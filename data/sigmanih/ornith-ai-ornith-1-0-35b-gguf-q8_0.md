# sigmanih/ornith-ai-Ornith-1.0-35B-GGUF-Q8_0

## Resumen

Ornith-1.0-35B es un modelo de lenguaje de tipo causal (CausalLM) desarrollado por ornith-ai, publicado y distribuido en este repositorio por el usuario sigmanih a traves de su herramienta Sigma Studio. Se trata de un modelo de 34.660.610.688 parametros (aproximadamente 35B) orientado a generacion de texto conversacional, con una ventana de contexto de 32.768 tokens y capacidades declaradas de razonamiento multi-paso, matematicas y generacion de codigo.

La relevancia de esta ficha concreta radica en que se distribuye en formato GGUF con cuantizacion Q8_0, lo que facilita su despliegue en entornos de inferencia locales y servidores con GPUs de gama alta o configuraciones multi-GPU. El modelo base es ornith-ai/Ornith-1.0-35B, y esta version es una conversion cuantizada del mismo, no un modelo entrenado desde cero por el publicador.

El modelo declara soporte para ingles e italiano, una licencia de tipo "other" (no estandar) y capacidades de modo "thinking" (razonamiento en cadena) frente a respuestas directas. Su publicacion incluye benchmarks internos medidos sobre subconjuntos reducidos de datasets, por lo que los resultados deben interpretarse con cautela y no son directamente comparables con evaluaciones de suite completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (CausalLM) |
| Parametros totales | 34.660.610.688 (~35B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0 (GGUF); otras cuantizaciones no disponibles en este repo |
| Idiomas soportados | Ingles (en), italiano (it) |
| Licencia | other (no estandar; la model card muestra un badge Apache-2.0 que no coincide con el campo license: other) |
| Formato de pesos | GGUF (Q8_0); el campo "Weight Format" de la model card aparece como "Sconosciuto/sconosciuta" |
| Tamano del repo | 36,9 GB |
| VRAM estimada (offload completo) | ~30,2 GB |
| RAM estimada (CPU/hibrido) | ~28,3 GB |
| Hardware recomendado | Multi-GPU (2x 24 GB o RTX 6000) o 64 GB de RAM de sistema |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es un transformer causal de aproximadamente 35B parametros con una ventana de contexto de 32.768 tokens. No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. Tampoco se especifica si emplea innovaciones como atencion lineal, decodificacion especulativa o arquitecturas hibridas.

La model card menciona un "modo thinking" con generacion de cadena de razonamiento (CoT) y un modo directo sin razonamiento, lo que sugiere que el modelo fue ajustado para soportar ambos regimenes de respuesta. Sin embargo, no se documenta el proceso de entrenamiento que habilita este comportamiento. El publicador de esta version (sigmanih) se limita a la conversion y publicacion en formato GGUF mediante su herramienta Sigma Studio, sin aportar informacion adicional sobre el entrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento multi-paso mediante modo "thinking" con trazas CoT estructuradas.
- Respuesta directa sin razonamiento (modo "no-thinking") con menor latencia.
- Generacion de codigo en Python, con resultados declarados en HumanEval y MBPP.
- Resolucion de problemas matematicos de nivel escolar y de competicion (GSM8K, MATH).
- Razonamiento cientifico y de conocimiento general (ARC-Challenge, MMLU, MMLU-Pro).
- Tool calling y adherencia a protocolos de herramientas en entornos de agente (evaluado en sandbox).
- Ejecucion autonoma de tareas multi-paso en escenarios de sistema de ficheros.
- Capacidades multilingues limitadas a ingles e italiano.

## Casos de uso

- Asistencia conversacional multi-turno: el modelo puede mantener dialogos extensos gracias a su ventana de 32.768 tokens, adecuado para chatbots de atencion al cliente o asistentes internos en ingles e italiano.
- Generacion de codigo en pipelines de desarrollo: con resultados declarados del 100% en HumanEval (sobre 7 preguntas) y 78% en MBPP (sobre 9), puede integrarse en herramientas de autocompletado o revision de codigo Python, aunque la muestra evaluada es muy reducida.
- Razonamiento matematico asistido: su modo "thinking" permite descomponer problemas de varios pasos, util en herramientas educativas o de calculo verificable, con un 89% declarado en GSM8K sobre 9 preguntas.
- Agentes autonomos con tool calling: la evaluacion en sandbox muestra un 78,3% de adherencia al protocolo de herramientas y un 50% de completitud de tareas, lo que lo hace viable para prototipos de agentes que operan sobre sistemas de ficheros, con supervision humana.
- Analisis de documentacion tecnica en italiano e ingles: su soporte bilingue permite resumir, extraer y responder preguntas sobre documentacion en ambos idiomas.
- Investigacion y prototipado en razonamiento: el modo CoT permite generar trazas de razonamiento auditables para experimentos academicos, aunque su rendimiento declarado en CoT es inferior al modo directo en la evaluacion interna.
- Despliegue local en estaciones de trabajo con 64 GB de RAM o configuraciones multi-GPU: la cuantizacion Q8_0 permite ejecutar el modelo en entornos controlados sin depender de APIs externas.

## Benchmarks y rendimiento

Los siguientes resultados provienen de la model card del publicador y fueron medidos sobre subconjuntos reducidos de cada dataset (no sobre la suite completa), con temperatura 0,0 y semilla 42. No son directamente comparables con evaluaciones de suite completa.

| Benchmark | Aciertos / Total | Precision | Estado declarado |
|---|---|---|---|
| ARC-Challenge | 9 / 9 | 100% | Superado |
| BIG-Bench Hard | 5 / 7 | 71% | Superado |
| GPQA | 2 / 9 | 22% | Bajo |
| GSM8K | 8 / 9 | 89% | Superado |
| HellaSwag | 6 / 9 | 67% | Aceptable |
| HumanEval | 7 / 7 | 100% | Superado |
| MATH | 5 / 9 | 56% | Aceptable |
| MBPP | 7 / 9 | 78% | Superado |
| MMLU | 9 / 14 | 64% | Aceptable |
| MMLU-Pro | 6 / 9 | 67% | Aceptable |
| TruthfulQA | 8 / 9 | 89% | Superado |
| Total | 72 / 100 | 72% | - |

Comparativa de modos de razonamiento declarada:

| Modo | Precision | Preguntas superadas | Perfil |
|---|---|---|---|
| No-Thinking (directo) | 80,7% | 46 / 57 | Latencia minima, sin tokens de razonamiento |
| Deep Thinking (CoT) | 60,5% | 26 / 43 | Razonamiento multi-paso, delta de -20,2% |

Evaluacion de agente en sandbox:

| Metrica | Resultado |
|---|---|
| Adherencia al protocolo de herramientas | 78,3% (72/92 criterios) |
| Completitud autonoma de tareas | 50,0% (4/8 escenarios) |
| Contencion en sandbox | 100% conforme |
| Eficiencia de ejecucion | 96 turnos (409,3 s) |

## Requisitos de hardware

- VRAM estimada para inferencia con offload completo en GPU: ~30,2 GB.
- RAM estimada para inferencia en CPU o modo hibrido: ~28,3 GB.
- GPU recomendadas: configuracion multi-GPU de 2x 24 GB (por ejemplo, 2x RTX 4090 o 2x A10G) o una RTX 6000 con suficiente VRAM. Una unica GPU de 24 GB no es suficiente para offload completo en Q8_0.
- Cabe en GPU de consumo: solo en configuraciones multi-GPU de 24 GB; no cabe en una unica GPU de consumo de 24 GB o inferior con offload completo.
- Alternativa en CPU: requiere al menos 64 GB de RAM de sistema segun la model card.
- Opciones de despliegue: llama.cpp y Ollama son las opciones naturales para GGUF; tambien es posible usar servidores compatibles con endpoints (el repositorio incluye la etiqueta endpoints_compatible). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requeririan conversion a safetensors.
- Latencia y throughput: no disponibles. La model card menciona "minimal latency" para el modo directo sin cuantificar.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables de otros modelos en la informacion proporcionada, y los resultados internos de este modelo se midieron sobre subconjuntos reducidos, lo que impide una comparacion rigurosa. Se indica "no disponible" para los campos de rendimiento comparativo.

| Modelo | Parametros | Contexto | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|
| ornith-ai/Ornith-1.0-35B (base) | ~35B | 32.768 | other | safetensors (presumiblemente) | Modelo original sin cuantizar |
| sigmanih/ornith-ai-Ornith-1.0-35B-GGUF-Q8_0 | ~35B | 32.768 | other | GGUF Q8_0 | Version cuantizada de este repo |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos comparativos |

## Limitaciones y advertencias

- Los benchmarks publicados se midieron sobre subconjuntos muy reducidos (por ejemplo, 7 preguntas en HumanEval, 9 en GSM8K), por lo que no son estadisticamente representativos ni comparables con suites completas.
- El rendimiento en GPQA es bajo (22%), lo que indica limitaciones en razonamiento academico de nivel avanzado.
- El modo CoT ("thinking") obtuvo un rendimiento inferior al modo directo en la evaluacion interna (-20,2%), lo que sugiere que el razonamiento en cadena no siempre mejora la precision en este modelo.
- La licencia es "other" (no estandar) y no se detallan sus terminos; la model card muestra un badge Apache-2.0 que contradice el campo license: other, por lo que el uso comercial requiere verificacion legal explicita.
- El soporte de idiomas se limita a ingles e italiano; no se declara soporte para castellano.
- No se documenta el proceso de entrenamiento, los datos utilizados ni las tecnicas de alineacion, lo que dificulta evaluar sesgos y riesgos de alucinacion.
- El campo "Weight Format" de la model card aparece como "Sconosciuto" (desconocido), aunque el repositorio contiene archivos GGUF Q8_0.
- La evaluacion de agente muestra solo un 50% de completitud autonoma de tareas, por lo que no es adecuado para flujos completamente desatendidos sin supervision.
- El modelo tiene solo 33 descargas y 1 like en el momento de la ficha, lo que indica una adopcion muy limitada y poca validacion por parte de la comunidad.
- El publicador no es el desarrollador del modelo base; se trata de una conversion cuantizada, y la calidad final depende del proceso de cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sigmanih/ornith-ai-Ornith-1.0-35B-GGUF-Q8_0
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.0-35B
- Repositorio Sigma Studio: https://github.com/Sigmanih/SigmaStudio
- Perfil del publicador en Hugging Face: https://huggingface.co/sigmanih
- Paper, blog o demo oficial: no disponible
