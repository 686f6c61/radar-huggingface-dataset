# zenteiq-ai/Dhir-5B-A1.7B-think

## Resumen

Dhīr 5B MoE Think es un modelo de lenguaje de tipo Mixture-of-Experts disperso, decoder-only, desarrollado por ZenteiQ AiTech Innovations Pvt. Ltd. (Bengaluru, India) y presentado como la variante de razonamiento de la familia BrahmAI. A diferencia de muchos modelos abiertos que se adaptan a partir de una base existente, el modelo fue disenado y preentrenado desde cero por el equipo de ZenteiQ, con soporte de la IndiaAI Mission (MeitY) dentro de su iniciativa de modelos fundacionales. Cuenta con 5.094 millones de parametros totales, pero solo activa 1.79 mil millones por token gracias a un enrutamiento top-2 sobre 12 expertos por capa.

El modelo incorpora razonamiento explicito mediante etiquetas think: antes de responder, genera un borrador de trabajo donde verifica pasos, prueba alternativas y se autocorrige, para luego cerrar el bloque y emitir la respuesta final. Esta capacidad esta orientada a matematicas multi-paso, codigo y decisiones de uso de herramientas. Su ventana de contexto es de 16.384 tokens y soporta once idiomas: ingles, hindi, gujarati, tamil, bengali, kannada, malayo, marathi, odia, punjabi y telugu.

La relevancia del modelo radica en su eficiencia computacional: al activar solo ~1.8B parametros por token, el coste de inferencia se aproxima al de un modelo denso de ese tamano mientras conserva la capacidad de uno de 5B. Esto lo hace desplegable en una unica GPU o dentro de un perimetro de infraestructura privada, algo relevante para escenarios con requisitos de soberania de datos. Se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Mixture-of-Experts disperso |
| Parametros totales | 5.094.471.168 (5.09B) |
| Parametros activos | 1.79B por token |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, hi, gu, bn, kn, ml, mr, or, pa, ta, te |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), con custom_code |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 28 capas, dimension oculta de 2560 y atencion de tipo Grouped-Query Attention con 20 cabezas de consulta y 5 cabezas de clave/valor, dimension de cabeza 128 y normalizacion QK. La capa feed-forward es un Mixture-of-Experts con 12 expertos enrutados por capa, enrutamiento top-2 y sin expertos compartidos, con dimension intermedia de experto de 1536. Emplea codificacion posicional rotatoria (RoPE), normalizacion RMSNorm y kernel de Flash Attention. El vocabulario es de 131.072 tokens, con un tokenizer propio disenado para lenguas indias.

El preentrenamiento se realizo desde cero con la pila MaxText (JAX) sobre Google TPU v6e; los checkpoints se entrenaron en formato Orbax y se convirtieron a formato Hugging Face para su publicacion. El post-entrenamiento combino SFT, aprendizaje por refuerzo y alineamiento de seguridad con un marco de red-teaming interno de ZenteiQ. El numero de tokens de entrenamiento y la composicion exacta del dataset no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso con cadena de pensamiento explicita en etiquetas think.
- Razonamiento matematico, incluyendo aritmetica multi-paso y problemas en lenguas indias (MGSM).
- Generacion de codigo y resolucion de problemas de programacion (MBPP+).
- Tool calling y function calling, con capacidad de decidir cuando invocar una herramienta (When2Call).
- Soporte de agentes y razonamiento multi-paso orientado a la toma de decisiones de uso de herramientas.
- Capacidades multilingues en once idiomas: ingles, hindi, gujarati, bengali, kannada, malayo, marathi, odia, punjabi, tamil y telugu.
- Conocimiento especifico de la India (IndicMMLU-Pro).
- Alineamiento de seguridad especifico para modelos de razonamiento, orientado a resistir prompts adversarios.

## Casos de uso

- Atencion al cliente multilingue en India: el modelo gestiona conversaciones multi-turno en once idiomas con una ventana de 16k tokens, lo que permite mantener contexto de varias interacciones y responder en la lengua del usuario, incluidos idiomas de bajos recursos como odia o punjabi.
- Tutoria educativa de matematicas: con GSM8K de 89.5 y buen rendimiento en MGSM bengali y telugu, puede resolver y explicar problemas paso a paso en la lengua del estudiante, mostrando el razonamiento en el bloque think antes de la respuesta final.
- Asistentes con tool calling en produccion: su puntuacion BFCL v3 single-turn de 79.7 y When2Call de 44.4 lo hacen adecuado para orquestar llamadas a APIs y decidir cuando no invocar una herramienta, reduciendo llamadas innecesarias en pipelines de agentes.
- Generacion y revision de codigo en entornos de desarrollo: con MBPP+ de 81.5, puede integrarse en flujos de asistencia a programadores, generacion de tests o revision de parches, aprovechando el razonamiento previo para problemas de varios pasos.
- Despliegue en infraestructura privada o con soberania de datos: al activar solo 1.79B parametros por token y caber en una unica GPU, es viable en entornos on-premise donde no se permite enviar datos a servicios en la nube, un requisito comun en el sector publico indio.
- Procesamiento de documentacion y conocimiento local: su rendimiento en IndicMMLU-Pro y su tokenizer para lenguas indias lo hacen util para extraccion y sintesis de informacion en corpus en hindi, tamil, bengali y otras lenguas del subcontinente.
- Automatizacion de soporte tecnico con razonamiento auditado: el bloque think permite revisar el razonamiento del modelo antes de la respuesta final, lo que facilita la supervision humana en flujos regulados.

