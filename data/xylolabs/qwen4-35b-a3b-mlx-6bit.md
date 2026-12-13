# Xylolabs/Qwen4-35B-A3B-MLX-6bit

## Resumen

Qwen4-35B-A3B-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por Xylolabs para su ejecución en Apple Silicon. El modelo base es un transformer híbrido con mezcla de expertos (MoE) que combina atención lineal y atención dispersa, con 55.518 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (según la nomenclatura A3B). Esta versión conserva únicamente los pesos de texto: el codificador de visión y el módulo MTP (multi-token prediction) se han omitido deliberadamente.

El paquete pesa 46,2 GB en safetensors, lo que lo sitúa en el rango de equipos Apple con memoria unificada de 64 GB o superior. La cuantización a 6 bits mantiene una divergencia KL de 0,029675 frente a la referencia BF16 en WikiText-2, con una tasa de coincidencia top-1 del 93,21 %, lo que la convierte en la opción de compromiso entre la variante de 8 bits (59,35 GB) y la de 4 bits (34,81 GB). Su relevancia actual radica en que permite ejecutar localmente un modelo de la familia Qwen4 con capacidades agénticas en portátiles y estaciones de trabajo Mac, sin depender de servicios en la nube.

El modelo base Qwen4-35B-A3B se distribuye bajo licencia Apache 2.0 y está pensado para aplicaciones de agente de largo horizonte, con una ventana de contexto nativa de 1.000.000 de tokens en el modelo original. Esta conversión MLX mantiene la licencia Apache 2.0 y está orientada a generación de texto y conversación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con mezcla de expertos (MoE), atención lineal + atención dispersa, n-gram embeddings |
| Parametros totales | 55.518.000.128 (55,52 B) |
| Parametros activos | ~3 B (nomenclatura A3B) |
| Longitud de contexto | 128K en Mac Studio M5 Max (128 GB); 256K en Mac Studio M5 Ultra (256 GB); no cabe en 48 GB |
| Tipos de cuantizacion | 6 bits (esta versión); la familia Xylolabs ofrece también 8, 4 y 3 bits |
| Idiomas soportados | no disponible (la model card no los enumera; la evaluación incluye coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina atención lineal con atención dispersa, diseñada para reducir el coste de caché y acelerar la inferencia en secuencias largas. Incorpora además n-gram embeddings, que mejoran la calidad sin incrementar el cómputo ni la memoria del acelerador. La variante A3B indica una MoE con aproximadamente 3.000 millones de parámetros activos por token sobre un total de 55,52 B, lo que permite un rendimiento de inferencia propio de un modelo mucho más pequeño.

La model card del modelo base menciona formación post-entrenamiento y mejoras en eficiencia de tokens, con niveles de esfuerzo de razonamiento claramente separados. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. Esta conversión concreta de Xylolabs sustituye los pesos de texto por versiones MLX cuantizadas a 6 bits y elimina el codificador de visión y el módulo MTP; no se ha reentrenado nada, solo convertido y cuantizado.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento con niveles de esfuerzo configurables (la model card del base menciona "thinking" más conciso y niveles mejor separados).
- Capacidades agénticas de largo horizonte, orientadas a tareas sostenidas de productividad.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales (según el modelo base).
- Soporte de tool calling y function calling (el servicio oficial Qwen Cloud incluye herramientas integradas; el modelo base es compatible con vLLM, SGLang y TokenSpeed).
- Capacidades multilingües: la evaluación de esta cuantización incluye coreano, aunque la lista oficial de idiomas no está disponible.
- Sin visión: el codificador de visión se ha omitido en esta conversión.
- Sin módulo MTP: la predicción multi-token del base no está incluida.

## Casos de uso

- Asistente de código local en Mac: con 46,2 GB y soporte de tool calling, se puede integrar en editores y terminales para autocompletado, refactorización y generación de tests, manteniendo el código en la máquina.
- Agente de productividad de largo horizonte: la arquitectura híbrida y el contexto de 128K en M5 Max permiten mantener conversaciones y planes de varios pasos con historial extenso sin disparar el consumo de caché.
- Análisis de documentos extensos: informes, contratos o bases de código de decenas de miles de tokens caben en la ventana de 128K, con la ventaja de la atención lineal para secuencias largas.
- Desarrollo frontend y prototipado 3D: el modelo base está optimizado para entregables visuales y creativos, y esta cuantización permite probar flujos de generación de UI y assets en local.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo y tool calling para consultar sistemas internos, desplegado en una estación Mac sin coste de API.
- Investigación y evaluación de cuantizaciones: el repositorio incluye tablas de KL y top-1 por tamaño, útil para estudiar el compromiso precisión/memoria en MLX.
- Procesamiento de código y prosa en varios idiomas: la evaluación held-out incluye coreano y código, lo que respalda su uso en pipelines multilingües ligeros.

## Benchmarks y rendimiento

Datos de la model card de Xylolabs (divergencia KL frente a BF16 y coincidencia top-1):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | 7-Q check |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX-8bit | 59,35 GB | 0,026875 | 93,37 % | 0,012320 | 0,027814 | 94,05 % | 7/7 |
| **MLX-6bit** | 46,17 GB | 0,029675 | 93,21 % | 0,015203 | 0,033112 | 93,65 % | 7/7 |
| MLX-4bit | 34,81 GB | 0,053613 | 90,36 % | 0,031849 | 0,063852 | 91,72 % | 6/7 |
| MLX-3bit | 27,76 GB | 0,116015 | 86,54 % | 0,066542 | 0,156930 | 86,83 % | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 46,2 GB solo para pesos; el contexto adicional requiere margen.
- MacBook Pro / Mac mini con M4/M5 Max y 48 GB: no cabe.
- MacBook Pro / Mac Studio con M4/M5 Max y 64 GB: cabe, pero requiere elevar el límite de memoria GPU de macOS.
- Mac Studio M5 Max con 128 GB: contexto de 128K.
- Mac Studio M5 Ultra con 256 GB: contexto de 256K.
- GPU NVIDIA: no aplicable de forma nativa; esta conversión es MLX para Apple Silicon. Para CUDA habría que usar los pesos originales del modelo base con vLLM, SGLang o TokenSpeed.
- Despliegue: `mlx-lm` (PR #2140) con `mlx >= 0.32.5`; comando `mlx_lm.generate`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-6bit (esta ficha) | 55,52 B totales / ~3 B activos | 128K–256K segun memoria | safetensors MLX 6-bit | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-MLX-8bit | 55,52 B totales / ~3 B activos | igual, mayor huella (59,35 GB) | safetensors MLX 8-bit | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-MLX-4bit | 55,52 B totales / ~3 B activos | igual, menor huella (34,81 GB) | safetensors MLX 4-bit | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 55,52 B totales / ~3 B activos | 1.000.000 tokens nativo | safetensors Transformers | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a modelos de otros fabricantes.

## Limitaciones y advertencias

- Sin visión: el codificador de visión se ha eliminado, por lo que no admite entradas de imagen.
- Sin MTP: el módulo de predicción multi-token del base no está incluido, lo que puede reducir el throughput frente al original.
- Contexto reducido en la práctica: aunque el base soporta 1M de tokens, esta conversión solo alcanza 128K o 256K según la memoria del equipo.
- Requiere elevar el límite de memoria GPU de macOS en equipos de 64 GB; en 48 GB no arranca.
- Dependencia de una versión concreta de `mlx-lm` (PR #2140) y de `mlx >= 0.32.5`; la API puede cambiar.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mitigaciones específicas.
- Sesgos: no disponibles en la información proporcionada.
- Idiomas: la lista oficial no está disponible; la evaluación solo cubre coreano además del inglés.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base y de las dependencias de MLX.
- Solo texto: no apto para pipelines multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de conversión: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Ficha del servicio Qwen4-35B-A3B: https://www.qwencloud.com/models/qwen4-35b-a3b
- PR de mlx-lm con soporte Qwen4: https://github.com/ml-explore/mlx-lm/pull/2140
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-6bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-6bit/blob/main/accuracy-by-size.csv
