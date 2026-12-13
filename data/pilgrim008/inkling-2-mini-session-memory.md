# pilgrim008/inkling-2-mini-session-memory

## Resumen

Inkling-2-Mini con memoria de sesión es un adaptador LoRA con una capa de memoria externa entrenada sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Lo desarrolla el usuario pilgrim008 para la competición White Circle Halo, pista `ft-inkling`, y se entrenó con la herramienta Halo. El problema que resuelve es la persistencia de información entre conversaciones distintas: en un primer diálogo el modelo escribe hechos del usuario en una memoria de pesos rápidos situada en la capa 11, y en una conversación posterior sin ese contexto recupera esos hechos al responder.

La innovación principal es la regla delta aplicada a una matriz de memoria por cabeza de atención (S ← S + β (v − S k) kᵀ), escrita en un único forward pass. El adaptador tiene rango 16 sobre las proyecciones de atención y las proyecciones de expertos, lo que indica que el modelo base es de arquitectura MoE. El repositorio pesa 2,7 GB e incluye el adaptador en safetensors, la memoria en un state dict de PyTorch y el tokenizer y chat template del modelo base.

Los resultados reportados por el autor son notables: 0,839 de acierto frente a 0,090 del base en 8 conjuntos de retención (7.675 preguntas sobre una conversación anterior planteadas en una nueva), y 0,924 en 144 chats de retención sobre información personal del usuario (1.283 preguntas). La información pública no detalla el tamaño del modelo base, el contexto ni la licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Inkling-2-Mini) con adaptador LoRA y capa de memoria de pesos rápidos con regla delta en la capa 11 |
| Parámetros totales | no disponible (el adaptador LoRA de rango 16 y la memoria se distribuyen en un repo de 2,7 GB) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (los pesos se publican en safetensors; la cuantización dependería del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`adapter_model.safetensors`), state dict de PyTorch (`memory.pt`), configuración JSON |

## Arquitectura y entrenamiento

El modelo base es `thinkingmachines/Inkling-2-Mini`, presumiblemente un transformer con mezcla de expertos (el adaptador incluye proyecciones de expertos en formato `LORA_WITH_EXP_EXPERT_LORA` de Halo). Sobre él se añade un adaptador LoRA de rango 16 en las proyecciones de atención y de expertos, más una capa de memoria de pesos rápidos insertada en la capa 11. Cada cabeza de atención dispone de una matriz de memoria que se actualiza con la regla delta S ← S + β (v − S k) kᵀ durante un único forward pass: el modelo lee el chat, notas o documento y lo escribe en esa memoria.

El entrenamiento se organizó en varias fases. Las dos últimas enseñaron al modelo conversaciones en las que el usuario habla de sí mismo ("¿Cómo se llama mi perro?"). Se entrenó además una compuerta aprendida que mantiene cerradas la memoria y los adaptadores cuando no aportan, de modo que una primera conversación se comporta como el modelo base. Tras el entrenamiento se aplicó un factor de escala de 3,0 a la compuerta (`gate_found_scale: 3.0`). No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Memoria entre sesiones: escribe hechos de una conversación en la capa de memoria y los recupera en conversaciones posteriores que no los contienen.
- Abstención: responde que no sabe cuando el hecho nunca se escribió o fue retractado.
- Conversaciones sobre el propio usuario: responde preguntas personales planteadas en diálogos posteriores (0,924 de acierto en el conjunto de retención).
- Lectura de chats, notas y documentos para volcarlos en memoria en un solo forward pass.
- Comportamiento neutro en primera conversación: la compuerta aprendida desactiva memoria y adaptadores cuando no ayudan.
- Generación de texto y razonamiento heredados del modelo base (no cuantificados en la información disponible).
- Soporte de tool calling, agentes y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistentes con memoria de usuario: el modelo guarda preferencias, nombres y datos personales en la primera sesión y los recupera en sesiones posteriores sin reinyectar el historial completo, gracias a la memoria de la capa 11.
- Atención al cliente multi-sesión: un agente puede recordar incidencias previas del cliente entre tickets distintos y abstenerse cuando el dato no consta, reduciendo respuestas inventadas.
- Gestión de notas y documentación personal: el usuario vuelca notas en una conversación y el modelo las escribe en memoria para consultarlas después en otro diálogo.
- Retractación de datos: cuando un hecho se corrige o se retira, el modelo deja de afirmarlo y responde que no lo sabe, útil en flujos con datos sensibles que deben olvidarse.
- Prototipos de agentes con estado persistente: la memoria actúa como almacén de hechos entre pasos de un pipeline multi-turno sin necesidad de una base de datos externa.
- Investigación en memorias de pesos rápidos: el repositorio sirve como referencia reproducible (código `memory/`, recetas en `competition/training-chain.md`) para estudiar reglas delta y compuertas aprendidas en modelos MoE.
- Evaluación de fidelidad conversacional: los conjuntos de retención y la regla de puntuación publicados permiten medir la tasa de alucinación de un asistente con memoria.

