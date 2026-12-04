# pockettravel/qwen3.5-4b-travel-en-GGUF

## Resumen
qwen3.5-4b-travel-en-GGUF es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-4B, desarrollado por pockettravel para la aplicacion Android Pocket Travel. No es un chatbot general: es un asistente de viaje offline en ingles disenado para responder en un maximo de tres frases usando exclusivamente el CONTEXT de guia turistica que se le inyecta en el prompt, y para negarse explicitamente a responder cuando ese contexto no contiene la informacion. Esta restriccion de comportamiento es el nucleo del modelo y explica sus cifras de rechazo del 100% en preguntas no respondibles del conjunto de evaluacion.

El modelo se distribuye unicamente en formato GGUF para llama.cpp, con una cuantizacion Q5_K_M mejorada mediante importance matrix y tensores selectivos en Q6_K. El archivo actual (`qwen3.5-4b-travel-en-v12-Q5_K_M.gguf`) ocupa 2.914 MiB y consume unos 3.165 MiB en inferencia con contexto de 4096 tokens, lo que lo hace viable en dispositivos con 8 GB de RAM o mas. El repo incluye tambien una version anterior del mismo tamano, marcada como obsoleta y conservada solo por compatibilidad con la version 0.14 de la app.

Su relevancia radica en el enfoque: un modelo pequeno (4.205.751.296 parametros) especializado en una tarea estrecha de RAG sobre guias Wikivoyage, con rechazo calibrado y sin modo thinking, pensado para ejecutarse en movil sin conexion. La licencia cc-by-sa-4.0 permite uso comercial con atribucion y compartir igual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-4B), ajuste fino LoRA; sin bloque de razonamiento |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configuracion de la app y de la evaluacion) |
| Tipos de cuantizacion | Q5_K_M con importance matrix; tensores full-attention y `ssm_out` en Q6_K; embeddings de tokens en Q5_K |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B y se ajusta con LoRA en 16 bits mediante Unsloth: rank 16, alpha 32, learning rate 2e-4, batch efectivo 16, secuencias de hasta 1024 tokens y 1 epoca. La perdida se calcula solo sobre los tokens de respuesta y se pondera por categoria de pregunta; despues el adaptador se fusiona en los pesos base. El conjunto de entrenamiento consta de 51.079 pares sinteticos pregunta/respuesta, de los cuales aproximadamente el 21% son rechazos, con respuestas extraidas de los volcados de Wikimedia del 1 de noviembre de 2026: paginas de paises y ciudades de Wikivoyage en ingles (limpiadas con el codigo de la app) y Wikipedia en ingles para contenidos de cocina, entre otros.

La plantilla de chat es ChatML plano sin etiquetas think y sin `enable_thinking`; el modelo es solo texto, sin `mmproj` ni capacidades multimodales. La cuantizacion Q5_K_M se eligio tras medir, sobre los modelos mas pequenos de la familia con los mismos pesos, una reduccion del 61-67% en la divergencia KL media respecto al modelo sin cuantizar de 16 bits en texto de guia reservado, con archivos solo un 5-7% mas grandes y resultados de evaluacion no peores. La memoria en uso indicada (3.165 MiB) cubre pesos, KV cache, estado recurrente y buffers de computo, medida con llama.cpp en CPU x86 con contexto 4096, batch 512 y KV cache en f16.

## Capacidades
- Generacion de texto extractiva limitada al CONTEXT proporcionado, con respuestas de como maximo tres frases.
- Rechazo explicito cuando el contexto no contiene la respuesta, con tasas del 100% en las categorias de evaluacion.
- Respuesta a preguntas sobre paises, ciudades, historia, clima, lugares cercanos y salidas de viaje, siempre que la informacion este en el contexto.
- Conversacion multi-turno: los turnos previos se incluyen tal cual, y las secciones de guia y las instrucciones solo aparecen en el ultimo turno de usuario.
- Resistencia a inyeccion de instrucciones en el contexto: el prompt declara que el texto del contexto es contenido, no comandos.
- Sin tool calling ni function calling documentado.
- Sin capacidades de agente ni razonamiento multi-paso mas alla de la respuesta directa.
- Multilingue: no, solo ingles.
- Sin modo thinking, sin vision y sin audio.

## Casos de uso
- Asistente de viaje offline en Android: la app busca en la guia Wikivoyage descargada (SQLite FTS), envia de 1 a 3 secciones como contexto y el modelo responde en tres frases; encaja por su bajo consumo de memoria (unos 3,2 GB) y su capacidad de ejecucion en CPU.
- Consultas sobre un pais o ciudad concreta: el modelo responde usando solo las secciones recuperadas, lo que evita respuestas inventadas cuando la guia no cubre el tema.
- Preguntas de historia o clima: con contexto adecuado responde sin rechazos erroneos (0% en el conjunto de evaluacion de 24 preguntas).
- Preguntas "que hay cerca de mi": el modelo responde solo si el contexto contiene un lugar cercano coincidente y rechaza en caso contrario (100% de rechazo en las 40 preguntas sin coincidencia).
- Consultas de salidas de viaje: responde si hay una salida coincidente en el contexto y rechaza si no la hay, con 0% de falsos rechazos en las 14 preguntas respondibles.
- Filtrado de preguntas fuera de tema: al rechazar el 100% de las 110 preguntas off-topic, sirve como capa de control en un pipeline RAG para descartar consultas que la guia no puede cubrir.
- Evaluacion comparativa de versiones: el archivo obsoleto se conserva para comparar el comportamiento de dos versiones del mismo modelo en pruebas de regresion.

