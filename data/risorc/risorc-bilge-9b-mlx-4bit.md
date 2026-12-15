# risorc/risorc-Bilge-9B-MLX-4bit

## Resumen

risorc-Bilge-9B-MLX-4bit es una cuantización no oficial en 4 bits del modelo base Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM. El modelo está empaquetado en formato MLX, la librería de Apple para ejecutar modelos de aprendizaje automático de forma nativa en chips Apple Silicon, lo que permite su despliegue en equipos Mac con memoria unificada. La cuantización fue realizada por el usuario risorc con mlx-lm 0.32.2 mediante el comando `mlx_lm convert -q`, sin entrenamiento ni ajuste fino adicional, únicamente conversión de formato y cuantización.

Se trata de un modelo de tipo base, orientado a la continuación de texto y no al diálogo conversacional: no incluye plantilla de chat, por lo que requiere prompts de continuación o ejemplos few-shot para tareas de pregunta-respuesta. El modelo soporta turco e inglés, con un tamaño de repositorio de 5,1 GB y un requisito mínimo de 8 GB de memoria en Mac (16 GB recomendados para mayor comodidad). Su relevancia radica en que permite ejecutar un modelo de 9 mil millones de parámetros en hardware de consumo Apple con una huella de memoria reducida y un rendimiento de aproximadamente 20,7 tokens por segundo en un Mac mini M4 de 16 GB.

La licencia es la TÜBİTAK Bilge Community License (bilge-community-1.0), basada en Apache-2.0 con términos adicionales, y el proyecto no está respaldado ni probado por TÜBİTAK BİLGEM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tags) |
| Parametros totales | 9B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (variantes disponibles: 3-bit, 4-bit, 5-bit, 6-bit, 8-bit, mixed-4-6) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License, Apache-2.0 con terminos adicionales) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La model card indica que el modelo deriva de Bilge-9B-base, de TÜBİTAK BİLGEM, y los tags lo asocian a la arquitectura qwen3. No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. La cuantización realizada por risorc no implicó entrenamiento ni ajuste fino: únicamente se realizó conversión de formato a MLX y cuantización a 4 bits con mlx-lm 0.32.2.

El modelo utiliza tokens especiales `<|im_start|>` como BOS (id 0) y `<|im_end|>` como end-of-text (id 1). Al ser un modelo base sin plantilla de chat, no dispone de modo conversacional integrado.

## Capacidades

- Generación de texto por continuación de prompts (modelo base, sin plantilla de chat).
- Razonamiento y respuesta a preguntas mediante ejemplos few-shot en el prompt.
- Generación de código y matemáticas (evaluado en GSM8K-TR con 56,00 puntos en la variante 4-bit).
- Comprensión de sentido común en turco (HellaSwag-TR 67,33; PIQA-TR 76,67; ARC-TR 68,00).
- Capacidades multilingües limitadas a turco e inglés.
- No dispone de soporte de tool calling, function calling ni modo agente documentado.
- No dispone de capacidades de visión, audio ni modo de razonamiento extendido documentadas.

## Casos de uso

- Continuación de texto en turco: el modelo puede generar texto coherente a partir de un prompt en turco, adecuado para tareas de redacción asistida, resumen o generación de contenido donde no se requiera formato conversacional.
- Evaluación de cuantizaciones en Apple Silicon: investigadores pueden comparar el rendimiento de las distintas variantes MLX (3, 4, 5, 6, 8 bits y mixed-4-6) usando los benchmarks publicados en el dataset risorc-Bilge-9B-quantization-benchmarks.
- Inferencia local en Mac de gama básica: con 8 GB de memoria mínima y 5,1 GB de pesos, el modelo cabe en un Mac mini M4 de 16 GB, permitiendo experimentación sin GPU dedicada.
- Tareas de pregunta-respuesta few-shot: proporcionando ejemplos en el prompt, el modelo puede responder preguntas en turco o inglés, aunque sin plantilla de chat nativa.
- Generación de código y matemáticas en turco: la variante 4-bit obtiene 56,00 en GSM8K-TR, lo que permite su uso en tareas aritméticas simples con prompts adecuados y sin penalización por repetición.
- Prototipado de pipelines MLX: desarrolladores que quieran integrar modelos en aplicaciones macOS nativas pueden usar mlx-lm para cargar y generar texto con unas pocas líneas de Python.

## Benchmarks y rendimiento

Los datos publicados corresponden a una medición en un subconjunto de 150 ítems por tarea en un Mac mini M4 de 16 GB, por lo que no son comparables con resultados de conjuntos completos de otros formatos.

