# zenteiq-ai/Dhir-5B-A1.7B

## Resumen

Dhīr 5B MoE es un modelo fundacional sparse Mixture-of-Experts diseñado y preentrenado desde cero en India por ZenteiQ AiTech Innovations Pvt. Ltd. (Bengaluru), con apoyo de la IndiaAI Mission y MeitY dentro de la iniciativa Foundation Model. Es el modelo de mayor capacidad de la familia BrahmAI y destaca por su soporte nativo de inglés y diez lenguas indias (hindi, tamil, bengalí, telugu, marathi, gujarati, kannada, malayalam, odia, punjabi), gracias a un tokenizer propio desarrollado específicamente para lenguas indias.

Su arquitectura decoder-only MoE cuenta con 5.09B de parámetros totales, de los cuales solo 1.79B se activan por token (2 de 12 expertos por capa), lo que permite que el coste de inferencia sea el de un modelo denso de ~1.8B manteniendo mayor capacidad. Tras el preentrenamiento, ha sido ajustado con SFT y aprendizaje por refuerzo GRPO, e incluye tool calling nativo. Es relevante ahora por ser uno de los primeros modelos fundacionales indios abiertos (Apache 2.0) competitivos en su clase, con métricas líderes en traducción, QA documental y generación de código entre modelos abiertos de hasta 3.2B activos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only sparse MoE, instruction-tuned (SFT + GRPO) |
| Parametros totales | 5.094.471.168 (5.09B) |
| Parametros activos | 1.79B por token (top-2 de 12 expertos por capa) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | bfloat16 (no se documentan cuantizaciones adicionales) |
| Idiomas soportados | Ingles, hindi, gujarati, bengali, kannada, malayalam, marathi, odia, punjabi, tamil, telugu |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (conversion desde checkpoints Orbax) |

## Arquitectura y entrenamiento

Dhīr 5B MoE es un Transformer decoder-only con sparse MoE: 28 capas, dimension oculta de 2560 y Grouped-Query Attention con 20 cabezas de query y 5 de key/value (head dim 128) con QK normalisation. La feed-forward usa MoE con 12 expertos enrutados por capa, enrutamiento top-2 y dimension intermedia por experto de 1536, sin expertos compartidos. Emplea RoPE como codificacion posicional, RMSNorm y kernel de Flash Attention. El vocabulario es de 131.072 tokens, con un tokenizer propio (in-house) construido para lenguas indias, lo que mejora la eficiencia de tokenizacion en estas lenguas frente a tokenizers genericos.

El entrenamiento se realizo con el stack MaxText (JAX) sobre Google TPU v6e; los checkpoints se entrenaron en formato Orbax y se convirtieron a formato Hugging Face para su publicacion. El post-training incluye SFT y aprendizaje por refuerzo GRPO. La model card no detalla el numero de tokens de preentrenamiento ni la composicion exacta del dataset, por lo que esos datos no estan disponibles.

## Capacidades

- Generacion de texto conversacional en ingles y diez lenguas indias, con plantilla de chat estandar.
- Traduccion Indico-ingles y resumen cross-lingual, con el mejor resultado entre modelos abiertos de hasta 3.2B activos segun la suite interna de ZenteiQ.
- QA sobre documentos suministrados (RAG reader) en ingles y lenguas indias, lider en IndicGenBench XQuAD-IN y XorQA-IN de su clase.
- Comprension lectora, analisis de sentimiento, razonamiento causal y completado de historias en lenguas indias.
- Conocimiento de India (benchmark INCLUDE), lider de su clase.
- Generacion de codigo Python basico (funciones cortas y autocontenidas), mejor de su clase entre modelos abiertos de hasta 3.2B.
- Tool calling y function calling nativo (precision 76.3 en BFCL v3), apto para asistentes que invocan APIs y herramientas.
- Instrucciones (instruction following) empatado como mejor de su clase.
- Base idonea para fine-tuning Indico de organizaciones que quieran construir su propio modelo.

## Casos de uso

- **RAG sobre documentacion en lenguas indias**: como lector de RAG, responde preguntas a partir de pasajes suministrados en hindi, tamil, bengali u otras lenguas soportadas; sus resultados lideres en XQuAD-IN y XorQA-IN lo hacen adecuado para bases de conocimiento empresariales indias.
- **Asistentes con tool calling**: el formato nativo de function calling (BFCL v3 76.3) permite integrarlo en asistentes que consultan APIs, gestionan calendarios o consultan bases de datos en flujos multi-paso.
- **Traduccion y comunicacion multilingue**: redaccion y traduccion entre las diez lenguas indias y el ingles, con resumen cross-lingual; la model card recomienda revision humana para contenido publicado o legal.
- **IA privada on-premises**: con ~1.8B de parametros activos cabe en una sola GPU, lo que permite desplegar asistentes empresariales dentro del perimetro de infraestructura privada, relevante para sectores regulados.
- **Atencion al cliente en India**: gestion de conversaciones multi-turno con analisis de sentimiento y comprension lectora en lenguas locales, con 16k tokens de contexto para historiales moderados.
- **Fine-tuning corporativo Indico**: como base preentrenada con tokenizer nativo indio, es punto de partida para organizaciones que entrenen su propio modelo de dominio con datos proprietary.
- **Asistencia de codigo Python ligera**: generacion de funciones cortas y autocontenidas, integrable en editores o scripts de apoyo al desarrollo.
- **Analisis de contenido regional**: resumen y clasificacion de sentimiento de textos en marathi, gujarati, kannada, etc., para monitoring de medios o feedback de clientes.

