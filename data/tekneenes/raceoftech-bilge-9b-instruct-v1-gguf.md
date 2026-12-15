# tekneenes/RaceOfTech-Bilge-9B-Instruct-v1-GGUF

## Resumen

RaceOfTech-Bilge-9B-Instruct-v1-GGUF es la distribucion cuantizada en formato GGUF del modelo instruct RaceOfTech-Bilge-9B-Instruct-v1, un modelo de 9.031.693.312 parametros (~9B) derivado de BILGEM-AI/Bilge-9B-base, desarrollado por TUBITAK BILGEM y afinado por el usuario independiente tekneenes. Su proposito principal es ofrecer un modelo instruct bilingue turco-ingles optimizado para generacion de texto, codigo y matematicas, con especial enfasis en el rendimiento en turco.

Esta publicacion GGUF incluye dos cuantizaciones: Q4_K_M (5,15 GiB) y Q8_0 (8,94 GiB), pensadas para ejecucion local con llama.cpp, Ollama y LM Studio. La relevancia actual radica en que permite desplegar un modelo de ~9B en GPUs de consumo (8 GB o 12-16 GB de VRAM) manteniendo, segun el autor, un 94,4% de acierto global en una suite de 54 preguntas frente a alternativas como Qwen3-8B o Qwen2.5-7B-Instruct.

La model card indica que el modelo esta construido sobre BILGE y sujeto a la licencia TUBITAK BILGEM Bilge Community License 1.0. Se trata de una publicacion comunitaria independiente, no oficial ni respaldada por TUBITAK BILGEM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3, segun etiquetas) |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (5,15 GiB) y Q8_0 (8,94 GiB) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (TUBITAK BILGEM Bilge Community License 1.0) |
| Formato de pesos | GGUF (modelo base en safetensors/BF16) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de las etiquetas, que apuntan a una base del tipo Qwen3 (modelo transformer denso de ~9B parametros derivado de BILGEM-AI/Bilge-9B-base). El proceso de ajuste indicado es un SFT de una sola etapa (single-stage SFT) sobre el modelo base, con el objetivo de obtener un modelo instruct bilingue turco-ingles con buen comportamiento en codigo y matematicas. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

Como innovaciones destacables, la model card menciona el uso de ChatML con token de parada `<|im_end|>` (ID 1) y advierte de que es necesario fijar `repeat_penalty = 1.0` para preservar la parada correcta por EOS y la precision aritmetica y de codigo. Se publica tambien un adaptador LoRA (r=64) y el modelo completo en BF16 como referencias separadas.

## Capacidades

- Generacion de texto en turco e ingles con formato instruct (ChatML).
- Razonamiento y resolucion de problemas de matematicas (11/12 en la suite del autor).
- Generacion de codigo (11/12 en la suite del autor).
- Conversacion multi-turno mediante plantilla ChatML y token de parada `<|im_end|>`.
- Buen comportamiento de parada limpia por EOS (53/54 en la suite del autor).
- Capacidad de retencion de contexto en la suite evaluada (8/8).
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistente conversacional en turco: el modelo esta afinado especificamente para turco (12/12 en la suite del autor) y puede gestionar conversaciones multi-turno con plantilla ChatML, siendo adecuado para atencion al usuario en mercados de habla turca.
- Generacion de codigo en local: con 11/12 en la suite de codigo y cuantizacion Q4_K_M de 5,15 GiB, puede integrarse en entornos de desarrollo sin conexion para autocompletado y explicacion de codigo.
- Tutoria de matematicas en turco e ingles: su rendimiento en aritmetica (11/12) permite usarlo como asistente de resolucion de problemas paso a paso en entornos educativos.
- Despliegue en portatiles y GPUs de consumo: la cuantizacion Q4_K_M cabe en 8 GB de VRAM/RAM, lo que facilita prototipos y demos locales con Ollama o LM Studio.
- Traduccion y generacion bilingue turco-ingles: el soporte declarado de ambos idiomas permite tareas de redaccion y traduccion asistida en contextos donde no se requiere un modelo multilingue amplio.
- Evaluacion comparativa de modelos turcos: al publicarse junto a una suite de 54 preguntas y comparativas con otros modelos Bilge, sirve como referencia para benchmarking interno de modelos de ~9B en turco.
- Procesamiento de texto por lotes en servidores modestos: la version Q8_0 (8,94 GiB) ofrece calidad casi sin perdida para tareas de generacion offline en GPUs de 12-16 GB.

## Benchmarks y rendimiento

La model card incluye una comparativa de 8 modelos sobre una suite de 54 preguntas en 5 dominios (`repeat_penalty=1.0`):