## Benchmarks y rendimiento

| Capacidad | Benchmark | Dhīr 5B MoE Think | Mejor de los otros modelos ≤3B |
|---|---|---|---|
| Matematicas | GSM8K | 89.5 | 88.3 (LFM2.5-2.6B) |
| Matematicas indicas | MGSM Bengali | 73.6 | 48.4 (Gemma 4 E2B) |
| Matematicas indicas | MGSM Telugu | 70.8 | 52.0 (Gemma 4 E2B) |
| Codigo | MBPP+ | 81.5 | 79.9 (Gemma 4 E2B) |
| Function calling | BFCL v3 single-turn | 79.7 | 78.1 (LFM2.5-2.6B) |
| Decision de uso de herramienta | When2Call | 44.4 | 29.5 (Gemma 4 E2B) |
| Conocimiento indio | IndicMMLU-Pro | 23.8 | 20.5 (Qwen3.5-2B) |
| Seguimiento de instrucciones | IFEval | 87.6 | 94.1 (LFM2.5-2.6B) |

Los resultados completos frente a cuatro modelos abiertos y un modelo de referencia de mayor tamano se encuentran en la seccion de evaluacion de la model card, no incluida en la informacion proporcionada. Los datos de MMLU, HumanEval y otros benchmarks no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 10.2 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 16 GB para contexto corto y 24 GB para aprovechar los 16k tokens.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB) para produccion y contextos largos; RTX 4090 (24 GB) viable en bfloat16 para un unico usuario.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y potencialmente en GPUs de 16 GB con cuantizacion, aunque los tipos de cuantizacion no estan disponibles en la informacion proporcionada.
- Opciones de despliegue: transformers con trust_remote_code; el soporte en vLLM, llama.cpp, Ollama o TGI no esta confirmado en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | BFCL v3 | Licencia |
|---|---|---|---|---|---|
| Dhīr 5B MoE Think | 5.09B totales / 1.79B activos | 16k | 89.5 | 79.7 | Apache 2.0 |
| LFM2.5-2.6B | 2.6B | no disponible | 88.3 | 78.1 | no disponible |
| Gemma 4 E2B | no disponible | no disponible | no disponible | no disponible | no disponible |
| Qwen3.5-2B | 2B | no disponible | no disponible | no disponible | no disponible |

Los datos de los modelos comparables provienen de la tabla de resultados de la model card; sus especificaciones completas no estan disponibles en la informacion proporcionada. El modelo de referencia de mayor tamano (Qwen3.5-4B) se menciona en la model card como superado en When2Call, pero no se dispone de sus cifras completas.

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas de conocimiento factual; el bloque de razonamiento no garantiza la veracidad de la respuesta final.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al estar entrenado principalmente con datos orientados a la India, puede presentar sesgos culturales o linguisticos en otros contextos.
- Limitaciones de contexto: 16.384 tokens es una ventana moderada; tareas que requieran documentos muy largos o conversaciones extensas pueden requerir estrategias de troceado o resumen.
- Rendimiento en seguimiento de instrucciones: IFEval de 87.6 queda por debajo del mejor comparable (94.1), por lo que puede ser menos fiable en instrucciones muy estrictas o formatos rigidos.
- Conocimiento indio limitado: IndicMMLU-Pro de 23.8, aunque lider en su clase, indica margen de mejora en conocimiento factual sobre la India.
- Coste de tokens: el modo de razonamiento genera tokens adicionales en el bloque think, lo que incrementa la latencia y el coste frente a la variante no-thinking (Dhīr 5B MoE).
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos de los datos de entrenamiento, no detallados en la informacion proporcionada.
- Soporte de ecosistema: al usar custom_code y requerir trust_remote_code, la integracion con herramientas de inferencia puede no estar estandarizada; el soporte en vLLM, llama.cpp u Ollama no esta confirmado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenteiq-ai/Dhir-5B-A1.7B-think
- Variante no-thinking: https://huggingface.co/zenteiq-ai/Dhir-5B-A1.7B
- Variante densa ligera: https://huggingface.co/zenteiq-ai/Dhir-2B-think
- Sitio web de ZenteiQ: https://www.zenteiq.ai
