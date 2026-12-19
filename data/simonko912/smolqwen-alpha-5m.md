# simonko912/smolqwen-alpha-5m

## Resumen

SmolQwen-5M (alpha) es un modelo de lenguaje conversacional de escala extrema entrenado desde cero por Simonko912, un desarrollador individual de Eslovaquia. Con 5,34 millones de parametros en el cuerpo del modelo y 7,44 millones totales contando la tabla de embeddings atada, esta disenado para ejecutarse en CPU y en dispositivos con recursos muy limitados, con un vocabulario de 8192 piezas SentencePiece y una ventana de entrenamiento de 4096 tokens.

Su relevancia reside en que documenta de forma transparente el rendimiento real de un modelo de ~5M de parametros en tareas estandar: sirve como referencia empirica del suelo de capacidad a esa escala, con resultados de lm-evaluation-harness publicados (MMLU 23,6%, sciq 67,2%, hellaswag 26,7%) y una evaluacion propia de 291 items donde alcanza el 63,2% tras un pase ligero de SFT. La arquitectura sigue un esquema hibrido estilo "Qwen4-preview" con bloques gated-linear (GDN-lite) y bloques gated softmax/GQA, parcialmente inspirado en la familia Qwen pero sin relacion oficial con Alibaba.

El modelo se distribuye bajo licencia Apache 2.0 en formato PyTorch (checkpoints `.pt` y `model.safetensors`), con codigo de arquitectura y scripts de generacion incluidos en el repositorio. Es un proyecto en fase alpha, orientado a investigacion sobre eficiencia y a despliegue on-device, no a produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: bloques gated-linear (GDN-lite) + bloques gated softmax/GQA, con enmascarado causal consciente de documento, RoPE parcial, RMSNorm, SwiGLU y embeddings atados con sesgo de logit aprendido |
| Parametros totales | 7.439.920 (5,34M en el cuerpo + tabla de embeddings atada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (longitud de entrenamiento) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en bf16/fp32 via PyTorch) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`ckpt_mid_sft.pt`, `ckpt_mid.pt`) y `model.safetensors` |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida que combina bloques gated-linear (denominados GDN-lite) con bloques de atencion softmax con GQA y compuerta, usando enmascarado causal consciente de documento, RoPE parcial, RMSNorm, SwiGLU, embeddings atados con un sesgo de logit aprendido y una cabeza MTP (multi-token prediction) de profundidad unica con unembedding compartido. El vocabulario es SentencePiece BPE de 8192 piezas, con byte-fallback y sin distincion de mayusculas.

El entrenamiento parte de cero sobre una mezcla curada de dominios: texto web puntuado por FineWeb-Edu, explicaciones de Cosmopedia, una porcion de fluidez de TinyStories, turnos de chat de TinyStories-Instruct y smoltalk, guias de wikiHow, trazas aritmeticas con pasos alineados, pares cortos de QA de ciencia y pareados con rima. Se uso el optimizador Muon (Newton-Schulz) para matrices y AdamW para embeddings, normas y compuertas, con EMA, un schedule tipo WSD, autocast en bf16 con maestros en fp32, empaquetado best-fit y mascaras de documento en bloque a `seq_len` 4096. El proceso es por etapas: mezcla amplia, luego un anneal corto con LR bajo sobre la mezcla manual de QA/instruccion con early stopping sobre un split de validacion (mejor 1,73 nats), y finalmente un pase ligero de SFT con formato `question\nanswer`.

## Capacidades

- Generacion de texto en ingles con formato conversacional simple (`question\nanswer`).
- Razonamiento basico y respuesta a preguntas de sentido comun, ciencia y matematicas de baja dificultad.
- Trazas aritmeticas de pasos alineados para problemas elementales.
- Generacion de pareados con rima.
- Instrucciones breves y formato QA tras el pase de SFT.
- No dispone de tool calling ni function calling documentados.
- No dispone de soporte de agentes ni razonamiento multi-paso robusto documentado.
- Capacidades multilingues limitadas al ingles.
- No tiene modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre escalado y eficiencia: el modelo permite estudiar como se degrada el rendimiento de tareas estandar a 5M de parametros, con benchmarks completos publicados para comparar curvas tokens-por-parametro.
- Prototipado de chatbots on-device: cabe en CPU y en dispositivos embebidos, por lo que sirve para validar pipelines de inferencia local con SentencePiece y PyTorch antes de escalar a modelos mayores.
- Educacion y demos de arquitecturas hibridas: el codigo `model.py` incluido permite inspeccionar y reutilizar bloques GDN-lite, GQA con compuerta y MTP en proyectos docentes.
- Generacion de pareados y texto creativo corto: la mezcla de entrenamiento incluye pareados con rima, util para tareas de generacion poetica elemental.
- Responder QA de ciencia de nivel escolar: obtiene 67,2% en sciq, por lo que puede usarse como baseline en tareas de QA cientifica de baja dificultad.
- Evaluacion comparativa de tecnicas de entrenamiento: el uso de Muon + AdamW, EMA y schedule WSD documentado sirve como referencia reproducible para experimentos de optimizacion a escala pequena.
- Generacion de como-haceres breves: entrenado con guias de wikiHow, puede producir instrucciones cortas en ingles dentro de su ventana de contexto.

