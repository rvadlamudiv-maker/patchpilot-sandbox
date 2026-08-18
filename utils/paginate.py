def paginate(items, offset, limit):
    end = offset + limit
    if end > len(items):
        end = len(items)
    return items[offset:end]
