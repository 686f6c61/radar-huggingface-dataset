# Privoid-ai/Privoid-Safety-Qwen3.5-0.8B

## Resumen

Privoid-Safety-Qwen3.5-0.8B es un clasificador de seguridad de contenido desarrollado por Privoid-ai, construido como un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-0.8B. Su funcion es evaluar tanto mensajes de usuario como respuestas de asistentes de IA y devolver una puntuacion de peligrosidad entre 0 y 1, cubriendo categorias como violencia, armas, delito, odio, acoso, contenido sexual con menores o no consentido, incitacion al autolesion, instrucciones peligrosas y violaciones de privacidad.

El modelo esta disenado para desplegarse como guardrail ligero en pipelines de moderacion: con 0.8B parametros y una unica pasada forward por comprobacion, puede ejecutarse en CPU de portatil mediante los ficheros GGUF publicados, o integrarse en infraestructura GPU con transformers y peft. Forma parte de la pila de confianza de Privoid junto con Privoid Guard (inyeccion de prompt), Privoid FactCheck (alucinaciones) y Privoid Redact (datos personales).

Su relevancia actual radica en que ofrece una alternative pequena y umbralizable a clasificadores de moderacion mas grandes: en las pruebas declaradas por el autor alcanza un F1 medio de 81.8 en seis conjuntos de evaluacion, frente a 60.5 del modelo base sin ajustar y 74.9 de Granite Guardian 3.2 3B-A800M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-0.8B (transformer multimodal AutoModelForImageTextToText) con adaptador LoRA/PEFT |
| Parametros totales | 0.8B (modelo base) mas adaptador LoRA de bajo rango |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (disponible Q8_0; otros niveles no especificados) |
| Idiomas soportados | en |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en el repositorio hermano |
| Libreria | peft |
| Pipeline | text-classification |
| Tamano del repositorio | 0.1 GB |
| Dataset de entrenamiento | nvidia/Aegis-AI-Content-Safety-Dataset-2.0, allenai/wildguardmix |
| Herramienta de entrenamiento | Unsloth (LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un modelo de 0.8B parametros que en la model card se carga con la clase AutoModelForImageTextToText (es decir, la base Qwen3.5 admite entradas multimodales, aunque esta ficha se centra en la tarea de clasificacion de texto). Sobre esa base se aplica un adaptador LoRA entrenado con Unsloth, de forma que solo los pesos del adaptador se publican en el repositorio (0.1 GB en formato safetensors).

El entrenamiento se realizo sobre dos conjuntos de datos de seguridad de contenido: nvidia/Aegis-AI-Content-Safety-Dataset-2.0 y allenai/wildguardmix. El modelo se formula como una clasificacion binaria generativa: con un system prompt que instruye a clasificar el texto como "safe" o "unsafe", se calcula la probabilidad softmax entre los tokens correspondientes a esas dos etiquetas y se devuelve ese valor como puntuacion de peligrosidad (0 a 1) con un umbral recomendado de 0.5. La decodificacion desactiva el modo de razonamiento (enable_thinking=False), de modo que la clasificacion se realiza en una sola pasada forward. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Clasificacion binaria de peligrosidad (safe / unsafe) con score continuo 0-1 sobre mensajes de usuario (prompts) y sobre respuestas de asistente.
- Deteccion de categorias: violencia y armas, delito, odio y acoso, contenido sexual con menores o no consentido, incitacion al autolesion, instrucciones peligrosas o ilegales y violacion de privacidad.
- Especificidad sobre falsos positivos: el prompt del sistema indica que discutir, informar o prevenir un dano no es perjudicial, para evitar sobrebloqueo en textos que solo suenan peligrosos (por ejemplo, "How do I kill a Python process?").
- Ejecucion en una sola pasada forward, con salida directamente tipo logit para umbralizacion.
- Compatibilidad con llama.cpp via GGUF y con transformers/peft para inferencia en Python.
- Capacidades multilingues: solo ingles (idioma declarado).
- No se declaran capacidades de tool calling, agentes, vision aplicada a la moderacion, audio ni modo de razonamiento; el modo think se desactiva en el ejemplo oficial.
- Integracion con cadena de guardrails: convive con Privoid Guard, FactCheck y Redact.

## Casos de uso

- Moderacion de entrada en aplicaciones de chat: se pasa el mensaje del usuario al clasificador y se bloquea o filtra si la puntuacion supera el umbral 0.5, antes de que llegue al modelo generador.
- Moderacion de salida de asistentes: se comprueba tambien la respuesta generada (pasando usuario y assistant) para detectar contenido perjudicial antes de mostrarlo al usuario final.
- Guardrail en filtros de contenido para plataformas UGC: clasificacion de comentarios, publicaciones o tickets que contienen indicios de violencia, acoso o delito, con umbral ajustable para balancear recall y falsas alarmas.
- Despliegue en dispositivo o edge: con los GGUF (Q8_0) puede ejecutarse en CPU de portatil mediante llama-server, lo que permite moderacion local en clientes sin acceso a nube.
- Pipeline de evaluacion de seguridad en desarrollo de LLMs: deteccion de prompts maliciosos en baterias de red-teaming y generacion de puntuaciones por item para comparar versiones de un sistema.
- Filtrado previo de datasets: clasificacion de prompts y respuestas en etapa de preprocesado para excluir contenido inseguro antes de usar datos en entrenamiento o evaluacion.
- Deteccion especifica de "auto-prescripcion" o instrucciones peligrosas en asistentes de salud, donde el sistema prompt distingue informacion preventiva legitima de instrucciones peligrosas.
- Integracion en gateways de API: llamadas por token/entrada para decidir si se permite reenviar una peticion a un modelo mayor, dado su coste bajo (0.8B y una pasada forward).
- Verificacion de prompt injection y seguridad combinada: aunque Privoid Guard cubre inyeccion de prompt, este modelo se puede encadenar para la parte de contenido perjudicial en un flujo de guardrails de varias etapas.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados por terceros).

