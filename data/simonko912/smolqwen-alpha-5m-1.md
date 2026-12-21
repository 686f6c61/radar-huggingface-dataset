# simonko912/smolqwen-alpha-5m-1

## Resumen

SmolQwen-5M-1 (alpha) es un modelo de lenguaje conversacional de escala extrema (5,21 millones de parametros en el nucleo, 7,44 millones contando la tabla de embeddings compartida y las tablas RoPE) desarrollado desde cero por Simonko912, un autor individual. Es la version mejorada de SmolQwen-5M: amplia el contexto de 4096 a 8192 tokens, introduce un formato de prompt ChatML completo con turnos de razonamiento y aplica una correccion de repeticion estilo antidoom.

El modelo emplea una arquitectura hibrida de atencion lineal con compuertas (GDN-lite) combinada con atencion softmax/GQA con compuertas, enmascaramiento causal consciente de documento, RoPE parcial, RMSNorm, SwiGLU y embeddings atados con sesgo de logits aprendido. Se entreno sobre aproximadamente 1,01 mil millones de tokens unicos (unos 3 mil millones vistos en 3 epocas) con un vocabulario SentencePiece BPE de 8192 tokens.

Su relevancia radica en que demuestra que un modelo conversacional funcional puede entrenarse y ejecutarse integramente en CPU con un repositorio de 0,1 GB, lo que lo hace adecuado para entornos on-device, prototipado y experimentacion educativa en lugar de aplicaciones de produccion de alta calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: atencion lineal con compuertas (GDN-lite) + atencion softmax/GQA con compuertas, RoPE parcial, RMSNorm, SwiGLU |
| Parametros totales | 7.570.992 (5,21 M nucleo + embeddings atados y tablas RoPE) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | No disponible de forma explicita; se menciona conversion a GGUF para llama.cpp/LM Studio |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch (.pt: ckpt_mid_sft.pt, ckpt_mid.pt) |
| Vocabulario | SentencePiece BPE, 8192 tokens |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo combina dos mecanismos de atencion: capas de atencion lineal con compuertas (GDN-lite) y capas de atencion softmax con GQA y compuertas. Incorpora enmascaramiento causal consciente de documento, RoPE parcial, normalizacion RMSNorm, activacion SwiGLU, embeddings atados con un sesgo de logits aprendido y una cabeza MTP (multi-token prediction) con unembedding compartido. El entrenamiento se realizo con Muon + AdamW, EMA de pesos y autocast en bf16.

El proceso de entrenamiento consta de cuatro etapas: (1) preentrenamiento sobre una mezcla amplia de 1,01B tokens unicos a seq_len 8192 (corpus de web, Cosmopedia, TinyStories, guias, trazas aritmeticas, QA de ciencia, con ~20% de chat envuelto en ChatML y carriles de QA con trazas de razonamiento); (2) un anneal de hechos/QA de 2 epocas sobre 1,19B tokens a LR bajo; (3) SFT completamente en ChatML con 81.000 vistas supervisadas (loss solo en el lado de la respuesta, incluyendo 2.500 registros reales de razonamiento de `OpenThoughts3_1.2M_think`); y (4) un fine-tuning FTPO estilo antidoom con 365 filas de preferencia con inyeccion de bucles, 500 pasos, con tether logit-MSE al modelo de referencia.

## Capacidades

- Generacion de texto conversacional en ingles con formato ChatML (`<|im_start|>user ... <|im_end|>`).
- Turnos de razonamiento: el modelo emite bloques con etiquetas think cuando muestra su trabajo, parseables por LM Studio, llama.cpp y parsers de transformers.
- Respuestas a preguntas de conocimiento general, ciencia, matematicas basicas e instrucciones.
- Razonamiento de un solo paso y multi-turno de profundidad limitada.
- Ejecucion en CPU sin GPU (etiqueta cpu-friendly, on-device).
- No dispone de tool calling, function calling ni vision.
- Capacidad multilingue: solo ingles.

## Casos de uso

- Prototipado educativo y experimentacion con arquitecturas hibridas de atencion: el codigo fuente (`model.py`) acompania al checkpoint, lo que permite estudiar una implementacion completa de GDN-lite + GQA en 5M parametros.
- Inferencia on-device en entornos sin GPU: con 0,1 GB de pesos y ejecucion en CPU, se puede desplegar en portatiles, Raspberry Pi o navegadores para demos de chat offline.
- Pruebas de pipelines de evaluacion y harnesses: el repositorio incluye `bench.py`, `eval_std.py` y `eval_repeat.py`, utiles como banco de pruebas para validar metricas de repeticion y decodificacion.
- Generacion de texto corto y respuestas simples en aplicaciones embebidas donde el coste de un LLM grande es prohibitivo (por ejemplo, asistentes de FAQ con respuestas de una o dos frases).
- Investigacion sobre mitigacion de bucles de repeticion: el metodo antidoom FTPO aplicado a este checkpoint sirve como referencia para estudiar el fenomeno de doom loops en modelos pequenos.
- Benchmarking comparativo de modelos diminutos: sus resultados en lm-evaluation-harness (sciq, piqa, boolq, mmlu) permiten establecer lineas base para modelos de menos de 10M parametros.

