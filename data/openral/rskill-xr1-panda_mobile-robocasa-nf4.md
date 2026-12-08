# OpenRAL/rskill-xr1-panda_mobile-robocasa-nf4

## Resumen

XR-1 RoboCasa es un modelo de visión-lenguaje-acción (VLA) desarrollado por Xiaomi Robotics y empaquetado por OpenRAL como skill de robótica sobre el embodiment PandaMobile en el simulador RoboCasa. El modelo parte de un backbone Qwen3-VL-4B-Instruct al que se le acopla una cabeza de acción DiT de 36 capas, y está post-entrenado específicamente para tareas de manipulación de cocina (pick, place, open, close) en entornos RoboCasa. El checkpoint que nos ocupa es la variante cuantizada a 4 bits en formato NF4 del modelo base original en bf16.

La relevancia de esta ficha es doble. Por un lado, documenta un VLA de ~5B parámetros con licencia Apache-2.0, lo que lo hace atractivo para investigación y prototipado en robótica. Por otro, expone una restricción importante del ecosistema OpenRAL: la variante NF4 solo puede cargarse con OpenRAL Pro, mientras que el runtime open source carga únicamente pesos fp32, fp16 y bf16. Es decir, el repo que estamos describiendo (NF4, 3.2 GB) no es ejecutable con la versión abierta de OpenRAL, aunque sí lo sea el checkpoint upstream del que deriva.

Arquitectónicamente, el modelo consume tres vistas RGB de 256x256 (base izquierda, base derecha y muñeca) más un vector de estado de 8 dimensiones (siete articulaciones del brazo y un valor de pinza), y emite chunks de acciones delta-EEF de 7 dimensiones. La latencia presupuestada por chunk es de 120 segundos, un dato que refleja que no estamos ante un modelo de tiempo real sino ante un policy de planificación por chunks en simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA: backbone Qwen3-VL-4B-Instruct + cabeza de acción DiT de 36 capas |
| Parametros totales | 5.053.149.696 (safetensors); la model card indica 5,44B para el modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 (4 bits) en este repo; bf16 en el checkpoint upstream; runtime open source soporta fp32, fp16 y bf16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 3,2 GB) |

## Arquitectura y entrenamiento

El modelo combina un backbone de lenguaje y visión Qwen3-VL-4B-Instruct con una cabeza de acción basada en Diffusion Transformer (DiT) de 36 capas. El adaptador de OpenRAL rellena (pad) el estado físico de 8 dimensiones hasta el tensor interno de 60 dimensiones que espera XR-1, aplica un center crop de 0,95 según la receta de Xiaomi y devuelve únicamente los primeros siete canales de acción decodificados. El contrato de observación incluye tres frames RGB de 256x256 (cámara base izquierda, base derecha y muñeca) y el vector `observation.state` de forma `(8,)`; la salida es un chunk de acciones `(T, 7)` con delta XYZ, delta eje-ángulo y valor de pinza.

El entrenamiento parte de XR-1 5B y se post-entrena con los datos de benchmark RoboCasa de Xiaomi. No se especifican en la información disponible el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO. La model card menciona el paper arXiv:2607.15330 como referencia del modelo Xiaomi-Robotics-1. Un detalle técnico relevante es que el checkpoint requiere código custom de Transformers, por lo que la carga exige `OPENRAL_ALLOW_REMOTE_CODE=1`; OpenRAL lo ejecuta en un sidecar aislado con torch 2.9.1, transformers 4.57.1 y FlashAttention.

## Capacidades

- Manipulación robótica de cocina: acciones de pick, place, open y close sobre objetos de cocina en escenas RoboCasa.
- Percepción multi-vista: procesa tres streams RGB simultáneos (base izquierda, base derecha y muñeca) a 256x256 o superior.
- Control de brazo y pinza: consume estado de 8 dimensiones (siete articulaciones más gripper) y emite acciones delta-EEF de 7 dimensiones.
- Generación de chunks de acción: produce secuencias de T acciones por consulta, lo que permite ejecución por bloques en lugar de paso a paso.
- Comprensión visión-lenguaje heredada del backbone Qwen3-VL-4B-Instruct.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada.
- Capacidades multilingües: solo inglés (`en`).
- Capacidades especiales: cuantización NF4 para reducir huella de memoria; integración con el stack de simulación OpenRAL mediante manifiesto y sidecar.

## Casos de uso

