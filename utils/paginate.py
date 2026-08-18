def paginate(items, offset, limit):
    if offset < 0:
        offset = 0
    if limit < 0:
        limit = 0

    end = min(offset + limit, len(items))
    return items[offset:end]
