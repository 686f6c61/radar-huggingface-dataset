# scottlowry/Swift-Qwen3.8-27B-oQ8e-mtp

## Resumen

Swift-Qwen3.8-27B-oQ8e-mtp es una cuantización mixta de 8 bits del modelo ukisai/Swift-Qwen3.8-27b, publicada por el usuario scottlowry. El checkpoint está empaquetado en formato MLX (safetensors) y pensado para ejecutarse en hardware Apple Silicon mediante la librería MLX. No se trata de un modelo entrenado desde cero, sino de una redistribución cuantizada del modelo base, con un peso efectivo medio de 8,639 bits por parámetro.

El modelo cuenta con 27.781 millones de parámetros lógicos distribuidos en tres componentes: el modelo de lenguaje (26.896B), un codificador visual (0.461B) y una cabeza MTP (multi-token prediction) de 0.425B. La presencia de visión y de cabeza MTP indica que el modelo base es multimodal y emplea decodificación especulativa basada en predicción multi-token, aunque la model card no detalla la arquitectura interna ni el proceso de entrenamiento.

La relevancia de esta ficha es acotada: se trata de una cuantización comunitaria con 54 descargas y sin métricas publicadas. Resulta útil para quienes quieran ejecutar un modelo de ~28B multimodal en Mac con MLX a un tamaño de ~30 GB, pero no aporta información sobre capacidades, rendimiento o licencia más allá de lo que declara la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con cabeza MTP (según componentes del checkpoint; detalles internos no disponibles) |
| Parametros totales | 27.781.427.952 (27,781B) |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 8-bit grupo 64 (98,143% de pesos) + BF16 (1,857%); media efectiva 8,639 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El checkpoint se compone de tres bloques: un modelo de lenguaje de 26.896B parámetros, un módulo de visión de 0.461B y una cabeza MTP de 0.425B. La cabeza MTP sugiere que el modelo base incorpora predicción multi-token, una técnica de decodificación especulativa que permite proponer varios tokens por paso y acelerar la generación. La parte visual confirma que el modelo base es multimodal, aunque la model card no especifica el tipo de codificador ni la resolución de imagen soportada.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documenta la arquitectura exacta del transformer (número de capas, dimensiones, tipo de atención). Todo lo relativo a entrenamiento debe considerarse no disponible en la información proporcionada.

## Capacidades

- Generación de texto: el modelo de lenguaje de 26.896B parámetros soporta generación autoregresiva, aunque no se detallan capacidades específicas.
- Procesamiento de visión: incluye un módulo visual de 0.461B parámetros, lo que indica soporte de entrada de imágenes, sin especificar tareas concretas.
- Predicción multi-token (MTP): la cabeza dedicada permite decodificación especulativa, potencialmente con mayor throughput que la decodificación estándar.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.
- Audio: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint en formato MLX está diseñado para ejecutarse en Macs con chip M-series mediante la librería MLX, aprovechando la memoria unificada para cargar los ~28 GiB del modelo.
- Prototipado multimodal en local: la inclusión del módulo de visión permite experimentar con tareas imagen-texto sin depender de servicios en la nube, aunque las capacidades exactas no estén documentadas.
- Evaluación de decodificación especulativa: la cabeza MTP permite medir el impacto de la predicción multi-token en latencia y throughput frente a decodificación estándar en MLX.
- Pruebas de cuantización mixta: sirve como caso de estudio de la técnica oQ (oMLX) con mezcla de affine 8-bit y BF16, útil para comparar calidad frente a cuantizaciones uniformes.
- Desarrollo de aplicaciones de escritorio en macOS: al integrarse con MLX, puede embeberse en apps nativas de Mac que requieran generación de texto o análisis de imágenes sin conexión.
- Investigación sobre modelos de ~28B: permite reproducir experimentos con un modelo de este tamaño en hardware de consumo Apple, algo inviable con pesos en BF16 completos (~55 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa 30,001 GB en disco (27,941 GiB). En inferencia se necesita al menos esa cantidad de memoria unificada, más overhead del runtime MLX.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente. Para cargar los ~28 GiB se requiere un Mac con 32 GB o más (M1/M2/M3/M4 Pro, Max o Ultra). En configuraciones de 32 GB el margen es muy ajustado; 36 GB o 48 GB en adelante es más seguro.
- GPU NVIDIA: el formato MLX no es compatible directamente con CUDA; para A100, H100 o RTX 4090 habría que reconvertir los pesos a otro formato, lo que no está documentado.
- Cabe en GPU de consumo: en el ecosistema Apple, sí, en equipos con 32 GB o más de memoria unificada. En GPU NVIDIA de consumo (RTX 4090, 24 GB) no cabría sin una cuantización adicional.
- Opciones de despliegue: MLX (librería nativa), mlx-lm y herramientas compatibles con MLX. No se declara compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-Qwen3.8-27B-oQ8e-mtp | 27,781B | no disponible | MLX safetensors 8-bit mixto | no disponible | Cuantización comunitaria, 54 descargas |
| ukisai/Swift-Qwen3.8-27b (base) | ~27,8B | no disponible | safetensors (BF16 presumiblemente) | no disponible | Modelo original sin cuantizar |
| Qwen3 de tamaño similar (referencia de familia) | variable | no disponible | safetensors, GGUF | variable según variante | El nombre sugiere linaje Qwen3, sin confirmar |

La comparación con alternativas concretas no es posible con los datos disponibles: no se conocen benchmarks, contexto ni licencia del modelo base, y no se identifican en la información proporcionada otros modelos comparables de la misma categoría con datos verificables.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del checkpoint ni la del modelo base, lo que impide confirmar si el uso comercial está permitido.
- Sin benchmarks: no hay métricas de calidad, lo que hace imposible evaluar la degradación introducida por la cuantización de 8 bits.
- Idiomas no documentados: se desconoce qué lenguas soporta y con qué calidad.
- Contexto desconocido: no se declara la longitud máxima de contexto, un dato crítico para aplicaciones de contexto largo.
- Riesgo de alucinación: inherente a los modelos generativos, agravado por la ausencia de evaluación publicada.
- Sesgos: no se documentan sesgos conocidos ni procesos de alineación.
- Formato restrictivo: al ser MLX, no es portable directamente a ecosistemas CUDA o a herramientas como llama.cpp sin reconversión.
- Adopción muy baja: 54 descargas y 0 likes sugieren poca validación por parte de la comunidad.
- Modelo derivado: cualquier problema del modelo base (ukisai/Swift-Qwen3.8-27b) se hereda, y este no está documentado en la información disponible.
- Fecha de creación futura (2026-11-11): conviene verificar la integridad y procedencia del repositorio antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/scottlowry/Swift-Qwen3.8-27B-oQ8e-mtp
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen3.8-27b
- Repositorio de la herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
