# realhandinc/realhand-teleop

## Resumen

RealHand Teleop es un paquete de software y activos de robotica publicado por RealHand Inc. en Hugging Face. No se trata de un modelo de IA en el sentido habitual: no contiene pesos preentrenados ni un modelo neuronal. Es un conjunto de integracion para teleoperar el robot bimanual RealHand P7, equipado con las manos diestras L6, O6 o L20, desde un casco PICO 4 Ultra a traves de OpenXR, Isaac Sim, Isaac Lab e Isaac Teleop.

El paquete resuelve el problema de conectar un dispositivo XR comercial con un simulador fisico de robotica y un robot bimanual con manos diestras, incluyendo retargeting de manos, cinematica inversa de doble brazo basada en Pink y calibracion de guantes RealForce. Es relevante para laboratorios de robotica que necesitan capturar demostraciones de manipulacion diestra para entrenamiento de politicas (imitation learning, RL) sin depender de hardware propietario cerrado.

El repositorio ocupa 0,2 GB y contiene activos USD, URDF y mallas, scripts de lanzamiento y calibracion, y una celda de trabajo de inspeccion y kitting autocontenida. La licencia es doble, Apache 2.0 y BSD 3-Clause, y el resto de dependencias (Isaac Sim, Isaac Lab, Isaac Teleop, CloudXR, runtime de PICO y SDK de FFG) se distribuyen por separado bajo sus propias licencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (paquete de software y activos de robotica; no es un modelo neuronal) |
| Parametros totales | No disponible (no contiene pesos de modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el paquete y la documentacion estan en ingles) |
| Licencia | Apache 2.0 y BSD 3-Clause (doble) |
| Formato de pesos | No aplica; activos en USD, URDF y mallas |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento. El paquete integra tres capas: el simulador NVIDIA Isaac Sim 6.0.0.1, el framework Isaac Lab (rama `release/3.0.0-beta2`, commit `1a88953ca1cd246feebb9e33b8d381c2c0b4736d`) e Isaac Teleop 1.3.105rc1 como capa de entrada XR. La comunicacion XR se realiza mediante OpenXR y CloudXR inalambrico desde el PICO 4 Ultra.

La cinematica inversa de doble brazo se resuelve con Pink, una libreria de IK basada en QP. El retargeting de manos admite tres modos: controladores PICO (pose de brazo por controlador y articulaciones de mano por gatillo), seguimiento de manos OpenXR con esqueleto de 26 articulaciones, y modo `controller_ffg` que combina poses de brazo por controlador con articulaciones de mano leidas de guantes RealForce mediante el SDK Python puro de FFG. La geometria de colision del torso usa descomposicion convexa para liberar el espacio lateral donde se apoyan los brazos en reposo.

## Capacidades

- Teleoperacion bimanual del robot RealHand P7 con las manos L6, O6 o L20, seleccionables mediante `P7_REALHAND_HAND_MODEL=l6|o6|l20`.
- Tres modos de entrada seleccionables con `P7_REALHAND_INPUT_MODE=controller|handtracking|controller_ffg`.
- Seguimiento de manos OpenXR con esqueleto de 26 articulaciones para retargeting de dedos.
- Lectura y calibracion de guantes RealForce (FFG) en tiempo de ejecucion y en modo offline.
- Cinematica inversa de doble brazo con Pink para resolver poses de brazo a partir de objetivos de muneca.
- Activos USD versionados con ensamblajes de brida de muneca verificados, resueltos directamente por las configuraciones de `isaaclab_assets`.
- Celda de trabajo de inspeccion y kitting autocontenida, con gravedad y autocolision de mano activadas por defecto.
- Soporte de montaje impreso en 3D para controladores PICO en configuraciones con guantes FFG.

## Casos de uso

