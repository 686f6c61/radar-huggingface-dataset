# rkcth/Qwen4-35B-A3B-Radiance-IQ3R-v4

## Resumen

Qwen4-35B-A3B-Radiance-IQ3R-v4 es una cuantización de 3 bits del modelo Qwen/Qwen4-35B-A3B publicada por el usuario rkcth bajo el formato propietario `.rad` del motor de inferencia Radiance. No se trata de un modelo entrenado desde cero, sino de una conversión del checkpoint BF16 original aplicando el esquema IQR-V4 (trellis MAD de 3 bits sobre los expertos enrutados y INT8 rotado W8A8 en las capas lineales del tronco), con el objetivo de reducir la huella de VRAM hasta unos 17,5 GiB y permitir su ejecución en GPUs de consumo de 24-32 GiB con amplio margen para la caché KV.

El modelo base es un MoE híbrido de 40 capas que combina Gated DeltaNet con atención QSA, 256 expertos enrutados con top-8, una tabla PLE de n-gramas y una cabeza de borrador MTP nativa, con contexto nativo de 1M de tokens. La cuantización conserva esa arquitectura y añade compatibilidad cruzada entre AMD RDNA4 (gfx1201) y NVIDIA Blackwell (sm_120) en un único contenedor.

Es relevante ahora porque demuestra un enfoque de cuantización agresiva (3 bits) específicamente diseñado para preservar el contexto largo en hardware asequible, un área donde las cuantizaciones tradicionales de GGUF o EXL2 suelen degradar gravemente el rendimiento con ventanas de contexto grandes. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido (3:1 Gated DeltaNet + QSA), 40 capas, 256 expertos enrutados top-8, HyperConn hc_count=4, tabla PLE de n-gramas, cabeza MTP nativa |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | A3B (aproximadamente 3B activos, según nombre del modelo base) |
| Longitud de contexto | 1M tokens nativo (configuración de ejemplo con max-model-len: 131072) |
| Tipos de cuantizacion | IQR-V4: expertos enrutados en trellis MAD u3 (tcq=16, fwht128); tronco en INT8 rotado W8A8 (group=128); HyperConn en BF16; lm_head en INT8 sin rotar; tabla PLE en fp8_e4m3; cabeza MTP en u2 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Contenedor `.rad` propietario de Radiance (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen4-35B-A3B: un transformer MoE híbrido de 40 capas que intercala bloques de Gated DeltaNet y atención QSA en proporción 3:1, con 256 expertos enrutados y activación top-8 por token, más una tabla PLE (n-gram lookup embedding) y una cabeza de borrador MTP para decodificación especulativa nativa. El contexto es de 1M de tokens de forma nativa.

Esta publicación concreta no entrena el modelo; aplica una receta de cuantización sobre el checkpoint BF16 original. Los expertos enrutados se comprimen con trellis MAD de 3 bits (códigos u3, tcq=16, transformada FWHT de 128 puntos, tcq_gain=1.08) y las capas lineales del tronco y expertos compartidos usan INT8 rotado con grupo de 128 y escala BF16. Los mezcladores HyperConn se mantienen en BF16 (unos 0,68 GiB) para garantizar compatibilidad cruzada entre RDNA4 y Blackwell. La tabla PLE de n-gramas (19,07 GiB) se mapea por defecto en RAM del host para no consumir VRAM. La cabeza MTP se cuantiza en u2 para habilitar 3 tokens especulativos en RDNA4.

## Capacidades

- Generación de texto con modo razonamiento (thinking) y modo no-thinking, verificado en la model card con salidas de ejemplo.
- Generación de código, verificada con ejemplos de Python.
- Tool calling / function calling nativo, verificado con una llamada de ejemplo (`get_weather({"city":"Tokyo"})`).
- Razonamiento multi-paso, gracias a la cabeza MTP y a la ventana de contexto de 1M tokens.
- Decodificación especulativa nativa mediante la cabeza MTP incluida (3 tokens especulativos en RDNA4).
- Capacidades multilingües: no disponible en la información proporcionada (los idiomas no están listados).
- Visión y audio: no disponible en la información proporcionada.

## Casos de uso

- Procesamiento de documentos largos en una sola GPU de 24 GiB: con 1M de tokens de contexto nativo y una huella de pesos de ~17,5 GiB, permite analizar contratos, informes o bases de código completas en un solo paso sin fragmentación, algo inviable con cuantizaciones de mayor tamaño.
- Asistentes de código en estación de trabajo: el modelo cabe en una RTX 4090 o R9700 y soporta tool calling, por lo que puede integrarse en un IDE local para autocompletado, refactorización y ejecución de herramientas sin enviar código a servicios externos.
- Despliegue en clústeres con GPUs AMD RDNA4: al ser un contenedor único compatible con gfx1201 y sm_120, permite usar la misma imagen en flotas mixtas AMD/NVIDIA, simplificando la operación.
- Agentes autónomos con contexto largo: la combinación de tool calling, razonamiento multi-paso y ventana de 1M tokens permite mantener el estado de tareas prolongadas (navegación web, ejecución de pipelines) sin resumir el historial.
- Atención al cliente con historial extenso: la ventana de contexto amplia y el modo no-thinking (respuestas directas) permiten gestionar conversaciones multi-turno con trazas largas y baja latencia.
- Investigación en cuantización: el contenedor incluye la receta exacta y los ficheros SHA256SUMS, lo que lo hace útil como referencia reproducible para estudiar el impacto de trellis de 3 bits en modelos MoE con contexto largo.
- Evaluación de decodificación especulativa: la cabeza MTP incluida permite medir aceleraciones de throughput en RDNA4 sin necesidad de un modelo borrador separado.

## Benchmarks y rendimiento

La model card incluye una tabla de calidad de cuantización (divergencia KL frente a BF16, acuerdo top-1 y perplejidad) para las variantes IQ8R, IQ4R-v4 e IQ3R-v4, pero todos los valores de esta última figuran como "Measuring (updating shortly)". No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Variante | Pesos en GPU | Fichero total | KL media vs BF16 | Acuerdo top-1 | PPL |
|---|---:|---:|---|---|---|
| IQ8R | ~36,6 GiB | 54,88 GiB | en medición | en medición | en medición |
| IQ4R-v4 | ~21,5 GiB | 40,50 GiB | en medición | en medición | en medición |
| IQ3R-v4 (este repo) | ~17,5 GiB | 36,66 GiB | en medición | en medición | en medición |

## Requisitos de hardware

- VRAM estimada para inferencia: ~17,5 GiB de pesos en GPU; verificado en vivo con 18,2 GiB (18.679 MiB) totales incluyendo caché KV en INT8.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (verificado), cualquier GPU NVIDIA sm_120; GPUs AMD RDNA4 gfx1201 (R9700 de 32 GiB mencionada explícitamente).
- Cabe en GPU de consumo: sí, en una GPU de 24 GiB con margen amplio para KV, y en una R9700 de 32 GiB con más de 14 GiB libres para caché KV.
- Opciones de despliegue: exclusivamente el motor Radiance (github.com/rkcth/radiance), con el contenedor `.rad`; no es compatible con vLLM, llama.cpp, Ollama ni TGI al usar un formato propietario.
- Latencia y throughput: no disponibles de forma numérica; la model card indica un arranque de 10 s y el uso de 3 tokens especulativos en RDNA4, pero no publica cifras de tokens por segundo.
- Memoria del host: la tabla PLE de n-gramas (19,07 GiB) se mapea en RAM del host por defecto, por lo que se requiere al menos esa cantidad de RAM disponible además de la VRAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Radiance-IQ3R-v4 | 35B totales / ~3B activos | 1M | `.rad` (Radiance) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B-Radiance-IQ4R-v4 | 35B totales / ~3B activos | 1M | `.rad` (Radiance) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Radiance-IQ8R | 35B totales / ~3B activos | 1M | `.rad` (Radiance) | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / ~3B activos | 1M | safetensors (BF16) | Apache 2.0 | Hugging Face (modelo base) |

Las tres variantes Radiance comparten arquitectura y solo difieren en el esquema de cuantización y la huella de memoria. No se dispone de datos de rendimiento comparado con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Los valores de divergencia KL y acuerdo top-1 frente a BF16 no están publicados todavía; no hay evidencia cuantitativa del impacto de la cuantización de 3 bits en la calidad.
- El formato `.rad` es propietario y solo funciona con el motor Radiance; no hay soporte en ecosistemas estándar como vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni validación independiente.
- Requiere al menos 19,07 GiB de RAM del host para la tabla PLE si se mantiene mapeada fuera de VRAM.
- Los idiomas soportados no están documentados; no se puede asumir cobertura multilingüe sin verificación.
- Riesgo de alucinación inherente al modelo base, no evaluado en esta cuantización.
- Sesgos conocidos del modelo base: no disponibles en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero la receta y el contenedor dependen de un motor cuyo mantenimiento y soporte no están garantizados.
- La verificación en vivo se limitó a un único ejemplo por capacidad (razonamiento, no-thinking, código, tool calling); no constituye una evaluación exhaustiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rkcth/Qwen4-35B-A3B-Radiance-IQ3R-v4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Radiance: https://github.com/rkcth/radiance
- Variante IQ4R-v4: https://huggingface.co/rkcth/Qwen4-35B-A3B-Radiance-IQ4R-v4
- Variante IQ8R: https://huggingface.co/rkcth/Qwen4-35B-A3B-Radiance-IQ8R
