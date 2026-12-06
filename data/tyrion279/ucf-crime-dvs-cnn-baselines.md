# Tyrion279/ucf-crime-dvs-cnn-baselines

## Resumen

`Tyrion279/ucf-crime-dvs-cnn-baselines` no es un modelo de lenguaje, sino un repositorio de checkpoints de referencia (baselines) para deteccion debilmente supervisada de anomalias en video sobre el conjunto UCF-Crime-DVS, un corpus de frames de camara de eventos. Lo publica el usuario Tyrion279 como material reproducible asociado a un proyecto de investigacion: cinco arquitecturas CNN (dos grandes y tres pequenas) entrenadas con tres semillas cada una, lo que suma 15 ejecuciones y 30 checkpoints. El repositorio pesa 9,5 GB porque cada checkpoint incluye el estado del optimizador, que representa dos tercios de su tamano.

El interes practico esta en que ofrece una linea base completa y auditable para una tarea concreta: clasificar ventanas de 16 frames de eventos como normales o anomalas usando solo etiquetas a nivel de video (MIL, multiple instance learning). Incluye no solo los pesos, sino tambien las puntuaciones sobre los 290 videos de test oficiales, los registros por epoca y las sumas de verificacion SHA256, lo que permite reproducir las tablas de resultados sin reentrenar.

