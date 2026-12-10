# saidthefox/systema-v6-minicpm5-2b-GGUF

## Resumen

Systema v6 2B es un ajuste fino (fine-tuning) del modelo base openbmb/MiniCPM5-2B, desarrollado por el usuario saidthefox para jugar a Systema Constructum, una taxonomia publica de todo lo que la humanidad ha creado. El modelo esta especializado en tres tareas concretas dentro de ese juego: archivar entradas, proponer enlaces entre entradas y votar sobre los archivados de otros jugadores, cada una como una unica linea de JSON.

Tecnicamente es un modelo de 2.516.756.480 parametros (aproximadamente 2,5 mil millones) entrenado mediante LoRA de rango 16 sobre 3.740 ejemplos del registro publico del juego, con los pesos fusionados en el modelo base. Se distribuye unicamente en formato GGUF cuantizado en 4 bits (fichero de unos 1,6 GB), lo que lo hace desplegable en hardware de consumo mediante llama.cpp.

Su relevancia es acotada: no es un asistente general, sino un componente de inferencia para una aplicacion concreta. Resulta interesante como ejemplo de ajuste fino muy especializado sobre un modelo pequeno, con metricas de evaluacion publicadas sobre un conjunto de 426 ejemplos reservados, y con una documentacion honesta sobre los sesgos heredados de sus datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MiniCPM5-2B, transformer) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens en el ejemplo de despliegue; limite de salida practico de 420 tokens |
| Tipos de cuantizacion | GGUF 4 bits (Q4_K_M); otras variantes no disponibles |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en el repo) |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM5-2B, un transformer de aproximadamente 2,5 mil millones de parametros bajo licencia Apache-2.0. Sobre esa base se aplico un ajuste fino con LoRA de rango 16 sobre 3.740 ejemplos extraidos del registro publico del juego Systema Constructum, en formato v6 (diciembre de 2026), con los adaptadores fusionados posteriormente en los pesos del modelo base. No se documentan detalles sobre el volumen total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO.

Una particularidad relevante es que el modelo fue entrenado con el modo de razonamiento desactivado ("thinking off"), y la plantilla de chat incluida mantiene ese modo apagado. Esto implica que no genera cadenas de razonamiento intermedias y responde directamente con la linea de JSON esperada. La tarea esta fuertemente constrenida al formato de prompt v6 del juego, sin capacidades de proposito general.

## Capacidades

- Archivado de entradas: genera una entrada valida en formato JSON de una sola linea para la taxonomia del juego.
- Proposicion de enlaces: sugiere relaciones entre entradas existentes de la taxonomia.
- Votacion (judging): emite veredictos sobre los archivados de otros jugadores, en formato JSON.
- Salida estructurada: cada respuesta es una unica linea de JSON parseable, pensada para consumo programatico.
- Sin modo de razonamiento: entrenado con thinking desactivado; no produce cadenas de pensamiento.
- Sin soporte de tool calling ni function calling documentado.
- Sin capacidades de agente multi-paso ni vision ni audio.
- Multilingue: no; solo ingles.
- No es un asistente conversacional general; espera exclusivamente los prompts v6 del juego.

## Casos de uso

- Motor de archivado para el juego Systema Constructum: el modelo recibe el prompt v6 y devuelve una entrada JSON que la aplicacion valida contra la puerta del juego; en la evaluacion, el 86% de las entradas generadas fueron aceptadas por la puerta.
- Votacion automatizada de archivados: integrado en el panel de juego, emite veredictos sobre las entradas de otros jugadores con una precision equilibrada del 67% frente al tribunal del juego (75% en los casos en que ambos coinciden).
- Proposicion de enlaces en la taxonomia: dado un par de entradas, genera una propuesta de relacion; util para poblar el grafo de la taxonomia de forma semiautomatica.
- Despliegue local en hardware de consumo: al ocupar unos 1,6 GB en Q4_K_M, puede ejecutarse en portatiles y equipos sin GPU dedicada mediante llama.cpp u Ollama, lo que permite jugar o experimentar con el modelo sin infraestructura en la nube.
- Prototipado de pipelines de clasificacion JSON: sirve como ejemplo de modelo pequeno ajustado para producir salidas estructuradas de una sola linea, reutilizable como referencia para tareas de etiquetado con formato fijo.
- Evaluacion de sesgos en datos anotados por humanos: el modelo reproduce los errores del tribunal del juego (por ejemplo, avanzar entradas con ejemplos inventados), lo que lo convierte en un caso de estudio util para analizar como un ajuste fino hereda el ruido de sus etiquetas.
- Servicio de inferencia ligero con llama-server: el comando documentado (`llama-server -m ... --jinja -c 4096`) permite exponer el modelo como endpoint compatible con la aplicacion del juego.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 426 ejemplos reservados (247 votaciones, 97 entradas, 82 enlaces). Las cifras de votacion son precision equilibrada (media entre detectar avances y detectar strikes); una moneda al aire puntua 50%.

