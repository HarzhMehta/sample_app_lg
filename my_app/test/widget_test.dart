import 'package:flutter_test/flutter_test.dart';
import 'package:lg_controller/app.dart';

void main() {
  testWidgets('App smoke test', (WidgetTester tester) async {
    // Build our app and trigger a frame.
    await tester.pumpWidget(const LGControllerApp());

    // Verify it launches without error.
    expect(find.text('LG Controller'), findsOneWidget);
  });
}
