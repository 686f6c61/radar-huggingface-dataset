# yeager1225/Emelia

## Resumen

Emelia es un sistema de aprendizaje por refuerzo para locomanipulacion de humanoides, desarrollado por investigadores de la Universidad de Zhejiang. No es un modelo de lenguaje: se trata de una politica de control entrenada para que el robot humanoide Unitree G1 realice tareas de locomocion y manipulacion combinadas (transportar y empujar cajas de distintos tamanos) hacia destinos especificados. El repositorio publica el checkpoint de despliegue en formato ONNX y un conjunto de datos de referencia de trayectorias ejecutables por el robot.

El trabajo propone un bucle de exploracion-masteria-destilacion (exploration-mastery-distillation) que combina aprendizaje por refuerzo con destilacion hacia una politica autocontenida. El checkpoint `GR_e16000.onnx` (198 MB) integra un decodificador SONIC congelado dentro del grafo ONNX, de modo que la politica recibe observaciones de dimension 2060 y emite acciones de 29 grados de libertad, ademas de codigos enteros FSQ de dimension 64.

La relevancia actual reside en que el repositorio va acompanado de un dataset filtrado de 7.556 trayectorias verificadas mediante rollouts cerrados en MuJoCo, lo que facilita la reproducibilidad y el despliegue sim2sim sin dependencias pesadas. El proyecto esta liberado bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de aprendizaje por refuerzo con decodificador SONIC fusionado en grafo ONNX; bucle exploracion-masteria-destilacion |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX float) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | ONNX (checkpoint de despliegue); trayectorias en `.pt` (PyTorch float32) |

## Arquitectura y entrenamiento

Emelia se entrena mediante un bucle de tres fases (exploracion, masteria y destilacion) sobre el humanoide Unitree G1 de 29 grados de libertad. La politica final se distribuye como un grafo ONNX autocontenido que ya incorpora un decodificador SONIC congelado; la interfaz de inferencia es `obs [1, 2060]` hacia `action [1, 29]`, con salida adicional de codigos enteros FSQ `[1, 64]`. Esto permite ejecutar simulacion sim2sim en MuJoCo con solo `mujoco` y `onnxruntime`.

El conjunto de datos parte de 8.406 clips de entrenamiento con comprobacion de marcha (v3.2). Cada trayectoria se verifico con 5 rollouts de seguimiento cerrado en MuJoCo usando el propio checkpoint, incluyendo perturbaciones de ±1,5 cm y ±2 grados en la posicion y orientacion del objeto. Se descartaron los clips que fallaban 3 o mas de los 5 ensayos, resultando en 7.556 trayectorias fisicamente rastreables (89,89 por ciento de retencion). Las trayectorias se muestrean a 50 Hz (dt = 0,02 s) y cada fichero `.pt` es un tensor float32 de forma `(T, 630)` que codifica posicion y cuaternion de pelvis, velocidades lineales y angulares, posiciones y velocidades articulares de los 29 DoF, estado del objeto, poses de eslabones y contactos por cuerpo.

## Capacidades

- Locomanipulacion de humanoides: ejecuta tareas combinadas de locomocion y manipulacion sobre el Unitree G1.
- Cinco tareas concretas: `01_largebox_carry`, `02_smallbox_carry`, `03_plasticbox_push`, `09_largebox_push` y `10_plasticbox_carry`.
- Navegacion hacia destino: la politica acepta un objetivo de posicion (por ejemplo, `--goal 1.2 0.3`) y genera la accion motora correspondiente.
- Control de 29 grados de libertad con salida de acciones continuas y codigos discretos FSQ.
- Despliegue sim2sim directo en MuJoCo mediante `onnxruntime`, sin necesidad de framework de aprendizaje.
- Generacion de video de demostracion (`--out demo.mp4`) en el script de despliegue.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Investigacion en locomanipulacion: servir de referencia reproducible para comparar nuevos metodos de RL sobre el Unitree G1, gracias a la publicacion conjunta de checkpoint y dataset.
- Despliegue sim2sim rapido: validar politicas en MuJoCo con solo `mujoco` y `onnxruntime`, sin instalar el stack completo de entrenamiento.
- Generacion de datos sinteticos de calidad: usar las 7.556 trayectorias filtradas como base para entrenar o evaluar politicas de imitacion.
- Evaluacion de robustez: emplear el protocolo de 5 rollouts con perturbaciones de ±1,5 cm y ±2 grados para medir la fiabilidad de un controlador.
- Prototipado de tareas de transporte y empuje en almacen simulado: las cinco tareas cubren carry y push sobre cajas grandes, pequenas y de plastico.
- Formacion y docencia: el pipeline de quickstart (clonar, instalar, descargar, ejecutar) facilita demostraciones en cursos de robotica y RL.
- Benchmarking de controladores: usar el checkpoint como linea base frente a nuevas politicas en las mismas cinco tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la tasa de retencion del filtrado del dataset, resumida a continuacion.

| Tarea | Original (v3.2) | Conservadas | Descartadas | Tasa de retencion | Tamano del archivo |
| --- | ---: | ---: | ---: | ---: | ---: |
| `01_largebox_carry` | 1733 | 1714 | 19 | 98,9 % | 1588,0 MB |
| `02_smallbox_carry` | 1741 | 1193 | 548 | 68,5 % | 1029,8 MB |
| `03_plasticbox_push` | 1601 | 1395 | 206 | 87,1 % | 1290,8 MB |
| `09_largebox_push` | 1665 | 1620 | 45 | 97,3 % | 1772,2 MB |
| `10_plasticbox_carry` | 1666 | 1634 | 32 | 98,1 % | 1680,3 MB |
| **Total** | **8406** | **7556** | **850** | **89,9 %** | **7361,1 MB** |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint ONNX ocupa 198 MB, por lo que la huella en memoria es reducida.
- GPU recomendadas: no especificadas; al ejecutarse con `onnxruntime`, puede correr en CPU o en GPU compatibles con ONNX Runtime.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del grafo, aunque el dato no esta confirmado en la informacion disponible.
- Opciones de despliegue: `onnxruntime` sobre MuJoCo mediante `deploy/sim2sim.py`; el repositorio incluye `deploy/requirements.txt` y `deploy/download_models.py`.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio completo ocupa 1,9 GB; el dataset filtrado suma aproximadamente 7,36 GB segun la tabla de la model card.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros modelos de locomanipulacion para humanoides con los que comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Ambito restringido: solo cubre cinco tareas de transporte y empuje sobre el Unitree G1; no generaliza a otros robots ni a tareas fuera de ese conjunto.
- Dependencia del simulador: la validacion reportada es sim2sim en MuJoCo; no se documenta despliegue en hardware real.
- Rendimiento desigual por tarea: la tarea `02_smallbox_carry` retuvo solo el 68,5 por ciento de las trayectorias, lo que sugiere mayor dificultad o menor fiabilidad.
- Sin datos de benchmarks estandar: no hay metricas comparables con la literatura mas alla de la tasa de retencion del filtrado.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento textual; cualquier uso fuera del control robotico no aplica.
- Licencia MIT: permite uso comercial, pero conviene revisar las dependencias (MuJoCo, ONNX Runtime) y los terminos del dataset.
- Ausencia de informacion sobre sesgos, alucinacion o limitaciones linguisticas, al no tratarse de un modelo generativo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/yeager1225/Emelia
- Pagina del proyecto: https://nangongyeee.github.io/Emelia/
- arXiv: https://arxiv.org/abs/2612.16207
- PDF: https://arxiv.org/pdf/2612.16207
- Codigo y despliegue: https://github.com/Nangongyeee/Emelia
