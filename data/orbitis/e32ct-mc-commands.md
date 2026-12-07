# orbitis/e32ct-mc-commands

## Resumen

El modelo `orbitis/e32ct-mc-commands` es un modelo de generación de texto especializado que traduce peticiones en inglés escritas en el chat de un jugador a comandos válidos de Minecraft Java 1.21.1. Lo desarrolla el usuario independiente orbitis y se apoya en el encoder Ettin de 32M parámetros de jhu-clsp como base, sobre el que se añade un decodificador transformer específico para el dominio de comandos. Resuelve un problema muy acotado: convertir lenguaje natural en instrucciones ejecutables por el servidor respetando el árbol de comandos oficial del juego, con mecanismos explícitos para abstenerse (ABSTAIN) o pedir aclaración (CLARIFY) cuando la petición no encaja.

El modelo tiene 35.067.347 parámetros totales según los pesos en safetensors, y está entrenado exclusivamente en inglés sobre un dataset sintético de 314.719 pares petición-comandos. Su relevancia es doble: por un lado demuestra que un modelo muy pequeño puede resolver una tarea estructurada con alta precisión cuando se le da una gramática externa (el árbol de comandos del juego) en lugar de forzar la generación libre; por otro, publica una evaluación honesta con ejecución real en servidor y comparativas frente a modelos mucho mayores.

La licencia es MIT y el repositorio pesa aproximadamente 0,1 GB, lo que lo hace trivial de desplegar en CPU. El autor lo posiciona explícitamente para investigación y para sugerir comandos que un operador revise antes de ejecutar, no para uso desatendido con privilegios de operador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder Ettin 32M (10 capas, 31.883.136 parámetros) + decodificador transformer de 2 capas y anchura 256 con cabezas de argumentos |
| Parámetros totales | 35.067.347 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el repo solo incluye safetensors; al ser 35M cabe en FP32 sin problema) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es híbrida y específica de la tarea. El encoder es Ettin 32M (31.883.136 parámetros, 10 capas), que codifica la petición del jugador. Sobre esa representación opera un decodificador transformer de 2 capas y anchura 256 que, en cada paso, puntúa únicamente los nodos siguientes que el árbol de comandos de Minecraft 1.21.1 permite en esa posición. Esto convierte la generación en una búsqueda restringida sobre la gramática del juego, lo que evita comandos sintácticamente inválidos. Los argumentos se rellenan con cabezas separadas que eligen entre una lista fija, una entrada de registro, un selector, un número extraído de la petición o una constante, o un span del texto de la petición. Una misma petición puede dar lugar a hasta 4 comandos.

El entrenamiento usa 314.719 pares sintéticos petición-comandos. Claude Sonnet 5.5 escribió el 97,45% del texto de las peticiones y Codex gpt-6.2-sol el 2,55%. Los comandos se generaron por programa en 285.702 filas y se etiquetaron con Claude Opus 5.5 en 28.207; 810 filas conservan la respuesta de un modelo anterior tras una comprobación de ejecución y una revisión puntual. Se entrenó durante 2 épocas: 13.912 pasos de 64 ejemplos, con 65.210 pares mostrados tres veces por época. Optimizador AdamW con learning rate de 0,0001 para el encoder y 0,0005 para el resto. Los pesos publicados son una media móvil exponencial de los pesos de entrenamiento (decay 0,999). El entrenamiento completo llevó unas 2 horas en una NVIDIA RTX 4060 Ti.

La innovación técnica principal no está en el modelo sino en el pipeline: decodificación restringida por gramática, cabezas de argumentos especializadas y un scorer de ejecución que compara el estado del mundo en un servidor real 1.21.1 en lugar de comparar cadenas.

## Capacidades

