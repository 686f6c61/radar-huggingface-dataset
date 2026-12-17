# simonko912/smolqwen-alpha-8m

## Resumen

SmolQwen-8M (alpha) es un modelo de lenguaje conversacional de escala muy reducida desarrollado por simonko912, con 8,13 millones de parámetros en el núcleo (10,76 millones contando la tabla de embeddings compartida y las tablas RoPE). Está entrenado desde cero sobre un corpus curado de aproximadamente 1.920 millones de tokens únicos, con carriles específicos de chat, tool calling y razonamiento en formato ChatML, y constituye el escalón siguiente a SmolQwen-5M-1.

La arquitectura es un híbrido entre capas lineales con compuerta (GDN-lite) y capas softmax con GQA: 6 bloques en total, cuatro lineales y dos softmax, con dimensión d=320, 5 cabezas, dimensión de cabeza 64, RoPE parcial de 16 dimensiones, RMSNorm, SwiGLU y embeddings atados con sesgo de logits aprendido. El objetivo declarado es un modelo ejecutable en CPU y dispositivos de baja capacidad, con soporte de formato conversacional ChatML, llamadas a herramientas y trazas de razonamiento opcionales.

Su relevancia actual es acotada pero concreta: cubre el nicho de modelos de menos de 15 millones de parámetros entrenados de forma reproducible desde cero, con una evaluación publicada en lm-evaluation-harness y un banco propio de 291 ítems, lo que permite estudiar el escalado en el régimen extremadamente pequeño y desplegar un chatbot funcional en hardware sin GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: GDN-lite (lineal con compuerta) + softmax/GQA con compuerta; 6 bloques (4 lineales + 2 softmax), RMSNorm, SwiGLU, RoPE parcial, embeddings atados |
| Parámetros totales | 8,13 M en el núcleo; 10,76 M incluyendo embeddings atados y tablas RoPE (11.017.276 según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (seq_len de entrenamiento) |
| Tipos de cuantización | No disponible (pesos en pytorch/safetensors; no se documentan variantes GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch / safetensors (tamaño del repo: 0,2 GB) |

## Arquitectura y entrenamiento

El modelo combina capas lineales con compuerta de tipo GDN-lite y capas de atención softmax con GQA en un patrón `("lin","lin","sm") x 2`, con dimensiones d=320, 5 cabezas, dimensión de cabeza 64, 5 cabezas KV y RoPE parcial de 16 dimensiones. Incluye enmascarado causal consciente de documento, RMSNorm, SwiGLU, embeddings atados con sesgo de logits aprendido y una cabeza MTP de unembedding compartida. El tokenizador es SentencePiece BPE con vocabulario de 8192 tokens. El optimizador combina Muon (Polar-Express Newton-Schulz con weight decay cauteloso) y AdamW (betas 0,9/0,98), con EMA y autocast en bf16.

El entrenamiento se organiza en tres etapas: preentrenamiento sobre `corpus_v4` (aproximadamente 1,92 mil millones de tokens únicos, 5,70 mil millones de caracteres, 234.567 bloques a longitud 8192, 2 épocas) con carriles dedicados de chat, tool calling y razonamiento en ChatML canónico junto a web, QA, matemáticas, código y texto de referencia; un ajuste fino de "fact anneal" sobre `anneal_v4` (1,08 mil millones de caracteres de QA, chat, herramientas, razonamiento, matemáticas y educación de alta calidad, más hechos escritos a mano) con LR bajo; y un SFT en ChatML con pérdida solo en el lado de la respuesta, vistas de razonamiento con etiquetas think y formato canónico de llamada a herramienta. Las fuentes incluyen `HuggingFaceTB/smoltalk2`, `smol_magpie_ultra`, `lima`, `OpenAssistant/oasst1`, `Salesforce/APIGen-MT-5k`, DCLM-edu, FineWeb-edu, Wikipedia, WikiHow, Project Gutenberg y The Stack v2, con purga de tallos de benchmarks y deduplicación casi exacta global. El carril de herramientas en preentrenamiento quedó pequeño (unos 3,5 M de caracteres, 990 bloques) por colapso de deduplicación de prefijos con `<tools>`, por lo que el tool calling depende principalmente del carril SFT de 14.000 bloques.

## Capacidades

- Generación de texto conversacional en inglés con formato ChatML y parada correcta en `<|im_end|>` o EOS.
- Tool calling / function calling en formato canónico: bloque de sistema `<tools>[JSON]</tools>` y respuesta `<tool_call>{"name":...,"arguments":{...}}</tool_call>`.
- Razonamiento con trazas opcionales mediante etiquetas think, entrenado en el carril de razonamiento aunque poco emitido en decodificación greedy con prompts cortos.
- Soporte de plantilla de chat (`chat_template.jinja` y `chat_template` en `tokenizer_config.json`) que pliega el argumento `tools` en un turno de sistema inicial.
- Capacidad multilingüe limitada: el modelo está etiquetado solo para inglés, aunque el dataset OASST1 incluye material multilingüe.
- Ejecución orientada a CPU y dispositivos de baja capacidad, con ventana de contexto de 8192 tokens.

## Casos de uso

- Chatbot de propósito general en dispositivo: el modelo cabe en menos de 50 MB en bf16 y puede ejecutarse en CPU sin GPU, gestionando conversaciones multi-turno de hasta 8192 tokens con la plantilla ChatML incluida.
- Asistente local con llamadas a herramientas simples: el formato `<tools>`/`<tool_call>` permite integrarlo en un bucle de agente para consultar APIs triviales, con la advertencia de que la fidelidad de argumentos y el encadenamiento multi-turno de resultados son débiles a esta escala.
- Prototipado de pipelines de agentes: sirve como modelo de pruebas de bajo coste para validar parsers de tool calls, plantillas Jinja y lógica de parada antes de migrar a modelos mayores.
- Investigación sobre escalado en régimen extremo: con evaluación publicada en lm-evaluation-harness y banco propio de 291 ítems, es útil para estudiar curvas de aprendizaje entre 5 M y 8 M de parámetros y el efecto de las etapas de anneal y SFT.
- Filtrado y clasificación ligera de texto en inglés: tareas de respuesta corta o puntuación de opciones múltiples (sciq 73,9 % de precisión, piqa 56,0 %) ejecutables por lotes en CPU.
- Educación y demostraciones: por su tamaño y licencia Apache-2.0, es adecuado para enseñar arquitecturas híbridas lineales-softmax, tokenización BPE pequeña y formatos de chat con herramientas en entornos sin recursos de GPU.
- Generación de texto de relleno o borradores en aplicaciones offline: con perplejidad de palabras 14,47 en wikitext, puede producir texto gramaticalmente plausible en inglés para pruebas de interfaz o datos sintéticos de baja exigencia.

## Benchmarks y rendimiento

Evaluación propia del autor (291 ítems, decodificación greedy con puntuación por reglas):

| Etapa | Prompts sin formato | Prompts ChatML |
|---|---|---|
| Preentrenamiento (`mid8`) | 33,7 % | - |
| + fact anneal (`mid8fact`) | 57,7 % | - |
| + SFT ChatML (`ckpt_mid8fact_sft.pt`) | 33,0 % | 39,9 % |

Resultados en lm-evaluation-harness (configuraciones oficiales, splits completos, batch_size 16, bootstrap_iters 1000, sin plantilla de chat):

| Tarea | n | smolqwen-alpha-5m-1 acc / acc_norm | smolqwen-alpha-8m acc / acc_norm | Notas |
|---|---|---|---|---|
| sciq | 1000 | 65,5 ±1,5 / 63,3 ±1,5 | 73,9 ±1,4 / 70,8 ±1,4 | +8,4 acc |
| piqa | 1838 | 55,6 ±1,2 / 54,8 ±1,2 | 56,0 ±1,2 / 57,2 ±1,2 | |
| boolq | 3270 | 62,1 ±0,8 / - | 48,4 ±0,9 / - | -13,7 |
| winogrande | 1267 | 50,3 ±1,4 / - | 49,8 ±1,4 / - | |
| hellaswag | 10042 | 27,0 ±0,4 / 26,7 ±0,4 | 27,2 ±0,4 / 27,8 ±0,5 | |
| arc_easy | 2376 | 34,0 ±1,0 / 33,1 ±1,0 | 34,6 ±1,0 / 35,6 ±1,0 | |
| arc_challenge | 1172 | 17,5 ±1,1 / 23,0 ±1,2 | 17,8 ±1,1 / 22,0 ±1,2 | |
| openbookqa | 500 | 11,2 ±1,4 / 23,8 ±1,9 | 13,8 ±1,5 / 25,8 ±2,0 | |
| mmlu | 14042 | 23,5 ±0,4 / - | 24,3 ±0,4 / - | |
| lambada_openai | 5153 | acc 16,2 ±0,5, ppl 899,0 ±49,2 | acc 19,9 ±0,6, ppl 611,3 ±38,1 | acc +3,7, ppl -32 % |
| wikitext | 62 | word-PPL ~16,3, byte-PPL ~1,69, bits/byte ~0,75 | word-PPL 14,47, byte-PPL 1,65, bits/byte 0,72 | |

Sonda de tool calling, parada y razonamiento (7 prompts ChatML fijos, greedy): parada 6/7, bucle 1/7, tool 3/4, think 0/1.

## Requisitos de hardware

- VRAM estimada: inferior a 50 MB en bf16 para los 10,76 M de parámetros; el repo completo ocupa 0,2 GB.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (incluso integradas) es más que suficiente.
- Cabe holgadamente en cualquier GPU consumer y en dispositivos móviles o embebidos.
- Opciones de despliegue: PyTorch con la plantilla `chat_template.jinja` incluida; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, la inferencia en CPU es viable en tiempo interactivo, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Rendimiento de referencia |
|---|---|---|---|---|---|
| smolqwen-alpha-8m | 8,13 M núcleo / 10,76 M total | 8192 | Apache-2.0 | en | sciq 73,9 acc; mmlu 24,3 acc; lambada acc 19,9 |
| smolqwen-alpha-5m-1 | ~5 M | no disponible | Apache-2.0 | en | sciq 65,5 acc; mmlu 23,5 acc; lambada acc 16,2 |
| Otros modelos de <15 M parámetros | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa disponible es con el escalón anterior de la misma familia, SmolQwen-5M-1, que mejora en la mayoría de tareas (sciq, lambada_openai, wikitext) salvo boolq, donde retrocede 13,7 puntos de precisión.

## Limitaciones y advertencias

- Escala extremadamente pequeña: con 8,13 M de parámetros, el conocimiento factual y el razonamiento son muy limitados; mmlu 24,3 % y arc_challenge 17,8 % están cerca o por debajo del azar en varias tareas.
- Regresión en boolq (48,4 %, cerca del azar) respecto a la versión de 5 M.
- Tool calling frágil: la sonda muestra 3/4 aciertos en llamadas simples, pero la fidelidad de argumentos y el encadenamiento multi-turno de resultados de herramienta son débiles; el carril de herramientas en preentrenamiento es pequeño.
- Trazas de razonamiento: el carril está entrenado, pero la decodificación greedy rara vez emite trazas con prompts cortos (0/1 en la sonda).
- Solo inglés: no hay soporte declarado de otros idiomas.
- Riesgo alto de alucinación y de bucles de generación (1/7 en la sonda de parada), aunque la parada en `<|im_end|>` está corregida respecto a la versión anterior.
- Licencia Apache-2.0: permite uso comercial con atribución y aviso de cambios; no hay restricciones adicionales documentadas.
- Versión alpha: el autor indica trabajo pendiente (ampliar el carril de herramientas en preentrenamiento para el siguiente escalón), por lo que la API y el comportamiento pueden cambiar.
- No se documentan sesgos específicos más allá de los derivados de los datasets de entrenamiento en inglés.

## Enlaces

- Hugging Face: https://huggingface.co/simonko912/smolqwen-alpha-8m
- Modelo anterior de la familia: https://huggingface.co/simonko912/smolqwen-alpha-5m-1
- Dataset de chat y herramientas: https://huggingface.co/datasets/HuggingFaceTB/smoltalk2
- Dataset de llamadas a herramientas: https://huggingface.co/datasets/Salesforce/APIGen-MT-5k
- Dataset conversacional: https://huggingface.co/datasets/OpenAssistant/oasst1
- Dataset de instrucciones: https://huggingface.co/datasets/lima
