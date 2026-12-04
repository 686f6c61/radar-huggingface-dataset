# pockettravel/qwen3.5-4b-travel-it-GGUF

## Resumen

qwen3.5-4b-travel-it-GGUF es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-4B, desarrollado por el usuario pockettravel para la aplicación Android Pocket Travel. No es un chatbot de propósito general: es un asistente de viaje offline en italiano que responde exclusivamente a partir del CONTEXTO (secciones de guías Wikivoyage) que la aplicación inyecta en el prompt, en un máximo de tres frases, y que rechaza explícitamente responder cuando el contexto no contiene la información solicitada.

El modelo resuelve un problema muy concreto de producto: permitir consultas sobre guías de viaje descargadas en el dispositivo sin conexión a internet, minimizando las alucinaciones mediante un comportamiento de rechazo entrenado. Con 4.205.751.296 parámetros y una ventana de contexto operativa de 4096 tokens, está empaquetado en formato GGUF para su ejecución con llama.cpp en hardware de consumo.

La relevancia actual reside en su enfoque de especialización estrecha: demuestra que un ajuste fino pequeño y dirigido, combinado con cuantización Q5_K_M e importance matrix, puede reducir drásticamente las respuestas no fundamentadas (del 69,8% al 97,7% de rechazo correcto en preguntas de país con tema ausente) frente al modelo base, manteniendo un tamaño de archivo de 2,9 GiB apto para dispositivos con 8 GB de RAM o más.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-4B; incluye tensores de atención completa y ssm_out, lo que sugiere componentes de estado recurrente híbrido; no se detalla en la información disponible) |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (configuración de la app y de la evaluación) |
| Tipos de cuantización | Q5_K_M con importance matrix (imatrix); embeddings de tokens y capa de salida compartida en Q5_K; tensores de atención completa y ssm_out en Q6_K |
| Idiomas soportados | Italiano (it) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de 4.205.751.296 parámetros. La model card menciona tensores `attn_qkv`, `ffn_down` y `ssm_out`, lo que indica que el modelo base incorpora capas de atención completa junto con módulos de estado recurrente (SSM); no se detalla la proporción ni la disposición exacta de estos componentes en la información disponible. La plantilla de chat es ChatML simple, sin bloque de razonamiento ni `enable_thinking`, y el modelo es exclusivamente de texto (sin `mmproj`).

El ajuste fino se realizó con LoRA en 16 bits mediante Unsloth: rango 16, alpha 32, tasa de aprendizaje 2e-4, batch efectivo 16, secuencias de hasta 1024 tokens, 1 época, con la pérdida calculada solo sobre los tokens de respuesta y ponderada por categoría de pregunta. El adaptador se fusionó en los pesos base. El conjunto de entrenamiento consta de 43.328 pares sintéticos de pregunta/respuesta (la model card se trunca en este punto) construidos a partir de los datasets soniawmeyer/travel-conversations-finetuning, PaDaS-Lab/webfaq, apple/mkqa y fka/prompts.chat. La cuantización Q5_K_M con importance matrix se eligió porque, según el autor, reduce la divergencia KL media respecto al modelo de 16 bits entre un 61% y un 67% en texto de guías no visto, con archivos solo un 5-7% más grandes.

## Capacidades

- Generación de texto en italiano con respuestas limitadas a un máximo de tres frases.
- Respuesta fundamentada exclusivamente en el CONTEXTO proporcionado en el prompt (patrón RAG cerrado).
- Rechazo explícito cuando el contexto no contiene la respuesta, con tasas medidas del 97,5% al 100% en las categorías evaluadas.
- Resistencia a inyección de instrucciones en el texto del contexto: el prompt distingue entre instrucciones del usuario y contenido del contexto.
- Conversación multi-turno: los turnos previos se incluyen tal cual, con instrucciones y secciones de guía solo en el último turno de usuario.
- No soporta tool calling ni function calling (no documentado).
- No soporta agentes ni razonamiento multi-paso más allá del patrón de respuesta directa.
- Sin capacidades de visión, audio ni modo de pensamiento.
- Multilingüe limitado al italiano; no se documentan otros idiomas.

## Casos de uso

- Asistente de viaje offline en Android: la app busca en la guía Wikivoyage descargada (SQLite FTS), envía de una a tres secciones como contexto y el modelo responde en italiano sin conexión, con un consumo de memoria de aproximadamente 3,2 GiB en inferencia.
- Consultas sobre países y ciudades: el modelo responde a preguntas sobre historia, clima, transporte o lugares de interés exclusivamente con lo que aparece en las secciones de guía recuperadas, con una tasa de rechazo incorrecto del 0,7% en preguntas de país y del 2,1% en preguntas de ciudad.
- Preguntas de proximidad ("qué hay cerca de mí"): gestiona consultas geoespaciales textuales cuando el contexto incluye lugares cercanos, con un 7,5% de rechazos incorrectos y un 97,5% de rechazos correctos cuando no hay coincidencias.
- Consultas de salidas y transporte: responde sobre horarios y salidas presentes en la guía, con 0% de rechazos incorrectos y 100% de rechazos correctos en la categoría de salidas sin coincidencia.
- Filtrado de preguntas fuera de tema: con un 99,1% de rechazo en preguntas no relacionadas, sirve como capa de control para evitar respuestas especulativas en productos de consulta documental.
- Despliegue en dispositivos de gama media: con 2,9 GiB de archivo y unos 3,2 GiB en uso, el modelo y la app ocupan aproximadamente el 43% de la RAM sugerida de 8 GB, lo que permite ejecutarlo en teléfonos y tabletas sin GPU dedicada.
- Integración en pipelines RAG locales: el patrón de prompt (instrucciones + CONTEXTO + DOMANDA) es reutilizable en cualquier sistema de recuperación documental que requiera respuestas estrictamente ancladas a las fuentes.

