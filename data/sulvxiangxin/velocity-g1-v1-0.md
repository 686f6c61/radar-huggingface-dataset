# SuLvXiangXin/Velocity-G1-v1.0

## Resumen

Velocity-G1-v1.0 es una política de control de locomoción para el robot humanoide Unitree G1, publicada por el usuario SuLvXiangXin en Hugging Face. Convierte comandos de velocidad lineal y de giro en objetivos articulares a 50 Hz, es decir, actúa como el controlador de bajo nivel que traduce una orden de movimiento (avanzar, girar) en consignas para las articulaciones del robot. Se distribuye en formato ONNX junto con un fichero de configuración YAML que debe mantenerse en el mismo directorio.

El modelo no es un modelo de lenguaje ni un transformer generativo: es una política entrenada para control robótico, etiquetada con `robotics`, `unitree-g1`, `locomotion` y `velocity-control`. Su relevancia radica en que permite desplegar locomoción de tipo velocity-tracking sobre el Unitree G1 mediante un runtime ONNX estándar, integrándose en un flujo de trabajo de simulación a realidad (Sim2real Workbench).

La información pública disponible es muy escasa: el repositorio aparece con un tamaño de 0,0 GB, sin descargas ni likes, sin licencia declarada y sin descripción de arquitectura, datos de entrenamiento ni benchmarks. Todos los datos no documentados se indican explícitamente como no disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control para locomoción, exportada a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: control en tiempo real a 50 Hz) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) acompañado de `policy.yaml` |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna de la política (tipo de red, número de capas, dimensión de observaciones o acciones). El único dato técnico explícito es que la política opera a 50 Hz y transforma comandos de velocidad y giro en objetivos articulares para el Unitree G1.

Tampoco se documentan el número de tokens o pasos de entrenamiento, la composición del dataset, el simulador empleado ni si se aplicaron técnicas de RL, imitación o ajuste fino. La única referencia al proceso de despliegue es la inclusión de un script de importación dentro del repositorio Sim2real Workbench.

## Capacidades

- Generación de objetivos articulares para el Unitree G1 a partir de comandos de velocidad lineal y angular, a una frecuencia de control de 50 Hz.
- Control de locomoción con seguimiento de comandos de velocidad (velocity tracking).
- Control de giro (turning commands) además del desplazamiento.
- Exportación a ONNX, lo que permite inferencia con runtimes ONNX estándar.
- Integración mediante script de importación en el repositorio Sim2real Workbench.
- No dispone de capacidades de lenguaje, visión, tool calling ni razonamiento multi-paso: no es un modelo generativo.

## Casos de uso

- Control de locomoción en simulación: cargar `policy.onnx` y `policy.yaml` en un simulador del Unitree G1 para ejecutar comandos de velocidad y validar el comportamiento antes de pasar al robot físico.
- Despliegue en el robot real (sim2real): usar la política como controlador de bajo nivel que recibe comandos de velocidad de un planificador de alto nivel y genera objetivos articulares a 50 Hz.
- Integración en el Sim2real Workbench: importar el modelo con el script `velocity.py` para incorporarlo a los pipelines de entrenamiento y evaluación del repositorio.
- Teleoperación con comandos de velocidad: alimentar la política con las consignas generadas por un joystick o una interfaz de mando para mover el G1 de forma continua.
- Navegación de alto nivel: combinar la política con un módulo de planificación que emita comandos de velocidad (por ejemplo, desde un stack de navegación) para desplazar el robot por un entorno.
- Evaluación comparativa de políticas: servir como referencia de locomoción velocity-tracking en experimentos con el Unitree G1, midiendo el seguimiento de comandos frente a otras políticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB y no se documenta el tamaño del fichero `policy.onnx`.
- GPU recomendadas: no disponible. Al ser una política de control a 50 Hz, es probable que pueda ejecutarse en CPU o en hardware embebido, pero no se documenta.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime ONNX (ONNX Runtime) e integración mediante el script de importación del repositorio Sim2real Workbench (`python3 src/control/wbc/scripts/import/velocity.py /path/to/Velocity-G1-v1.0`).
- Latencia y throughput: no disponibles; la única referencia temporal es la frecuencia de control de 50 Hz (periodo de 20 ms).

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de locomoción para el Unitree G1.

## Limitaciones y advertencias

- No se declara licencia: el uso comercial y la redistribución quedan sin marco legal explícito y deben consultarse con el autor.
- No se documentan sesgos, pero al ser una política entrenada en simulación existe el riesgo habitual de brecha sim2real (diferencias de dinámica, fricción y sensores entre simulación y robot físico).
- La política está específicamente diseñada para el Unitree G1; no se garantiza su funcionamiento en otras plataformas.
- `policy.onnx` y `policy.yaml` deben mantenerse juntos en el mismo directorio; separarlos puede impedir la carga correcta.
- No hay información sobre el rango de comandos de velocidad soportado, condiciones de terreno, estabilidad ante perturbaciones ni comportamiento ante fallos.
- El repositorio no presenta descargas ni likes, y la documentación es mínima, por lo que el soporte y la madurez del proyecto son inciertos.
- No se documentan requisitos de versión de ONNX Runtime ni del Sim2real Workbench.

## Enlaces

- Hugging Face: https://huggingface.co/SuLvXiangXin/Velocity-G1-v1.0
