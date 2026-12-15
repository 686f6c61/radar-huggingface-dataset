# simonko912/smolqwen-alpha-5m

## Resumen

SmolQwen-5M (alpha) es un modelo de lenguaje conversacional de escala muy reducida (5,34 millones de parámetros efectivos, 7,44 millones contando la tabla de embeddings atada) desarrollado desde cero por Simonko912, un autor individual residente en Eslovaquia. Está entrenado con un mix curado de datos: texto web puntuado con FineWeb-Edu, explicaciones de Cosmopedia, una porción de TinyStories para fluidez, turnos de chat de TinyStories-Instruct y smoltalk, guías de wikiHow, trazas aritméticas paso a paso, pares de preguntas y respuestas científicas breves y pareados con rima.

Su relevancia radica en que explora una arquitectura híbrida inspirada en "Qwen4-preview" (bloques gated-linear GDN-lite combinados con bloques gated softmax/GQA) a una escala extrema, pensada para ejecutarse en CPU y dispositivos con recursos muy limitados. El modelo se distribuye bajo licencia Apache 2.0, con pesos en safetensors y checkpoints PyTorch, y soporta únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: bloques gated-linear (GDN-lite) + bloques gated softmax/GQA, con partial RoPE, RMSNorm, SwiGLU, embeddings atados con sesgo de logits aprendido y cabeza MTP compartida de profundidad única |
| Parametros totales | 7.439.920 (5,34 M efectivos + tabla de embeddings atada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens durante entrenamiento (contexto de inferencia no especificado aparte) |
| Tipos de cuantizacion | no disponible (repo en pytorch/safetensors; no se documentan cuantizaciones GGUF ni similares) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y checkpoints PyTorch (`ckpt_mid_sft.pt`, `ckpt_mid.pt`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura híbrida que alterna bloques gated-linear (denominados GDN-lite) con bloques de atención softmax con GQA, enmascarado causal consciente de documento (doc-aware), RoPE parcial, RMSNorm, SwiGLU y embeddings atados con un sesgo de logits aprendido. Incorpora además una cabeza MTP (multi-token prediction) de profundidad única con unembedding compartido. El vocabulario es SentencePiece BPE de 8192 piezas con byte-fallback y sin distinción de mayúsculas.

El entrenamiento se realizó a seq_len 4096 con empaquetado best-fit y máscaras de documento en bloque diagonal. Como optimizador se usó Muon (Newton–Schulz) para matrices y AdamW para embeddings, normas y compuertas, con EMA, un schedule tipo WSD y autocast en bf16 con maestros en fp32. El proceso fue por etapas: primero un mix amplio, después un anneal corto con LR bajo sobre el mix manual de QA e instrucciones con early stopping sobre un split de validación (mejor pérdida de 1,73 nats), y finalmente un pase ligero de SFT con formato `question\nanswer`.

## Capacidades

- Generación de texto en inglés a escala muy pequeña, orientada a conversación breve y preguntas factuales simples.
- Razonamiento aritmético básico a partir de trazas alineadas paso a paso; el propio autor reconoce limitaciones en composición de varios dígitos más allá de ~3 cifras.
- Preguntas y respuestas de ciencia de formato corto (el autor reporta 82% en su benchmark propio en la categoría de ciencia).
- Capacidad de chat mediante prompting plano con formato `question\nanswer` y decodificación con parada por frase.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidad especial: identidad opcional anteponiendo una frase fija ("You are SmolQwen, an AI assistant created by Simonko912, based in Slovakia."); no hay modo de pensamiento ni visión ni audio.

## Casos de uso

- Prototipado educativo de arquitecturas híbridas: sirve para estudiar en local cómo se comportan bloques gated-linear combinados con atención GQA a escala de millones de parámetros, sin necesidad de GPU.
- Clasificación y respuesta breve en dispositivos empotrados: con 5,34 M de parámetros efectivos y pesos en el orden de 0,1 GB en el repo, puede ejecutarse en CPU o en microcontroladores con memoria limitada para tareas de QA muy acotadas.
- Generación de respuestas de ciencia de formato corto: el modelo rinde relativamente bien en su categoría de ciencia (82% en el benchmark propio del autor), por lo que puede usarse en demos de QA científico de una frase.
- Evaluación comparativa de escalado: útil como línea base de "tokens por parámetro" frente a modelos como SmolLM2-135M-Instruct o TinyStories-Instruct-8M en experimentos académicos sobre qué aprende un LM a esta escala.
- Generación de pareados con rima y textos de fluidez infantil: el mix de entrenamiento incluye TinyStories y pareados rimados, así que puede emplearse en demos de generación creativa muy simple.
- Pruebas de prompting y decodificación: el autor documenta que la decodificación greedy puede entrar en bucles con aperturas sociales y que temperatura >= 0,7 lo corrige, lo que lo convierte en un banco de pruebas para estudiar estrategias de decodificación en modelos diminutos.
- Filtrado o generación de respuestas en pipelines offline sin conectividad: al ser CPU-friendly y Apache 2.0, puede incrustarse en scripts locales de generación de texto breve sin dependencias de servicios externos.

## Benchmarks y rendimiento

El autor publica resultados con lm-evaluation-harness (configuraciones oficiales, splits completos, error estándar bootstrap con 1000 remuestreos):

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

Además, en el benchmark propio del autor (`bench.py`, 291 ítems, greedy + rule scoring): 57,7% en etapa de pretrain y 63,2% tras el pase de SFT (instrucción 61%, ciencia 82%, matemáticas 43%, sentido común 50%). En un conjunto neutral retenido de 34 ítems en estilos no presentes en el mix de entrenamiento, obtiene 41,2%, frente a 41,2 de TinyStories-Instruct-8M y 55,9 de SmolLM2-135M-Instruct.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 7,44 M de parámetros totales (pesos del orden de decenas de MB); el repo ocupa 0,1 GB.
- GPU recomendadas: no requiere GPU; está diseñado para CPU. Cualquier GPU consumer (RTX 4090, RTX 3060, etc.) es sobredimensionada para este modelo.
- Cabe en GPU consumer: sí, en cualquier GPU consumer y en la mayoría de CPUs modernas.
- Opciones de despliegue: PyTorch (con `model.py` y `gen.py` incluidos en el repo) y SentencePiece; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible (no se publican cifras).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (referencia del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolQwen-5M (alpha) | 7,44 M totales (5,34 M efectivos) | 4096 | 41,2% en set neutral; 63,2% en benchmark propio | Apache 2.0 | Hugging Face (simonko912/smolqwen-alpha-5m) |
| TinyStories-Instruct-8M | ~8 M | no disponible | 41,2% en el mismo set neutral | no disponible en la información | citado como referencia por el autor |
| SmolLM2-135M-Instruct | 135 M | no disponible | 55,9% en el mismo set neutral | no disponible en la información | citado como referencia por el autor |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al entrenarse con texto web (FineWeb-Edu) y datasets sintéticos, es esperable que herede sesgos de esas fuentes; el autor no publica análisis al respecto.
- Riesgo de alucinación: alto en relación con su escala; el autor reconoce que las colas de respuesta pueden derivar hacia prosa de historia en salidas largas y que la composición aritmética de más de ~3 dígitos falla.
- Limitaciones de contexto e idioma: solo inglés; el contexto de entrenamiento es de 4096 tokens y no se documenta comportamiento más allá de esa longitud.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo es un alpha con calidad muy limitada y sin garantías de producción.
- Caveats para producción: la decodificación greedy puede entrar en bucles con aperturas sociales ("hi! i am hi! ..."); se recomienda temperatura >= 0,7. El formato ChatML con etiquetas `<|im_start|>` rinde peor que texto plano porque esas cadenas no aparecen en entrenamiento. El modelo está marcado como alpha y el autor planea más épocas de chat y una versión de ~10 M.

## Enlaces

- Hugging Face: https://huggingface.co/simonko912/smolqwen-alpha-5m
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
