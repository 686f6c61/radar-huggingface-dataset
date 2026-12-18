# tekneenes/RaceOfTech-Bilge-9B-Instruct-v1-GGUF

## Resumen

RaceOfTech-Bilge-9B-Instruct-v1-GGUF es la version cuantizada en formato GGUF del modelo instruct RaceOfTech-Bilge-9B-Instruct-v1, un fine-tuning independiente de la comunidad sobre la base turca Bilge-9B-base desarrollada por TÜBİTAK BİLGEM. El modelo esta orientado a generacion de texto en turco e ingles, con enfasis en razonamiento, codigo y matematicas, y esta empaquetado para su uso directo con llama.cpp, Ollama y LM Studio.

Con 9.031.693.312 parametros (aproximadamente 9B) y derivado de la familia Qwen3 segun las etiquetas del repositorio, el modelo se distribuye en dos cuantizaciones: Q4_K_M (5,15 GiB) y Q8_0 (8,94 GiB). Su relevancia actual radica en que ofrece un modelo instruct de 9B con buen rendimiento en turco (12/12 en la suite de evaluacion del autor) ejecutable en GPUs de consumo de 8 GB o mas, algo poco comun en la categoria de modelos centrados en turco.

Es importante senalar que se trata de una publicacion no oficial de la comunidad (`tekneenes`), no respaldada ni validada por TÜBİTAK ni por TÜBİTAK BİLGEM, y que el autor recomienda ya una version posterior (v2.2) con mejores resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3 (segun etiquetas del repositorio); detalles de capas y atencion no disponibles |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (5,15 GiB) y Q8_0 (8,94 GiB) |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Bilge Community License 1.0 (`bilge.gov.tr/license`), etiquetada como "other" |
| Formato de pesos | GGUF (modelo base en BF16 disponible por separado) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es Bilge-9B-base de TÜBİTAK BİLGEM y que las etiquetas del repositorio lo asocian a la familia Qwen3. El modelo instruct se obtuvo mediante un ajuste supervisado (SFT) de una sola etapa, segun la tabla comparativa del autor ("Single-stage SFT"). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en esta version.

Como innovaciones tecnicas destacables, el autor menciona el uso de plantilla ChatML con token de fin de turno `<|im_end|>` (ID 1) y advierte de que es necesario fijar `repeat_penalty = 1.0` para preservar la parada correcta por EOS y la precision aritmetica y de codigo. El modelo base BF16 reporta una tasa de parada limpia por `<|im_end|>` del 98,1% (53/54). Existe tambien un adaptador LoRA (r=64) publicado por el mismo autor.

## Capacidades

- Generacion de texto en turco e ingles con plantilla de chat ChatML.
- Razonamiento y resolucion de problemas: 11/12 en la categoria de matematicas de la suite del autor.
- Generacion de codigo: 11/12 en la categoria de codigo de la suite del autor.
- Instrucciones conversacionales multi-turno (formato instruct).
- Buen comportamiento de parada EOS (53/54 limpios en la evaluacion del autor).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistente conversacional en turco: el modelo esta ajustado especificamente para turco (12/12 en la evaluacion del autor), lo que lo hace adecuado para atencion al usuario en ese idioma ejecutandose localmente con Ollama.
- Generacion de codigo asistida en entornos locales: con la cuantizacion Q4_K_M (5,15 GiB) puede ejecutarse en un portatil con 8 GB de RAM o GPU y usarse como autocompletado o explicacion de codigo en IDE.
- Tutoria de matematicas en turco: su rendimiento de 11/12 en matematicas permite usarlo como asistente educativo paso a paso en ese idioma.
- Prototipado offline en dispositivos sin conexion: al ser GGUF, puede desplegarse en estaciones de trabajo aisladas mediante llama.cpp sin dependencia de API externas.
- Traduccion y redaccion bilingue turco-ingles: cubre tareas de reescritura, resumen y traduccion entre ambos idiomas.
- Evaluacion comparativa de modelos turcos: sirve como referencia para investigadores que comparan fine-tunings de la familia Bilge-9B (el autor publica una suite de 54 preguntas y 5 dominios).

## Benchmarks y rendimiento

El autor publica una suite propia de 54 preguntas en 5 dominios (con `repeat_penalty=1.0`). Los resultados del modelo BF16 completo y de modelos comparables son:

| Modelo | Overall | EOS limpio | TR | Coding | Math | ENG | Retencion |
|---|---|---|---|---|---|---|---|
| AlperKTS/KTS-Bilge-9B-Sohbet (SFT+DPO) | 52/54 (96,3%) | 54/54 | 11/12 | 12/12 | 12/12 | 9/10 | 8/8 |
| aydndglr/aydn-Bilge-9B-Instruct-TR | 52/54 (96,3%) | 48/54 | 11/12 | 11/12 | 12/12 | 10/10 | 8/8 |
| RaceOfTech-Bilge-9B-Instruct-v1 (SFT) | 51/54 (94,4%) | 53/54 | 12/12 | 11/12 | 11/12 | 9/10 | 8/8 |
| OrkhonAI/Tigin-9B-Instruct | 49/54 (90,7%) | 54/54 | 11/12 | 11/12 | 11/12 | 8/10 | 8/8 |
| merterbak/Mert-Bilge-9B-Instruct-TR | 49/54 (90,7%) | 54/54 | 11/12 | 12/12 | 10/12 | 8/10 | 8/8 |
| Qwen/Qwen3-8B | 46/54 (85,2%) | 41/54 | 7/12 | 10/12 | 11/12 | 10/10 | 8/8 |
| Qwen/Qwen2.5-7B-Instruct | 46/54 (85,2%) | 44/54 | 6/12 | 12/12 | 12/12 | 10/10 | 6/8 |
| BILGEM-AI/Bilge-9B-base | 44/54 (81,5%) | 17/54 | 9/12 | 8/12 | 12/12 | 9/10 | 6/8 |

Estos resultados corresponden al modelo BF16; no se publican resultados especificos de las cuantizaciones Q4_K_M y Q8_0 en la informacion disponible. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M requiere 8 GB o mas; Q8_0 requiere 12-16 GB o mas (segun la tabla del autor).
- GPU recomendadas: no se especifican modelos concretos; por tamano, Q4_K_M cabe en GPUs de consumo de 8 GB (por ejemplo, RTX 3060/4060 de 8 GB) y Q8_0 en GPUs de 12-16 GB (RTX 4070/4080, etc.).
- Cabe en GPU de consumo: si, en el rango de 8 GB con Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (`ollama run hf.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v1-GGUF:Q4_K_M`), LM Studio. No se mencionan vLLM ni TGI (GGUF no es su formato nativo).
- Parametros de inferencia recomendados por el autor: `repeat_penalty = 1.0`, `temp = 0.6`, `top_p = 0.9`, stop `<|im_end|>`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall (suite autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RaceOfTech-Bilge-9B-Instruct-v1 | ~9B | No disponible | 51/54 (94,4%) | Bilge Community 1.0 | GGUF + BF16 + LoRA |
| AlperKTS/KTS-Bilge-9B-Sohbet | ~9B | No disponible | 52/54 (96,3%) | Bilge Community 1.0 (derivada) | HF |
| OrkhonAI/Tigin-9B-Instruct | ~9B | No disponible | 49/54 (90,7%) | Bilge Community 1.0 (derivada) | HF |
| Qwen/Qwen3-8B | 8B | No disponible | 46/54 (85,2%) | Apache 2.0 (segun modelo original) | HF |
| Qwen/Qwen2.5-7B-Instruct | 7B | No disponible | 46/54 (85,2%) | Apache 2.0 (segun modelo original) | HF |

La comparativa se basa exclusivamente en la suite propia del autor, centrada en turco; no sustituye a benchmarks estandar.

## Limitaciones y advertencias

- Publicacion no oficial: no esta respaldada, patrocinada ni validada por TÜBİTAK ni por TÜBİTAK BİLGEM; el autor lo declara explicitamente.
- Licencia restrictiva: Bilge Community License 1.0; es obligatorio revisar `https://bilge.gov.tr/license` antes de cualquier uso comercial o redistribucion.
- Configuracion delicada: con `repeat_penalty` distinto de 1.0 se degradan la parada EOS y la precision en codigo y matematicas, segun el autor.
- Cobertura linguistica limitada a turco e ingles; no se documenta rendimiento en castellano.
- Riesgo de alucinacion: no se publican evaluaciones de factualidad ni de sesgos.
- Version superada: el autor recomienda la v2.2 (56,12% de media en 4 tareas), por lo que v1 puede considerarse obsoleta para nuevos despliegues.
- Los benchmarks disponibles provienen de una suite propia de 54 preguntas, no de evaluaciones independientes.
- Longitud de contexto no documentada en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v1-GGUF
- Modelo base BF16: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v1
- Adaptador LoRA: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v1-LoRA
- Version posterior v2.2 GGUF: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v2.2-GGUF
- Version posterior v2.2 BF16: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v2.2
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia: https://bilge.gov.tr/license