- Captura de demostraciones para imitation learning: el modo `handtracking` registra trayectorias de brazo y dedos sobre el P7 en Isaac Lab, generando datasets de manipulacion diestra reutilizables para entrenar politicas.
- Investigacion en manipulacion bimanual: la celda de inspeccion y kitting permite reproducir tareas de ensamblaje con dos brazos y manos de 6 a 20 grados de libertad por mano, con fisica y colisiones activas.
- Evaluacion de retargeting de guantes: el modo `controller_ffg` compara la fidelidad de los guantes RealForce frente al seguimiento OpenXR en las mismas tareas, util para validar hardware de captura.
- Desarrollo de algoritmos de IK: la integracion con Pink permite experimentar con solvers de doble brazo y comparar estrategias de resolucion ante objetivos de muneca alcanzables o singulares.
- Formacion y teleoperacion remota: con CloudXR y PICO 4 Ultra, un operador puede controlar el robot simulado de forma inalambrica, lo que sirve para prototipar interfaces de operacion antes de desplegar en hardware real.
- Pruebas de regresion de activos roboticos: los paquetes USD versionados permiten verificar que cambios en mallas, bridas o limites articulares no rompen las configuraciones de Isaac Lab en integracion continua.
- Prototipado de montajes fisicos: el soporte impreso en 3D para controladores PICO facilita replicar la configuracion de captura en laboratorio sin comprar utillaje adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de exito de tareas, latencia de teleoperacion ni tasas de error de retargeting.

## Requisitos de hardware

- GPU NVIDIA con driver Linux reciente compatible con Isaac Sim; validar con `nvidia-smi`. No se especifica VRAM minima en la informacion disponible.
- Sistema operativo probado: Ubuntu 24.04.4 LTS, Python 3.12.3.
- Isaac Sim 6.0.0.1, Isaac Lab `release/3.0.0-beta2` e Isaac Teleop 1.3.105rc1 como dependencias obligatorias en todos los modos.
- Casco PICO 4 Ultra con controladores y ruta OpenXR a traves de Isaac Teleop.
- Runtime CloudXR para el flujo inalambrico actual; requiere aceptar la EULA de NVIDIA CloudXR una vez antes del primer uso.
- SDK Python puro de FFG (`FFG_realhand_pure_python`) solo para el modo `controller_ffg`.
- No se documentan latencias ni throughput estimados. La primera cocion de colisiones del torso puede tardar mas en el primer arranque.

## Comparativa con modelos similares

| Proyecto | Tipo | Robot soportado | Entrada XR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RealHand Teleop | Paquete de integracion y activos | RealHand P7 con manos L6, O6 y L20 | PICO 4 Ultra via OpenXR y CloudXR | Apache 2.0 y BSD 3-Clause | Hugging Face |
| Isaac Lab Teleop (NVIDIA) | Framework de teleoperacion | Generico, segun activos | OpenXR | BSD 3-Clause | GitHub de NVIDIA |
| ALOHA / Mobile ALOHA | Stack de bajo coste | ALOHA y variantes | Teleoperacion fisica con brazos lider | MIT (segun repositorio) | GitHub |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de IA: no puede usarse para generacion de texto, codigo ni ninguna tarea cognitiva. Cualquier expectativa en ese sentido es un error de clasificacion del repositorio.
- El paquete no incluye pesos, runtimes de NVIDIA ni el SDK externo de FFG; sin instalar Isaac Sim, Isaac Lab, Isaac Teleop, CloudXR y el runtime de PICO por separado, no funciona.
- La compatibilidad esta verificada unicamente con las versiones listadas; otras versiones de Isaac Sim o Isaac Lab pueden romper la resolucion de activos o los entry points de OpenXR.
- Dependencia de hardware propietario: casco PICO 4 Ultra y, opcionalmente, guantes RealForce. No hay soporte documentado para otros cascos o sistemas de captura.
- La licencia del repositorio es doble (Apache 2.0 y BSD 3-Clause), pero las dependencias externas imponen terminos adicionales, incluida la EULA de CloudXR, que puede restringir el uso comercial del flujo inalambrico.
- El repositorio tiene 0 descargas y 3 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de contexto porque no aplican a este tipo de artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/realhandinc/realhand-teleop
- Licencia: https://huggingface.co/realhandinc/realhand-teleop/blob/main/LICENSE
- Documentacion de activos de Isaac Lab: https://huggingface.co/realhandinc/realhand-teleop/tree/main/assets/isaaclab
- Guia de compatibilidad: https://huggingface.co/realhandinc/realhand-teleop/blob/main/COMPATIBILITY.md
- SDK Python puro de FFG: https://github.com/RealHand-Robotics/FFG_realhand_pure_python
- Isaac Sim: https://developer.nvidia.com/isaac/sim
- Isaac Lab: https://github.com/isaac-sim/IsaacLab
- Isaac Teleop: https://github.com/NVIDIA/IsaacTeleop
- Pink (IK basada en QP): https://github.com/stephane-caron/pink
