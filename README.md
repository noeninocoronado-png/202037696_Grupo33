# Sistema de monitoreo y control de procesos industriales

Curso: Lenguajes Interpretados (202037696) - UNAD
Grupo: 33

## Integrantes y roles
| Integrante | Rol |
|---|---|
| Noe Niño Coronado | Líder de Integración y Auditor PEP 8 |
| Nestor Fabian Gomez Alvarado | Redactor Técnico y Revisor de Calidad |

## Descripción
Sistema en Python que integra módulos de control para procesos
industriales: una planta solar fotovoltaica, una destiladora de
bioetanol y un brazo robótico con servomotores.

## Módulos
| Archivo | Autor | Función |
|---|---|---|
| `control_banco_baterias.py` | Noe | Control por umbrales del voltaje del banco de baterías |
| `consulta_phocos_mppt.py` | Noe | Consulta segura de registros del controlador Phocos MPPT |
| `optimizacion_cpu.py` | Noe | Validación de frecuencia del inversor optimizada |
| `control_caudal_destilacion.py` | Nestor | Control de caudal en destiladora de bioetanol |
| `optimizacion_servomotores.py` | Nestor | Conversión optimizada de ángulos de servomotores |

## Estándar
Todo el código sigue PEP 8: 4 espacios de indentación, nombres en
snake_case, constantes en mayúsculas y líneas de máximo 79 caracteres.

## Ejecución
python control_banco_baterias.py
python consulta_phocos_mppt.py
python optimizacion_cpu.py
python control_caudal_destilacion.py
python optimizacion_servomotores.py
