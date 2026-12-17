# rizamohamed/kinetic-so101

## Resumen

Kinetic SO-101 es un predictor determinista de vídeo para robótica publicado por el usuario rizamohamed en Hugging Face. No es una red neuronal: es un modelo geométrico implementado en Python y NumPy que, a partir de una única imagen RGB de cámara fija y una secuencia de consignas articulares a 30 Hz, genera el vídeo futuro de un brazo robótico SO-101 negro sobre una superficie clara y estima cuándo se mueve un cubo azul. No requiere descarga de pesos ni inferencia remota, y funciona íntegramente en CPU.

El modelo está diseñado para la tarea concreta de "pick blue cube into blue tray" del dataset `mohsinarf/so101_pick_blue_cube_into_tray`. Su relevancia radica en que demuestra que una proyección geométrica explícita con warps de imagen puede superar a baselines estáticos y a proyecciones más simples en métricas de predicción condicional de imagen (PSNR y edge F1), con un coste computacional mínimo y sin entrenamiento.

La arquitectura es completamente no aprendida: proyecta siluetas del brazo y del cubo mediante geometría de cámara aproximada, aplica retardos y suavizado a las consignas articulares y compone la imagen final. El repositorio ocupa 0.0 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo geométrico determinista (proyección de siluetas y warps de imagen), sin pesos aprendidos |
| Parametros totales | 0 (no hay pesos entrenados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; secuencia de acciones T frames a 30 Hz |
| Tipos de cuantizacion | No aplica (código Python + NumPy, sin pesos) |
| Idiomas soportados | Inglés (documentación y etiquetas) |
| Licencia | MIT |
| Formato de pesos | No hay pesos; código fuente Python y archivos de configuración (`config.json`, `projection.py`, `original.py`, `run.py`) |

## Arquitectura y entrenamiento

El modelo no tiene entrenamiento ni pesos. El módulo `projection.py` recibe la imagen inicial y las consignas secuencialmente: para el frame t dispone como máximo de las consignas hasta t−1. Aplica un retardo de tres frames adicionales a las consignas y avanza un 42% hacia cada objetivo retardado. Mezcla proyecciones de silueta nítidas y suavizadas, añade una sombra y preserva el soporte fijo del brazo. La geometría subyacente (`original.py`) aproxima la calibración de cámara, las posiciones articulares del robot y la región agarrada.

El dataset describe los ángulos articulares en grados; el modelo aplica seis multiplicadores heurísticos motivados por el recorrido articular aproximado. Ni la conversión ni la pose de cámara son calibraciones medidas. La segmentación por color depende de este brazo negro concreto, la mesa clara, el cubo azul y la bandeja azul mayor. Si no se identifican las regiones iniciales, la CLI repite la primera imagen reescalada e informa `fallback: true` (ningún episodio evaluado necesitó este fallback).

## Capacidades

- Predicción condicional de vídeo futuro (image-to-video) a partir de una imagen RGB fija y consignas articulares.
- Proyección geométrica de un brazo SO-101 y detección temporal del movimiento de un cubo azul.
- Funcionamiento íntegro en CPU sin descarga de checkpoints ni llamadas de inferencia remotas.
- Entrada: `first_rgb` (600×800×3, uint8) y `actions` (T×6, float32 a 30 Hz) con columnas shoulder pan, shoulder lift, elbow flexion, wrist flexion, wrist roll y gripper position.
- Salida: array T×128×128×3 uint8 con los frames 1 a T en orden RGB (excluye la imagen de entrada).
- No soporta tool calling, agentes, razonamiento multi-turno ni capacidades multilingües más allá del inglés en la documentación.
- No tiene modo thinking, visión general ni audio.

## Casos de uso

- Evaluación de políticas robóticas en simulación ligera: el modelo permite previsualizar el resultado visual de una secuencia de consignas articulares antes de ejecutarla en un robot real, útil para depurar trayectorias en un entorno de laboratorio con cámara fija.
- Generación de datos sintéticos de vídeo para entrenamiento: al no requerir GPU ni pesos, se pueden generar miles de rollouts visuales de la tarea "pick blue cube into blue tray" para aumentar datasets de robótica.
- Validación de datasets de demostraciones: comparar los frames reales de un episodio grabado con la predicción del modelo ayuda a detectar anomalías en las consignas o en la calibración de la cámara.
- Benchmarking de modelos de vídeo predictivo: sirve como baseline geométrico fuerte (20.067 dB PSNR en episodios posteriores) frente al que medir modelos aprendidos de image-to-video.
- Educación y prototipado en robótica: al ser código Python legible con dos dependencias fijadas, es adecuado para enseñar cinemática, proyección de cámara y evaluación de predicciones visuales.
- Integración en pipelines de CI para robótica: el script `run.py` con entrada `request.npz` y salida `predicted.npy` permite tests de regresión deterministas sobre la proyección geométrica sin infraestructura de GPU.
- Análisis de sensibilidad a las consignas: modificar columnas de `actions` y observar el efecto en el vídeo predicho para estudiar qué articulaciones dominan el movimiento del cubo.

## Benchmarks y rendimiento

Evaluación sobre los 40 episodios de la tarea de colocación de cubo. Episodios 0–5 para desarrollo; el método se congeló antes de evaluar en los episodios 6–39 (34 episodios posteriores).

| Forecast | Development PSNR | Development edge F1 | Later PSNR | Later edge F1 |
|---|---:|---:|---:|---:|
| Repetir la primera imagen | 15.023 dB | 0.6626 | 15.083 dB | 0.6535 |
| Proyección original del brazo | 18.687 dB | 0.7124 | 18.238 dB | 0.6924 |
| Brazo y cubo originales | 18.856 dB | 0.7174 | 18.337 dB | 0.6955 |
| Kinetic SO-101 | 20.893 dB | 0.7199 | 20.067 dB | 0.6884 |

En los 34 episodios posteriores, el modelo redujo el error cuadrático medio RGB agrupado un 67.5% frente a repetir el frame cero. Su PSNR mejoró sobre los tres baselines en todos los episodios. El edge F1 superó al baseline estático en 28 de 34 episodios posteriores, aunque el modelo original de brazo y cubo retuvo un edge F1 medio ligeramente mejor. El informe cubre 12.800 frames futuros (2.046 de desarrollo y 10.754 posteriores), con resize por área a 128×128, PSNR sobre el error cuadrático RGB medio del episodio y edge F1 con escala de grises, suavizado gaussiano 3×3 y Canny con umbrales 50 y 100 y gradientes L2, permitiendo un píxel de error por eje en precisión y recall.

## Requisitos de hardware

- VRAM: 0 GB; el modelo no usa GPU ni pesos.
- GPU recomendadas: no aplica; funciona en CPU.
- Cabe en cualquier equipo con Python 3.12 y dos dependencias fijadas en `requirements.txt`.
- Despliegue: ejecución local con `python run.py --demo --output demo.npy` o `python run.py --input request.npz --output predicted.npy`. No hay integración con vLLM, llama.cpp, Ollama ni TGI porque no existen pesos.
- Latencia y throughput: no disponibles en la información proporcionada; al ser operaciones NumPy sobre arrays de 128×128 y T frames, el coste es bajo pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | PSNR (later) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kinetic SO-101 | Geométrico determinista | 0 | Imagen 600×800 + T×6 acciones | 20.067 dB | MIT | Hugging Face |
| Baseline "repeat first image" | Estático | 0 | Imagen inicial | 15.083 dB | No aplica | Incluido en la evaluación |
| Proyección original del brazo | Geométrico simple | 0 | Imagen + acciones | 18.238 dB | No aplica | Incluido en la evaluación |
| Brazo y cubo originales | Geométrico simple | 0 | Imagen + acciones | 18.337 dB | No aplica | Incluido en la evaluación |

No se dispone de comparación con modelos aprendidos de image-to-video o de robótica en la información proporcionada.

## Limitaciones y advertencias

- Sesgos y dependencia de dominio: la segmentación por color depende de un brazo negro, mesa clara, cubo azul y bandeja azul mayor concretos; no generaliza a otros robots, colores o configuraciones de cámara.
- Calibración aproximada: ni la conversión de grados a la geometría ni la pose de cámara son calibraciones medidas; los seis multiplicadores heurísticos son aproximados.
- No elige consignas: las consignas del teleoperador pueden codificar feedback humano, pero el modelo no puede decidirlas, verificar contacto físico ni recuperar superficies ocultas.
- Las métricas miden predicción condicional de imagen en una única configuración de cámara; no demuestran manipulación autónoma ni generalización a un robot nuevo.
- Riesgo de fallback: si no se identifican las regiones iniciales, la CLI repite la primera imagen reescalada y marca `fallback: true`.
- Licencia MIT: permite uso comercial sin restricciones, pero el código y los datos de evaluación no incluyen footage original ni trazas articulares.
- Idioma: solo inglés en documentación; no hay soporte multilingüe.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/rizamohamed/kinetic-so101
- Página de investigación: https://rizamohamed.com/kinetic/
- Studio (Space): https://huggingface.co/spaces/rizamohamed/kinetic
- Resultados: https://rizamohamed-kinetic.static.hf.space/results.html
- Colección Kinetic: https://huggingface.co/collections/rizamohamed/kinetic-6b24057713635b33e9981ee6
- Dataset fuente: https://huggingface.co/datasets/mohsinarf/so101_pick_blue_cube_into_tray
- MuJoCo Menagerie SO-101: https://github.com/google-deepmind/mujoco_menagerie/tree/3abca2e302625cec9429c49806121ea2855cef81/robotstudio_so101
