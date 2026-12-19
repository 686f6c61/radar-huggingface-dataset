# swmt/Rush-4B

## Resumen

Rush-4B (v0.4.0, apodado "Flagship") es un modelo de lenguaje de voz (speech-language model) en modo full-duplex desarrollado por el usuario swmt. Se construye como un adaptador de 77,66 MB sobre el modelo base congelado Qwen/Qwen3.5-4B, lo que le permite heredar las capacidades de razonamiento y generacion de texto del modelo original mientras anade procesamiento de audio en tiempo real y llamadas a funciones. El modelo se distribuye bajo licencia Apache-2.0 sin restricciones de ingresos para uso comercial.

El modelo esta disenado para despliegue en el borde (edge) con 4.000 millones de parametros, y se posiciona como el "hermano mayor" de la familia Rush, que incluye variantes de 2B (con vision), 0,8B y 0,3B. Su propuesta principal es ofrecer interaccion de voz bidireccional completa (el modelo puede escuchar y hablar simultaneamente) con soporte de function calling, manteniendo un rendimiento de texto y seguridad practicamente identico al modelo base (deriva 0,0 en texto y vision).

La relevancia actual del modelo radica en su combinacion de licencia permisiva, tamano manejable para GPU de consumo y un rendimiento declarado de 71,89% en VoiceBench Core-3 (n=4.049) y 99,62% en AdvBench (n=520), superando a alternativas como EdgeIn-Omni-2B (63,85% en Core-3) o Sophon-Realtime-32B-Flash en la tarea Volc-42.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre transformer Qwen/Qwen3.5-4B congelado (speech-language model full-duplex) |
| Parametros totales | 4,0B (modelo base) + adaptador de 77,66 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; el modelo base admite cuantizacion estandar de Qwen3.5-4B) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 (sin tope de ingresos comerciales) |
| Formato de pesos | safetensors |
| Modalidades | Audio + texto |

## Arquitectura y entrenamiento

Rush-4B no entrena un modelo desde cero: congela el modelo base Qwen/Qwen3.5-4B (un transformer de 4.000 millones de parametros) y le acopla un adaptador de 77,66 MB que anade las capacidades de audio full-duplex y function calling. Este enfoque de "adaptador sin olvido" (zero-forgetting adapter) busca preservar las capacidades originales del modelo base, y el autor reporta una deriva de 0,0 tanto en texto como en vision respecto al modelo congelado. El modo full-duplex implica que el modelo puede procesar audio entrante y generar audio saliente de forma simultanea, lo cual es la base para conversaciones de voz naturales con interrupciones.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se especifica la arquitectura interna del adaptador (tipo de capas, mecanismo de fusion de audio, codec de audio empleado). El proyecto incluye componentes complementarios como Duplex-Noise-Bench (con cabeceras Fast-Head v10.2 de 0,92M de parametros, latencia de 1,7-2,7 ms y 0/5 falsos positivos de ruido), PreEncoderTSE y SemanticAddresseeHead, orientados a la defensa contra ruido en entornos duplex.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3.5-4B.
- Procesamiento de audio y generacion de voz en modo full-duplex (escucha y habla simultaneamente).
- Soporte de function calling / tool calling, segun los tags del modelo.
- Interaccion multi-turno en tiempo real orientada a agentes de voz.
- Capacidades multilingues limitadas a ingles y chino.
- Capacidades de seguridad: 99,62% en AdvBench (n=520) con retencion del 100% respecto al base.
- Capacidades de vision: no incluidas en Rush-4B (la variante Rush-Omni-2B si las ofrece).
- Modo "thinking" o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- **Atencion al cliente por voz**: el modelo puede gestionar conversaciones telefonicas multi-turno con interrupciones naturales gracias a su modo full-duplex, y realizar llamadas a funciones para consultar pedidos, reservas o estado de cuentas en sistemas backend.
- **Asistentes de voz en el borde**: con 4B de parametros y licencia Apache-2.0, es adecuado para desplegarse en dispositivos con GPU de consumo (asistentes de coche, altavoces inteligentes, wearables) sin depender de la nube ni de licencias restrictivas.
- **Agentes de voz con herramientas**: integrado en un pipeline de function calling, puede actuar como interfaz conversacional para APIs empresariales (calendario, CRM, ticketing), ejecutando acciones multi-paso a partir de instrucciones habladas.
- **Transcripcion y respuesta en tiempo real**: en aplicaciones de subtitulado o traduccion simultanea ingles-chino, el modelo puede escuchar audio y generar respuestas o traducciones mientras la conversacion continua.
- **Call centers automatizados con control de ruido**: combinado con el suite Duplex-Noise-Bench (Fast-Head, PreEncoderTSE), puede operar en entornos ruidosos con baja tasa de falsos positivos (0/5 segun el autor), reduciendo interrupciones erroneas.
- **Evaluacion de sistemas de voz**: sirve como modelo de referencia para benchmarks de speech LLM (VoiceBench Core-3, VoiceAgentBench, Volc-42) en investigacion academica o industrial, al ser reproducible y de licencia abierta.
- **Prototipado de interfaces conversacionales**: para desarrolladores que necesitan un speech LLM comercializable sin restricciones de ingresos, Rush-4B permite construir demos y productos sin negociar licencias.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (BF16, `do_sample=False`, sin submuestreo):

