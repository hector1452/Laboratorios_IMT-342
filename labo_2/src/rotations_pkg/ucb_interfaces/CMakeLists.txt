cmake_minimum_required(VERSION 3.5)
project(ucb_interfaces)

# Encontrar ament_cmake y rosidl generators
find_package(ament_cmake REQUIRED)
find_package(rosidl_default_generators REQUIRED)

# Generar interfaces
rosidl_generate_interfaces(${PROJECT_NAME}
  "srv/Rot.srv"
)

# Exportar dependencias de runtime
ament_export_dependencies(rosidl_default_runtime)

# Finalizar paquete
ament_package()

