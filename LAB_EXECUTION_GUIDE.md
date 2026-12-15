# Hướng dẫn hoàn thiện & lấy minh chứng trên GitHub + Coursera Lab

Codebase và cấu hình đã được dựng hoàn chỉnh. Để có đủ **33/33 minh chứng thật** trước khi nhấn **Submit assignment**, thực hiện lần lượt các bước sau:

---

## Bước 1: Đưa project lên GitHub (Public) & Lấy 6 Public URLs

1. Tạo repository **Public** trên GitHub (ví dụ: `devops-capstone-project`).
2. Cập nhật `cuacaniuthung` trong `README.md` (dòng build status badge) và `tekton/pipelinerun.yaml` (`repo-url`).
3. Push toàn bộ code lên nhánh `main`:
   ```bash
   git init
   git add .
   git commit -m "feat: complete Customer Accounts microservice and DevOps pipeline"
   git branch -M main
   git remote add origin https://github.com/cuacaniuthung/devops-capstone-project.git
   git push -u origin main
   ```
4. Mở tab **Actions** trên GitHub, kiểm tra workflow `CI Build` chạy xanh hoàn toàn:
   - Lưu log các step thành công vào file **`ci-workflow-done`** (Task 19).
   - Xác nhận badge trên `README.md` hiển thị `passing`.
5. Lấy **6 Public GitHub URLs** (trỏ thẳng đến từng file):
   - Task 1: `https://github.com/cuacaniuthung/devops-capstone-project/blob/main/README.md`
   - Task 2: `https://github.com/cuacaniuthung/devops-capstone-project/blob/main/user-story.md`
   - Task 7: `https://github.com/cuacaniuthung/devops-capstone-project/blob/main/setup.cfg`
   - Task 21: `https://github.com/cuacaniuthung/devops-capstone-project/blob/main/.github/workflows/ci-build.yaml`
   - Task 22: `https://github.com/cuacaniuthung/devops-capstone-project/blob/main/service/__init__.py`
   - Task 29: `https://github.com/cuacaniuthung/devops-capstone-project/blob/main/Dockerfile`

---

## Bước 2: Tạo GitHub Project (Kanban Board) & Chụp 16 Screenshots

Tạo 7 User Stories theo mẫu trong `user-story.md` và chụp ảnh toàn bảng (thấy rõ tên story + tên cột) theo từng giai đoạn:

1. **Planning (Sprint 1):**
   - `planning-userstories-done.png`: tất cả stories ở cột `New Issues` (Task 3).
   - `planning-productbacklog-done.png`: stories dưới `Ice Box` (Task 4).
   - `planning-labels-done.png`: stories ở `Product Backlog` gắn nhãn `Technical Debt` / `Enhancement` (Task 5).
   - `planning-kanban-done.png`: stories ở `Sprint Backlog`, có estimate và gán `Sprint 1` (Task 6).
2. **REST API (Done):**
   - `rest-techdebt-done.png`: *"Setting up the development environment"* ở `Done` (Task 8).
   - `read-accounts.png`: *"Read an account from the service"* ở `Done` (Task 9).
   - `list-accounts.png`: *"List all accounts in the service"* ở `Done` (Task 10).
   - `update-accounts.png`: *"Update an account in the service"* ở `Done` (Task 11).
   - `delete-accounts.png`: *"Delete an account from the service"* ở `Done` (Task 12).
   - `sprint2-plan.png`: 2 stories mới trong `Sprint Backlog` của `Sprint 2` (Task 18).
3. **CI & Security (Done):**
   - `ci-kanban-done.png`: *"Need the ability to automate continuous integration checks"* ở `Done` (Task 20).
   - `security-kanban-done.png`: *"Need to add security headers and CORS policies"* ở `Done` (Task 24).
   - `sprint3-plan.png`: 3 stories thêm vào `Sprint 3` (Task 25).
4. **Docker, Kubernetes & CD (Done):**
   - `kube-docker-done.png`: *"Containerize your microservice using Docker"* ở `Done` (Task 27).
   - `kube-kubernetes-done.png`: *"Deploy your Docker image to Kubernetes"* ở `Done` (Task 28).
   - `cd-pipeline-done.png`: *"Create a CD pipeline to automate deployment to Kubernetes"* ở `Done` (Task 33).

---

## Bước 3: Chạy Docker, Kubernetes & Tekton trên Coursera Lab

Clone repo của bạn vào môi trường **Coursera Skills Network Lab / OpenShift**, sau đó chạy các lệnh sau:

### 3.1. Docker & Kubernetes (Tasks 26, 30, 31)
```bash
# Build Docker image và lưu thông tin (Task 30)
docker build -t accounts:1 .
docker images accounts:1 > kube-images

# Deploy lên Kubernetes (hoặc thay kubectl bằng oc nếu dùng OpenShift)
kubectl apply -f deploy/
kubectl get deployments,pods,replicasets,services > kube-deploy-accounts

# Port-forward để mở trên internal web browser port 8080 (Task 26)
kubectl port-forward service/accounts 8080:8080
```
- Mở internal browser tại `http://localhost:8080`, copy toàn bộ JSON output (`{"name":"Account REST API Service",...}`) lưu vào **`kube-app-output`** (Task 26).

### 3.2. Tekton Continuous Deployment (Task 32 – 5 điểm)
```bash
# Cài đặt tasks, pipeline và chạy PipelineRun
kubectl apply -f tekton/tasks.yaml
kubectl apply -f tekton/pipeline.yaml
kubectl apply -f tekton/pipelinerun.yaml

# Theo dõi và xuất TOÀN BỘ logs ra pipelinerun.txt
tkn pipelinerun logs cd-pipeline-run-1 -f > pipelinerun.txt
```
- Kiểm tra file `pipelinerun.txt` bảo đảm chứa đầy đủ log các bước (`clone` → `lint` → `tests` → `build` → `deploy`) và trạng thái thành công cuối cùng.
