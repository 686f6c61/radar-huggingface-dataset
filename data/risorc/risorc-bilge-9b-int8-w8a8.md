# risorc/risorc-Bilge-9B-INT8-W8A8

## Resumen

risorc-Bilge-9B-INT8-W8A8 es una cuantizacion no oficial en INT8 (W8A8) del modelo base Bilge-9B-base, desarrollado por TUBITAK BILGEM. El modelo original es un transformer decoder-only de 9.031 millones de parametros (9B) entrenado principalmente en turco, con soporte secundario de ingles. Esta version cuantizada la publica el usuario independiente `risorc` en formato `compressed-tensors`, pensada para servir con vLLM y tambien cargable con transformers.

La cuantizacion aplica GPTQ de 8 bits tanto a pesos como a activaciones (W8A8), calibrada sobre 256 muestras de 512 tokens, dejando la cabeza de salida (`lm_head`) sin cuantizar. El resultado ocupa 10,23 GB en disco frente a los 18,06 GB del BF16 original, lo que permite desplegarlo en GPUs con 12 GB o mas de VRAM. Es relevante para quien necesite ejecutar un modelo turco de 9B en hardware modesto manteniendo casi intacta la calidad del original.

Se trata de un modelo base, no ajustado para instrucciones: no incluye plantilla de chat y su funcion es la continuacion de texto. El autor advierte que esta build se publica sin puntuacion de benchmarks (las celdas de rendimiento figuran como `n/m`), y que vLLM 0.35 rechaza este formato en GPUs RTX 50 / Blackwell (SM120), donde debe usarse la variante FP8 del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, segun tag `qwen3`) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de despliegue usa `--max-model-len 4096`) |
| Tipos de cuantizacion | INT8 W8A8 (GPTQ, formato compressed-tensors); `lm_head` sin cuantizar |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (TUBITAK Bilge Community License, Apache-2.0 con terminos adicionales) |
| Formato de pesos | safetensors en formato compressed-tensors |
| Tamano en disco | 10,23 GB |
| Tokens especiales | BOS `<|im_start|>` (id 0), EOS `<|im_end|>` (id 1) |
| Librerias | transformers (>= 5), vLLM (>= 0.35), llm-compressor 0.15.0, compressed-tensors 0.20.1 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only denso de 9B parametros, etiquetado en el repositorio con la familia `qwen3`, lo que sugiere que la arquitectura del modelo base sigue el diseno de Qwen3 adaptado al turco. Esta version concreta no ha sido reentrenada ni ajustada: el autor indica explicitamente que solo se realizo conversion de formato y cuantizacion de los pesos originales de Bilge-9B-base.

La cuantizacion es GPTQ de 8 bits con activaciones tambien de 8 bits (W8A8), calibrada con 256 muestras de 512 tokens. El proceso se realizo con llm-compressor 0.15.0 y compressed-tensors 0.20.1. La cabeza de salida (`lm_head`) queda en precision original para preservar la distribucion del vocabulario. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion y continuacion de texto en turco e ingles (modelo base, sin modo chat).
- Razonamiento y conocimiento general evaluado en tareas tipo ARC, HellaSwag y PIQA en turco.
- Razonamiento matematico basico (GSM8K-TR), sensible al uso de penalizacion por repeticion.
- Aprendizaje en contexto mediante few-shot prompting, ya que no hay plantilla de chat.
- No se documenta soporte de tool calling ni function calling en la informacion proporcionada.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta vision, audio ni modo thinking.
- Capacidad multilingue limitada a turco e ingles.

## Casos de uso

