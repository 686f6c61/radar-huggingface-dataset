# Walkowicz/kairos-phronesis-2.0-nano

## Resumen

Kairos Phronesis 2.0 Nano es un modelo de decision bilingue (ingles y portugues de Brasil) de 1.078 millones de parametros, afinado por el autor independiente Walkowicz a partir de la base IFM/K2-Horizon-0.9B. No es un modelo de proposito general al uso: esta especializado en tomar decisiones calibradas de una sola pasada sobre opciones presentadas, con capacidad explicita de abstenerse cuando la evidencia es insuficiente. Se distribuye principalmente en formato GGUF para su uso con llama.cpp y Ollama.

El modelo se entrena mediante una combinacion de SFT con alineamiento contrastivo de logits sobre opciones, GRPO con verificacion por reglas y ejecucion (RLVR), y un proceso de calibracion posterior. Segun la model card, esta orientado a lo que el autor denomina "system-one": respuestas rapidas, de baja latencia (57,7 ms reportados) y con probabilidades calibradas, mas que a la generacion de texto largo o al razonamiento multi-paso.

Su relevancia practica esta en el nicho: modelos pequenos y calibrados para enrutamiento, clasificacion con abstención y toma de decisiones automatizada donde la latencia y la fiabilidad de la confianza importan mas que la calidad literaria. La licencia Apache 2.0 facilita su integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (fine-tune de IFM/K2-Horizon-0.9B) |
| Parametros totales | 1.078.285.824 (1,08B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes no detalladas en la informacion disponible) |
| Idiomas soportados | en, pt (portugues de Brasil) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 5,1 GB); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo parte de IFM/K2-Horizon-0.9B, un transformer decoder-only de aproximadamente 1,08B parametros, y se afina con un pipeline en tres fases descrito en la model card: primero un SFT con perdida solo en la completacion (completion-only SFT) y alineamiento contrastivo de logits sobre opciones en una sola pasada; despues GRPO con recompensas verificadas por ejecucion y reglas (RLVR); y finalmente un ajuste de calibracion. El conjunto de entrenamiento es bilingue con una mezcla declarada 50,0% EN / 50,0% PT-BR y "cero destilacion", es decir, sin datos generados por otros modelos.

La innovacion principal es el diseno "dual-mode" con abstención activa: el modelo aprende a emitir una decision entre opciones o a declarar que no puede decidir, y a acompanar la decision con una confianza calibrada (se reportan ECE de 0,0467 en calibracion y 0,1117 en Hanno DecisionBench). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni la longitud de contexto soportada.

## Capacidades

