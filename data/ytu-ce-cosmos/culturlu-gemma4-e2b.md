# ytu-ce-cosmos/CulTURLU-Gemma4-E2B

## Resumen

CulTURLU-Gemma4-E2B es un ajuste fino del modelo base google/gemma-4-E2B desarrollado por el grupo ytu-ce-cosmos (autores H. Toprak Kesgin y M. Fatih Amasyali), orientado a reforzar el conocimiento de la cultura turca manteniendo las capacidades generales del modelo original. El modelo forma parte del proyecto CulTURLU: Learning Turkish Culture, Keeping General Skills, y esta disenado para ejecutarse en hardware local gracias a su tamano reducido.

El modelo cuenta con 5.104.297.539 parametros segun los metadatos del Hub y un tamano de repositorio de 10,2 GB en formato safetensors. Soporta los idiomas turco (tr) e ingles (en) y se distribuye bajo la etiqueta de licencia "other", con una nota en la model card que indica que la licencia de Gemma 4 esta pendiente de verificar. La pipeline declarada es text-generation, aunque los tags incluyen image-text-to-text, lo que sugiere que hereda capacidades multimodales del modelo base.

Su relevancia radica en que demuestra una receta de entrenamiento completa (CPT+SFT, GRPO, fusion lineal y destilacion on-policy) para especializar un modelo pequeno en un dominio cultural concreto sin degradar significativamente el rendimiento general, con mejoras medibles en el benchmark de cultura turca CulTURLU-Bench (de 0,498 a 0,588).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base google/gemma-4-E2B; familia Gemma 4) |
| Parametros totales | 5.104.297.539 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | other (pendiente de verificar licencia de Gemma 4) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura concreta no se detalla en la model card; el modelo hereda la arquitectura de google/gemma-4-E2B, de la familia Gemma 4. No se especifica si emplea atencion estandar, atencion lineal u otra variante, ni el numero de capas o dimensiones del modelo.

El entrenamiento sigue una receta en varias fases: primero CPT+SFT con ponderacion hacia datos culturales partiendo del modelo base pretrainado; despues GRPO durante 200 rondas; a continuacion una fusion lineal con gemma-4-E2B-it con lambda = 0,05; posteriormente destilacion on-policy desde gemma-4-E2B-it sobre prompts de instruccion con una recompensa basada en un verificador durante 20 rondas; y finalmente una fusion 50/50 con el paso anterior. Los datos de entrenamiento provienen del CulTURLU-Corpus (datos de cultura turca verificados y con fuentes), mezclados con datos generales en ingles y turco.

## Capacidades

- Generacion de texto conversacional en turco e ingles.
- Conocimiento reforzado de cultura turca (CulTURLU-Bench: 0,588 frente a 0,498 del modelo base).
- Razonamiento matematico basico: GSM8K 0,529 y GSM8K-TR 0,329 (5-shot).
- Comprension lectora y sentido comun: ARC-Challenge 0,543, HellaSwag 0,701.
- Seguimiento de instrucciones: 47 de 60 items superados.
- Capacidad multimodal potencial (tag image-text-to-text heredado del modelo base, no confirmada en la model card).
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento extendido.

## Casos de uso

- Asistente cultural turco en local: el modelo puede responder preguntas sobre tradiciones, personajes historicos y patrimonio cultural turco (por ejemplo, "Kemal Sunal kimdir?") con un conocimiento reforzado especificamente en ese dominio, ejecutandose en hardware de consumo.
- Chatbot de atencion al cliente en turco: gracias a su tamano de 5.100 millones de parametros y soporte bilingue tr/en, puede desplegarse en servidores modestos para gestionar conversaciones multi-turno en turco.
- Generacion de material educativo en turco: puede utilizarse para redactar explicaciones y preguntas de cultura general turca en plataformas educativas, aprovechando la mejora en CulTURLU-Bench.
- Investigacion en especializacion cultural: sirve como referencia reproducible de una receta CPT+SFT+GRPO+destilacion para otros grupos que quieran adaptar modelos pequenos a dominios culturales concretos.
- Prototipado de aplicaciones de razonamiento matematico en turco: con GSM8K-TR de 0,329, es adecuado para tareas de aritmetica basica en entornos de bajo coste.
- Evaluacion comparativa de modelos pequenos: el modelo y sus benchmarks publicados (CulTURLU-Bench, TurkishMMLU, MMLU-TR, ARC, HellaSwag) permiten usarlo como linea base en estudios de ajuste fino.