## Benchmarks y rendimiento

Resultados de lm-evaluation-harness publicados por el autor (configuraciones oficiales, splits completos, error estandar bootstrap sobre 1000 remuestreos):

| Tarea | n | acc | acc_norm | Notas |
|---|---|---|---|---|
| sciq | 1000 | 67,2 ±1,5 | 69,2 ±1,5 | |
| piqa | 1838 | 54,0 ±1,2 | 54,0 ±1,2 | |
| boolq | 3270 | 51,9 ±0,9 | - | |
| winogrande | 1267 | 50,2 ±1,4 | - | |
| hellaswag | 10042 | 26,7 ±0,4 | 27,1 ±0,4 | |
| arc_easy | 2376 | 29,9 ±0,9 | 29,2 ±0,9 | |
| arc_challenge | 1172 | 16,6 ±1,1 | 20,1 ±1,2 | |
| openbookqa | 500 | 13,8 ±1,5 | 20,4 ±1,8 | |
| mmlu | 14042 | 23,6 ±0,4 | - | |
| lambada_openai | 5153 | 16,4 ±0,5 | - | ppl 781,6 ±46,6 |
| wikitext | 62 | - | - | word-PPL ~32,3, byte-PPL ~1,9, bits/byte ~0,65 |
| gsm8k | 1319 | - | - | exact_match 0,4 ±0,2, decodificacion muestreada |
| mmlu_pro | 12032 | - | - | exact_match 0,0, scoring generativo |
| aime_2026 | 30 | - | - | exact_match 0,0, decodificacion muestreada |
| hmmt_feb_2026 | 33 | - | - | exact_match 3,0, decodificacion muestreada |

Evaluacion propia de 291 items (`bench.py`, decodificacion greedy con scoring por reglas): 57,7% en etapa de pretrain y 63,2% tras el pase de SFT (instruccion 61%, ciencia 82%, matematicas 43%, sentido comun 50%). En un conjunto neutral de 34 items con estilos ausentes de la mezcla de entrenamiento obtiene 41,2%, frente a 41,2 de TinyStories-Instruct-8M y 55,9 de SmolLM2-135M-Instruct. El autor atribuye la brecha restante a tokens-por-parametro, no a la arquitectura.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 para los 7,44M de parametros, mas el overhead de activaciones y del tokenizador; ejecutable integramente en CPU.
- GPU recomendadas: cualquier GPU consumer (RTX 3050, RTX 4090) o integrada; tambien funciona en CPU sin GPU.
- Cabe en GPU consumer y en dispositivos embebidos con pocos cientos de MB de RAM.
- Opciones de despliegue: inferencia directa con PyTorch (el repositorio incluye `model.py` y `gen.py`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el autor solo indica que es "cpu-friendly" sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento relevante | Disponibilidad |
|---|---|---|---|---|---|
| SmolQwen-5M (alpha) | 7,44M (5,34M cuerpo) | 4096 | Apache 2.0 | sciq 67,2%, MMLU 23,6%, bench propio 63,2% | Hugging Face |
| TinyStories-Instruct-8M | ~8M | no disponible | no disponible | 41,2% en el set neutral del autor | Hugging Face |
| SmolLM2-135M-Instruct | 135M | no disponible | no disponible | 55,9% en el set neutral del autor | Hugging Face |

## Limitaciones y advertencias

- Escala muy reducida: MMLU 23,6%, hellaswag 26,7% y arc_easy 29,9% indican capacidad muy por debajo de modelos de cientos de millones de parametros.
- Riesgo alto de alucinacion y de deriva de la respuesta hacia prosa narrativa en salidas largas.
- La decodificacion greedy puede entrar en bucle con aperturas sociales ("hi! i am hi! ..."); el autor recomienda temperatura >= 0,7.
- Composicion aritmetica limitada a unos 3 digitos; gsm8k exact_match 0,4%.
- Solo ingles; sin soporte multilingue.
- El formato de chat ChatML (`<|im_start|>`) rinde peor que el texto plano `question\nanswer` porque esas cadenas no aparecen en el entrenamiento.
- En tareas de scoring generativo (gsm8k, MMLU-Pro, aime_2026) el modelo rara vez formatea la respuesta esperada, por lo que los resultados no son comparables con los de modelos mayores.
- Licencia Apache 2.0 permite uso comercial, pero el proyecto es alpha y no hay garantias de estabilidad ni soporte.
- La identidad del asistente solo se mantiene de forma consistente si se antepone el prompt indicado por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/simonko912/smolqwen-alpha-5m
- Resultados de evaluacion en el Hub (archivo `.eval_results/lm-eval.yaml`): https://huggingface.co/simonko912/smolqwen-alpha-5m/tree/main/.eval_results
