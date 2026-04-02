export interface Student {
  id: string;
  name: string;
  email: string;
  grade: string;
  phone?: string;
  address?: string;
}

export type StudentCreate = Omit<Student, 'id'>;