- Generación de comandos de Minecraft Java 1.21.1 a partir de peticiones en inglés, construidos caminando el árbol de comandos oficial del juego.
- Abstención controlada: responde ABSTAIN cuando ningún comando permitido realiza lo pedido.
- Petición de aclaración: responde CLARIFY cuando falta un valor necesario en la petición.
- Composición de hasta 4 comandos por petición.
- Relleno de argumentos de varios tipos: listas fijas, entradas del registro del juego, selectores, números extraídos del texto y spans de la petición.
- Guarda de comandos destructivos activada por defecto (se puede desactivar con `guard=False`).
- No soporta tool calling genérico ni function calling fuera del árbol de comandos de Minecraft.
- No soporta agentes de razonamiento multi-paso ni modo thinking.
- No tiene capacidades de visión, audio ni matemáticas generales.
- Multilingüe: solo inglés.

## Casos de uso

- Asistente de chat en servidores de Minecraft: el modelo recibe la petición del jugador en el chat y devuelve el comando correspondiente, que un operador o un plugin revisa antes de ejecutar. Adecuado por su latencia de unos 11 ms por petición con 8 hilos de CPU.
- Herramienta de autoría de comandos para administradores: un operador describe lo que quiere hacer ("give me 3 apples") y el modelo propone el comando exacto, reduciendo errores de sintaxis en el árbol de 1.21.1.
- Filtro de seguridad previo a la ejecución: combinado con la guarda de comandos destructivos y la respuesta ABSTAIN, sirve para descartar peticiones que no deberían convertirse en comandos.
- Generación de macros y datapacks: dado que puede encadenar hasta 4 comandos por petición, se puede usar para esbozar secuencias de comandos que luego se revisan y se incorporan a un datapack.
- Investigación en gramáticas restringidas: el código y el scorer de ejecución sirven como referencia para estudiar decodificación restringida por árbol en dominios estructurados.
- Evaluación de modelos grandes en tareas de dominio: la comparativa publicada frente a Qwen3.5-0.8B y Claude Haiku 5.5 permite usar este modelo como línea base pequeña y barata en estudios de NL-to-command.
- Docencia y demostraciones: al caber en CPU y pesar 0,1 GB, se puede desplegar en un portátil para mostrar cómo un modelo de 35M con gramática externa compite con modelos mucho mayores en una tarea acotada.

## Benchmarks y rendimiento

Resultados publicados por el autor. La puntuación se obtiene ejecutando la predicción y la referencia en un servidor real 1.21.1 y comparando el estado del mundo. Los pesos publicados corresponden a la semilla 2040; se incluye la media de 3 semillas.

| Conjunto de test | Ítems | Media de 3 semillas | Estos pesos |
|---|---|---|---|
| Peticiones sintéticas, mismo redactor que el entrenamiento (dev) | 6.358 | 96,9% | 96,8% |
| Peticiones sintéticas, otros redactores (bench v2) | 600 | 71,2% | 73,2% |
| Peticiones humanas a un asistente de 2019 (CraftAssist), todas las que requieren comando | 187 | 42,6% | 38,5% |
| CraftAssist con una única respuesta de comando clara | 85 | 70,2% | 69,4% |

Comparativa en las mismas 85 peticiones de CraftAssist frente a modelos con prompt fijo:

| Sistema | Aciertos (n=85) | Diferencia frente a este modelo, IC 95% | Respuestas de comando erróneas, 343 peticiones |
|---|---|---|---|
| Este modelo, media de 3 semillas | 70,2% | — | 24,9% |
| Qwen3.5-0.8B, con gramática de comandos | 24,7% | -45,5 (-56,1 a -34,9) | 70,3% |
| Claude Haiku 5.5, low effort, puede preguntar o declinar | 52,9% | -17,3 (-29,0 a -5,5) | 6,4% |
| Claude Haiku 5.5, low effort, obligado a responder siempre con un comando | 94,1% | +23,9 (+14,9 a +32,9) | 67,1% |

