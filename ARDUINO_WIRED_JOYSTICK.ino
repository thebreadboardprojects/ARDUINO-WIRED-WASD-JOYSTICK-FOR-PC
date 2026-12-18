
const int joyX = A0;
const int joyY = A1;
const int joySW = 2;

void setup() {
  Serial.begin(9600);
  pinMode(joySW, INPUT_PULLUP);
}

void loop() {
  int xValue = analogRead(joyX);
  int yValue = analogRead(joyY);
  int button = digitalRead(joySW);

  // Send joystick values to Python
  Serial.print(xValue);
  Serial.print(",");
  Serial.print(yValue);
  Serial.print(",");
  Serial.println(button);

  delay(20);
}