| Modelo | Global | EOS limpio | TR | Coding | Math | ENG | Retention |
|---|---|---|---|---|---|---|---|
| AlperKTS/KTS-Bilge-9B-Sohbet (SFT + DPO) | 52/54 (96,3%) | 54/54 | 11/12 | 12/12 | 12/12 | 9/10 | 8/8 |
| aydndglr/aydn-Bilge-9B-Instruct-TR | 52/54 (96,3%) | 48/54 | 11/12 | 11/12 | 12/12 | 10/10 | 8/8 |
| tekneenes/RaceOfTech-Bilge-9B-Instruct-v1 (SFT una etapa) | 51/54 (94,4%) | 53/54 | 12/12 | 11/12 | 11/12 | 9/10 | 8/8 |
| OrkhonAI/Tigin-9B-Instruct | 49/54 (90,7%) | 54/54 | 11/12 | 11/12 | 11/12 | 8/10 | 8/8 |
| merterbak/Mert-Bilge-9B-Instruct-TR | 49/54 (90,7%) | 54/54 | 11/12 | 12/12 | 10/12 | 8/10 | 8/8 |
| Qwen/Qwen3-8B (global 8B) | 46/54 (85,2%) | 41/54 | 7/12 | 10/12 | 11/12 | 10/10 | 8/8 |
| Qwen/Qwen2.5-7B-Instruct (global 7B) | 46/54 (85,2%) | 44/54 | 6/12 | 12/12 | 12/12 | 10/10 | 6/8 |
| BILGEM-AI/Bilge-9B-base (base sin ajustar) | 44/54 (81,5%) | 17/54 | 9/12 | 8/12 | 12/12 | 9/10 | 6/8 |

Los datos corresponden a la suite propia del autor; no se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para Q4_K_M: 8 GB o mas (tamano de fichero 5,15 GiB).
- VRAM/RAM para Q8_0: 12-16 GB o mas (tamano de fichero 8,94 GiB).
- GPU recomendadas: no se especifican modelos concretos; la model card orienta Q4_K_M a portatiles y GPUs de 8 GB, y Q8_0 a GPUs de 12-16 GB o superiores (categoria RTX 4090, A100, H100 compatible por capacidad, aunque no se cita explicitamente).
- Cabe en GPU de consumo: si, en GPUs de 8 GB con Q4_K_M y de 12-16 GB con Q8_0.
- Opciones de despliegue: Ollama (`ollama run hf.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v1-GGUF:Q4_K_M`), llama.cpp (`llama-cli`), LM Studio. Tambien es compatible con endpoints segun las etiquetas del Hub.
- Parametros de inferencia recomendados: `repeat_penalty=1.0`, `temp=0.6`, `top_p=0.9`, parada `<|im_end|>`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Global (suite del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RaceOfTech-Bilge-9B-Instruct-v1 (este) | ~9B | no disponible | 51/54 (94,4%) | bilge-community-1.0 | GGUF, BF16, LoRA |
| AlperKTS/KTS-Bilge-9B-Sohbet | ~9B | no disponible | 52/54 (96,3%) | no disponible | no disponible |
| Qwen/Qwen3-8B | ~8B | no disponible | 46/54 (85,2%) | no disponible | no disponible |
| Qwen/Qwen2.5-7B-Instruct | ~7B | no disponible | 46/54 (85,2%) | no disponible | no disponible |

El modelo destaca frente a Qwen3-8B y Qwen2.5-7B-Instruct en turco (12/12 frente a 7/12 y 6/12), mientras que los modelos Qwen mantienen ventaja en ingles (10/10 frente a 9/10). Frente a otras variantes Bilge afinadas, se situa ligeramente por debajo en global (94,4% frente a 96,3%) pero con parada EOS mas limpia que aydndglr (53/54 frente a 48/54).

## Limitaciones y advertencias

- Licencia restrictiva: bilge-community-1.0 (TUBITAK BILGEM Bilge Community License 1.0); es necesario revisar los terminos en https://bilge.gov.tr/license antes de cualquier uso comercial o redistribucion.
- Publicacion no oficial: es una release comunitaria de tekneenes, no respaldada ni certificada por TUBITAK ni TUBITAK BILGEM.
- Cobertura idiomatica limitada a turco e ingles; no se garantiza buen rendimiento en otros idiomas.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Requisito critico de inferencia: fijar `repeat_penalty=1.0`; de lo contrario se degradan la parada por EOS y la precision en codigo y aritmetica.
- Longitud de contexto no documentada, lo que impide planificar tareas de contexto largo.
- Los benchmarks proceden de una suite propia de 54 preguntas del autor, no de evaluaciones estandar independientes; deben interpretarse con cautela.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v1-GGUF
- Modelo base BF16: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v1
- Adaptador LoRA: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v1-LoRA
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia: https://bilge.gov.tr/license
- Sitio Bilge: https://bilge.gov.tr/
