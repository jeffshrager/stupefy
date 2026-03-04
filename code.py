import board
import busio
import adafruit_mlx90640
import adafruit_ssd1306
import microcontroller
import time

microcontroller.cpu.frequency = 200_000_000
i2c = busio.I2C(board.SCL, board.SDA, frequency=1_000_000)

oled = adafruit_ssd1306.SSD1306_I2C(128, 32, i2c)
mlx = adafruit_mlx90640.MLX90640(i2c)
mlx.refresh_rate = adafruit_mlx90640.RefreshRate.REFRESH_16_HZ # Bumped speed for tracking

frame = [0] * 768

while True:
    try:
        mlx.getFrame(frame)
    except ValueError:
        continue 

    oled.fill(0)
    
    max_t = max(frame)
    min_t = min(frame)
    # Tight threshold to isolate the wand tip (top 10% of heat)
    threshold = min_t + (max_t - min_t) * 0.70
    
    oled.text(f"TIP: {max_t:.1f}C", 35, 0, 1)
    
    # Drawing tiny 1x1 squares centered on the screen
    for h in range(24):
        for w in range(32):
            t = frame[h * 32 + w]
            if t > threshold:
                # x: centered (Offset by 48 pixels)
                # y: shifted down by 8 pixels to clear text
                oled.pixel(w + 48, h + 8, 1)

    oled.show()