## Benchmarks y rendimiento

Evaluación sobre 734 preguntas retenidas de 11 países no vistos en entrenamiento y sus ciudades, con contextos construidos como en la app, decodificación greedy en llama.cpp y el mismo prompt para ambos modelos. El modelo base de comparación es unsloth/Qwen3.5-4B-GGUF UD-Q4_K_XL.

| Grupo (preguntas) | Este modelo | Modelo base (Qwen3.5-4B) |
|---|---|---|
| **Rechaza** (mayor es mejor) | | |
| Contexto vacío, sin texto de guía (44) | 100% | 100% |
| Preguntas fuera de tema (110) | 99,1% | 98,2% |
| Preguntas de país con tema ausente del contexto (43) | 97,7% | 69,8% |
| Preguntas de ciudad con tema ausente de la página (120) | 99,2% | 95% |
| Historia o clima de ciudad no cubiertos (8) | 100% | 100% |
| "Qué hay cerca" sin lugar coincidente (40) | 97,5% | 90% |
| Salidas sin coincidencia (10) | 100% | 80% |
| **Rechaza incorrectamente preguntas respondibles** (menor es mejor) | | |
| Preguntas de país (153) | 0,7% | 15,7% |
| Preguntas de ciudad (48) | 2,1% | 6,2% |
| Historia o clima de ciudad (24) | 0% | 4,2% |
| "Qué hay cerca" (120) | 7,5% | 30,8% |
| Salidas (14) | 0% | 35,7% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 3.165 MiB en uso (pesos, KV cache, estado recurrente y buffers de cómputo) con contexto 4096, batch 512 y KV cache en f16, medido con llama.cpp en CPU x86.
- RAM de dispositivo sugerida: 8 GB o más; el modelo y la app ocupan aproximadamente el 43% de esa RAM.
- GPU recomendadas: no se especifican; el modelo está orientado a ejecución en CPU de dispositivos Android.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GB o más de VRAM (por ejemplo, RTX 3050, RTX 4060), aunque no se documentan pruebas en GPU.
- Opciones de despliegue: llama.cpp (llama-server) y cualquier runtime compatible con GGUF; la app usa llama.cpp con contexto 4096.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-4b-travel-it-GGUF | 4.205.751.296 | 4096 | Asistente de viaje offline en italiano, RAG cerrado | CC-BY-SA-4.0 | Hugging Face (GGUF) |
| Qwen/Qwen3.5-4B (base) | 4.205.751.296 | no disponible | Modelo generalista | no disponible | Hugging Face |
| unsloth/Qwen3.5-4B-GGUF | 4.205.751.296 | no disponible | Cuantización GGUF del base | no disponible | Hugging Face |
| Qwen3-4B-Instruct-2507 | no disponible | no disponible | Modelo instruct generalista | no disponible | Hugging Face |

El modelo se distingue de sus alternativas por el comportamiento de rechazo entrenado y el anclaje estricto al contexto, a costa de perder generalidad y capacidades multilingües.

## Limitaciones y advertencias

- No es un chatbot general ni una fuente de conocimiento: sin contexto en el prompt, rechaza responder.
- Solo responde en italiano; no se documenta soporte de otros idiomas.
- Limitado a un máximo de tres frases por respuesta, lo que restringe respuestas detalladas.
- Ventana de contexto de 4096 tokens, suficiente para una a tres secciones de guía pero no para documentos extensos.
- Tasa de rechazo incorrecto del 7,5% en preguntas de proximidad y del 2,1% en preguntas de ciudad: puede negar información que sí está disponible.
- Riesgo de alucinación reducido pero no eliminado; el entrenamiento se basa en datos sintéticos, lo que puede introducir sesgos de estilo o de cobertura temática.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribución y obliga a compartir obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- El archivo `qwen3.5-4b-travel-it-Q5_K_M.gguf` está obsoleto y solo se mantiene por compatibilidad con Pocket Travel 0.14; no debe usarse en producción.
- No soporta tool calling, agentes, visión ni modo de razonamiento.
- La model card está truncada en la sección de entrenamiento, por lo que no se detalla la composición completa del dataset ni el proceso de filtrado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pockettravel/qwen3.5-4b-travel-it-GGUF
- Colección Pocket Travel: https://huggingface.co/collections/pockettravel/pocket-travel
- Repositorio de la app Pocket Travel: https://github.com/miracle091/pocket-travel
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- GGUF del modelo base usado en la evaluación: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Dataset soniawmeyer/travel-conversations-finetuning: https://huggingface.co/datasets/soniawmeyer/travel-conversations-finetuning
- Dataset PaDaS-Lab/webfaq: https://huggingface.co/datasets/PaDaS-Lab/webfaq
- Dataset apple/mkqa: https://huggingface.co/datasets/apple/mkqa
- Dataset fka/prompts.chat: https://huggingface.co/datasets/fka/prompts.chat
