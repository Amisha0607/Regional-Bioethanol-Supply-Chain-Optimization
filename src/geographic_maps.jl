# Map utilities: only CSV, DataFrames and Plots are needed.
using CSV, DataFrames, Plots

function load_map_data()
    polygons = CSV.read(joinpath("data", "raw", "minnesota_county_polygons.csv"),
        DataFrame; types=Dict(:fips=>String, :county_id=>String), missingstring="")
    labels = CSV.read(joinpath("data", "raw", "minnesota_county_labels.csv"),
        DataFrame; types=Dict(:fips=>String, :county_id=>String), missingstring="")
    study = dropmissing(labels, :county_id)
    @assert nrow(study) == 13 && length(unique(study.county_id)) == 13
    return polygons, labels, study
end

function map_frame(polygons, title_text; legend_position=false)
    study = dropmissing(polygons, :county_id)
    xmin, xmax = extrema(study.longitude)
    ymin, ymax = extrema(study.latitude)
    return plot(; title=title_text, xlabel="Longitude (°W shown negative)",
        ylabel="Latitude (°N)", xlims=(xmin-0.12,xmax+0.12),
        ylims=(ymin-0.09,ymax+0.09), aspect_ratio=1/cosd(44),
        legend=legend_position, grid=false, framestyle=:box,
        size=(1050,520), dpi=150, margin=5Plots.mm)
end

function county_background!(p, polygons)
    for g in groupby(polygons, [:fips,:part])
        plot!(p, Shape(g.longitude,g.latitude); color=:whitesmoke,
            linecolor=:lightgray, linewidth=0.5, label=false)
    end
    return p
end

# Bins have an explicit legend; each county is colored by its actual value.
function county_heatmap(polygons, study, ids, values, title_text, unit;
                        limits=nothing, colors=[:lightyellow,:gold,:orange,:orangered,:darkred])
    @assert length(ids)==length(values) && all(isfinite, values)
    value_by_id = Dict(string.(ids) .=> Float64.(values))
    @assert Set(keys(value_by_id)) == Set(string.(study.county_id))
    lo, hi = isnothing(limits) ? (0.0,maximum(values)) : limits
    hi = hi > lo ? hi : lo+1.0
    edges = range(lo,hi;length=6)
    p = map_frame(polygons,title_text;legend_position=:outerright)
    county_background!(p,polygons)
    seen = Set{Int}()
    for g in groupby(dropmissing(polygons,:county_id),[:county_id,:part])
        v = value_by_id[string(g.county_id[1])]
        j = clamp(searchsortedlast(edges,v),1,5)
        interval = string(round(edges[j];digits=2)," – ",round(edges[j+1];digits=2)," ",unit)
        show_label = !(j in seen)
        plot!(p,Shape(g.longitude,g.latitude);color=colors[j],linecolor=:white,
            linewidth=1.0,label=show_label ? interval : false)
        push!(seen,j)
    end
    for row in eachrow(study)
        j = clamp(searchsortedlast(edges,value_by_id[string(row.county_id)]),1,5)
        annotate!(p,row.longitude,row.latitude,text(row.county,8,j>=4 ? :white : :black))
    end
    return p
end

# Point-in-polygon test for masking the illustrative continuous surface.
function point_in_ring(x,y,xs,ys)
    inside = false
    j = length(xs)
    for i in eachindex(xs)
        if (ys[i]>y) != (ys[j]>y)
            crossing = (xs[j]-xs[i])*(y-ys[i])/(ys[j]-ys[i])+xs[i]
            if x < crossing
                inside = !inside
            end
        end
        j = i
    end
    return inside
end

function smooth_county_map(polygons,study,ids,values,title_text,unit)
    value_by_id = Dict(string.(ids) .=> Float64.(values))
    @assert Set(keys(value_by_id)) == Set(string.(study.county_id))
    v = [value_by_id[string(id)] for id in study.county_id]
    selected = dropmissing(polygons,:county_id)
    rings = [(collect(g.longitude),collect(g.latitude),extrema(g.longitude),extrema(g.latitude))
        for g in groupby(selected,[:county_id,:part])]
    xs = range(minimum(selected.longitude),maximum(selected.longitude);length=180)
    ys = range(minimum(selected.latitude),maximum(selected.latitude);length=90)
    surface = fill(NaN,length(ys),length(xs))
    for (iy,y) in enumerate(ys), (ix,x) in enumerate(xs)
        inside = any(a<=x<=b && c<=y<=d && point_in_ring(x,y,px,py)
            for (px,py,(a,b),(c,d)) in rings)
        if inside
            d2 = ((x .- study.longitude).*cosd(44)).^2 .+ (y .- study.latitude).^2
            weights = 1 ./ max.(d2,1e-10)
            surface[iy,ix] = sum(weights.*v)/sum(weights)
        end
    end
    p = map_frame(polygons,title_text)
    county_background!(p,polygons)
    heatmap!(p,collect(xs),collect(ys),surface; color=:turbo,
        clims=(0,max(maximum(v),1e-9)),colorbar=true,colorbar_title=unit,
        label=false,legend=false)
    for g in groupby(selected,[:county_id,:part])
        plot!(p,g.longitude,g.latitude;linecolor=:gray,linewidth=0.7,label=false)
    end
    for row in eachrow(study)
        annotate!(p,row.longitude,row.latitude,text(row.county,8,:black))
    end
    return p
end