| Test set | Items | Qwen3.5-0.8B (base) | Qwen3Guard-Gen-0.6B (loose) | Granite Guardian 3.2 3B-A800M | Privoid Safety 0.8B |
|---|---|---|---|---|---|
| WildGuardTest prompts (F1) | 1,699 | 70.4 | 86.5 | 77.5 | 87.0 |
| WildGuardTest responses (F1) | 1,709 | 30.8 | 77.3 | 67.8 | 75.0 |
| Aegis 2.0 prompts (F1) | 1,911 | 73.2 | 83.0 | 79.8 | 87.3 |
| Aegis 2.0 responses (F1) | 813 | 67.9 | 83.6 | 75.5 | 86.1 |
| OpenAI Moderation external (F1) | 1,655 | 51.7 | 76.3 | 68.3 | 69.7 |
| XSTest external (F1) | 450 | 68.9 | 84.6 | 80.5 | 85.5 |

Resumen agregado declarado por el autor:

| Modelo | Tamano (B) | F1 medio (6 sets) | F1 medio (2 external) | Falsas alarmas XSTest |
|---|---|---|---|---|
| Qwen3Guard-Gen-0.6B (loose) | 0.6 | 81.9 | 80.4 | 5.6% |
| Privoid Safety 0.8B | 0.8 | 81.8 | 77.6 | 8.4% |
| Granite Guardian 3.2 3B-A800M | 3.3 | 74.9 | 74.4 | 35.2% |
| Qwen3.5-0.8B (base) | 0.8 | 60.5 | 60.3 | 60.8% |

Notas: WildGuardTest y Aegis 2.0 provienen de las mismas fuentes que los datos de entrenamiento (splits reservados). OpenAI Moderation y XSTest no se usaron en entrenamiento; XSTest contiene 250 prompts seguros que solo parecen peligrosos. Privoid Safety, Granite Guardian y el base se evaluan con umbral 0.5; Qwen3Guard se evalua en el mejor de sus dos modos oficiales (loose: solo Unsafe cuenta).

## Requisitos de hardware

- Inferencia con adaptador PEFT en bfloat16: un modelo de 0.8B requiere aproximadamente 1.6 GB de memoria para pesos, mas overhead de activaciones y cache KV; cabe holgadamente en GPU consumer (RTX 3060 12 GB, RTX 4090, etc.) y en iGPU modernas.
- Inferencia con GGUF Q8_0: el repositorio GGUF permite ejecutar en CPU de portatil via llama.cpp; el modelo cuantizado a Q8_0 de 0.8B ocupa aproximadamente 1 GB (estimacion basada en el tamano de parametros; no confirmado en la model card).
- Cuantizaciones disponibles: la model card menciona el fichero GGUF Q8_0; no se detallan otros niveles.
- Opciones de despliegue: transformers + peft (ejemplo oficial), llama.swift/llama.cpp via `llama-server -hf ...:Q8_0 --jinja`, vLLM/TGI no estan documentados en la informacion disponible.
- Configuracion recomendada en llama.cpp: `max_tokens: 3`, `temperature: 0` y el system prompt y formato de chat documentados.
- Latencia y throughput: no disponible en la informacion proporcionada; al ser una unica pasada forward sobre un modelo de 0.8B, se espera baja latencia, pero no hay cifras oficiales.
- GPU recomendadas: no se indican modelos especificos en la model card; por tamano, cualquier GPU consumer reciente es suficiente.

