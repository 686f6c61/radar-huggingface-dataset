# risorc/risorc-Bilge-9B-GPTQ-INT4

## Resumen

risorc/risorc-Bilge-9B-GPTQ-INT4 es una cuantización no oficial en GPTQ de 4 bits (W4A16) del modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM. El modelo original es un transformer de tipo Qwen3 con aproximadamente 9.000 millones de parámetros, orientado a la generación de texto en turco e inglés. Esta versión cuantizada reduce el peso en disco de 18,06 GB (BF16) a 6,42 GB, lo que permite desplegarlo en GPU de consumo con 8 GB o más de VRAM.

La cuantización se realizó con llm-compressor 0.15.0 y compressed-tensors 0.20.1, usando cuantización de pesos de segundo orden GPTQ calibrada sobre 256 muestras de 512 tokens, sin cuantizar la cabeza de salida (`lm_head`). El formato resultante es compatible con vLLM y con transformers. Se trata de un modelo base sin plantilla de chat: continúa texto en lugar de mantener conversaciones, por lo que requiere prompts few-shot para tareas de pregunta-respuesta.

La relevancia de esta ficha radica en que ofrece datos medidos de degradación por cuantización (pérdida media de 1,20 puntos frente a BF16 en un conjunto de cuatro tareas en turco) y de rendimiento en vLLM sobre una RTX 5090, lo que permite evaluar el compromiso entre tamaño, calidad y velocidad antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según tags del repo) |
| Parametros totales | 9B (según nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de vLLM usa `--max-model-len 4096`) |
| Tipos de cuantizacion | GPTQ INT4 (W4A16), formato compressed-tensors; `lm_head` sin cuantizar |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | TÜBİTAK Bilge Community License (`bilge-community-1.0`, Apache-2.0 con términos adicionales) |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM y transformers |

## Arquitectura y entrenamiento

El modelo subyacente es BILGEM-AI/Bilge-9B-base, un transformer de la familia Qwen3 con unos 9.000 millones de parámetros. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; el modelo es de tipo base, sin ajuste conversacional ni plantilla de chat.

Esta versión concreta no ha sido entrenada ni ajustada: solo se han convertido y cuantizado los pesos originales. La cuantización emplea GPTQ de segundo orden con precisión W4A16 (pesos de 4 bits, activaciones de 16 bits), calibrada sobre 256 muestras de 512 tokens, y deja la cabeza de salida `lm_head` en precisión completa. Los tokens especiales son `<|im_start|>` como BOS (id 0) y `<|im_end|>` como fin de texto (id 1).

## Capacidades

- Generación de texto por continuación de secuencia (modelo base, sin plantilla de chat).
- Razonamiento y respuesta a preguntas en formato few-shot, con resultados medidos en ARC-TR, HellaSwag-TR y PIQA-TR.
- Resolución de problemas matemáticos de varios pasos en turco (GSM8K-TR, evaluación 8-shot).
- Generación de código y formatos estructurados (el autor recomienda desactivar la penalización por repetición en estos casos).
- Capacidad multilingüe limitada a turco e inglés.
- Sin soporte documentado de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Continuación de texto en turco: el modelo está diseñado para recibir un prefijo y generar la continuación, por lo que encaja en tareas de redacción asistida, autocompletado de documentos y generación de descripciones de producto en turco.
- Evaluación de cuantizaciones: al incluir datos comparativos frente a BF16, FP8, NVFP4, NVFP4A16 y AWQ-INT4 medidos con el mismo harness, sirve como referencia para decidir qué formato desplegar en producción.
- Despliegue en GPU de consumo: con 6,42 GB en disco y 8 GB o más de VRAM recomendados, permite servir el modelo en tarjetas como la RTX 5090 (probado por el autor) o GPUs de gama media con memoria suficiente.
- Servicio de inferencia de alto rendimiento con vLLM: el formato compressed-tensors está pensado para vLLM; en una RTX 5090 el autor mide 211 tokens/s con un stream y 4.751 tokens/s totales con 32 streams, adecuado para cargas por lotes.
- Investigación en PLN turca: los benchmarks ARC-TR, HellaSwag-TR, PIQA-TR y GSM8K-TR permiten reproducir evaluaciones sobre los conjuntos oficiales de BILGEM-AI con un modelo de menor huella de memoria.
- Clasificación y puntuación por verosimilitud: el protocolo de evaluación del autor usa log-likelihood de etiquetas y de opciones, lo que indica que el modelo puede emplearse para selección de respuestas o ranking de candidatos en tareas de opción múltiple.
- Generación few-shot de formatos estructurados: con ejemplos en el prompt y sin penalización por repetición, puede producir salidas con formato fijo para extracción de datos o plantillas.

## Benchmarks y rendimiento

Calidad medida con el mismo harness sobre los conjuntos oficiales de BILGEM-AI (ARC-TR: 1.172 preguntas; HellaSwag-TR: 1.554 ítems; PIQA-TR: 1.838 ítems; GSM8K-TR: 1.319 problemas en 8-shot; PPL sobre 64 ventanas de 512 tokens de Wikipedia turca y wikitext-2 inglés):

