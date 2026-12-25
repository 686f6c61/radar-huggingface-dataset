# Xylolabs/clairic-MLX-8bit

## Resumen
Clairic MLX 8-bit es una conversión cuantizada a 8 bits, en formato MLX, del modelo Cloudflare/clairic, un modelo multimodal de 27B parámetros orientado a la extracción estructurada de información. Lo publica Xylolabs y está pensado para ejecutarse en Apple Silicon mediante `mlx-lm`. El modelo convierte un estado de entrada (texto o JSON) y un esquema de campos tipados en respuestas estructuradas, con valores tipados, listas, nulos, estimaciones y trayectorias de pronóstico, e incluye confianza de extracción y probabilidades de nulo.

Esta versión MLX 8-bit se ha generado a partir del commit `2c161be5cc` de Cloudflare/clairic, pero incluye solo el modelo de texto: no incorpora el vision tower ni la cabeza de scoring del original. Por tanto, aunque la etiqueta de pipeline sea `image-text-to-text`, las capacidades de imagen del modelo base no están disponibles en esta conversión. La cuantización a 8 bits preserva un acuerdo top-1 del 98,2% frente al modelo BF16 en WikiText-2, lo que la hace adecuada para despliegues locales en macOS con Apple Silicon que priorizan fidelidad.

El modelo base deriva de Qwen3.8-27B y se distribuye bajo licencia Apache-2.0. Su relevancia actual radica en la combinación de un modelo grande (27B) con un esquema de salida tipado y un runtime ligero (MLX) para inferencia local sin GPU NVIDIA.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.8-27B); conversión MLX solo texto, sin vision tower ni scoring head |
| Parametros totales | 27B (modelo base Cloudflare/clairic, según model card del base; recuento no verificado) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible (la evaluación de precisión usa contexto de 512 tokens) |
| Tipos de cuantizacion | 8-bit MLX (existe versión alternativa MLX 4-bit mixed de 17,83 GB) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (tamaño del repo: 28,6 GB) |

## Arquitectura y entrenamiento
La versión MLX 8-bit es una conversión del checkpoint Cloudflare/clairic (commit `2c161be5cc`) al framework MLX de Apple para su uso con `mlx-lm` (versión recomendada 0.32.2). Se ha eliminado el vision tower y la cabeza de scoring del modelo original, por lo que el artefacto es únicamente un modelo de texto cuantizado a 8 bits. El modelo base Cloudflare/clairic se construye sobre Qwen3.8-27B y está especializado en transformar un estado de entrada (texto o JSON) más un esquema de campos tipados en salidas estructuradas, incluyendo valores, listas, nulos, estimaciones y pronósticos.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada. La model card del modelo base menciona soporte de `xgrammar` para restricciones de esquema mediante un logits processor de Transformers, pero esa funcionalidad pertenece al runtime PyTorch/Transformers original, no a esta conversión MLX. La evaluación de precisión de la cuantización se realizó comparando la divergencia KL media y el acuerdo top-1 contra el modelo BF16 de texto en contexto de 512 tokens.

## Capacidades
- Generación de texto y salida estructurada a partir de un estado y un esquema de campos tipados (texto, número, fecha, lista, nulo).
- Extracción de información con confianza de extracción y probabilidades de nulo por campo (capacidad del modelo base; en esta conversión MLX no se incluye la cabeza de scoring).
- Estimaciones numéricas dentro de un rango declarado y pronósticos con horizonte e intervalo (capacidad del modelo base).
- Razonamiento y matemáticas básicas orientadas a la extracción de valores numéricos.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión: no disponibles en esta conversión (se ha eliminado el vision tower, aunque el pipeline del repo figure como `image-text-to-text`).

