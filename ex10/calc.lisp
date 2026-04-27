(defun calculator ()
  (loop
    (format t "~%--- Calculator Menu ---~%")
    (format t "1. Add~%2. Subtract~%3. Multiply~%4. Divide~%5. Exit~%")
    (format t "Enter choice: ")
    (finish-output)

    (let ((choice (read)))
      (if (= choice 5)
          (progn
            (format t "Exiting...~%")
            (return))
          
          (progn
            (format t "Enter two numbers: ")
            (finish-output)
            (let ((a (read))
                  (b (read)))
              
              (cond
                ((= choice 1)
                 (format t "Result = ~a~%" (+ a b)))

                ((= choice 2)
                 (format t "Result = ~a~%" (- a b)))

                ((= choice 3)
                 (format t "Result = ~a~%" (* a b)))

                ((= choice 4)
                 (if (= b 0)
                     (format t "Error: Division by zero~%")
                     (format t "Result = ~a~%" (/ a b))))

                (t
                 (format t "Invalid choice~%")))))))))

(calculator)
