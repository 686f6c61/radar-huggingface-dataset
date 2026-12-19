# TreyPrograms/Thad-Murder-Drone-MiniCPM5-1B-GGUF

## Resumen

Thad-Murder-Drone-MiniCPM5-1B-GGUF es un fine-tune no oficial (fan model) del modelo base openbmb/MiniCPM5-1B, publicado por el usuario TreyPrograms. El modelo adapta el comportamiento conversacional de MiniCPM5-1B para imitar la personalidad de Thad, un personaje de la serie animada *Murder Drones* (Glitch Productions): un worker drone amistoso, relajado, algo torpe pero leal, con tendencia a usar metaforas deportivas. El entrenamiento se realizo mediante LoRA (r=16) sobre un conjunto de datos muy reducido de 194 filas (116 pares escritos a mano en personaje mas datos generados de matematicas y capitales), durante 8 epocas, con un trainer propio en PyTorch puro sobre una A100 de Colab.

El modelo se distribuye unicamente en formato GGUF con un amplio abanico de cuantizaciones (desde F32 hasta Q1_0), pensadas para ejecucion en llama.cpp, incluyendo dispositivos moviles con Q4_K_M. Su relevancia es acotada: no es un modelo de proposito general ni compite en benchmarks, sino un ejemplo de fine-tuning de bajo coste para roleplay y personajes, util para desarrolladores que quieran estudiar el flujo completo de adaptacion de un LLM pequeno con recursos minimos y para la comunidad de fans de la serie.