| Variante | Tamano (GB) | ARC-TR | HellaSwag-TR | PIQA-TR | GSM8K-TR | Media | PPL tr | PPL en |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 (original) | 18,06 | 73,38 | 60,49 | 72,31 | 57,54 | 65,93 | 18,27 | 16,29 |
| FP8 | 10,23 | 73,21 | 60,55 | 72,31 | 57,54 | 65,90 (-0,03) | 18,32 | 16,33 |
| NVFP4 | 6,79 | 69,20 | 59,20 | 72,80 | 52,84 | 63,51 (-2,42) | 19,04 | 17,31 |
| NVFP4A16 | 6,79 | 70,39 | 59,91 | 72,63 | 52,46 | 63,85 (-2,08) | 18,72 | 16,83 |
| AWQ-INT4 | 6,45 | 71,16 | 59,59 | 72,91 | 54,21 | 64,47 (-1,46) | 18,57 | 16,67 |
| GPTQ-INT4 (este repo) | 6,42 | 71,08 | 59,85 | 73,12 | 54,89 | 64,73 (-1,20) | 18,49 | 16,60 |
| INT8-W8A8 | 10,23 | n/m | n/m | n/m | n/m | n/m | n/m | n/m |

Rendimiento en vLLM sobre una RTX 5090, 256 tokens nuevos por petición:

| Modelo | 1 stream (tok/s) | 8 streams (tok/s total) | 32 streams (tok/s total) |
|---|---:|---:|---:|
| BF16 | 85 | 633 | 2368 |
| FP8 | 139 | 1092 | 3941 |
| NVFP4 | 205 | 1590 | 5600 |
| NVFP4A16 | 199 | 1541 | 4569 |
| AWQ-INT4 | 210 | 1624 | 4713 |
| GPTQ-INT4 | 211 | 1634 | 4751 |

Notas del autor: el ruido entre ejecuciones del harness es de aproximadamente ±0,3 puntos; estas cifras no son comparables con las de la model card original, cuyos prompts exactos no se publican.

## Requisitos de hardware

- VRAM estimada: 8 GB o más según el autor (pesos de 6,42 GB más caché KV; vLLM preasigna la memoria que se le permita).
- GPU probada: RTX 5090 con driver 610 y CUDA 13, con vLLM 0.35.0 y transformers ≥ 5.
- Cabe en GPU de consumo con 8 GB o más de VRAM; no se especifican otros modelos de GPU probados.
- Opciones de despliegue: vLLM (recomendado, formato compressed-tensors) y transformers. No se documentan GGUF, llama.cpp, Ollama ni TGI para esta variante.
- Rendimiento medido en una RTX 5090: 211 tok/s con un stream, 1.634 tok/s totales con 8 streams y 4.751 tok/s totales con 32 streams.
- Comando de referencia: `vllm serve risorc/risorc-Bilge-9B-GPTQ-INT4 --max-model-len 4096`.

## Comparativa con modelos similares

Comparación con las otras cuantizaciones del mismo modelo base, publicadas por el mismo autor y medidas con el mismo harness:

| Variante | Tamano (GB) | Media de calidad | 1 stream (tok/s) | Licencia |
|---|---:|---:|---:|---|
| BF16 (original) | 18,06 | 65,93 | 85 | bilge-community-1.0 |
| FP8 | 10,23 | 65,90 | 139 | bilge-community-1.0 |
| AWQ-INT4 | 6,45 | 64,47 | 210 | bilge-community-1.0 |
| GPTQ-INT4 (este repo) | 6,42 | 64,73 | 211 | bilge-community-1.0 |
| NVFP4A16 | 6,79 | 63,85 | 199 | bilge-community-1.0 |
| NVFP4 | 6,79 | 63,51 | 205 | bilge-community-1.0 |

No se dispone de datos en la información proporcionada para comparar con modelos de otros desarrolladores de tamaño similar.

## Limitaciones y advertencias

- Es un modelo base sin plantilla de chat: no mantiene conversaciones; para pregunta-respuesta hay que usar few-shot.
- La penalización por repetición de 1,1 que aplica vLLM por defecto desde `generation_config.json` degrada gravemente los resultados en tareas numéricas: el autor mide que GSM8K-TR cae de 57,5 a menos de 1. En números, código y few-shot debe pasarse `repetition_penalty: 1.0`.
- Cuantización no oficial: no está creada, probada, respaldada ni soportada por TÜBİTAK ni por TÜBİTAK BİLGEM.
- Pérdida de calidad medida de 1,20 puntos de media frente a BF16, con el mayor descenso en GSM8K-TR (57,54 a 54,89).
- Idiomas limitados a turco e inglés; no hay datos de rendimiento en castellano.
- No se documentan sesgos conocidos, riesgos de alucinación ni evaluaciones de seguridad en la información disponible.
- Licencia `bilge-community-1.0`: Apache-2.0 con términos adicionales; los términos de uso aceptable se aplican a estos archivos. "Tübitak Bilge" es marca registrada de TÜBİTAK BİLGEM y se usa solo para identificar el origen del modelo.
- Los benchmarks del autor no son comparables con los de la model card original porque los prompts exactos de BİLGEM no se publican.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/risorc/risorc-Bilge-9B-GPTQ-INT4
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Colección de cuantizaciones del autor: https://huggingface.co/risorc
- Benchmarks y scripts sin procesar: https://huggingface.co/risorc/risorc-Bilge-9B-quantization-benchmarks
- Licencia Bilge: https://bilge.gov.tr/license
- Sitio del cuantizador: https://risorc.com