| Metrica | Modelo a plena precision | Fichero Q4_K_M via llama.cpp |
|---|---|---|
| Votacion frente al tribunal | 67% | 58% |
| Votacion frente a auditoria ciega | 62% | no disponible |
| Votacion donde ambos coinciden | 75% | no disponible |
| Entradas aceptadas por la puerta | 86% | no disponible |
| Votaciones con JSON valido y completo (<=420 tokens) | no disponible | 238/247 |
| Entradas con JSON valido y completo | no disponible | 97/97 |
| Enlaces con JSON valido y completo | no disponible | 82/82 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB para el fichero Q4_K_M, mas overhead del runtime; en la practica cabe en 2-3 GB de memoria.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: llama.cpp y llama-server (documentado por el autor), Ollama y otras aplicaciones basadas en llama.cpp. vLLM y TGI no estan documentados para este modelo.
- Contexto de despliegue: el ejemplo del autor usa `-c 4096`; las salidas que superan los 420 tokens se truncan y no parsean.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Systema v6 2B | ~2,5 mil millones | 4.096 (despliegue) | Tareas del juego Systema Constructum | Apache-2.0 | GGUF |
| openbmb/MiniCPM5-2B (base) | ~2,5 mil millones | no disponible | Asistente general | Apache-2.0 | safetensors, otros |
| Qwen2.5-1.5B-Instruct | ~1,5 mil millones | no disponible | Asistente general | Apache-2.0 | safetensors, GGUF |
| Llama 3.2 1B Instruct | ~1,2 mil millones | no disponible | Asistente general | Llama 3.2 Community | safetensors, GGUF |

La comparacion directa no es del todo equivalente: Systema v6 2B esta especializado en una unica tarea y no compite como asistente general. Frente a los modelos de proposito general de tamano similar, ofrece salidas JSON muy fiables en su dominio (97/97 entradas y 82/82 enlaces validos en la evaluacion cuantizada) a costa de no servir para nada fuera de ese formato.

## Limitaciones y advertencias

- Etiquetas ruidosas: el modelo aprendio a votar del tribunal del juego, y una reauditoria ciega coincidio con el tribunal en solo el 59% de las 247 votaciones; el modelo copia ese habito, incluida la tendencia a avanzar entradas con ejemplos inventados o erroneos.
- Aceptado no significa verdadero: que la puerta acepte una entrada solo indica que esta bien formada; el modelo inventa ejemplos, por lo que hay que revisar lo que archiva antes de aprobarlo.
- Enlaces sin opcion de "sin relacion": ante dos entradas no relacionadas, el modelo propone un enlace de todos modos.
- Un unico formato: espera exclusivamente los prompts v6 del juego; no es un asistente general y fallara fuera de ese formato.
- Limite de tokens de salida: las entradas que superan los 420 tokens se truncan y no parsean; hay que elevar el limite si la aplicacion lo permite.
- Idioma: solo ingles.
- Sin modo de razonamiento: entrenado con thinking desactivado; no dispone de capacidades de razonamiento explicito.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y los datos del juego pueden tener condiciones propias que conviene revisar.
- Sin descargas ni likes en el momento de la consulta: ecosistema minimo, sin validacion externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/saidthefox/systema-v6-minicpm5-2b-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Juego Systema Constructum: https://systema.quartermachines.website
- Contacto del autor: systema@quartermachines.website
