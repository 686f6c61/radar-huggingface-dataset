# risorc/risorc-Bilge-9B-NVFP4

## Resumen

risorc-Bilge-9B-NVFP4 es una cuantizacion no oficial del modelo base Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM. Se trata de una version comprimida en formato NVFP4 (W4A4, 4 bits tanto en pesos como en activaciones) realizada por el usuario risorc, sin entrenamiento ni ajuste fino adicional: solo conversion de formato y cuantizacion. El modelo resultante ocupa 6,79 GB en disco frente a los 18,06 GB de la version BF16 original, lo que permite desplegarlo en GPUs de consumo con 8 GB o mas de VRAM.

El modelo subyacente es un transformer decoder-only de 9.031.693.312 parametros con arquitectura de la familia Qwen3, orientado a generacion de texto en turco e ingles. Es un modelo base (no instruct), por lo que no dispone de plantilla de chat y su funcion es continuar texto; para tareas de pregunta-respuesta requiere prompting few-shot. La cuantizacion esta calibrada sobre 256 muestras de 512 tokens y utiliza el formato de bloque FP4 de NVIDIA, disenado para GPUs Blackwell (RTX 50, B200).

La relevancia de esta ficha radica en que documenta el primer formato NVFP4 disponible para Bilge-9B, con mediciones comparativas frente a BF16, FP8, AWQ-INT4 y GPTQ-INT4 sobre el mismo harness. La cuantizacion NVFP4 pierde 2,42 puntos de media respecto a BF16, pero multiplica por 2,4 el throughput en un solo stream y por 2,36 en 32 streams sobre una RTX 5090, lo que la hace atractiva para despliegues de alta concurrencia con VRAM limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de despliegue usa `--max-model-len 4096`) |
| Tipos de cuantizacion | NVFP4 (W4A4), con `lm_head` sin cuantizar; el autor publica tambien FP8, NVFP4A16, AWQ-INT4, GPTQ-INT4 e INT8-W8A8 |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License, Apache-2.0 con terminos adicionales) |
| Formato de pesos | safetensors en formato `compressed-tensors` (compatible con vLLM y transformers) |

## Arquitectura y entrenamiento

El modelo base Bilge-9B-base es un transformer decoder-only de aproximadamente 9.000 millones de parametros, con tokenizer propio cuyos identificadores especiales son `<|im_start|>` (BOS, id 0) y `<|im_end|>` (end-of-text, id 1). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo original.

Esta version concreta no ha sido entrenada ni ajustada: el autor indica explicitamente que solo se realizo conversion de formato y cuantizacion. La cuantizacion NVFP4 aplica el formato de bloque FP4 de NVIDIA a pesos y activaciones (W4A4), con calibracion sobre 256 muestras de 512 tokens, y deja la cabeza de salida (`lm_head`) en precision sin cuantizar. Se genero con llm-compressor 0.15.0 y compressed-tensors 0.20.1, y esta pensada para GPUs Blackwell (RTX 50, B200) con vLLM 0.35.0 o superior; tambien es cargable con transformers 5 o superior.

## Capacidades

