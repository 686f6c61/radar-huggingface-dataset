# Xylolabs/Qwen4-35B-A3B-MLX-8bit

## Resumen

Qwen4-35B-A3B-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo Qwen4-35B-A3B de Alibaba Qwen, preparada por Xylolabs para su ejecución en Apple Silicon. El modelo base es un transformer híbrido de tipo MoE (mezcla de expertos) disperso con arquitectura Qwen4, que combina atención lineal y atención dispersa para reducir el coste computacional y el footprint de caché en secuencias largas. Según la model card, la arquitectura nativa soporta una ventana de contexto de 1.000.000 de tokens, aunque la tabla de hardware de esta cuantización limita el contexto práctico a 256K en configuraciones de 256 GB de memoria unificada.

La relevancia de esta ficha reside en que permite ejecutar localmente un modelo de clase frontier (con capacidades agénticas de horizonte largo, generación de código y flujos multi-paso) en equipos Mac Studio de gama alta, sin depender de APIs en la nube. La cuantización de 8 bits conserva una fidelidad alta respecto al BF16 de referencia: la model card reporta una divergencia KL de 0,026875 en WikiText-2 y un 93,37 % de coincidencia top-1, además de superar las 7 comprobaciones de calidad (7/7) definidas por el autor.

El paquete omite el codificador de visión y el módulo MTP del modelo original, por lo que se trata de una variante estrictamente de texto. El repositorio ocupa 59,4 GB y declara 55.518.000.128 parámetros totales en los safetensors, un dato que conviene contrastar con la nomenclatura "35B-A3B" del modelo base (35B totales, 3B activos según la convención de nombres de Qwen), ya que los pesos cuantizados pueden incluir buffers y metadatos adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con mezcla de expertos (MoE) dispersa; combinación de atención lineal y atención dispersa; embeddings n-gram |
| Parametros totales | 55.518.000.128 (según safetensors del repo cuantizado); el modelo base se denomina 35B-A3B |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 1.000.000 de tokens nativa en el modelo base; limitada a 128K (128 GB) o 256K (256 GB) en esta cuantización según la tabla de hardware del autor |
| Tipos de cuantizacion | 8 bits (MLX); el autor publica también variantes de 6, 4 y 3 bits |
| Idiomas soportados | No disponible (la model card no detalla la lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), cuantización de 8 bits |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea la arquitectura Qwen4, descrita en la model card como un híbrido de atención lineal y atención dispersa orientado a eficiencia en secuencias largas: reduce el footprint de la caché KV y acelera la inferencia, lo que hace viable una ventana nativa de 1.000.000 de tokens. Incorpora además embeddings n-gram, que según el autor mejoran la calidad sin coste adicional de cómputo ni de memoria del acelerador. La variante es MoE con aproximadamente 3B parámetros activos sobre un total nominal de 35B, lo que abarata la inferencia por token frente a un modelo denso del mismo tamaño.

