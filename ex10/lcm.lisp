(defun my-gcd (a b)
  (if (= b 0)
      a
      (my-gcd b (mod a b))))

(defun my-lcm (a b)
  (/ (* a b) (my-gcd a b)))

(defun main ()
  (format t "Enter two numbers: ")
  (finish-output)
  (let ((a (read))
        (b (read)))
    (format t "GCD = ~a~%" (my-gcd a b))
    (format t "LCM = ~a~%" (my-lcm a b))))

(main)