El modelo usa el formato de chat ChatML con modo "no-think" (bloque think vacio pre-rellenado), de modo que las respuestas son directas sin deliberacion intermedia. La licencia declarada es Apache 2.0 para el modelo base, pero el autor restringe explicitamente el uso a caracter no comercial por los derechos del personaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de MiniCPM5-1B); adaptacion mediante LoRA r=16 |
| Parametros totales | No disponible (el nombre del modelo sugiere ~1B, dato no verificado en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de llama.cpp usa `-c 2048` |
| Tipos de cuantizacion | F32, F16, BF16, Q8_0, Q6_K, Q5_0, Q4_K_M, Q4_K_S, Q4_0, Q3_K_L, Q3_K_M, Q3_K_S, Q2_0, Q1_0 |
| Idiomas soportados | No disponibles (la model card no los declara; los datos de entrenamiento incluyen pares en ingles) |
| Licencia | Apache 2.0 (modelo base); uso declarado como no comercial por derechos de personaje de Glitch Productions |
| Formato de pesos | GGUF (unico formato distribuido en el repo) |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM5-1B, un transformer pequeno de la familia MiniCPM. Sobre el se aplico un LoRA de rango 16 entrenado durante 8 epocas con un trainer escrito a mano en PyTorch puro (sin transformers ni peft), ejecutado en una A100 de Google Colab. El dataset de entrenamiento es extremadamente pequeno: 194 filas compuestas por 116 pares conversacionales escritos a mano en el personaje de Thad, mas datos generados de matematicas y capitales de paises. No se menciona uso de RLHF, DPO ni datos adicionales de gran escala.

La innovacion tecnica del proyecto no reside en la arquitectura sino en el flujo de trabajo: adaptacion de un modelo de ~1B con recursos minimos, cuantizacion exhaustiva en GGUF mediante llama-quantize y configuracion de chat ChatML en modo no-think, con el bloque think pre-rellenado vacio para forzar respuestas directas. El autor indica explicitamente que no se incluyen cuantizaciones no soportadas por llama.cpp (FP8, Q7_0, Q6_0, Q4_K_XL, Q4_K_L, Q3_K_XL, Q3_0).

## Capacidades

- Generacion de texto conversacional en el personaje de Thad (worker drone de *Murder Drones*): tono amistoso, relajado, con metaforas deportivas.
- Roleplay de un solo personaje; no esta disenado para interpretar otros personajes ni para conversacion general fuera de personaje.
- Respuestas directas en modo no-think: el bloque think se pre-rellena vacio, por lo que no hay deliberacion ni razonamiento encadenado visible.
- Datos de entrenamiento limitados de matematicas y capitales, lo que sugiere capacidades basicas en esas areas, aunque sin evaluacion publicada.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues.
- Compatible con endpoints (tag `endpoints_compatible`) y con el pipeline `conversational` segun los metadatos de Hugging Face.

## Casos de uso

- Chatbot de personaje para comunidades de fans: el modelo responde en el registro de Thad gracias al LoRA entrenado sobre 116 pares en personaje; adecuado para demos interactivas en Discord o web con llama.cpp y una ventana de 2048 tokens.
- Prototipado de roleplay en movil: la cuantizacion Q4_K_M, recomendada por el autor para telefonos, permite ejecutar el modelo en dispositivos con pocos recursos mediante llama.cpp.
- Estudio de fine-tuning de bajo coste: sirve como caso practico reproducible de LoRA r=16 con 194 filas y trainer propio en PyTorch, util para aprender el flujo completo desde el dataset hasta la cuantizacion GGUF.
- Generacion de dialogos de fan-fiction: el modelo puede producir replicas coherentes con la personalidad de Thad para guiones o relatos no comerciales de la comunidad.
- Evaluacion de cuantizaciones: el repo ofrece 14 variantes GGUF (de F32 a Q1_0), lo que permite comparar perdida de calidad frente a tamano en un modelo pequeno, con Q8_0 como referencia casi sin perdida y Q1_0/Q2_0 como extremos "for science".
- Integracion en pipelines de inferencia local: al ser GGUF y compatible con endpoints, puede desplegarse en servidores ligeros con llama.cpp o wrappers compatibles con la API de OpenAI para pruebas de integracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta metricas de MMLU, HumanEval, GSM8K ni evaluaciones de calidad conversacional; el modelo se presenta como fan model sin evaluacion cuantitativa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El autor recomienda Q4_K_M para telefonos y Q8_0 "si tienes espacio"; el repo ocupa 16,0 GB en total por incluir todas las cuantizaciones, no porque una sola las ocupe.
- GPU recomendadas: no se especifican; el entrenamiento se realizo en una A100 de Colab, pero la inferencia con GGUF esta pensada para hardware modesto.
- Cabe en GPU de consumo: si, segun la recomendacion del autor (Q4_K_M para moviles); no se detallan modelos concretos de GPU.
- Opciones de despliegue: llama.cpp (ejemplo oficial con `llama-cli -m thad-Q4_K_M.gguf -c 2048 -t 4 --jinja`), compatible con endpoints; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thad-Murder-Drone-MiniCPM5-1B-GGUF | No disponible (~1B segun nombre) | No disponible (ejemplo con 2048) | Roleplay de personaje (fan model) | Apache 2.0 base; no comercial por personaje | Solo GGUF en HF |
| openbmb/MiniCPM5-1B (base) | No disponible (~1B segun nombre) | No disponible | Modelo generalista pequeno | Apache 2.0 | HF |
| Otros fan models de roleplay en GGUF | Variable | Variable | Roleplay / personajes | Variable, a menudo no comercial | HF |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada; el unico comparable claro es el modelo base openbmb/MiniCPM5-1B, del que este fine-tune hereda arquitectura y licencia.

## Limitaciones y advertencias

- Dataset de entrenamiento muy reducido (194 filas, 116 pares en personaje): riesgo alto de sobreajuste, respuestas repetitivas y poca generalizacion fuera del personaje.
- Riesgo de alucinacion elevado en conocimiento factual, matematicas y capitales, ya que esos datos fueron generados y el volumen es minimo.
- El modelo esta entrenado para un unico personaje; no es apto para tareas generales de asistencia, codigo o razonamiento.
- Idiomas soportados no declarados; los datos de entrenamiento parecen estar en ingles, por lo que el rendimiento en castellano es incierto.
- Restriccion de licencia: aunque el modelo base es Apache 2.0, el autor declara el fan model como no comercial por los derechos del personaje de Glitch Productions, e indica que lo retirara si la productora lo solicita. No usar en produccion comercial.
- El modelo es no oficial y no esta afiliado ni respaldado por Glitch Productions.
- El recuento de parametros no esta verificado en la informacion proporcionada; no debe inferirse VRAM ni tamano de pesos a partir de el.
- Las cuantizaciones Q1_0 y Q2_0 degradan la calidad de forma significativa segun el propio autor.
- El contexto de 2048 tokens del ejemplo de llama.cpp puede ser insuficiente para conversaciones largas; no se documenta la longitud de contexto nativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TreyPrograms/Thad-Murder-Drone-MiniCPM5-1B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