## Casos de uso
- Extracción de datos de facturas y recibos en local: usando el modelo base con entrada de texto (por ejemplo, el texto de una factura) y un esquema de campos, se obtienen vendor, total, fecha e ítems estructurados; esta conversión MLX permite ejecutarlo en un Mac sin GPU dedicada.
- Procesamiento de documentos financieros con salida tipada: el esquema de campos fuerza tipos (número con decimales, fecha, lista) y reduce errores de formato en pipelines downstream.
- Estimación de valores numéricos con rango: declarando campos de tipo `estimate` con mínimo y máximo, el modelo devuelve estimaciones acotadas para magnitudes inciertas.
- Pronóstico de series temporales simples: con campos de tipo `forecast` y horizonte e intervalo, el modelo base genera trayectorias de pronóstico a partir de secuencias históricas cortas.
- Integración en pipelines de datos en macOS: mediante `mlx-lm` y el comando `mlx_lm.generate`, se puede invocar el modelo desde scripts locales para normalizar registros JSON en lotes.
- Prototipado de agentes de extracción en Apple Silicon: al ser una conversión MLX con 28,6 GB de pesos, permite pruebas de concepto en equipos con memoria unificada amplia antes de desplegar el modelo completo en CUDA.
- Evaluación de cuantización y fidelidad: los datos de KL y top-1 permiten usar esta versión como referencia para comparar cuantizaciones (8-bit frente a 4-bit mixed) en tareas de extracción.

## Benchmarks y rendimiento
Datos de precisión de la cuantización frente al modelo BF16 de texto en contexto de 512 tokens (proporcionados en la model card):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 28,58 GB | 0,001003 | 98,230% | 0,009460 | 97,858% | 0,001054 | 98,451% |
| Xylolabs MLX 4-bit mixed | 17,83 GB | 0,012139 | 94,765% | 0,079188 | 91,510% | 0,028625 | 94,412% |

No se han publicado resultados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM/memoria: el repo ocupa 28,6 GB, por lo que la inferencia requiere al menos esa cantidad de memoria unificada o VRAM para cargar los pesos en 8 bits (sin contar overhead de contexto y activaciones).
- GPU recomendadas: Apple Silicon con memoria unificada de 32 GB o superior para el modelo completo; no requiere GPU NVIDIA, ya que el formato es MLX.
- ¿Cabe en consumer GPU?: en Apple Silicon de gama alta (M-series con 32-128 GB) sí; en GPUs NVIDIA consumer no es el formato nativo y requeriría conversión.
- Opciones de despliegue: `mlx-lm` (versión 0.32.2 en el quickstart) en macOS; el modelo base original se ejecuta con PyTorch y Transformers en CUDA.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento (KL / top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/clairic-MLX-8bit | 27B (base) | No disponible | WikiText-2 KL 0,001003 / 98,230% | Apache-2.0 | Hugging Face, MLX |
| Xylolabs/clairic-MLX-4bit | 27B (base) | No disponible | WikiText-2 KL 0,012139 / 94,765% | Apache-2.0 | Hugging Face, MLX |
| Cloudflare/clairic | 27B | No disponible | Referencia BF16 | Apache-2.0 | Hugging Face, PyTorch/Transformers |
| Cloudflare/clairic-flash | No disponible | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias
- Esta conversión MLX es solo texto: no incluye el vision tower ni la cabeza de scoring del modelo base, por lo que no puede procesar imágenes ni devolver confianza de extracción ni probabilidades de nulo.
- La evaluación de precisión se limita a 512 tokens de contexto y a las métricas de KL y top-1 frente al BF16; no hay benchmarks de tareas de extracción en la información disponible.
- No se especifican idiomas soportados; el rendimiento multilingüe es desconocido.
- Riesgo de alucinación y sesgos: no evaluados en la información proporcionada.
- El recuento de parámetros de 27B procede de la model card del modelo base y no está verificado para esta conversión.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de atribución y NOTICE correspondientes.
- Requiere macOS con Apple Silicon y `mlx-lm`; no es ejecutable directamente en entornos CUDA sin conversión.
- El tamaño del repo (28,6 GB) exige hardware con memoria unificada amplia; en equipos de 16 GB no es viable cargar los pesos completos.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/clairic-MLX-8bit
- Modelo base: https://huggingface.co/Cloudflare/clairic
- Variante 4-bit: https://huggingface.co/Xylolabs/clairic-MLX-4bit
- Clairic Flash: https://huggingface.co/Cloudflare/clairic-flash
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen3.8-27B
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/clairic-mlx-8bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio MLX: https://github.com/ml-explore/mlx
- BENCHMARKS.md: ./BENCHMARKS.md (en el repositorio de Hugging Face)
- LICENSE: ./LICENSE (en el repositorio de Hugging Face)