## Benchmarks y rendimiento

Datos de la suite interna de ZenteiQ (2 de noviembre de 2026). Los rangos comparan contra modelos abiertos de hasta 3.2B parametros (11 modelos instruction-tuned en tareas generativas y 12 en la comparativa de base), ejecutados en el mismo harness. La model card publicada en la informacion disponible se trunca antes de la tabla completa de resultados; los valores explicitos que aparecen son:

| Benchmark | Resultado | Posicion en su clase (≤3.2B) |
|---|---|---|
| BFCL v3 (tool calling) | 76.3 | no disponible |
| Traduccion Indico-ingles | no disponible | 1º |
| Resumen cross-lingual | no disponible | 1º |
| Sentiment | no disponible | 1º |
| Razonamiento causal | no disponible | 1º |
| Comprension lectora | no disponible | 1º |
| Completado de historias | no disponible | 1º |
| INCLUDE (conocimiento de India) | no disponible | 1º |
| IndicGenBench XQuAD-IN (QA documental) | no disponible | 1º |
| IndicGenBench XorQA-IN (QA documental) | no disponible | 1º |
| Generacion de codigo Python | no disponible | 1º |
| Instruction following | no disponible | 1º (empatado) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, y las cifras provienen de una suite interna del propio desarrollador, lo que conviene tener en cuenta al evaluar de forma independiente.

## Requisitos de hardware

- En bfloat16, los 5.09B de pesos ocupan aproximadamente 10.2 GB (tamano del repositorio), por lo que se necesita al menos ~12 GB de VRAM para carga completa en BF16.
- Cabe en GPUs consumer de gama alta: RTX 4090 (24 GB) o RTX 3090 lo ejecutan sin cuantizar; tambien en GPUs de datacenter como A100, L4 o T4 (esta ultima con margen ajustado).
- El coste computacional por token corresponde a un modelo denso de ~1.8B activos, lo que mejora latencia y throughput frente a un denso de 5B equivalente.
- Despliegue via Hugging Face Transformers (requiere `trust_remote_code=True`), o vLLM con `--trust-remote-code`. No se documenta soporte para llama.cpp, Ollama ni TGI en la informacion disponible, y no hay pesos GGUF publicados.
- Se recomienda `device_map="auto"` y `torch_dtype=torch.bfloat16` para carga eficiente en GPUs con soporte BF16.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Dhīr 5B MoE | 5.09B | 1.79B | 16k | Apache 2.0 | 11 lenguas (10 indias + ingles), tool calling nativo |
| Dhīr 2B (companero de familia) | 2B | 2B (denso) | no disponible | Apache 2.0 | Optimizado para QA Indico y despliegue on-device ligero |
| Qwen2.5-3B-Instruct | 3.09B | 3.09B | 32k | Qwen license | Fuerte en multilingue y codigo, pero sin enfoque Indico nativo |
| Gemma 2 2B | 2.6B | 2.6B | 8k | Gemma license | Denso, buen rendimiento general, cobertura India limitada |

No se dispone de comparativas numericas directas publicadas contra estos modelos en la informacion proporcionada; los rangos de la model card son internos a su suite.

## Limitaciones y advertencias

- El modelo requiere `trust_remote_code=True` (arquitectura como codigo custom en el repositorio), lo que implica ejecutar codigo del autor y exige revision antes de uso en produccion.
- Las cifras de evaluacion provienen de una suite interna de ZenteiQ sin verificacion independiente publicada; el truncado de la model card impide ver la tabla completa de resultados.
- La traduccion Indico-ingles esta pensada para borradores y comunicacion cotidiana; se recomienda revision humana para contenido publicado o legal.
- Las capacidades de codigo son basicas: funciones cortas y autocontenidas, no apto para Ingenieria de software compleja sin verificacion.
- No se publica informacion sobre tokens de preentrenamiento, composicion del dataset ni procesos de mitigacion de sesgos; como todo LLM, presenta riesgo de alucinacion, especialmente en QA sin pasajes de apoyo.
- La longitud de contexto de 16k tokens es moderada frente a otros modelos actuales (32k-128k), lo que limita documentos muy largos en una sola pasada.
- No hay pesos cuantizados (GGUF, AWQ, GPTQ) ni soporte documentado de llama.cpp/Ollama, lo que restringe el despliegue en hardware muy limitado.
- La licencia Apache 2.0 permite uso comercial, investigación y redistribucion sin restricciones relevantes.
- El modelo es reciente y con adopcion muy temprana (206 descargas en el momento de la ficha), por lo que el ecosistema de herramientas y la documentacion de terceros son limitados.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/zenteiq-ai/Dhir-5B-A1.7B
- Web de ZenteiQ: https://www.zenteiq.ai
- Ficha en AIKosh (IndiaAI): https://aikosh.indiaai.gov.in/home/models/details/dhir_5b_1.html
