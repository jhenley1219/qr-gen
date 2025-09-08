import qrcode

url = input("Enter a URL: ")

img = qrcode.make(url)

img.save("qrcode.png")