- Decision de una sola pasada entre opciones presentadas, con salida estructurada (88% de formato JSON valido en Gauntlet 2.0).
- Abstención activa: puede declarar que no dispone de evidencia suficiente en lugar de forzar una respuesta (6/14 casos de abstención correcta reportados).
- Calibracion de confianza: probabilidades acompanadas de metricas ECE y NLL, utiles para umbrales en produccion.
- Bilingue EN / PT-BR con mezcla de entrenamiento equilibrada.
- Modo dual (decision rapida y modo con mayor deliberacion, segun la nomenclatura "dual-mode" de la model card).
- Generacion de texto conversacional basica (pipeline text-generation).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Enrutamiento de peticiones en pipelines: dado un mensaje de usuario y un conjunto de intents, el modelo elige la ruta con una confianza calibrada y se abstiene cuando la peticion es ambigua, lo que permite derivar a un humano o a un modelo mayor.
- Clasificacion con abstención en moderacion de contenido: el umbral sobre la confianza calibrada (ECE bajo) permite fijar tasas de derivacion a revision manual de forma controlada.
- Triaje de tickets de soporte en portugues de Brasil e ingles: clasificacion rapida (latencia reportada de 57,7 ms) de categoria y prioridad, con abstención en casos limite.
- Guardarraíl de decisiones en agentes: antes de ejecutar una accion costosa o irreversible, el modelo verifica si la evidencia disponible respalda la accion y bloquea o escala cuando no.
- Evaluacion de respuestas candidatas en sistemas RAG: seleccionar entre varias respuestas generadas la mas consistente con el contexto y abstenerse si ninguna lo esta.
- Despliegue en el borde o en CPU: con 1,08B parametros en GGUF cabe en entornos sin GPU dedicada mediante llama.cpp u Ollama, adecuado para prefilter local de decisiones antes de llamar a un modelo en la nube.
- Investigacion en calibracion y RLVR: base pequena y reproducible para experimentos de alineamiento contrastivo y recompensas verificadas.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Kairos Phronesis 2.0 Nano | Base IFM/K2-Horizon-0.9B |
|---|---|---|
| Decision Index Public Probe (14 tareas) | 48,19 | 24,57 |
| Decision Index, subconjunto 5 tareas | 39,53 | no disponible |
| Decision Index, tareas no vistas | 34,20 | no disponible |
| Hanno DecisionBench | 58,84% | 43,26% |
| Gauntlet 2.0 (80 casos bilingues) | 60,00% | no disponible |
| Gauntlet 2.0, formato JSON valido | 88% | no disponible |
| Gauntlet 2.0, twins | 5/7 | no disponible |
| Gauntlet 2.0, abstención | 6/14 | no disponible |
| ECE (Hanno DecisionBench) | 0,1117 | no disponible |
| NLL (Hanno DecisionBench) | 1,4431 | no disponible |
| ECE de calibracion | 0,0467 | no disponible |
| Latencia | 57,7 ms | no disponible |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,1 GB en FP16 para los pesos; entre 0,6 y 0,9 GB con cuantizaciones GGUF de 4-8 bits, mas overhead de contexto KV.
- Cabe en cualquier GPU consumer con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, etc.) y en CPU modesta.
- GPU de datacenter (A100, H100) innecesarias; el modelo esta pensado para despliegue ligero.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia estandar.
- Latencia reportada por el autor: 57,7 ms por decision en el entorno de evaluacion (hardware no especificado). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kairos Phronesis 2.0 Nano | 1,08B | no disponible | Decision calibrada con abstención, EN/PT | Apache 2.0 | GGUF en Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K (segun modelo base) | Instrucciones generales multilingue | Apache 2.0 | safetensors y GGUF |
| SmolLM2-1.7B-Instruct | 1,7B | 8K (segun modelo base) | Instrucciones generales | Apache 2.0 | safetensors y GGUF |
| Gemma 3 1B IT | 1B | 32K (segun modelo base) | Instrucciones generales | Gemma license | safetensors y GGUF |

La comparacion directa es limitada: los modelos de la tabla son de proposito general y no publican metricas de decision calibrada comparables. Kairos se distingue por la abstención activa y la calibracion, no por capacidades generativas generales.

## Limitaciones y advertencias

- Especializado en decision entre opciones; su rendimiento en generacion abierta, codigo o matematicas no esta documentado y probablemente sea limitado dado su tamano.
- Solo ingles y portugues de Brasil; el castellano no esta soportado explicitamente.
- Los benchmarks son autoinformados por el autor y no se han verificado de forma independiente; los conjuntos (Decision Index, Hanno DecisionBench, Gauntlet 2.0) parecen ser propios.
- Longitud de contexto no documentada: no debe asumirse una ventana amplia en produccion.
- Riesgo de alucinacion en tareas fuera de su dominio de decision; la abstención no garantiza correccion cuando decide responder.
- La calibracion reportada puede degradarse fuera de la distribucion de entrenamiento; conviene revalidar umbrales con datos propios.
- Sesgos no documentados en la model card; al ser un fine-tune sobre base de terceros, hereda los sesgos de IFM/K2-Horizon-0.9B.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base debe cumplir su propia licencia; verificar la de IFM/K2-Horizon-0.9B antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Walkowicz/kairos-phronesis-2.0-nano
- Modelo base: https://huggingface.co/IFM/K2-Horizon-0.9B
- BENCHMARK.md (referenciado en la model card): https://huggingface.co/Walkowicz/kairos-phronesis-2.0-nano/blob/main/BENCHMARK.md
- No se han encontrado papers, blogs ni repositorios adicionales en la informacion disponible.