- Generacion de texto por continuacion (modelo base, sin plantilla de chat).
- Razonamiento y conocimiento factual en turco e ingles, medido sobre ARC-TR, HellaSwag-TR y PIQA-TR.
- Razonamiento matematico basico en turco (GSM8K-TR, evaluado en modo 8-shot).
- Capacidad multilingue limitada a turco e ingles.
- Soporte de tool calling / function calling: no disponible (es un modelo base sin entrenamiento de instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa; requeriria prompting few-shot o un modelo instruct derivado.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Generacion de texto en turco a gran escala: el modelo puede utilizarse para completar articulos, resumenes o descripciones en turco con un throughput de hasta 5.600 tokens/s en 32 streams sobre una RTX 5090, lo que lo hace adecuado para pipelines de generacion masiva por lotes.
- Prototipado de asistentes conversacionales en turco: aunque no tiene plantilla de chat, mediante prompting few-shot se pueden construir respuestas de pregunta-respuesta; la ventana de contexto de al menos 4.096 tokens permite mantener varios ejemplos en el prompt.
- Evaluacion de modelos base en investigacion: sirve como referencia cuantizada para comparar el impacto de NVFP4 frente a BF16 en tareas turcas, con datos publicos de ARC-TR, HellaSwag-TR, PIQA-TR y GSM8K-TR.
- Despliegue en hardware de consumo: con 8 GB o mas de VRAM cabe en GPUs como la RTX 5090 o modelos Blackwell de gama inferior, permitiendo inferencia local sin depender de servidores con A100/H100.
- Servicio de inferencia con vLLM en produccion: el formato `compressed-tensors` y la compatibilidad con el endpoint `/v1/completions` de vLLM permiten integrarlo en infraestructuras OpenAI-compatible existentes.
- Generacion de datos sinteticos en turco: la velocidad de decodificacion (205 tok/s en un solo stream) y el bajo coste de memoria lo hacen util para generar corpus de entrenamiento o evaluacion a gran volumen.
- Fine-tuning posterior sobre la base cuantizada: al ser un modelo base, puede servir de punto de partida para ajustes especificos (clasificacion, extraccion, resumen) siempre que se respete la licencia.

## Benchmarks y rendimiento

Resultados del harness comun del autor sobre los conjuntos oficiales turcos de BILGEM-AI (puntuacion media = media de ARC-TR, HellaSwag-TR, PIQA-TR y GSM8K-TR):

| Variante | Tamano (GB) | ARC-TR | HellaSwag-TR | PIQA-TR | GSM8K-TR | Media | PPL tr | PPL en |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 (original) | 18,06 | 73,38 | 60,49 | 72,31 | 57,54 | 65,93 | 18,27 | 16,29 |
| FP8 | 10,23 | 73,21 | 60,55 | 72,31 | 57,54 | 65,90 | 18,32 | 16,33 |
| **NVFP4 (este repo)** | 6,79 | 69,20 | 59,20 | 72,80 | 52,84 | 63,51 | 19,04 | 17,31 |
| NVFP4A16 | 6,79 | 70,39 | 59,91 | 72,63 | 52,46 | 63,85 | 18,72 | 16,83 |
| AWQ-INT4 | 6,45 | 71,16 | 59,59 | 72,91 | 54,21 | 64,47 | 18,57 | 16,67 |
| GPTQ-INT4 | 6,42 | 71,08 | 59,85 | 73,12 | 54,89 | 64,73 | 18,49 | 16,60 |
| INT8-W8A8 | 10,23 | n/m | n/m | n/m | n/m | n/m | n/m | n/m |

Velocidad con vLLM en una RTX 5090, 256 tokens nuevos por peticion:

| Modelo | 1 stream (tok/s) | 8 streams (tok/s total) | 32 streams (tok/s total) |
|---|---:|---:|---:|
| BF16 | 85 | 633 | 2.368 |
| FP8 | 139 | 1.092 | 3.941 |
| **NVFP4** | 205 | 1.590 | 5.600 |
| NVFP4A16 | 199 | 1.541 | 4.569 |
| AWQ-INT4 | 210 | 1.624 | 4.713 |
| GPTQ-INT4 | 211 | 1.634 | 4.751 |

Nota del autor: estas cifras no coinciden con las de la model card original (54,35 / 58,40 / 72,91 / 51,48) porque los prompts exactos de BILGEM no estan publicados; solo PIQA-TR se reproduce con fidelidad. El ruido entre ejecuciones del harness es de aproximadamente ±0,3 puntos.

## Requisitos de hardware

- VRAM estimada: 8 GB o mas (pesos de 6,79 GB mas cache KV; vLLM preasigna lo que se le permita).
- GPUs recomendadas: NVIDIA Blackwell (RTX 50, B200) por el soporte nativo de NVFP4; probado en RTX 5090 con driver 610 y CUDA 13.
- Cabe en GPU de consumo: si, en RTX 5090 y en general en GPUs Blackwell con 8 GB o mas.
- Opciones de despliegue: vLLM 0.35.0 o superior (recomendado, endpoint `/v1/completions`); tambien cargable con transformers 5 o superior. No se menciona soporte de llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 205 tok/s en un stream y 5.600 tok/s agregados en 32 streams sobre RTX 5090 con 256 tokens de salida.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria (modelos base turcos de ~9B con cuantizacion NVFP4) en la informacion proporcionada. La comparativa mas directa disponible es entre las propias variantes de cuantizacion del mismo modelo Bilge-9B:

| Variante | Parametros | Contexto | Media benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BF16 (original) | 9,03B | no disponible | 65,93 | bilge-community-1.0 | Hugging Face (BILGEM-AI) |
| FP8 | 9,03B | no disponible | 65,90 | bilge-community-1.0 | Hugging Face (risorc) |
| NVFP4 | 9,03B | no disponible | 63,51 | bilge-community-1.0 | Hugging Face (risorc) |
| AWQ-INT4 | 9,03B | no disponible | 64,47 | bilge-community-1.0 | Hugging Face (risorc) |
| GPTQ-INT4 | 9,03B | no disponible | 64,73 | bilge-community-1.0 | Hugging Face (risorc) |

## Limitaciones y advertencias

- Es una cuantizacion no oficial: no ha sido creada, probada, respaldada ni soportada por TÜBİTAK ni por TÜBİTAK BİLGEM.
- Perdida de calidad respecto a BF16: 2,42 puntos de media, con caida notable en GSM8K-TR (de 57,54 a 52,84) y en ARC-TR (de 73,38 a 69,20).
- Modelo base sin plantilla de chat: no responde a instrucciones de forma nativa; requiere prompting few-shot para tareas de pregunta-respuesta.
- La `repetition_penalty` de 1,1 por defecto degrada gravemente tareas numericas y de codigo (el autor reporta que GSM8K-TR cae por debajo de 1); debe ponerse a 1,0 en esos casos.
- Riesgo de alucinacion inherente a un modelo base de 9B sin alineamiento por RLHF/DPO; no se han publicado evaluaciones de sesgo.
- Idiomas limitados a turco e ingles; el rendimiento en castellano no esta evaluado y previsiblemente sera bajo.
- Licencia `bilge-community-1.0` con terminos de uso aceptable adicionales sobre Apache-2.0: es obligatorio revisar `LICENSE`, `NOTICE` y `TRADEMARK.md` antes de un uso comercial; "Tübitak Bilge" es una marca registrada de TÜBİTAK BİLGEM.
- Requiere hardware Blackwell para aprovechar NVFP4; en GPUs anteriores el formato puede no ser eficiente o no estar soportado.
- Repositorio sin descargas ni likes en el momento de la consulta y creado el 11 de diciembre de 2026: madurez y mantenimiento no verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/risorc/risorc-Bilge-9B-NVFP4
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Coleccion de cuantizaciones del autor: https://huggingface.co/risorc
- Benchmarks y scripts de cuantizacion: https://huggingface.co/risorc/risorc-Bilge-9B-quantization-benchmarks
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset ARC-Challenge-TR: https://huggingface.co/datasets/BILGEM-AI/ARC-Challenge-TR
- Dataset Hellaswag-TR: https://huggingface.co/datasets/BILGEM-AI/Hellaswag-TR
- Dataset PIQA-TR: https://huggingface.co/datasets/BILGEM-AI/PIQA-TR
- Dataset GSM8K-TR: https://huggingface.co/datasets/BILGEM-AI/GSM8K-TR