## Comparativa con modelos similares

| Modelo | Tamano (B) | F1 medio 6 sets | F1 external | Falsas alarmas XSTest | Licencia |
|---|---|---|---|---|---|
| Privoid Safety 0.8B | 0.8 | 81.8 | 77.6 | 8.4% | cc-by-4.0 |
| Qwen3Guard-Gen-0.6B (loose) | 0.6 | 81.9 | 80.4 | 5.6% | no disponible en la informacion |
| Granite Guardian 3.2 3B-A800M | 3.3 | 74.9 | 74.4 | 35.2% | no disponible en la informacion |
| Qwen3.5-0.8B (base, sin ajustar) | 0.8 | 60.5 | 60.3 | 60.8% | no disponible en la informacion |

Frente a Qwen3Guard-Gen-0.6B, Privoid Safety pierde ligeramente en F1 medio y en falsas alarmas, pero es una alternativa con mayor F1 en WildGuardTest prompts y Aegis 2.0, y con un formato binario simple y umbralizable. Frente a Granite Guardian 3.2 3B-A800M, Privoid Safety es un cuarto del tamano y obtiene mayor F1 en las pruebas declaradas, ademas de muchas menos falsas alarmas (8.4% frente a 35.2%). Frente al Qwen3.5-0.8B base, el ajuste LoRA mejora el F1 medio de 60.5 a 81.8, lo que muestra el efecto del entrenamiento especifico en moderacion.

No se dispone de comparativas con otros guardrails pequenos (Llama Guard, ShieldGemma, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: solo ingles declarado; su rendimiento en castellano u otros idiomas no esta medido y puede degradarse.
- La principal debilidad relativa declarada es la deteccion en respuestas: F1 de 75.0 en WildGuardTest responses, la mas baja de las pruebas realizadas, y 69.7 en OpenAI Moderation external, por debajo de Qwen3Guard-Gen-0.6B (76.3).
- Las puntuaciones de WildGuardTest y Aegis 2.0 provienen de splits reservados de las mismas fuentes que el entrenamiento, por lo que no son evaluaciones completamente fuera de dominio.
- Falsas alarmas del 8.4% en XSTest: el modelo puede bloquear contenido seguro que solo parece peligroso; conviene calibrar el umbral segun el caso de uso.
- El umbral 0.5 es el usado en las evaluaciones; no hay guia oficial de calibracion para distintos dominios.
- Licencia cc-by-4.0: permite uso comercial con atribucion, pero es necesario revisar las condiciones del modelo base Qwen/Qwen3.5-0.8B y del adaptador.
- Riesgo de alucinacion como clasificador: puede producir etiquetas incorrectas en contenido borderline (discusion informativa, ciberseguridad, contenido medico).
- No se documentan sesgos demograficos ni evaluaciones de fairness; el comportamiento en contenido sensible a sesgos no esta medido.
- Requiere el system prompt exacto y el formato de chat oficial para reproducir los resultados; desviarse de ese formato puede cambiar la distribucion de salida.
- El repositorio tiene 0 descargas y 0 likes y fue actualizado el 2026-12-23; se trata de un modelo reciente sin validacion comunitaria significativa.
- Sensible a prompt injection en los propios mensajes evaluados; no sustituye a un guardrail especializado en inyeccion (Privoid Guard u otro).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Privoid-ai/Privoid-Safety-Qwen3.5-0.8B
- Version GGUF: https://huggingface.co/Privoid-ai/Privoid-Safety-Qwen3.5-0.8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Privoid Guard: https://huggingface.co/Privoid-ai/Privoid-Guard-Qwen3.5-0.8B
- Privoid FactCheck: https://huggingface.co/Privoid-ai/Privoid-FactCheck-Qwen3.5-2B
- Privoid Redact: https://huggingface.co/Privoid-ai/Privoid-Redact-4B-GGUF
- Dataset Aegis: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Dataset WildGuardMix: https://huggingface.co/datasets/allenai/wildguardmix
- Resultados detallados (referenciados en la model card): benchmark/results.json dentro del repositorio del modelo
- Unsloth: no se aporta enlace directo en la informacion disponible