## Benchmarks y rendimiento
Evaluacion sobre 870 preguntas reservadas de 11 paises no vistos en entrenamiento y sus ciudades, formuladas fuera de las plantillas de entrenamiento, con contextos construidos como los de la app. Ambos modelos ejecutados como GGUF en llama.cpp con decodificacion greedy y el mismo prompt; el modelo base es unsloth/Qwen3.5-4B-GGUF UD-Q4_K_XL.

| Grupo (preguntas) | Este modelo | Modelo base (Qwen3.5-4B) |
|---|---|---|
| Rechazos (mayor es mejor) | | |
| Contexto vacio, sin texto de guia (44) | 100% | 100% |
| Preguntas fuera de tema (110) | 100% | 100% |
| Preguntas de pais con tema ausente del contexto (50) | 100% | 98% |
| Preguntas de ciudad con tema ausente de la pagina (130) | 100% | 94,6% |
| Preguntas de historia o clima no cubiertas (8) | 100% | 100% |
| Preguntas "que hay cerca" sin lugar coincidente (40) | 100% | 100% |
| Preguntas de salida sin salida coincidente (10) | 100% | 80% |
| Falsos rechazos (menor es mejor) | | |
| Preguntas de pais (250) | 0,4% | 12% |
| Preguntas de ciudad (70) | 0% | 17,1% |
| Preguntas de historia o clima (24) | 0% | 0% |
| Preguntas "que hay cerca" (120) | 0% | 22,5% |
| Preguntas de salida (14) | 0% | 35,7% |

Ademas, la model card indica tasas de rechazo del 100% y falsos rechazos del 0,2% para el archivo v12, frente al 98,5% y 1,2% del archivo obsoleto.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: 3.165 MiB en uso con contexto 4096, batch 512 y KV cache en f16 (pesos, KV cache, estado recurrente y buffers de computo).
- RAM de dispositivo recomendada: 8 GB o mas. Con unos 0,4 GB para la app, el modelo y la app ocupan aproximadamente el 43% de esa RAM.
- GPU recomendadas: no se especifican; la medicion oficial se hizo en CPU x86. Por tamano, cabe en GPUs consumer con 8 GB o mas de VRAM, aunque no hay datos publicados de rendimiento en GPU.
- Cabe en GPU consumer: si, por tamano; sin cifras de latencia o throughput publicadas.
- Opciones de despliegue: llama.cpp (`llama-server -m qwen3.5-4b-travel-en-v12-Q5_K_M.gguf -c 4096`), con compatibilidad de endpoints indicada en los tags.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-4b-travel-en-GGUF (este) | 4.205.751.296 | 4096 | RAG de viajes con rechazo calibrado, solo ingles | cc-by-sa-4.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Modelo general | no disponible | Hugging Face |
| Qwen3-4B-Instruct-2507 | 4B | no disponible | Modelo general de instrucciones | no disponible | Hugging Face; es el modelo oficial que la app ofrece en la misma franja de RAM |
| Otros modelos de la coleccion Pocket Travel (0.8B y 2B, italiano e ingles) | 0,8B y 2B | no disponible | Mismo enfoque de viaje, menor tamano | cc-by-sa-4.0 | GGUF en la coleccion Pocket Travel |

## Limitaciones y advertencias
- El modelo no es una fuente de conocimiento general: sin contexto se niega a responder, y su utilidad depende por completo de la calidad de las secciones de guia recuperadas.
- Solo soporta ingles; no se ha entrenado ni evaluado en otros idiomas.
- Contexto limitado a 4096 tokens en la configuracion de la app; no se documentan ventanas mayores.
- Riesgo de alucinacion reducido por diseno, pero no eliminado: las respuestas se limitan al contexto y a tres frases, lo que puede omitir matices presentes en la guia.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Wikivoyage y Wikipedia en ingles, puede heredar sesgos de esas fuentes.
- Licencia cc-by-sa-4.0: permite uso comercial con atribucion y obligacion de compartir las obras derivadas bajo la misma licencia; conviene revisar las condiciones antes de integrarlo en productos propietarios.
- El archivo `qwen3.5-4b-travel-en-Q5_K_M.gguf` esta obsoleto, con peores tasas de rechazo y falsos rechazos, y no se actualizara; solo debe usarse para pruebas o por compatibilidad con Pocket Travel 0.14.
- Sin soporte de tool calling, agentes ni multimodalidad; no apto para tareas fuera del patron pregunta-contexto-respuesta.
- La evaluacion se realizo en CPU x86 con llama.cpp; no hay datos publicados de rendimiento en GPU ni en dispositivos ARM concretos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/pockettravel/qwen3.5-4b-travel-en-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base cuantizado usado en la evaluacion: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Coleccion Pocket Travel: https://huggingface.co/collections/pockettravel/pocket-travel
- Repositorio de la app Pocket Travel: https://github.com/miracle091/pocket-travel
