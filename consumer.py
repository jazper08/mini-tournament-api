
import requests

# GROUP 10 - MINI TOURNAMENT SCOREBOARD
# PARTNER API: JEEPNEY ROUTE FINDER

BASE_URL = "http://127.0.0.1:5000"

results = []


def test_api(name, method, endpoint, expected_status, data=None):
    """Send a request and record whether the test passes."""

    try:
        response = requests.request(
            method=method,
            url=BASE_URL + endpoint,
            json=data,
            timeout=10
        )

        actual_status = response.status_code

        try:
            response_data = response.json()
        except ValueError:
            response_data = {
                "error": "Response is not valid JSON"
            }

        print(f"\n{name}")
        print(f"Method: {method}")
        print(f"Endpoint: {endpoint}")
        print(f"Status Code: {actual_status}")
        print(f"Response: {response_data}")

        passed = (
            actual_status == expected_status
            and response.headers.get(
                "Content-Type", ""
            ).lower().startswith("application/json")
        )

        results.append({
            "name": name,
            "passed": passed
        })

        if passed:
            print("Result: PASSED")
        else:
            print("Result: FAILED")

        return response_data if passed else None

    except requests.exceptions.RequestException as error:
        print(f"\n{name}")
        print(f"Connection Error: {error}")
        print("Result: FAILED")

        results.append({
            "name": name,
            "passed": False
        })

        return None


print("=" * 45)
print("GROUP 10 - API CONSUMER TEST")
print("PARTNER: JEEPNEY ROUTE FINDER")
print("=" * 45)


# TEST 1: GET ALL ROUTES
test_api(
    "GET ALL ROUTES",
    "GET",
    "/routes",
    200
)


# TEST 2: GET ONE ROUTE
test_api(
    "GET ONE ROUTE",
    "GET",
    "/routes/1",
    200
)


# TEST 3: POST - ADD ROUTE
new_route = {
    "route_number": "25",
    "origin": "Mabalacat",
    "destination": "Dau",
    "fare": 15
}

created = test_api(
    "POST ADD ROUTE",
    "POST",
    "/routes",
    201,
    new_route
)


# Get the actual ID created by the API
created_id = None

if isinstance(created, dict):
    route = created.get("route", {})

    if isinstance(route, dict):
        created_id = route.get("route_id")


# TEST 4: PUT - UPDATE ROUTE
if created_id is not None:

    updated_route = {
        "route_number": "25",
        "origin": "Mabalacat",
        "destination": "Angeles City",
        "fare": 18
    }

    test_api(
        "PUT UPDATE ROUTE",
        "PUT",
        f"/routes/{created_id}",
        200,
        updated_route
    )

else:
    print("\nPUT UPDATE ROUTE")
    print("Result: FAILED - No created route ID")
    results.append({
        "name": "PUT UPDATE ROUTE",
        "passed": False
    })


# TEST 5: DELETE ROUTE
if created_id is not None:

    test_api(
        "DELETE ROUTE",
        "DELETE",
        f"/routes/{created_id}",
        200
    )

else:
    print("\nDELETE ROUTE")
    print("Result: FAILED - No created route ID")
    results.append({
        "name": "DELETE ROUTE",
        "passed": False
    })


# TEST 6: ERROR HANDLING - ROUTE NOT FOUND
error_result = test_api(
    "GET INVALID ROUTE",
    "GET",
    "/routes/999",
    404
)

if isinstance(error_result, dict):
    print("Error Handled:", error_result.get("error"))


# SUMMARY REPORT
print("\n" + "=" * 45)
print("          SUMMARY REPORT")
print("=" * 45)

for result in results:
    name = result["name"]
    status = "PASSED" if result["passed"] else "FAILED"
    print(f"{name}: {status}")

total_tests = len(results)
passed_tests = sum(
    1 for result in results if result["passed"]
)
failed_tests = total_tests - passed_tests

print("-" * 45)
print(f"Total Tests: {total_tests}")
print(f"Passed: {passed_tests}")
print(f"Failed: {failed_tests}")
print("=" * 45)