## Benchmarks y rendimiento

| Benchmark | gemma-4-E2B (base) | gemma-4-E2B-it | CulTURLU-Gemma4-E2B |
|---|---:|---:|---:|
| CulTURLU-Bench (cultura turca, 1.000 preguntas, 5-shot) | 0,498 | 0,497 | **0,588** |
| TurkishMMLU (5-shot) | 0,421 | **0,449** | 0,413 |
| MMLU-TR (4-shot) | 0,455 | **0,458** | 0,419 |
| Seguimiento de instrucciones (items superados / 60) | – | **57** | 47 |
| GSM8K (5-shot) | 0,232 | **0,537** | 0,529 |
| GSM8K-TR (5-shot) | 0,156 | **0,333** | 0,329 |
| ARC-Challenge (25-shot) | **0,582** | 0,573 | 0,543 |
| ARC-TR (25-shot) | 0,440 | **0,487** | 0,451 |
| HellaSwag (10-shot) | **0,753** | 0,561 | 0,701 |
| HellaSwag-TR (10-shot) | **0,517** | 0,415 | 0,484 |

La evaluacion de CulTURLU-Bench usa la plantilla de chat y log-probabilidades de la letra de respuesta, con cinco ejemplos de un conjunto de desarrollo separado como turnos previos de conversacion. El resto de benchmarks se evaluaron con lm-evaluation-harness anadiendo el token de inicio de secuencia; ARC y HellaSwag reportan precision normalizada por longitud.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5.104 millones de parametros, en bfloat16 se situaria en torno a 10-11 GB de VRAM (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: no especificadas por el autor; el modelo esta pensado para ejecutarse en hardware local segun la model card.
- Compatibilidad con GPU de consumo: plausible en tarjetas con 12 GB o mas en bfloat16, o en tarjetas de 8 GB con cuantizacion (no confirmado).
- Opciones de despliegue: transformers (ejemplo oficial con AutoTokenizer, AutoModelForCausalLM, torch_dtype="bfloat16" y device_map="auto"); el tag endpoints_compatible indica compatibilidad con endpoints gestionados del Hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CulTURLU-Bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CulTURLU-Gemma4-E2B | 5.104.297.539 | No disponible | 0,588 | other | Hugging Face |
| google/gemma-4-E2B (base) | No disponible | No disponible | 0,498 | No disponible | Hugging Face |
| google/gemma-4-E2B-it | No disponible | No disponible | 0,497 | No disponible | Hugging Face |

La comparativa se limita a las variantes de la misma familia Gemma 4 incluidas en la model card. No se han proporcionado datos de otros modelos comparables de la misma categoria o tamano.

## Limitaciones y advertencias

- Puede producir hechos incorrectos; el autor recomienda verificar la informacion importante.
- La evaluacion se realizo principalmente con pruebas de opcion multiple, por lo que el rendimiento en tareas abiertas de generacion no esta caracterizado.
- Entrenado con datos generados automaticamente a partir de textos web y respuestas de modelos Gemini; puede contener errores, informacion incorrecta y sesgos.
- El rendimiento en seguimiento de instrucciones (47/60) y en TurkishMMLU (0,413) o MMLU-TR (0,419) es inferior al de gemma-4-E2B-it, lo que indica una degradacion en tareas generales frente al modelo ajustado por instrucciones.
- La licencia figura como "other" y la model card incluye un TODO para verificar la licencia de Gemma 4; antes de uso comercial debe confirmarse la licencia aplicable.
- No se documenta la longitud de contexto soportada, lo que limita la planificacion de despliegues con ventanas largas.
- El soporte de idiomas se limita a turco e ingles; no se garantiza rendimiento en otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ytu-ce-cosmos/CulTURLU-Gemma4-E2B
- Dataset CulTURLU-Corpus: https://huggingface.co/datasets/ytu-ce-cosmos/CulTURLU-Corpus
- Dataset CulTURLU-Bench: https://huggingface.co/datasets/ytu-ce-cosmos/CulTURLU-Bench
- Modelo base: google/gemma-4-E2B (referenciado en la model card; sin URL explicita en la informacion proporcionada)
- Cita: Kesgin, H. Toprak y Amasyali, M. Fatih (2026), "CulTURLU: Learning Turkish Culture, Keeping General Skills"
