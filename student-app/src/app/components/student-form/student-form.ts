import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ReactiveFormsModule, FormBuilder, FormGroup, Validators } from '@angular/forms';
import { Router, ActivatedRoute, RouterModule } from '@angular/router';
import { StudentService } from '../../services/student';

@Component({
  selector: 'app-student-form',
  imports: [CommonModule, ReactiveFormsModule, RouterModule],
  templateUrl: './student-form.html',
  styleUrl: './student-form.css',
})
export class StudentForm implements OnInit {
  form!: FormGroup;
  isEditMode = false;
  studentId: string | null = null;
  loading = false;
  saving = false;
  error = '';

  grades = ['9', '10', '11', '12'];

  constructor(
    private fb: FormBuilder,
    private studentService: StudentService,
    private router: Router,
    private route: ActivatedRoute
  ) {}

  ngOnInit(): void {
    this.form = this.fb.group({
      name: ['', [Validators.required, Validators.minLength(2)]],
      email: ['', [Validators.required, Validators.email]],
      grade: ['', Validators.required],
      phone: [''],
      address: [''],
    });

    this.studentId = this.route.snapshot.paramMap.get('id');
    if (this.studentId) {
      this.isEditMode = true;
      this.loading = true;
      this.studentService.getStudent(this.studentId).subscribe({
        next: (student) => {
          this.form.patchValue(student);
          this.loading = false;
        },
        error: () => {
          this.error = 'Failed to load student data.';
          this.loading = false;
        },
      });
    }
  }

  onSubmit(): void {
    if (this.form.invalid) return;
    this.saving = true;
    this.error = '';
    const data = this.form.value;

    const request = this.isEditMode && this.studentId
      ? this.studentService.updateStudent(this.studentId, data)
      : this.studentService.createStudent(data);

    request.subscribe({
      next: () => {
        this.router.navigate(['/students']);
      },
      error: () => {
        this.error = 'Failed to save student. Please try again.';
        this.saving = false;
      },
    });
  }
}
