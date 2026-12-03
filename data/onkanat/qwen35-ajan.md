# onkanat/qwen35-ajan

## Resumen
qwen35-ajan es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-4B, publicado por el usuario onkanat en Hugging Face. Su objetivo es especializar un modelo de 4.326 millones de parámetros en la generación de llamadas a herramientas (tool calling) de un solo paso en turco, pensado para actuar como subagente en tareas acotadas: leer ficheros, ejecutar comandos de terminal, buscar en el sistema de archivos o recuperar contenido web. No es un modelo de propósito general, sino una pieza de infraestructura para orquestadores de agentes que delegan pasos concretos a un modelo pequeño y barato de ejecutar.

La relevancia del modelo está en su enfoque de destilación: el autor generó 2.320 pares tarea-llamada en turco con un profesor de 180B y los combinó con 1.500 trazas reales de agente y 300 respuestas directas, sumando 4.120 ejemplos. El resultado es un modelo que emite llamadas con formato `<tool_call>{"name": ..., "arguments": {...}}</tool_call>` con una tasa de validez del 77,5% en 200 pasos reservados, frente al 9% de un modelo de dominio sin entrenamiento en herramientas. La licencia Apache-2.0 y la disponibilidad en GGUF lo hacen desplegable en hardware de consumo.

La versión actual es la v11 (1 de diciembre de 2026), que añade 128 sesiones reales de agente validadas en sandbox para enseñar el comportamiento de cierre (terminar, verificar, resumir). El modelo está pensado para ejecutarse con llama.cpp u Ollama, con un contexto de entrenamiento de solo 2.048 tokens y una clara división de responsabilidades: el modelo propone un paso, el orquestador construye el bucle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-4B), ajuste LoRA r=32, α=64 |
| Parametros totales | 4.326.350.848 (4,33B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (longitud de entrenamiento); el ejemplo de llama.cpp usa -c 4096 |
| Tipos de cuantizacion | GGUF Q4_K_M (v11 publicada); QLoRA 4-bit en entrenamiento |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama); safetensors en el repo base |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.5-4B, un transformer decoder-only de 4,33B parámetros, y se ajusta con QLoRA de 4 bits: LoRA con r=32 y α=64, una época, learning rate 6e-5, contexto de 2.048 tokens y packing. El entrenamiento se ejecutó en una única RTX 2080 Ti de 11 GB. La innovación no está en la arquitectura, sino en la estrategia de datos: el autor documenta que las trazas reales de agente no contenían ni un solo ejemplo de `read_file`, por lo que el modelo inventaba el contenido de los ficheros; para corregirlo destiló 2.320 ejemplos turcos con un profesor de 180B (600 `read_file`, 400 `terminal`, 300 `search_files`, 260 `write_file`, 160 `patch`, 150 `web_search`, 100 `browser_navigate` y 350 respuestas directas).

El dataset final combina esos 2.320 ejemplos de destilación con 1.500 trazas de agente reales (eliminando los pasos de escritura de contenido largo) y 300 respuestas directas en turco. El autor probó además dos rondas de DPO (963 y 1.468 pares) y ambas quedaron por debajo del SFT en tasa de llamadas válidas (0,59 y 0,69 frente a 0,76), por lo que descartó la optimización de preferencias y atribuyó la mejora a la calidad y cantidad de datos. La versión v11 incorpora 128 sesiones de agente validadas en sandbox con peso 8× para enseñar el patrón de cierre de tarea.

