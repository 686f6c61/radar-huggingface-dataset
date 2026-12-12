# OsaurusAI/Dexter-1-0.8B-MXFP8

## Resumen

Dexter-1-0.8B-MXFP8 es una cuantización calibrada en formato MXFP8 (e4m3 con escala compartida e8m0, `group_size=32`) para Apple Silicon MLX del modelo SteelmanLabs/Dexter-1-0.8B. No es un modelo de chat generativo, sino una política VLA (vision-language-action) especializada en control de ratón para agentes de interfaz gráfica, lo que el autor denomina un "System 1" de control motor visual. Lo publica OsaurusAI como parte de su catálogo de pesos optimizados para el runtime Osaurus en macOS.

El modelo subyacente, desarrollado por Steelman Labs, se construye sobre un backbone visión-lenguaje `qwen3_5` de 0,8B (Holo-3.1-0.8B) al que se añaden cabezas personalizadas para puntero, gestos y estado de tarea. En cada paso consume dos fotogramas de escritorio separados 200 ms, un recorte foveal alrededor del cursor, 60 estados de historial del cursor y una instrucción de tarea, y predice coordenadas objetivo (x, y), acciones de botón o scroll y el estado de finalización de la tarea en un único prefill causal.

La relevancia de esta ficha es doble: por un lado, demuestra una cuantización de 8 bits con calibración que reduce el error de puntero medio de 6,78 px a 0,98 px frente a la versión sin calibrar, manteniendo latencia de paso de 82,3 ms en un Apple M5 Max; por otro, ejemplifica el despliegue de políticas de computer-use en hardware de consumo Apple, un nicho hasta ahora dominado por GPUs de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA sobre backbone vision-lenguaje `qwen3_5` (Holo-3.1-0.8B) con cabezas personalizadas de puntero, gestos y estado de tarea |
| Parametros totales | 0,8B (backbone); parámetros de cabezas VLA no disponibles por separado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (e4m3 + escala compartida e8m0, `group_size=32`, `bits=8`); checkpoint original en BF16/FP32 |
| Idiomas soportados | no disponible (las instrucciones de tarea se infieren en inglés en los fixtures, pero no se declara cobertura multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shard único alineado de 887,7 MB), librería `mlx` |

## Arquitectura y entrenamiento

El backbone es un transformer visión-lenguaje de la familia `qwen3_5` con 24 capas de lenguaje y 12 bloques visuales, más un merger de parches visuales. Sobre él, Steelman Labs añade 13 tensores personalizados que constituyen la política de control: `pointer_head`, `step_expert`, `task_status_head`, `state_proj` y `head_tokens`. La inferencia es causal y de un solo paso: el modelo procesa la observación multimodal (dos frames, recorte foveal, historial de cursor e instrucción) y emite directamente la acción, sin bucle autoregresivo de texto.

La cuantización de OsaurusAI afecta a las 24 capas de lenguaje, los 12 bloques visuales, el merger de parches y `embed_tokens`, mientras que las 13 cabezas VLA, normas, biases, `patch_embed`, `pos_embed`, `conv1d`, `A_log` y `dt_bias` se mantienen en precisión completa. Se omite el tensor `lm_head` por no usarse en inferencia VLA. La calibración se realizó contra el runner BF16 de referencia sobre episodios GUI retenidos de 1280×800 y los fixtures oficiales `fire_0.npz`, `fire_1.npz` y `fire_2.npz`. No se dispone de información sobre el dataset de entrenamiento original (número de tokens, composición, uso de RLHF o DPO).

## Capacidades

- Predicción de coordenadas de puntero (x, y) sobre capturas de escritorio de 1280×800.
- Clasificación de acciones de ratón: clic, doble clic, pulsación de botones y scroll.
- Detección de estado de tarea (completada o en curso) mediante la cabeza `task_status_head`.
- Procesamiento multimodal de dos fotogramas consecutivos separados 200 ms para capturar movimiento.
- Uso de recorte foveal alrededor del cursor para precisión sub-píxel en zonas densas de UI.
- Integración de 60 estados de historial del cursor como contexto de trayectoria.
- Ejecución de instrucciones de tarea en lenguaje natural (p. ej. "Click the blue Submit button", "Open the File menu").
- Inferencia en un único prefill causal, sin generación de texto intermedia.
- No soporta tool calling, function calling, agentes multi-paso conversacionales ni modo thinking: es una política de acción, no un modelo de chat.

## Casos de uso

- Automatización de pruebas de interfaz gráfica: el modelo recibe capturas de la app bajo test y una instrucción de clic, y devuelve coordenadas con error sub-píxel (0,95 px máximo en episodios retenidos), lo que permite orquestar suites de regresión visual sin selectores DOM.
- Agentes de computer-use en macOS: al ejecutarse sobre MLX en Apple Silicon con 82,3 ms por paso, puede integrarse en bucles de control en tiempo real sobre un Mac de sobremesa o portátil, sin GPU dedicada.
- Asistencia a usuarios con movilidad reducida: traducción de instrucciones verbales o textuales en acciones de ratón precisas sobre el escritorio, con la cabeza de estado de tarea informando de la finalización.
- RPA ligera en estaciones de trabajo Apple: sustitución de scripts frágiles basados en coordenadas fijas por una política que se adapta a cambios de layout dentro del mismo dominio visual.
- Investigación en políticas VLA: servir como referencia cuantizada de 8 bits para estudiar el impacto de la calibración MXFP8 en tareas de control motor visual, con métricas de paridad publicadas frente a BF16.
- Prototipado de demos interactivas: el tamaño de 887,7 MB permite distribuir el checkpoint junto a una aplicación de escritorio y cargarlo en memoria unificada de un Mac moderno.
- Evaluación de robustez de agentes GUI: los fixtures de paridad oficiales (`fire_0`, `fire_1`, `fire_2`) ofrecen un conjunto reproducible para comparar variantes de cuantización o de backbone.

