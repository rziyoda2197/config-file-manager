def sliding_window_statistics(arr, window_size):
    if window_size > len(arr):
        return "Window size cannot be greater than array length"

    result = []
    for i in range(len(arr) - window_size + 1):
        window = arr[i:i + window_size]
        mean = sum(window) / window_size
        median = sorted(window)[window_size // 2] if window_size % 2 != 0 else (sorted(window)[window_size // 2 - 1] + sorted(window)[window_size // 2]) / 2
        mode = max(set(window), key=window.count)
        std_dev = (sum((x - mean) ** 2 for x in window) / window_size) ** 0.5
        result.append({
            "mean": mean,
            "median": median,
            "mode": mode,
            "std_dev": std_dev
        })

    return result

# Test the function
arr = [1, 2, 3, 4, 5, 6, 7, 8, 9]
window_size = 3
print(sliding_window_statistics(arr, window_size))
```

Kodni ishlatish uchun quyidagilar kerak:

1. `arr` - bu sizning ma'lumotlar massivingiz.
2. `window_size` - bu sizning oynaning o'lchamini anglatadi.

Kod sizga oynaning har birida o'rtacha, o'rtacha, mod va standart sapma qiymatlarini qaytaradi.