Es relevante ahora porque el conjunto UCF-Crime-DVS y la deteccion de anomalias con camaras de eventos son areas activas, y disponer de baselines publicos con semillas multiples y metricas de falsos positivos (FAR) facilita comparaciones honestas. No obstante, conviene subrayar que son modelos de investigacion con rendimiento modesto (AUC de frame entre 54 y 70) y sin licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 2D (Wide-ResNet-50-2 y CNN pequena) y CNN 3D (ResNet-34 y CNN 3D pequena); no es un transformer ni un modelo de lenguaje |
| Parametros totales | 66,93 M (`cnn2d_wrn50`), 63,47 M (`cnn3d_r34`), 0,44 M (`cnn2d`), 0,30 M (`cnn3d` y `cnn3d_frame`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de 16 frames de eventos a resolucion 720x1280 |
| Tipos de cuantizacion | no disponible (solo se distribuyen checkpoints PyTorch en `.pt`) |
| Idiomas soportados | no aplica (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `.pt` (PyTorch, incluye estado del optimizador); puntuaciones en `.pkl`, metricas en `.json` y `.jsonl` |

## Arquitectura y entrenamiento

El repositorio contiene cinco configuraciones. `cnn2d_wrn50` aplica una Wide-ResNet-50-2 sobre los 16 frames de eventos apilados como 32 canales de entrada (dos canales por frame). `cnn3d_r34` usa una 3D ResNet-34 que procesa directamente la dimension temporal, de altura y de anchura. Las tres restantes son redes pequenas: una CNN 2D sobre frames apilados (`cnn2d`), una CNN 3D (`cnn3d`) y la misma CNN 3D con `per_frame=true`, que emite una puntuacion por frame en lugar de una por ventana (`cnn3d_frame`).

Todos los modelos se entrenan desde cero, sin pesos preentrenados, sobre frames de eventos de 720x1280 agrupados en ventanas de 16 frames. El objetivo es una perdida MIL (multiple instance learning), con 20 epocas, optimizador AdamW y schedule de learning rate coseno, usando las semillas 525, 526 y 527. Los dos modelos grandes emplean `--lr 1e-4` y los pequenos el valor por defecto `1e-3`. No se menciona RLHF, DPO ni aumentos de datos especificos; la innovacion tecnica es la reproducibilidad (tres semillas, registros por epoca, checksums) y la separacion explicita entre seleccion de checkpoint sobre test (`best_test.pt`) y sobre validacion (`best.pt`).

## Capacidades

- Deteccion binaria de anomalias en secuencias de frames de camara de eventos (normal frente a anomalo).
- Puntuacion a nivel de ventana de 16 frames (`cnn2d_wrn50`, `cnn3d_r34`, `cnn2d`, `cnn3d`).
- Puntuacion a nivel de frame individual (`cnn3d_frame` con `per_frame=true`).
- Aprendizaje debilmente supervisado: solo requiere etiquetas a nivel de video, no anotaciones temporales.
- Evaluacion estandarizada mediante `common/eval_auc.py`, que calcula AUC de frame y tasa de falsos positivos (FAR).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Investigacion en deteccion de anomalias en video: sirve como linea base reproducible para comparar nuevos metodos sobre UCF-Crime-DVS, ya que incluye tres semillas y las puntuaciones de test listas para calcular AUC y FAR.
- Vigilancia con camaras de eventos: los modelos puntuan ventanas de 16 frames para senalar posibles incidentes, aprovechando la baja latencia (entre 2,8 y 19,8 ms por ventana en A100) para procesamiento en tiempo casi real.
- Deteccion de eventos en entornos de bajo consumo: `cnn2d` (0,44 M de parametros, 5,3 MB) y `cnn3d` (0,30 M, 3,6 MB) pueden desplegarse en dispositivos con recursos limitados, a costa de mayor FAR.
- Analisis forense y revision de grabaciones: `cnn3d_frame` ofrece puntuacion por frame, util para localizar el instante concreto de una anomalia dentro de un video.
- Validacion de pipelines de datos de camara de eventos: los checkpoints y sus checksums SHA256 permiten verificar que un pipeline de preprocesado reproduce las puntuaciones publicadas.
- Educacion y formacion: el repositorio documenta el flujo completo (entrenamiento, seleccion de checkpoint, evaluacion con AUC y FAR) y sirve como ejemplo de buenas practicas de reproducibilidad en vision por computador.

## Benchmarks y rendimiento

Resultados de `common/eval_auc.py` sobre los 290 videos de test oficiales, media ± desviacion tipica sobre tres semillas. FAR es la proporcion de frames normales, sobre todos los videos de test, que puntuan 0,5 o mas.

| Ejecuciones | `best_test.pt`: AUC de frame | FAR | `best.pt`: AUC de frame | FAR | Latencia (ms por ventana, A100) |
|---|---|---|---|---|---|
| `cnn2d_wrn50_lr1e-4` | 67,70 ± 1,22 | 24,03 ± 23,96 | 59,97 ± 6,47 | 50,42 ± 14,00 | 12,9 |
| `cnn3d_r34_lr1e-4` | 69,79 ± 7,25 | 19,46 ± 11,62 | 64,23 ± 8,12 | 65,33 ± 14,34 | 7,0 |
| `cnn2d` | 62,15 ± 2,35 | 69,96 ± 42,35 | 47,28 ± 4,71 | 71,98 ± 13,28 | 2,8 |
| `cnn3d` | 66,01 ± 4,13 | 74,80 ± 33,10 | 40,88 ± 2,74 | 85,52 ± 2,31 | 19,1 |
| `cnn3d_frame` | 54,64 ± 3,91 | 13,96 ± 1,69 | 52,89 ± 1,97 | 9,25 ± 1,65 | 19,8 |

El metodo MSF, que introdujo el conjunto de datos, reporta 65,01 de AUC de frame y 3,27 de FAR. Los autores advierten de que `best_test.pt` se selecciona evaluando sobre test en cada epoca, de modo que sus cifras son optimistas y comparables a las del paper; `best.pt` se elige sobre una particion de validacion de 241 videos tomada de la lista oficial de entrenamiento y no correlaciona bien con el rendimiento en test.

## Requisitos de hardware

- VRAM estimada para inferencia: los checkpoints incluyen estado del optimizador, pero para inferencia solo se cargan los pesos; `cnn2d_wrn50` (66,93 M) y `cnn3d_r34` (63,47 M) ocupan unos cientos de MB en precision completa, y las variantes pequenas apenas unos MB.
- GPU recomendadas: los datos de latencia se midieron en una A100. Cualquier GPU con suficiente memoria para cargar el modelo y procesar ventanas de 16 frames a 720x1280 es valida.
- Cabe en GPU de consumo: si, las cinco configuraciones caben en tarjetas consumer (RTX 4090, RTX 3090, etc.), especialmente las tres pequenas.
- Opciones de despliegue: PyTorch nativo, cargando los `.pt` con el codigo del repositorio de codigo del proyecto; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 2,8 ms (cnn2d), 7,0 ms (cnn3d_r34), 12,9 ms (cnn2d_wrn50), 19,1 ms (cnn3d) y 19,8 ms (cnn3d_frame) por ventana en A100, segun `latency.json` de la ejecucion con semilla 525 de cada modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | AUC de frame (test) | FAR | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `cnn3d_r34_lr1e-4` (este repo) | 63,47 M | 16 frames de eventos | 69,79 ± 7,25 | 19,46 ± 11,62 | no disponible | Hugging Face |
| `cnn2d_wrn50_lr1e-4` (este repo) | 66,93 M | 16 frames apilados (32 canales) | 67,70 ± 1,22 | 24,03 ± 23,96 | no disponible | Hugging Face |
| MSF (metodo del paper del dataset) | no disponible | no disponible | 65,01 | 3,27 | no disponible | codigo publicado por los autores |
| `cnn3d_frame` (este repo) | 0,30 M | 16 frames, puntuacion por frame | 54,64 ± 3,91 | 13,96 ± 1,69 | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks tipo MMLU, HumanEval o GSM8K.
- Rendimiento modesto: el mejor AUC de frame ronda 70 y el FAR es alto y muy variable entre semillas (desviaciones de hasta ±23,96 puntos), lo que limita su uso en produccion sin post-procesado o umbrales calibrados.
- `best_test.pt` se selecciona sobre el conjunto de test, por lo que sus metricas son optimistas; para una evaluacion honesta debe usarse `best.pt` o una particion de validacion propia.
- La particion de validacion de 241 videos no correlaciona bien con el test: una AUC de validacion alta no garantiza buen rendimiento en test.
- Sesgos conocidos: no se documentan analisis de sesgo; el conjunto UCF-Crime-DVS puede heredar sesgos de las categorias de crimen y de las condiciones de grabacion.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos (FAR de hasta 99,95 en algunas ejecuciones de `cnn2d` y `cnn3d`).
- Restricciones de licencia: no se declara licencia, por lo que el uso comercial queda sin autorizacion explicita y requiere contactar con el autor.
- El repositorio pesa 9,5 GB por incluir el estado del optimizador; para inferencia conviene descargar solo lo necesario o usar `--exclude "*.pt"` para obtener solo puntuaciones y registros (9 MB).
- Los frames de entrada son de camara de eventos a 720x1280; no se garantiza su funcionamiento con video RGB convencional sin adaptacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tyrion279/ucf-crime-dvs-cnn-baselines
- Conjunto de datos UCF-Crime-DVS y metodo MSF: no disponible en la informacion proporcionada
- Repositorio de codigo del proyecto (entrenamiento, carga y evaluacion): no disponible en la informacion proporcionada
- Paper de referencia del dataset: no disponible en la informacion proporcionada
- Demo o espacio interactivo: no disponible