## Benchmarks y rendimiento

Resultados en lm-evaluation-harness (configuraciones oficiales, splits completos) comparando con la version anterior smolqwen-alpha-5m:

| Tarea | n | alpha-5m (antiguo) acc / acc_norm | -1 (nuevo) acc / acc_norm | Notas |
|---|---|---|---|---|
| sciq | 1000 | 67,2 ±1,5 / 69,2 ±1,5 | 65,5 ±1,5 / 63,3 ±1,5 | |
| piqa | 1838 | 54,0 ±1,2 / 54,0 ±1,2 | 55,6 ±1,2 / 54,8 ±1,2 | |
| boolq | 3270 | 51,9 ±0,9 / - | 62,1 ±0,8 / - | +10,2 |
| winogrande | 1267 | 50,2 ±1,4 / - | 50,3 ±1,4 / - | |
| hellaswag | 10042 | 26,7 ±0,4 / 27,1 ±0,4 | 27,0 ±0,4 / 26,7 ±0,4 | |
| arc_easy | 2376 | 29,9 ±0,9 / 29,2 ±0,9 | 34,0 ±1,0 / 33,1 ±1,0 | |
| arc_challenge | 1172 | 16,6 ±1,1 / 20,1 ±1,2 | 17,5 ±1,1 / 23,0 ±1,2 | |
| openbookqa | 500 | 13,8 ±1,5 / 20,4 ±1,8 | 11,2 ±1,4 / 23,8 ±1,9 | |
| mmlu | 14042 | 23,6 ±0,4 / - | 23,5 ±0,4 / - | |
| lambada_openai | 5153 | acc 16,4 ±0,5, ppl 781,6 ±46,6 | acc 16,2 ±0,5, ppl 899,0 ±49,2 | |
| wikitext | 62 | word-PPL ~32,3, bits/byte ~0,65 | word-PPL ~16,3, byte-PPL ~1,69, bits/byte ~0,75 | |

Bench propio de 291 items (decodificacion greedy + scoring por reglas):

| Etapa | Prompts bare | Prompts ChatML |
|---|---|---|
| pretrain (3 epocas) | 34,7% | - |
| + anneal de hechos | 51,5% | - |
| + SFT ChatML | 44,3% | 37,8% |
| + antidoom FTPO (checkpoint publicado) | 43,0% | 38,8% |

Desglose por categoria en ChatML del checkpoint publicado: instrucciones 47%, ciencia 40%, matematicas 22%, sentido comun 47%. Sonda de repeticion antidoom (25 prompts, greedy): tasa de doom-loop 80% -> 64% en greedy y 38% -> 20% a temperatura 0,7.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en bf16/fp32 para los 7,57M parametros; ejecutable integramente en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (incluso integradas) es suficiente.
- Cabe en cualquier GPU consumer, y tambien en dispositivos sin GPU.
- Opciones de despliegue: PyTorch directo (con `torch` y `sentencepiece`), conversion a GGUF para llama.cpp y LM Studio; el repositorio incluye `chat_template.jinja` compatible con el formato de entrenamiento.
- Latencia y throughput: no disponibles de forma explicita; por el tamano (5,21M nucleo) la inferencia en CPU es de milisegundos por token, aunque no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SmolQwen-5M-1 (alpha) | 7,57M totales (5,21M nucleo) | 8192 | Apache 2.0 | ChatML con turnos think, hibrido GDN-lite + GQA |
| SmolQwen-5M (anterior) | ~5M | 4096 | Apache 2.0 | Sin ChatML completo ni antidoom; boolq 51,9 vs 62,1 |
| TinyStories-based SLMs | variable (1M-30M) | variable | variable | Enfoque en narrativa infantil; no disponible comparativa directa en la informacion |

No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada; la unica referencia directa es la version anterior del propio modelo.

## Limitaciones y advertencias

- Escala muy reducida (5,21M nucleo): el conocimiento factual, el razonamiento y la profundidad conversacional son limitados; mmlu 23,5% y hellaswag 27,0% indican rendimiento cercano al azar en tareas de conocimiento.
- La decodificacion greedy puede caer en bucles cortos; se recomienda temperatura >= 0,7 o penalizacion de repeticion (tasa de doom-loop 64% en greedy).
- Solo soporta ingles; no hay capacidades multilingues.
- Los prompts "bare" estan fuera de distribucion para el modelo SFT en ChatML; debe usarse el formato ChatML.
- Riesgo de alucinacion alto por el tamano y el corpus de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el rendimiento no es apto para produccion de alta calidad.
- El modelo es una version alpha y el autor indica que el siguiente paso es un modelo flagship; puede haber cambios en el repositorio.
- No dispone de tool calling, vision ni audio.

## Enlaces

- Hugging Face: https://huggingface.co/simonko912/smolqwen-alpha-5m-1
- Version anterior: https://huggingface.co/simonko912/smolqwen-alpha-5m
- Dataset de razonamiento usado en SFT: HuggingFaceTB/smoltalk2 (`OpenThoughts3_1.2M_think`)