## Benchmarks y rendimiento

Datos de paridad publicados por el autor frente al runner BF16 de referencia, medidos en Apple M5 Max:

| Metrica (pantalla 1280x800) | MXFP8 sin calibrar (RTN) | MXFP8 calibrado (publicado) |
|---|---:|---:|
| Error medio de puntero en fixtures oficiales | 6,78 px | 0,98 px (-85,5 %) |
| Error máximo de puntero en fixtures oficiales | 15,25 px | 1,93 px (-87,3 %) |
| Similitud coseno del estado oculto en fixtures oficiales | 0,99954 | 0,99988 |
| Error medio de puntero en episodios GUI retenidos | 0,46 px | 0,25 px (-45,9 %) |
| Error máximo de puntero en episodios GUI retenidos | 2,30 px | 0,95 px (sub-píxel) |
| Similitud coseno del estado oculto en episodios retenidos | 0,99944 | 0,99984 |
| Latencia de paso extremo a extremo (M5 Max, en caliente) | 82,3 ms | 82,3 ms (BF16: 80,0 ms) |

Desglose por fixture de paridad:

| Fixture | Tarea | Error de puntero vs BF16 | Diferencia máxima en estado de tarea |
|---|---|---:|---:|
| `fire_0.npz` | Click the blue Submit button | 0,44 px | 7,0e-6 |
| `fire_1.npz` | Click the Cancel button | 0,56 px | 3,0e-6 |
| `fire_2.npz` | Open the File menu | 1,93 px | 3,3e-5 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es un LLM de propósito general.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el shard pesa 887,7 MB, por lo que la inferencia cabe holgadamente en 2 GB de memoria unificada, incluyendo buffers de activación.
- GPU recomendadas: Apple Silicon con soporte MLX; el autor verifica en Apple M5 Max. No se ha validado en GPUs NVIDIA ni AMD, ya que el formato MXFP8 de MLX es específico de Apple Silicon.
- Cabe en GPU de consumo: sí, en cualquier Mac con chip M-series (M1 o posterior) con al menos 8 GB de memoria unificada; no aplica a GPUs de consumo NVIDIA por la dependencia de MLX.
- Opciones de despliegue: runtime `dexter_mlx` del repositorio Steelman-Labs/dexter, con carga personalizada de pares `.weight`/`.scales`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de chat estándar.
- Latencia y throughput: 82,3 ms por paso en M5 Max en caliente, frente a 80,0 ms en BF16; el autor no publica throughput agregado ni latencia en otros chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OsaurusAI/Dexter-1-0.8B-MXFP8 | 0,8B | no disponible | MXFP8 safetensors / `dexter_mlx` | Apache 2.0 | Hugging Face (0 descargas) |
| SteelmanLabs/Dexter-1-0.8B | 0,8B | no disponible | BF16 / `dexter_mlx` | Apache 2.0 | Hugging Face |
| OsaurusAI/Holo-3.1-0.8B-MXFP8 | 0,8B | no disponible | MXFP8 safetensors / Osaurus chat | Apache 2.0 | Hugging Face |

La comparación con Holo-3.1-0.8B-MXFP8 es pertinente porque comparte backbone y cuantización, pero Holo es un VLM de chat de computer-use, mientras que Dexter es una política de control motor. No se dispone de datos de benchmarks comparables entre ambos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat: no genera texto ni responde preguntas; su salida son coordenadas, acciones y estado de tarea. Usarlo como VLM conversacional producirá resultados sin sentido.
- Dependencia estricta de `dexter_mlx`: el cargador estándar `load_backbone_weights` no lee checkpoints MXFP8; es necesario aplicar la lógica de cuantización y mapeo descrita en la model card.
- Dependencia de plataforma: MLX y MXFP8 están atados a Apple Silicon; no hay ruta de despliegue en CUDA, ROCm ni CPU genérica.
- Dominio visual restringido: validado en escritorios de 1280×800; no se han publicado resultados en otras resoluciones, escalas HiDPI ni sistemas operativos distintos de macOS.
- Riesgo de alucinación de acción: como política de control, puede emitir clics plausibles pero incorrectos en interfaces no vistas; el estado de tarea tiene diferencias de hasta 3,3e-5 frente a BF16, lo que en producción conviene monitorizar.
- Idiomas: no se declara cobertura multilingüe; los fixtures y tareas de validación están en inglés.
- Sesgos: no se documentan sesgos demográficos ni de contenido, pero al operar sobre capturas de escritorio puede heredar sesgos de los datasets de entrenamiento originales, no publicados.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; la responsabilidad de validación en producción recae en el integrador.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/OsaurusAI/Dexter-1-0.8B-MXFP8
- Modelo base: https://huggingface.co/SteelmanLabs/Dexter-1-0.8B
- Variante de chat del mismo backbone: https://huggingface.co/OsaurusAI/Holo-3.1-0.8B-MXFP8
- Repositorio del runtime: https://github.com/Steelman-Labs/dexter