## Benchmarks y rendimiento

| Conjunto | Métrica | Inkling-2-Mini con memoria | Inkling-2-Mini base |
|---|---|---|---|
| 8 conjuntos de retención (7.675 preguntas sobre una conversación anterior, planteadas en una nueva) | Acierto | 0,839 | 0,090 |
| 144 chats de retención sobre el usuario (1.283 preguntas) | Acierto | 0,924 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La tabla de resultados por conjunto y la regla de puntuación están en el writeup del autor.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repo del adaptador y la memoria ocupa 2,7 GB, pero la inferencia requiere cargar además el modelo base completo, cuyo tamaño no se especifica.
- GPU recomendadas: no disponible. Dependerá del tamaño del modelo base Inkling-2-Mini y de la cuantización elegida.
- Compatibilidad con GPU de consumo: no determinable sin conocer el tamaño del modelo base; el adaptador LoRA y la memoria en sí son ligeros.
- Opciones de despliegue: el autor proporciona `python -m memory.talk` para conversar con la memoria; el adaptador es compatible con PEFT. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y la capa de memoria personalizada probablemente requiera el código del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Memoria entre sesiones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini con memoria de sesión (pilgrim008) | no disponible (base MoE + LoRA rango 16) | no disponible | Sí, capa de pesos rápidos con regla delta | no disponible | Hugging Face, 6 descargas |
| Inkling-2-Mini (thinkingmachines) | no disponible | no disponible | No | no disponible | Hugging Face |
| Alternativas de memoria a largo plazo (RAG, bases vectoriales) | no aplica | depende del sistema | Sí, mediante recuperación externa | variable | amplia |

No se dispone de datos suficientes para comparar con otros adaptadores de memoria de la misma competición ni con modelos de tamaño equivalente.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: el autor reporta abstención cuando el hecho no se escribió o se retractó, pero no se detalla la tasa de falsos positivos ni el comportamiento fuera de los conjuntos de retención.
- Limitaciones de contexto e idioma: no se especifican la ventana de contexto ni los idiomas soportados; los conjuntos de evaluación parecen centrados en conversaciones en inglés.
- Licencia: no disponible, lo que impide confirmar si se permite uso comercial del adaptador o del modelo base.
- Dependencia del código: la memoria es una capa personalizada en la capa 11; su uso en producción exige integrar el código del repositorio y no basta con cargar el adaptador en un servidor de inferencia estándar.
- Madurez: 6 descargas y 0 likes; es un artefacto de competición sin validación externa.
- Escala de la compuerta: el factor `gate_found_scale: 3.0` aplicado tras el entrenamiento puede afectar al equilibrio entre memoria y comportamiento base y conviene revisarlo antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pilgrim008/inkling-2-mini-session-memory
- Writeup con conjuntos, regla de puntuación y tabla por conjunto: https://huggingface.co/spaces/pilgrim008/inkling-2-mini-session-memory-writeup
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Herramienta de entrenamiento Halo: https://github.com/whitecircle/halo