## Capacidades
- Generación de llamadas a herramienta de un solo paso con el formato `<tool_call>{"name": "...", "arguments": {...}}</tool_call>`.
- Selección correcta de herramienta y de claves de argumento en tareas turcas e inglesas: 49,5% de acierto en nombre de herramienta y 42,5% en claves de argumento sobre 200 pasos reservados.
- Respuesta directa sin herramienta en preguntas de información o explicación.
- Llamada de lectura de fichero ante instrucciones del tipo "lee el fichero X" (comportamiento ausente en versiones anteriores y corregido mediante destilación).
- Comportamiento de cierre aprendido en v11: terminar la tarea, verificarla y resumirla.
- Soporte de tool calling compatible con el endpoint `/v1/chat/completions` de llama.cpp mediante `--jinja`.
- Capacidades multilingües limitadas a turco e inglés.
- No soporta planificación multi-paso: el bucle lo debe construir el ejecutor externo.
- No soporta escritura de ficheros largos: el contenido objetivo por llamada es de unos 400 tokens.

## Casos de uso
- Subagente de lectura de ficheros en un orquestador: el modelo recibe "lee tests/runner.js" y emite la llamada `read_file` con la ruta correcta; el orquestador ejecuta y devuelve el contenido. Es adecuado porque la destilación corrigió específicamente la invención de contenido de ficheros.
- Ejecución de comandos de terminal en pipelines de CI/CD: dado un paso de build o test, el modelo propone la llamada `terminal` con los argumentos; el runner valida y ejecuta. Su tamaño de 4,33B permite tenerlo como servicio local sin coste por token.
- Búsqueda en el sistema de archivos: ante tareas como localizar un fichero por patrón, emite `search_files`; útil en asistentes de desarrollo que necesitan explorar repositorios antes de responder.
- Recuperación web acotada: llamadas a `web_search` y `browser_navigate` para tareas de obtención de contenido, con el orquestador gestionando la paginación y el filtrado.
- Aplicación de parches de código: la herramienta `patch` permite proponer modificaciones puntuales sobre ficheros existentes, integrable en flujos de revisión automática.
- Asistente de atención en turco: para consultas informativas que no requieren herramienta, responde directamente en turco, lo que permite usarlo como capa de clasificación y respuesta en un chatbot de soporte.
- Despliegue en hardware de consumo: con GGUF Q4_K_M cabe en una GPU de 11 GB como la RTX 2080 Ti usada en el entrenamiento, lo que facilita prototipos locales de agentes sin infraestructura cloud.

## Benchmarks y rendimiento
Datos publicados por el autor en la model card. La medición principal es sobre 200 pasos reservados, temperatura 0 y n_predict 400.

| Modelo | tool_call válido | Nombre de herramienta | Claves de argumento |
|---|---|---|---|
| Qwen3.5-4B (base) | no disponible | no disponible | no disponible |
| mixE (modelo de dominio, sin entrenamiento en herramientas) | 0,09 | 0,060 | 0,055 |
| ajan v1 (solo herramientas, 4.961 ejemplos) | 0,57 | 0,425 | 0,365 |
| ajan v2 (equilibrado, 5.500 ejemplos) | 0,53 | 0,360 | 0,305 |
| ajan v3 (SFT) | 0,76 | 0,440 | 0,370 |
| + DPO ronda 1 (963 pares) | 0,59 | 0,400 | 0,340 |
| + DPO ronda 2 (1.468 pares) | 0,69 | 0,410 | 0,340 |
| ajan v4 (destilación, contenido largo) | 0,72 | 0,485 | 0,400 |
| ajan v5 (este modelo) | 0,775 | 0,495 | 0,425 |

Resultados de la versión v11 en las puertas de evaluación del autor:

| Puerta | v9 | v10 | v11 |
|---|---|---|---|
| sandbox (30 tareas, dos muestras independientes) | 20/30 | 18/30 | 27/30 · 27/30 |
| kbench (65 sesiones, dos muestras) | 43 | 42 | 45 · 43 (media 44) |
| paso incorrecto (kbench) | 17 | 18 | 14 · 15 |
| afirmación falsa (kbench) | 1 | 4 | 3 · 3 |

El autor advierte que la superioridad de v11 sobre v9 en kbench no queda demostrada (43-45 frente a 43, con concordancia entre muestras del 70%) y que la puerta de sandbox es la que discrimina. También señala que en v11 la línea de sistema "verifica el cambio y luego resume" perjudica el resultado (27 a 25) y debe omitirse.

