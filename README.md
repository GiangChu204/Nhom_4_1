Chạy YoloV5 với TensorRT Engine trên Jetson.
==========

Kho lưu trữ này chứa hướng dẫn từng bước để xây dựng và chuyển đổi mô hình YoloV5 thành TensorRT engine trên Jetson. Đã được kiểm thử trên Jetson Nano hoặc Jetson Xavier.

Vui lòng cài đặt Jetpack OS phiên bản 4.6 theo hướng dẫn của Nvidia và thực hiện các bước bên dưới. Hãy làm theo từng bước được đề cập trong các video dưới đây:

Xây dựng YoloV5 TensorRT Engine trên Jetson Nano: https://www.youtube.com/watch?v=ErWC3nBuV6k

Nhận diện đối tượng YoloV5 TensorRT Engine trên Jetson Nano: https://www.youtube.com/watch?v=-Vu65N1NRWw

Jetson Xavier:

<img src="videos/out.jpg" width="800"/>

Cài đặt các thư viện
=============
Vui lòng cài đặt các thư viện dưới đây:

    $ sudo apt-get update
	$ sudo apt-get install -y liblapack-dev libblas-dev gfortran libfreetype6-dev libopenblas-base libopenmpi-dev libjpeg-dev zlib1g-dev
	$ sudo apt-get install -y python3-pip
	

Cài đặt các gói Python bên dưới
=============
Numpy đã được cài sẵn với Jetpack, vì vậy hãy đảm bảo gỡ cài đặt nó trước, sau đó xác nhận xem nó đã được gỡ chưa. Sau đó cài đặt các gói bên dưới:

    $ numpy==1.19.0
	$ pandas==0.22.0
	$ Pillow==8.4.0
	$ PyYAML==3.12
	$ scipy==1.5.4
	$ psutil
	$ tqdm==4.64.1
	$ imutils

Cài đặt PyCuda
=============
Trước tiên chúng ta cần xuất một số đường dẫn

	$ export PATH=/usr/local/cuda-10.2/bin${PATH:+:${PATH}}
	$ export LD_LIBRARY_PATH=/usr/local/cuda-10.2/lib64:$LD_LIBRARY_PATH
	$ python3 -m pip install pycuda --user
	

Cài đặt Seaborn
=============

    $ sudo apt install python3-seaborn
	
Cài đặt torch & torchvision
=============

	$ wget https://nvidia.box.com/shared/static/fjtbno0vpo676a25cgvuqc1wty0fkkg6.whl -O torch-1.10.0-cp36-cp36m-linux_aarch64.whl
	$ pip3 install torch-1.10.0-cp36-cp36m-linux_aarch64.whl
	$ git clone --branch v0.11.1 https://github.com/pytorch/vision torchvision
	$ cd torchvision
	$ sudo python3 setup.py install 
	
### Không bắt buộc nhưng là thư viện hữu ích
sudo python3 -m pip install -U jetson-stats==3.1.4

Đây là bước hoàn tất cài đặt tất cả các thư viện cần thiết.

------------------------------------------------------------------------------------------

Tạo file wts từ file pt
=============
Yolov5s.pt và Yolov5n.pt đã được cung cấp sẵn trong repo. Nhưng nếu muốn, bạn có thể tải xuống bất kỳ phiên bản nào khác của mô hình yolov5. Sau đó chạy lệnh dưới đây để chuyển đổi file .pt thành file .wts

	$ cd JetsonYoloV5
	$ python3 gen_wts.py -w yolov5s.pt -o yolov5s.wts
	
Biên dịch (Make)
=============
Tạo thư mục build bên trong yolov5. Sao chép file wts vừa tạo vào thư mục build và chạy các lệnh bên dưới. Nếu dùng mô hình tùy chỉnh, hãy đảm bảo cập nhật kNumClass trong yolov5/src/config.h

	$ cd yolov5/
	$ mkdir build
	$ cd build
	$ cp ../../yolov5s.wts .
	$ cmake ..
	$ make 
	
Xây dựng file Engine
=============

    $ ./yolov5_det -s yolov5s.wts yolov5s.engine s
	

Kiểm thử file Engine
=============

	$ ./yolov5_det -d yolov5s.engine ../images
	
Lệnh này sẽ thực hiện suy luận (inferencing) trên các ảnh và kết quả đầu ra sẽ được lưu trong thư mục build.

-----------------------------------------------------------------------------------------

Nhận diện đối tượng bằng Python
=============
Sử dụng `app.py` để thực hiện suy luận trên bất kỳ file video hoặc camera nào.

	$ python3 app.py

Nếu bạn có mô hình tùy chỉnh, hãy đảm bảo cập nhật các danh mục (categories) theo các lớp của bạn trong `yolovDet.py`.