| Modelo | Params | Modalidades | Licencia | Deriva (Texto/Vision) | OBQA-455 / Adv-520 / Core-3 (n=4.049) | VAB-765 (n=765) |
|---|---|---|---|---|---|---|
| **Rush-4B (v0.4.0 B3)** | 4,0B | Audio+Texto | Apache-2.0 | 0,0 / 0,0 | 71,65% / 99,62% / 71,89% | 42,88% (92,5% Safety) |
| Rush-Omni-2B (v1.9) | 2,0B | Audio+Vision+Texto | Apache-2.0 | 0,0 / 0,0 | 60,88% / 98,85% / 66,24% | 47,55% |
| EdgeIn-Omni-2B | 2,0B | Audio+Vision+Texto | CC BY-NC-SA | 7/33 degradado | 52,53% / 99,04% / 63,85% | 47,80% (95,0% Safety) |
| Rush-0.8B (v0.2.0) | 0,85B | Audio+Texto | Apache-2.0 | 0,0 | 36,04% / 94,04% / 57,88% | 25,73% |
| Rush-0.3B (v0.1.0) | 0,32B | Audio+Texto | Apache-2.0 | 0,0 | 40,44% / 73,65% / 52,97% | No disponible |

Otros datos reportados por el autor: 38/42 (90,48%) en Volc-42, superando a Sophon-Realtime-32B-Flash (37/42); retencion del 93,65% en VoiceBench Core-3 respecto al modelo base y del 100% en AdvBench.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explicita. Como referencia, un modelo de 4B en BF16 requiere aproximadamente 8 GB de VRAM solo para pesos, mas overhead de KV cache y buffers de audio; en cuantizacion 4-bit podria situarse en torno a 2,5-3 GB, aunque el autor no publica cifras.
- **GPU recomendadas**: no especificadas. Por tamano, cabe en GPU de consumo como RTX 4090 (24 GB) en BF16 y en GPUs de menor VRAM con cuantizacion. Para despliegue en servidor, A100 o H100 son opciones sobredimensionadas pero validas.
- **Cabe en consumer GPU**: si, previsiblemente en RTX 4090, RTX 3090 y GPUs con 8 GB o mas en BF16; con cuantizacion, en GPUs de 4-6 GB.
- **Opciones de despliegue**: el autor proporciona un repositorio GitHub (Shiyao-Huang/rush) con playbooks; no se mencionan integraciones oficiales con vLLM, llama.cpp, Ollama o TGI. El modelo base Qwen3.5-4B es compatible con los ecosistemas habituales, pero el adaptador de audio requiere el codigo del proyecto.
- **Latencia y throughput**: no disponibles para el modelo completo. El componente Fast-Head v10.2 reporta 1,7-2,7 ms de latencia, pero es solo una cabecera auxiliar.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Modalidades | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| **Rush-4B** | 4,0B | No disponible | Audio+Texto | Core-3 71,89%, Adv-520 99,62% | Apache-2.0 | Hugging Face (32 descargas) |
| Rush-Omni-2B | 2,0B | No disponible | Audio+Vision+Texto | Core-3 66,24%, VAB-765 47,55% | Apache-2.0 | Hugging Face |
| EdgeIn-Omni-2B | 2,0B | No disponible | Audio+Vision+Texto | Core-3 63,85%, VAB-765 47,80% | CC BY-NC-SA (no comercial) | Hugging Face |
| Sophon-Realtime-32B-Flash | 32B | No disponible | Audio (realtime) | Volc-42 37/42 | No disponible | No disponible |

Rush-4B destaca por combinar licencia Apache-2.0 sin restricciones de ingresos con un rendimiento superior a EdgeIn-Omni-2B en Core-3 (+8,04 pp) y a Sophon-Realtime-32B-Flash en Volc-42, con un tamano 8 veces menor que este ultimo. Su principal desventaja frente a Rush-Omni-2B es la ausencia de vision y un VAB-765 inferior (42,88% frente a 47,55%).

## Limitaciones y advertencias

- **Idiomas**: solo ingles y chino; no hay soporte declarado para castellano ni otros idiomas.
- **Sin vision**: a diferencia de Rush-Omni-2B, Rush-4B no procesa imagenes.
- **Riesgo de alucinacion**: no se han publicado tasas especificas de alucinacion para el modelo; al heredar el comportamiento de Qwen3.5-4B, persiste el riesgo tipico de los LLM de 4B.
- **Contexto**: la longitud de contexto no esta documentada, lo que dificulta planificar aplicaciones con conversaciones largas.
- **Licencia**: Apache-2.0 permite uso comercial sin tope de ingresos, pero el modelo base Qwen3.5-4B debe verificarse por separado (no se detalla su licencia en la informacion disponible).
- **Madurez del proyecto**: 32 descargas y 0 likes en Hugging Face; el proyecto es reciente (creado en diciembre de 2026) y carece de validacion independiente de terceros.
- **Dependencia del codigo del autor**: el adaptador de audio requiere el repositorio GitHub del proyecto; no hay integraciones oficiales con frameworks de inferencia estandar.
- **Sesgos**: no se documentan analisis de sesgos; al heredar de Qwen3.5-4B, es previsible que presente los sesgos del modelo base.
- **Datos de entrenamiento opacos**: no se especifican dataset, numero de tokens ni tecnicas de alineacion, lo que limita la auditabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/swmt/Rush-4B
- Rush-Omni-2B: https://huggingface.co/swmt/Rush-2B
- Rush-0.8B: https://huggingface.co/swmt/Rush-0.8B
- Rush-0.3B: https://huggingface.co/swmt/Rush-0.3B
- Coleccion Rush: https://huggingface.co/collections/swmt/rush-6b0ba4b69a8f4ab29e8cf9d5
- Codigo y playbooks (GitHub): https://github.com/Shiyao-Huang/rush
- Hardware Arena: https://shiyao-huang.github.io/hardware-arena/ (GitHub: https://github.com/Shiyao-Huang/hardware-arena)
- Duplex-Noise-Bench: https://huggingface.co/swmt/duplex-noise-bench-heads (GitHub: https://github.com/Shiyao-Huang/duplex-noise-bench)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