- Continuacion de texto en turco: dado un parrafo inicial, el modelo lo completa de forma coherente; adecuado para generacion de contenido editorial en turco donde no se requiere dialogo.
- Clasificacion por log-verosimilitud: el modelo permite puntuar opciones o etiquetas calculando la probabilidad de cada una, como se hace en los benchmarks ARC-TR y HellaSwag-TR, util para evaluacion de respuestas o filtrado.
- Evaluacion comparativa de cuantizaciones: sirve como referencia INT8 frente a BF16, FP8, NVFP4 y AWQ/GPTQ-INT4 del mismo modelo base usando el mismo arnes de evaluacion.
- Despliegue en GPU de 12-16 GB: al ocupar 10,23 GB, cabe en tarjetas de gama consumer o profesional con memoria moderada, permitiendo servir un modelo turco de 9B en hardware accesible.
- Generacion de texto en pipelines de vLLM: se integra en el endpoint de completions de vLLM para tareas por lotes de continuacion de texto en turco.
- Investigacion sobre cuantizacion: util para estudiar el impacto de W8A8 frente a otros esquemas en un modelo multilingue turco-ingles, aunque en este repositorio faltan las metricas de esta variante concreta.
- Prototipado de aplicaciones en turco: para pruebas rapidas de generacion de texto sin necesidad de un modelo de chat, usando few-shot para adaptar el formato de salida.

## Benchmarks y rendimiento

El autor no publico resultados para esta variante INT8-W8A8: la fila correspondiente figura como `n/m` (no medido) en todas las columnas. La tabla siguiente recoge las metricas del resto de variantes del mismo modelo base, medidas con el mismo arnes, como referencia comparativa.

| Variante | Tamano (GB) | ARC-TR | HellaSwag-TR | PIQA-TR | GSM8K-TR | Media | PPL tr | PPL en |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 (original) | 18,06 | 73,38 | 60,49 | 72,31 | 57,54 | 65,93 | 18,27 | 16,29 |
| FP8 | 10,23 | 73,21 | 60,55 | 72,31 | 57,54 | 65,90 | 18,32 | 16,33 |
| NVFP4 | 6,79 | 69,20 | 59,20 | 72,80 | 52,84 | 63,51 | 19,04 | 17,31 |
| NVFP4A16 | 6,79 | 70,39 | 59,91 | 72,63 | 52,46 | 63,85 | 18,72 | 16,83 |
| AWQ-INT4 | 6,45 | 71,16 | 59,59 | 72,91 | 54,21 | 64,47 | 18,57 | 16,67 |
| GPTQ-INT4 | 6,42 | 71,08 | 59,85 | 73,12 | 54,89 | 64,73 | 18,49 | 16,60 |
| INT8-W8A8 (este repo) | 10,23 | n/m | n/m | n/m | n/m | n/m | n/m | n/m |

Nota del autor: estas cifras no coinciden con las de la model card original (54,35 / 58,40 / 72,91 / 51,48) porque los prompts exactos de BILGEM no estan publicados; solo PIQA-TR se reproduce con cercania. La tabla sirve para comparar cuantizaciones entre si, no frente a otros leaderboards. El ruido entre ejecuciones es de aproximadamente +-0,3 puntos.

En cuanto a velocidad (vLLM sobre una RTX 5090, 256 tokens nuevos por peticion), el autor no publica cifra para esta variante INT8. Como referencia, BF16 alcanza 85 tok/s en un stream y 2.368 tok/s con 32 streams; FP8 llega a 139 tok/s y 3.941 tok/s respectivamente.

## Requisitos de hardware

