import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterModule } from '@angular/router';
import { Student } from '../../models/student';
import { StudentService } from '../../services/student';

@Component({
  selector: 'app-student-list',
  imports: [CommonModule, RouterModule],
  templateUrl: './student-list.html',
  styleUrl: './student-list.css',
})
export class StudentList implements OnInit {
  students: Student[] = [];
  loading = true;
  error = '';
  successMessage = '';

  constructor(private studentService: StudentService) {}

  ngOnInit(): void {
    this.loadStudents();
  }

  loadStudents(): void {
    this.loading = true;
    this.error = '';
    this.studentService.getStudents().subscribe({
      next: (data) => {
        this.students = data;
        this.loading = false;
      },
      error: () => {
        this.error = 'Failed to load students. Is the API server running?';
        this.loading = false;
      },
    });
  }

  deleteStudent(id: string, name: string): void {
    if (!confirm(`Delete student "${name}"?`)) return;
    this.studentService.deleteStudent(id).subscribe({
      next: () => {
        this.students = this.students.filter((s) => s.id !== id);
        this.successMessage = `Student "${name}" deleted successfully.`;
        setTimeout(() => (this.successMessage = ''), 4000);
      },
      error: () => {
        this.error = 'Failed to delete student.';
      },
    });
  }
}