- Investigación en VLA sobre RoboCasa: usar el checkpoint como baseline reproducible para comparar políticas de manipulación de cocina en el benchmark RoboCasa v0.2, aprovechando que el modelo base es Apache-2.0 y el adapter está documentado.
- Prototipado de políticas pick-and-place: el modelo ya está post-entrenado para pick y place de objetos de cocina, por lo que sirve para validar pipelines de percepción-acción sin entrenar desde cero.
- Manipulación de puertas y cajones: las acciones open y close permiten probar tareas de apertura y cierre en escenas de cocina simuladas, útiles para estudiar generalización en articulaciones.
- Evaluación de cuantización en robótica: comparar el comportamiento del checkpoint bf16 frente a la variante NF4 (con OpenRAL Pro) para medir la degradación de la política bajo cuantización de 4 bits.
- Integración de nuevos embodiments: el manifiesto y el contrato de observación/acción sirven como plantilla para adaptar XR-1 a otros robots con estado de 8 dimensiones y tres cámaras.
- Docencia y divulgación: al ser Apache-2.0 y ejecutable en GPUs de consumo en bf16, es un candidato razonable para cursos de robótica aprendida y demostraciones de VLA en simulación.
- Benchmarking de latencia y throughput: con un presupuesto declarado de 120.000 ms por chunk, sirve para dimensionar infraestructura de simulación y estudiar el coste de políticas basadas en DiT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se incluye ningún JSON de evaluación hasta completar una ejecución alineada con la versión upstream, y que las afirmaciones de integración se limitan a la validación de esquema y adaptador. Como dato cualitativo, en una ejecución propia de OpenRAL (2026-10-28, portátil con RTX de 8 GB, NF4 vía OpenRAL Pro, horizonte de 500 pasos, semillas 0–2) la política colocó la baguette en el armario en 2 de 3 episodios, a los 270 y 330 pasos.

| Benchmark | Resultado | Notas |
|---|---|---|
| RoboCasa v0.2 (oficial Xiaomi) | no disponible | No se ha reproducido con la versión upstream |
| RoboCasa (stack propio OpenRAL) | 2/3 episodios | RTX 8 GB, NF4, 500 pasos, semillas 0–2; baguette en armario a 270 y 330 pasos |

## Requisitos de hardware

- VRAM estimada: el repo NF4 ocupa 3,2 GB en disco; en bf16 el checkpoint upstream de ~5B parámetros requiere aproximadamente 10-11 GB de VRAM solo para pesos, más overhead de activaciones y del sidecar.
- GPU recomendadas: para bf16, una RTX 4090 (24 GB) o A100/H100; para NF4, una GPU de 8 GB es suficiente según la reproducción documentada.
- Cabe en GPU de consumo: sí, en bf16 en tarjetas de 12-16 GB con margen ajustado; en NF4 en tarjetas de 8 GB, pero solo mediante OpenRAL Pro.
- Opciones de despliegue: OpenRAL (sidecar PyTorch con torch 2.9.1, transformers 4.57.1 y FlashAttention); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y el pipeline es `robotics` con `inference: false` en el repo.
- Latencia y throughput: presupuesto declarado de 120.000 ms por chunk (`latency_budget.per_chunk_ms`); no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XR-1 RoboCasa NF4 (este repo) | 5,05B | no disponible | sin JSON publicado; 2/3 en stack propio | Apache-2.0 | Hugging Face; NF4 requiere OpenRAL Pro |
| Xiaomi-Robotics-1-RoboCasa (upstream bf16) | 5,44B | no disponible | no disponible | Apache-2.0 | Hugging Face; ejecutable en OpenRAL open source |
| Otros VLA de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye otros modelos VLA comparables con datos verificables, por lo que la comparativa se limita al par upstream/cuantizado del mismo modelo.

## Limitaciones y advertencias

- La variante NF4 de este repo no es ejecutable con OpenRAL open source: según ADR-0123, los formatos cuantizados (int8, fp8, int4/NF4, nvfp4) requieren OpenRAL Pro.
- El modelo solo soporta inglés y está especializado en escenas RoboCasa; no es un modelo generalista de robótica.
- No se han publicado resultados de benchmarks oficiales; las afirmaciones de rendimiento se limitan a validación de esquema e integración.
- La reproducción de OpenRAL no equivale a la puntuación publicada por Xiaomi, porque Xiaomi evalúa RoboCasa v0.2 y OpenRAL usa su propio stack de cocina fijado.
- Requiere `OPENRAL_ALLOW_REMOTE_CODE=1` para cargar el código custom de Transformers, lo que implica ejecutar código remoto y aumenta la superficie de riesgo.
- La latencia por chunk es alta (120 s de presupuesto), incompatible con control reactivo en tiempo real.
- Riesgo de alucinación: no evaluado en la información disponible; en políticas VLA el fallo se manifiesta como acciones inválidas o colisiones, no como texto incorrecto.
- Sesgos conocidos: no documentados; al entrenarse sobre RoboCasa, puede sobreajustar a la distribución de objetos y escenas de cocina de ese benchmark.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del backbone Qwen3-VL-4B-Instruct y del código custom upstream antes de desplegar en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenRAL/rskill-xr1-panda_mobile-robocasa-nf4
- Modelo base upstream: https://huggingface.co/XiaomiRobotics/Xiaomi-Robotics-1-RoboCasa
- Paper Xiaomi-Robotics-1: https://arxiv.org/abs/2607.15330
- Vídeo de rollout de ejemplo: https://huggingface.co/datasets/OpenRAL/website-media/resolve/main/benchmarks/robocasa-pick-place_xr1-nf4_fail/full.mp4
- Póster del rollout: https://huggingface.co/datasets/OpenRAL/website-media/resolve/main/benchmarks/robocasa-pick-place_xr1-nf4_fail/poster.jpg