Notas del autor: en bench v2 con peticiones escritas fuera de la familia Claude (n=399), Haiku obligado a responder va 10,0 puntos por delante y Haiku con política de declinar va 8,3 puntos por detrás. CraftAssist no es un test ciego: se usó durante el desarrollo y sus referencias las escribió un pase de Claude. Las dos configuraciones de Haiku se puntuaron después de ver el primer resultado y no son un techo para modelos con prompt.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 (35M parámetros); en la práctica cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU. El autor reporta entrenamiento en una RTX 4060 Ti y unos 11 ms por petición en CPU con 8 hilos.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4060, GTX 1650, etc.) y en Raspberry Pi con suficiente RAM para el runtime de Python.
- Opciones de despliegue: transformers con el `load_model.py` y `predict` incluidos en el repo. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; el modelo depende de los cinco ficheros de datos generados por `get_minecraft_data.sh` a partir del jar del servidor 1.21.1 de Mojang, que no se distribuyen con el modelo.
- Latencia: aproximadamente 11 ms por petición en CPU con 8 hilos. Throughput no publicado.
- Almacenamiento: 0,1 GB para el repo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| orbitis/e32ct-mc-commands | 35M | No disponible | Encoder Ettin + decodificador restringido por árbol de comandos de Minecraft 1.21.1 | MIT | Hugging Face |
| Qwen3.5-0.8B (con gramática de comandos, según el autor) | 0,8B | No disponible en la ficha | LLM generalista con gramática externa | No disponible en la información | Público |
| Claude Haiku 5.5 (API, low effort) | No disponible | No disponible | LLM propietario con prompt fijo | Propietaria | API de Anthropic |

El modelo especializado supera claramente a Qwen3.5-0.8B con gramática en la tarea (70,2% frente a 24,7%) y queda por debajo de Haiku obligado a responder (94,1%), pero con muchas menos respuestas de comando erróneas en el conjunto completo (24,9% frente a 67,1%). No se dispone de otros modelos especializados en NL-to-command de Minecraft en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: cualquier petición en otro idioma queda fuera de su distribución de entrenamiento.
- Solo Minecraft Java 1.21.1: el autor no hace ninguna afirmación sobre servidores con mods ni otras versiones del juego.
- Dependencia de datos de Mojang: el modelo necesita los cinco ficheros generados por `get_minecraft_data.sh` a partir del jar del servidor 1.21.1; sin ellos no funciona.
- Degradación fuera de distribución: la precisión cae del 96,9% en dev al 71,2% en bench v2 y al 42,6% en peticiones humanas de CraftAssist.
- Riesgo de comandos destructivos: la guarda está activada por defecto, pero el autor advierte explícitamente de no ejecutar la salida de forma desatendida con privilegios de operador.
- Sesgo de generación sintética: el 97,45% del texto de entrenamiento lo escribió Claude Sonnet 5.5 y las referencias de CraftAssist un pase de Claude, lo que introduce sesgo de estilo y limita la generalización a habla humana real.
- Evaluación no ciega en CraftAssist: se usó para tomar decisiones de entrenamiento y ajustar umbrales, por lo que sus cifras están optimistas.
- Riesgo de alucinación estructural: aunque la decodificación está restringida al árbol de comandos, puede elegir el nodo o el argumento equivocado; el 24,9% de respuestas erróneas en las 343 peticiones de CraftAssist lo cuantifica.
- Sin soporte documentado de tool calling genérico, agentes o modo thinking.
- Uso previsto: investigación y sugerencia de comandos revisados por un operador. El autor no reclama idoneidad para producción desatendida.
- Proyecto no afiliado a Mojang ni a Microsoft.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orbitis/e32ct-mc-commands
- Dataset de entrenamiento: https://huggingface.co/datasets/orbitis/mc-commands-1.21.1
- Resultados completos, reglas de comparación y limitaciones: `full-results.md` en el repositorio del modelo
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Scorer de ejecución: carpeta `scorer/` del repositorio del modelo
- Script de datos del juego: `get_minecraft_data.sh` en el repositorio del modelo
