"""Comprehensive tests for Task Management API endpoints."""

import pytest


class TestCreateTask:
    """Tests for POST /tasks endpoint."""

    def test_create_task_success(self, client, sample_task):
        """Test creating a task with all fields."""
        # Arrange
        task_data = sample_task

        # Act
        response = client.post("/tasks", json=task_data)

        # Assert
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == task_data["title"]
        assert data["description"] == task_data["description"]
        assert data["status"] == task_data["status"]
        assert "id" in data
        assert "created_at" in data
        assert "updated_at" in data

    def test_create_task_minimal(self, client):
        """Test creating a task with only required fields."""
        # Arrange
        task_data = {"title": "Minimal Task"}

        # Act
        response = client.post("/tasks", json=task_data)

        # Assert
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == "Minimal Task"
        assert data["status"] == "pending"
        assert data["description"] is None

    def test_create_task_with_status(self, client):
        """Test creating a task with completed status."""
        # Arrange
        task_data = {"title": "Completed Task", "status": "completed"}

        # Act
        response = client.post("/tasks", json=task_data)

        # Assert
        assert response.status_code == 201
        assert response.json()["status"] == "completed"

    def test_create_task_missing_title(self, client):
        """Test creating a task without title fails."""
        # Arrange
        task_data = {"description": "No title"}

        # Act
        response = client.post("/tasks", json=task_data)

        # Assert
        assert response.status_code == 422

    def test_create_task_invalid_status(self, client):
        """Test creating a task with invalid status fails."""
        # Arrange
        task_data = {"title": "Task", "status": "invalid"}

        # Act
        response = client.post("/tasks", json=task_data)

        # Assert
        assert response.status_code == 422


class TestGetTasks:
    """Tests for GET /tasks endpoint."""

    def test_get_tasks_empty(self, client):
        """Test getting tasks when none exist."""
        # Act
        response = client.get("/tasks")

        # Assert
        assert response.status_code == 200
        assert response.json() == []

    def test_get_tasks_with_data(self, client, created_task):
        """Test getting tasks when tasks exist."""
        # Act
        response = client.get("/tasks")

        # Assert
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
        assert data[0]["id"] == created_task["id"]


class TestGetTaskById:
    """Tests for GET /tasks/{id} endpoint."""

    def test_get_task_success(self, client, created_task):
        """Test getting a task by valid ID."""
        # Act
        response = client.get(f"/tasks/{created_task['id']}")

        # Assert
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == created_task["id"]
        assert data["title"] == created_task["title"]

    def test_get_task_not_found(self, client):
        """Test getting a task with non-existent ID."""
        # Act
        response = client.get("/tasks/999")

        # Assert
        assert response.status_code == 404
        assert response.json()["detail"] == "Task not found"


class TestUpdateTask:
    """Tests for PUT /tasks/{id} endpoint."""

    def test_update_task_title(self, client, created_task):
        """Test updating task title."""
        # Arrange
        update_data = {"title": "Updated Title"}

        # Act
        response = client.put(f"/tasks/{created_task['id']}", json=update_data)

        # Assert
        assert response.status_code == 200
        data = response.json()
        assert data["title"] == "Updated Title"
        assert data["description"] == created_task["description"]

    def test_update_task_status(self, client, created_task):
        """Test updating task status to completed."""
        # Arrange
        update_data = {"status": "completed"}

        # Act
        response = client.put(f"/tasks/{created_task['id']}", json=update_data)

        # Assert
        assert response.status_code == 200
        assert response.json()["status"] == "completed"

    def test_update_task_not_found(self, client):
        """Test updating a non-existent task."""
        # Arrange
        update_data = {"title": "Updated"}

        # Act
        response = client.put("/tasks/999", json=update_data)

        # Assert
        assert response.status_code == 404

    def test_update_task_invalid_status(self, client, created_task):
        """Test updating task with invalid status."""
        # Arrange
        update_data = {"status": "invalid"}

        # Act
        response = client.put(f"/tasks/{created_task['id']}", json=update_data)

        # Assert
        assert response.status_code == 422


class TestDeleteTask:
    """Tests for DELETE /tasks/{id} endpoint."""

    def test_delete_task_success(self, client, created_task):
        """Test deleting an existing task."""
        # Act
        response = client.delete(f"/tasks/{created_task['id']}")

        # Assert
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == created_task["id"]

        # Verify deletion
        get_response = client.get(f"/tasks/{created_task['id']}")
        assert get_response.status_code == 404

    def test_delete_task_not_found(self, client):
        """Test deleting a non-existent task."""
        # Act
        response = client.delete("/tasks/999")

        # Assert
        assert response.status_code == 404


class TestHealthCheck:
    """Tests for GET / endpoint."""

    def test_health_check(self, client):
        """Test the health check endpoint."""
        # Act
        response = client.get("/")

        # Assert
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