- VRAM estimada: 12 GB o mas (pesos de 10,23 GB mas cache KV; vLLM preasigna la memoria que se le permita).
- GPU probadas por el autor: RTX 5090 (driver 610, CUDA 13) con vLLM 0.35.0 y transformers >= 5.
- Incompatibilidad conocida: vLLM 0.35 rechaza este formato INT8 en GPUs RTX 50 / Blackwell (SM120) con el error "Int8 not supported on SM120. Use FP8 quantization instead, or run on older arch". En esas GPUs debe usarse la variante FP8 del mismo autor.
- Cabe en GPUs consumer de gama alta con 12-16 GB (por ejemplo, RTX 4080/4090, RTX 3090) y en GPUs profesionales tipo A100 o H100 con holgura.
- Opciones de despliegue: vLLM (`vllm serve ... --max-model-len 4096`) y carga con transformers + compressed-tensors. No se documenta soporte de llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput de esta variante: no disponibles (no se completo la medicion antes de apagar las GPUs alquiladas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| risorc-Bilge-9B-INT8-W8A8 | 9,03B | no disponible | INT8 W8A8 (compressed-tensors) | bilge-community-1.0 | Sin metricas publicadas; incompatible con SM120 en vLLM 0.35 |
| risorc-Bilge-9B-FP8 | 9,03B (base) | no disponible | FP8 | bilge-community-1.0 | Media 65,90 en el arnes del autor; recomendado en RTX 50/Blackwell |
| Bilge-9B-base (BF16) | 9,03B | no disponible | BF16 safetensors | bilge-community-1.0 | Referencia de calidad: media 65,93; 18,06 GB |
| risorc-Bilge-9B-GPTQ-INT4 | 9,03B (base) | no disponible | GPTQ INT4 | bilge-community-1.0 | Media 64,73; 6,42 GB, mas ligero pero con mayor perdida |

No se dispone de comparacion con modelos de otros desarrolladores (por ejemplo, Qwen3-8B o Llama-3.1-8B) en la informacion proporcionada, ya que el arnes de evaluacion es especifico en turco y no se publican resultados cruzados.

## Limitaciones y advertencias

- Modelo base sin plantilla de chat: no responde a instrucciones de forma conversacional; para preguntas y respuestas hay que usar few-shot prompting.
- Sin metricas de calidad publicadas para esta variante INT8: el autor no completo la evaluacion, por lo que no hay garantia medida de que iguale al BF16 (aunque por diseno W8A8 suele degradar menos que INT4).
- Penalizacion por repeticion: con `repetition_penalty: 1.1` (valor por defecto en `generation_config.json`) la puntuacion GSM8K-TR cae de 57,5 a menos de 1; para numeros, codigo y few-shot debe pasarse `1.0`.
- Incompatibilidad con GPUs RTX 50 / Blackwell en vLLM 0.35: el formato INT8 no esta soportado en SM120; usar FP8 en ese hardware.
- Cuantizacion no oficial: no esta creada, probada ni respaldada por TUBITAK ni TUBITAK BILGEM; los pesos fueron modificados (conversion de formato y cuantizacion).
- Riesgo de alucinacion: inherente a un modelo base de 9B; no se documentan mitigaciones.
- Sesgos: no se documentan sesgos especificos en la informacion proporcionada; el entrenamiento esta centrado en turco, con posibles sesgos culturales y linguisticos de ese corpus.
- Cobertura linguistica limitada a turco e ingles; el rendimiento en otros idiomas no esta evaluado.
- Licencia: bilge-community-1.0 (Apache-2.0 con terminos adicionales, incluidos terminos de uso aceptable); revisar `LICENSE`, `NOTICE` y `TRADEMARK.md` antes de uso comercial.
- Contexto: la longitud de contexto del modelo base no se especifica en la informacion disponible; el ejemplo de despliegue limita a 4.096 tokens.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/risorc/risorc-Bilge-9B-INT8-W8A8
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Variante FP8 recomendada en RTX 50: https://huggingface.co/risorc/risorc-Bilge-9B-FP8
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset ARC-Challenge-TR: https://huggingface.co/datasets/BILGEM-AI/ARC-Challenge-TR
- Dataset Hellaswag-TR: https://huggingface.co/datasets/BILGEM-AI/Hellaswag-TR
- Dataset PIQA-TR: https://huggingface.co/datasets/BILGEM-AI/PIQA-TR
- Dataset GSM8K-TR: https://huggingface.co/datasets/BILGEM-AI/GSM8K-TR
- llm-compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