## Requisitos de hardware
- VRAM estimada: el fichero GGUF Q4_K_M de 4,33B ocupa aproximadamente 2,7-3 GB; con contexto de 2.048 tokens y overhead de llama.cpp, el consumo se sitúa en torno a 4-5 GB.
- GPU recomendadas: RTX 2080 Ti (11 GB) validada por el autor en entrenamiento; cualquier GPU consumer con 6 GB o más es suficiente para inferencia Q4_K_M (RTX 3060, RTX 4060, RTX 4090). Para mayor throughput, A100 o H100 no son necesarias dado el tamaño.
- Cabe en GPU consumer: sí, en cualquier tarjeta con 6 GB o más; también puede ejecutarse en CPU con llama.cpp, aunque con latencia mayor.
- Opciones de despliegue: llama.cpp (`llama-server -m ... -c 4096 --jinja`), Ollama (el repo incluye `Modelfile` con el system prompt embebido), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles; el autor no publica mediciones de latencia ni tokens por segundo.
- Nota operativa: el system prompt con el formato de herramienta está embebido en el `Modelfile`; si se elimina, el modelo no emite llamadas y escribe bloques de código planos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen35-ajan (este) | 4,33B | 2.048 (entrenamiento) | Tool calling turco de un paso, destilado | Apache-2.0 | GGUF en Hugging Face |
| Qwen3.5-4B (base) | 4,33B | no disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| ajan v3 (SFT del mismo autor) | 4,33B | 2.048 | Tool calling sin destilación | Apache-2.0 | No publicado como release separada en la información disponible |
| mixE (modelo de dominio) | no disponible | no disponible | Dominio sin entrenamiento en herramientas | no disponible | Referenciado solo como baseline |

La comparación con alternativas de la misma categoría (modelos pequeños especializados en tool calling) no está disponible en la información proporcionada; los únicos puntos de comparación publicados son variantes del propio autor y el modelo base.

## Limitaciones y advertencias
- Contexto de solo 2.048 tokens: las salidas de herramienta más largas deben truncarse antes de reinyectarlas.
- Diseñado para un solo paso: no planifica; el orquestador debe implementar el bucle multi-paso.
- 45 de 200 llamadas quedan sin cerrar en la evaluación; 16 de ellas corresponden a pasos de escritura con referencia superior a 1.300 caracteres, irresolubles con un presupuesto de 400 tokens.
- Escritura de ficheros limitada: el contenido por llamada debe caber en unos 400 tokens; los ficheros mayores deben trocearse.
- Riesgo de alucinación en contenido de ficheros si el orquestador no ejecuta realmente la herramienta y confía en la salida del modelo.
- Identidad inconsistente: el modelo puede presentarse con el nombre de la familia base (Qwen3.8); la identidad de producto debe fijarse en el prompt.
- Conocimiento general limitado al nivel de Qwen3.5-4B; el conocimiento de dominio turco procede de la línea `elektor-qwen35`.
- Idiomas: solo turco e inglés; el rendimiento en castellano no está evaluado.
- Dependencia del system prompt embebido: sin él, el modelo no emite llamadas a herramienta.
- En v11, la instrucción de sistema "verifica el cambio y luego resume" degrada el resultado y debe omitirse.
- Licencia Apache-2.0 permite uso comercial, pero requiere mantener el aviso de atribución del modelo base en el fichero `NOTICE`.
- Las cifras de benchmark proceden del propio autor, con muestras pequeñas (30 tareas en sandbox, 65 sesiones en kbench) y concordancia entre muestras del 70%; deben tomarse como orientativas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/onkanat/qwen35-ajan
- Dataset de entrenamiento: https://huggingface.co/datasets/onkanat/qwen35-ajan-veri
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Hermes Agent (Nous Research), usado en la cadena de producción: https://hermes-agent.nousresearch.com