La model card del modelo base menciona entrenamiento post-entrenamiento (post-trained) y hace referencia a técnicas de entrenamiento de la familia Qwen4, pero no detalla el número de tokens, la composición del dataset ni si se aplicaron RLHF o DPO de forma explícita. Sí se destaca una mejora en eficiencia de tokens: menos rondas de interacción y razonamiento más conciso en todos los niveles de esfuerzo. La cuantización de Xylolabs convierte los pesos de texto a MLX y los cuantiza a 8 bits; omite el codificador de visión y el módulo MTP. Requiere `mlx >= 0.32.5` y `mlx-lm` con soporte para Qwen4 (PR #2140).

## Capacidades

- Generación de texto conversacional y de formato largo.
- Razonamiento multi-paso y capacidades agénticas de horizonte largo, con niveles de esfuerzo de razonamiento configurables (la model card menciona "effort levels").
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales, según la model card del modelo base.
- Soporte de tool calling y function calling (el servicio oficial Qwen Cloud incluye herramientas integradas; el modelo base es compatible con Transformers, vLLM, SGLang y TokenSpeed).
- Capacidades multilingües: no detalladas en la información disponible; la evaluación de la cuantización incluye un conjunto held-out de coreano, código y prosa.
- Capacidades de visión: no disponibles en esta cuantización (el codificador de visión se omite explícitamente).
- Etiquetas think para modos de razonamiento, mencionadas en la model card del modelo base.

## Casos de uso

- Asistencia de programación local en Mac: ejecutar el modelo con `mlx_lm` para autocompletado, refactorización y generación de tests en un Mac Studio de 128 GB, aprovechando los 128K de contexto para incluir varios ficheros del repositorio en el prompt.
- Agentes autónomos de horizonte largo: el modelo base está diseñado para tareas sostenidas de varios pasos; en local se puede orquestar con tool calling para tareas de investigación, extracción de datos o automatización de flujos de trabajo con contexto de hasta 256K tokens.
- Análisis de documentos extensos: con 256K de contexto en un Mac Studio M5 Ultra, se pueden procesar informes, contratos o bases de código completas en una sola pasada sin fragmentación.
- Desarrollo frontend y creativo: generación de componentes UI, maquetación y código de shaders o scripts para herramientas 3D, una capacidad destacada en la model card del modelo base.
- Prototipado sin conexión y privacidad: despliegue en equipos Apple Silicon para entornos donde los datos no pueden salir de la máquina (sanidad, legal, finanzas), con licencia Apache 2.0 que permite uso comercial.
- Evaluación e investigación de cuantizaciones: el repositorio incluye métricas de KL y top-1 frente a BF16, útil para estudiar el impacto de la cuantización de 8 bits en tareas de código y multilingües.
- Chatbot de atención al cliente autoalojado: conversaciones multi-turno con contexto largo y tool calling para consultar sistemas internos, siempre que se despliegue en hardware con memoria suficiente.

## Benchmarks y rendimiento

La model card de la cuantización reporta métricas de fidelidad frente a la referencia BF16 en `mlx-lm`:

| Cuantización | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | 7-Q check |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX-8bit | 59,35 GB | 0,026875 | 93,37 % | 0,012320 | 0,027814 | 94,05 % | 7/7 |
| MLX-6bit | 46,17 GB | 0,029675 | 93,21 % | 0,015203 | 0,033112 | 93,65 % | 7/7 |
| MLX-4bit | 34,81 GB | 0,053613 | 90,36 % | 0,031849 | 0,063852 | 91,72 % | 6/7 |
| MLX-3bit | 27,76 GB | 0,116015 | 86,54 % | 0,066542 | 0,156930 | 86,83 % | 6/7 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para el modelo base ni para esta cuantización.

## Requisitos de hardware

- Memoria unificada necesaria: 59,3 GB solo para los pesos; el autor indica que no cabe en equipos de 48 GB ni 64 GB.
- Mac Studio M5 Max con 128 GB: contexto de 128K.
- Mac Studio M5 Ultra con 256 GB: contexto de 256K.
- GPU dedicadas: no aplicable, al ser un formato MLX exclusivo para Apple Silicon; para CUDA habría que usar los pesos originales en Transformers, vLLM o SGLang.
- Despliegue: `mlx-lm` (PR #2140) con `mlx >= 0.32.5`; comando de ejemplo `mlx_lm.generate --model Xylolabs/Qwen4-35B-A3B-MLX-8bit --prompt "Hello"`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen4-35B-A3B-MLX-8bit | 55,5B totales / 3B activos | 128K–256K en esta cuantización (1M nativo) | 8 bits MLX | Apache 2.0 | Hugging Face, solo Apple Silicon |
| Xylolabs Qwen4-35B-A3B-MLX-6bit | 55,5B totales / 3B activos | 128K–256K | 6 bits MLX | Apache 2.0 | Hugging Face, 46,17 GB |
| Xylolabs Qwen4-35B-A3B-MLX-4bit | 55,5B totales / 3B activos | 128K–256K | 4 bits MLX | Apache 2.0 | Hugging Face, 34,81 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M nativo | BF16 | Apache 2.0 | Hugging Face, Transformers/vLLM/SGLang |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo texto: el codificador de visión y el módulo MTP se omiten, por lo que no hay capacidades multimodales.
- Exclusivo de Apple Silicon: el formato MLX no es portable a CUDA ni a CPU convencional; requiere `mlx-lm` con soporte Qwen4.
- Contexto práctico reducido: aunque el modelo base soporta 1M de tokens, esta cuantización se limita a 128K o 256K según la memoria del equipo.
- Riesgo de alucinación: no cuantificado en la model card; como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en tareas de código y datos factuales.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- Idiomas: la lista de idiomas soportados no está disponible; la evaluación held-out incluye coreano, código y prosa, pero no se detalla la cobertura.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base y las dependencias de `mlx-lm`.
- La discrepancia entre los 55,5B parámetros de los safetensors y la denominación 35B-A3B del modelo base debe verificarse antes de dimensionar infraestructura.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Ficha del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- PR de soporte Qwen4 en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-8bit/blob/main/BENCHMARKS.md
- CSV de precisión por tamaño: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-8bit/blob/main/accuracy-by-size.csv