| Variante | Tamano (GB) | Gen tok/s (Mac mini M4, 16 GB) | Memoria pico (GB) | ARC-TR | HellaSwag-TR | PIQA-TR | GSM8K-TR | PPL tr |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-3bit | 3,96 | 26,4 | 4,0 | n/m | n/m | n/m | n/m | n/m |
| MLX-4bit | 5,09 | 20,7 | 5,1 | 68,00 | 67,33 | 76,67 | 56,00 | 23,81 |
| MLX-5bit | 6,22 | 17,3 | 6,3 | 66,00 | 70,00 | 78,00 | 53,33 | 19,27 |
| MLX-6bit | 7,35 | 14,9 | 7,4 | 67,33 | 68,00 | 80,67 | 55,33 | 18,57 |
| MLX-8bit | 9,61 | 11,3 | 9,6 | 65,33 | 70,67 | 79,33 | 57,33 | 18,35 |
| MLX-mixed-4-6 | 5,52 | 19,1 | 5,6 | 65,33 | 70,00 | 78,00 | 52,67 | 18,85 |

No se han publicado resultados de benchmarks del modelo original Bilge-9B-base en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 5,1 GB de memoria pico para la variante 4-bit; mínimo 8 GB de memoria en Mac, 16 GB recomendados.
- GPU recomendadas: chips Apple Silicon (el benchmark se realizó en Mac mini M4 de 16 GB). No está diseñado para GPUs NVIDIA o AMD, ya que usa el formato MLX.
- Cabe en GPU de consumo: sí, en equipos Mac con Apple Silicon y al menos 8 GB de memoria unificada.
- Opciones de despliegue: mlx-lm (librería oficial de Apple), con comandos `mlx_lm.generate` y API de Python `mlx_lm.load`/`generate`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que no soportan formato MLX.
- Latencia y throughput estimados: 20,7 tokens/s en Mac mini M4 de 16 GB para la variante 4-bit; 26,4 tokens/s para 3-bit; 11,3 tokens/s para 8-bit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| risorc-Bilge-9B-MLX-4bit | 9B | no disponible | bilge-community-1.0 | Hugging Face (MLX) | Cuantizacion 4-bit no oficial, solo Apple Silicon |
| risorc-Bilge-9B-MLX-8bit | 9B | no disponible | bilge-community-1.0 | Hugging Face (MLX) | Mayor precision (PPL 18,35 vs 23,81), menor velocidad (11,3 tok/s) |
| risorc-Bilge-9B-MLX-3bit | 9B | no disponible | bilge-community-1.0 | Hugging Face (MLX) | Menor tamano (3,96 GB) y mayor velocidad (26,4 tok/s), sin benchmarks publicados |
| BILGEM-AI/Bilge-9B-base | 9B | no disponible | bilge-community-1.0 | Hugging Face | Modelo original sin cuantizar, formato no MLX |

No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin plantilla de chat: no mantiene conversaciones multi-turno de forma nativa y requiere prompts de continuación o ejemplos few-shot.
- La cuantización es no oficial y no está probada, respaldada ni soportada por TÜBİTAK ni TÜBİTAK BİLGEM.
- Los benchmarks publicados se midieron en subconjuntos de 150 ítems, por lo que no son comparables con resultados de conjuntos completos.
- La penalización por repetición de 1,1 colapsa la puntuación GSM8K-TR de 57,5 a menos de 1; para números, código y formatos few-shot debe usarse sin penalización por repetición.
- El modelo solo soporta turco e inglés; no hay soporte documentado para español ni otros idiomas.
- La licencia bilge-community-1.0 incluye términos de uso aceptable adicionales a Apache-2.0 que deben revisarse antes de uso comercial.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es ejecutable en GPUs NVIDIA, AMD ni en entornos Linux/Windows estándar.
- Riesgo de alucinación inherente a modelos de lenguaje de 9B sin datos específicos de evaluación en la información disponible.
- El recuento de parámetros de 9B no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-4bit
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Variante MLX-3bit: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-3bit
- Variante MLX-5bit: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-5bit
- Variante MLX-6bit: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-6bit
- Variante MLX-8bit: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-8bit
- Variante MLX-mixed-4-6: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-mixed-4-6
- Dataset de benchmarks de cuantización: https://huggingface.co/datasets/risorc/risorc-Bilge-9B-quantization-benchmarks
- Colección de cuantizaciones: https://huggingface.co/risorc
- Sitio del cuantizador: https://risorc.com
- Licencia Bilge: https://bilge.gov.tr/license
