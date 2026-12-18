# onkanat/qwen35-ajan

## Resumen

qwen35-ajan es un modelo de lenguaje de 4.000 millones de parámetros derivado de Qwen/Qwen3.5-4B, ajustado mediante LoRA por el usuario onkanat para generar llamadas a herramientas (tool calling) en tareas en turco. Su propósito es actuar como sub-agente ligero en flujos de automatización: leer ficheros, ejecutar comandos en un sandbox y recuperar contenido web, emitiendo llamadas estructuradas en formato `<tool_call>{"name": "...", "arguments": {...}}</tool_call>`.

El modelo se distribuye principalmente en formato GGUF cuantizado (q4_k_m) para su uso con llama.cpp y Ollama, con un repositorio de 11,3 GB que incluye varias versiones (v18 y v27, entre otras). La versión más reciente, v27 (18 de diciembre de 2026), se entrenó sobre 9.280 líneas de datos verificados en contenedor y alcanza un pass@1 de 0,778 y un pass-any de 0,900 en la puerta de evaluación v3 (30 tareas × 3 repeticiones, 14 categorías). El modelo está publicado bajo licencia Apache 2.0 y soporta turco e inglés.

Su relevancia radica en que demuestra un patrón de ajuste muy orientado a evaluación: cada versión se valida contra umbrales predefinidos antes de publicarse, con métricas de robustez como JSON malformado, final vacío y afirmaciones falsas. Es un ejemplo práctico de destilación y ajuste de un modelo pequeño para una tarea concreta de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-4B, ajuste LoRA) |
| Parametros totales | 4B (modelo base Qwen3.5-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ejemplo de uso con `-c 4096`) |
| Tipos de cuantizacion | GGUF q4_k_m (distribuido); otras no disponibles |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ajusta con LoRA para especializarlo en generación de llamadas a herramientas en turco. El entrenamiento se realizó con un conjunto de datos propio (onkanat/qwen35-ajan-veri) que creció desde 6.320 hasta 9.280 líneas en la versión v27. Cada línea de datos fue ejecutada en un contenedor y pasada por un verificador, de modo que las trazas de solución están validadas empíricamente. La v27 añadió 2.960 líneas de habilidades verificadas sobre el conjunto v18, incluyendo la familia `tirnak_kacis` (tareas que fuerzan comillas dobles en los comandos) para corregir la emisión de JSON inválido.

El proceso de ajuste se caracteriza por una disciplina de evaluación estricta: los umbrales de la puerta v3 se fijaron antes del entrenamiento y no se modificaron al ver los resultados. La model card documenta explícitamente que la pérdida de entrenamiento no se usa como métrica de decisión (en v18 la pérdida fue mayor que en v17 pero las puertas mejoraron), sino que las decisiones se toman únicamente con las puertas de tareas. La v18 incorporó 100 trazas de "rompe-bucles" y 200 ejemplos de llamada a función en turco para enseñar al modelo a detenerse tras completar una tarea.

## Capacidades

- Generación de llamadas a herramientas en formato `<tool_call>{"name": "...", "arguments": {...}}</tool_call>` a partir de esquemas `<tools>` en el prompt de sistema.
- Respuesta directa sin herramientas cuando la pregunta no requiere invocación (conocimiento, explicación).
- Llamada de lectura de ficheros (`read_file`) en tareas de fichero.
- Terminación autónoma: tras verificar, escribe una línea de resultado y no repite el comando.
- Tareas multi-paso: el conjunto v27 incluye trazas de solución de 1 a 20 pasos (media de 3,0 pasos en la puerta v3).
- Soporte bilingüe turco-inglés.
- Integración con llama.cpp y Ollama mediante servidor compatible con la API de chat completions.

## Casos de uso

- Automatización de tareas de sistema en sandbox: el modelo ejecuta comandos (disk, permisos, configuración, sqlite, logs, python) y emite la llamada correcta con los argumentos adecuados; en la puerta v3 obtiene 6/6 en disk, izin, json, yapılandırma, sqlite y log.
- Sub-agente en pipelines de agentes: al ser un modelo de 4B, puede actuar como ejecutor de bajo coste para subtareas delegadas por un modelo mayor, con un bucle controlado y techo de pasos (la puerta v3 usa techo de 20 pasos).
- Lectura y análisis de ficheros: ante una instrucción como "lee el fichero X", emite `read_file` con la ruta correcta, lo que permite integrarlo en flujos de inspección de repositorios.
- Automatización de tareas programadas (cron): la puerta de cron (8 tareas × 2) alcanzó 8/16 en v18 y 4/6 en la categoría cron de v3.
- Generación de JSON estructurado para APIs: la v27 logra 0 JSON malformado en la puerta v3, lo que lo hace adecuado para pipelines que consumen la salida como JSON estricto.
- Flujos de trabajo con git y systemd: aunque con rendimiento más limitado (git 3/6, systemd 2/6 en v3), puede usarse como primer nivel de automatización con supervisión humana.
- Atención al cliente o asistente interno en turco: al soportar turco e inglés y responder directamente cuando no hay herramienta, puede gestionar consultas informativas y derivar a herramientas cuando procede.

## Benchmarks y rendimiento

La model card publica resultados de su puerta de evaluación v3 (30 tareas × 3 repeticiones, temperatura 0,7, techo de 20 pasos, 14 categorías):

| Metrica | Umbral | baz35 (base) | v24 | v25 | v26 | v27 |
|---|---:|---:|---:|---:|---:|---:|
| pass@1 | ≥ 0,744 | 0,611 | 0,756 | 0,756 | 0,778 | 0,778 |
| pass-any | ≥ 0,850 | – | 0,867 | 0,867 | 0,867 | 0,900 |
| afirmación falsa | ≤ 6 | – | 8 | 7 | 3 | 4 |
| JSON malformado | ≤ 4 | – | 0 | 1 | 4 | 0 |
| final vacío | ≤ 8 | – | 6 | 8 | 8 | 2 |
| texto | ≥ 7/9 | 7/9 | 8/9 | 7/9 | 6/9 | 5/9 |
| log | ≥ 5/6 | 5/6 | 3/6 | 6/6 | 6/6 | 6/6 |
| cadena | ≥ 6/9 | 6/9 | 5/9 | 6/9 | 7/9 | 7/9 |
| proceso | ≥ 8/9 | 8/9 | 7/9 | 5/9 | 3/9 | 7/9 |

Resultados por categoría en v27 (aprobadas/ejecuciones, prompt clásico, 3 repeticiones): disk 6/6, izin 6/6, json 6/6, yapılandırma 6/6, sqlite 6/6, log 6/6, python 3/3, proceso 7/9, cadena 7/9, cron 4/6, arşiv 3/6, git 3/6, systemd 2/6, texto 5/9.

La model card indica que v27 no supera el umbral completo: 7 de 9 criterios se cumplen y quedan abiertos texto (5/9 frente a ≥ 7/9) y proceso (7/9 frente a ≥ 8/9). Tampoco se cumple la condición de superar 0,778 con p<0,05 emparejada (frente a v26: 2↑ 3↓, p=0,812; frente a baz35: 15↑ 3↓, +16,7 puntos, p=0,004). La última versión que supera los 5/5 umbrales de su propia puerta es v18.

Resultados de v18 (puerta anterior, 30 tareas): sandbox 28/30 en dos muestras independientes, bucle de 12 pasos en 1 tarea, cron 8/16, afirmación falsa 1, 196 tokens por tarea resuelta, JSON malformado 0.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El repositorio ocupa 11,3 GB e incluye múltiples versiones y cuantizaciones; el peso concreto de cada GGUF no se detalla.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; al tratarse de un modelo de 4B cuantizado en q4_k_m, es plausible su ejecución en GPU de consumo, pero no se aporta dato verificado.
- Opciones de despliegue: llama.cpp (`llama-server -m v27/qwen35-ajan-v27-q4_k_m.gguf -c 4096 --jinja`) y Ollama (etiqueta `ollama` en los tags).
- Latencia y throughput: no disponible. La model card reporta 196 tokens por tarea resuelta en v18 y un promedio de 3,0 pasos en v27, pero no tiempos absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen35-ajan (v27) | 4B | no disponible | pass@1 0,778 / pass-any 0,900 (puerta v3 propia) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | pass@1 0,611 en la misma puerta | no disponible en la ficha | Hugging Face |
| Alternativas de 4B para tool calling | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación con datos verificables es frente al modelo base Qwen/Qwen3.5-4B, que obtiene 0,611 de pass@1 en la puerta v3 frente a 0,778 de v27 (+16,7 puntos, p=0,004). No se dispone de datos de benchmarks estándar (MMLU, HumanEval, GSM8K) ni de comparativas con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La v27 no supera el umbral completo de su propia puerta: falla en texto (5/9 frente a ≥ 7/9) y proceso (7/9 frente a ≥ 8/9), y no supera a v26 con significación estadística. La model card la describe como versión experimental con el pass@1 más alto, no como versión que supera la puerta.
- Rendimiento desigual por categoría: systemd (2/6), git (3/6) y arşiv (3/6) son claramente inferiores a disk, json o sqlite (6/6).
- El modelo puede identificarse con el nombre de su familia base (Qwen3.5); si se requiere identidad de producto, debe indicarse en el prompt.
- En tareas multi-paso el ejecutor debe imponer un bucle y un techo de pasos; el modelo no garantiza la terminación por sí solo en todos los casos.
- Limitación en escritura de ficheros largos: el objetivo es contenido que quepa en ~400 tokens por llamada.
- Riesgo de alucinación: la model card reporta 4 "afirmaciones falsas" en la puerta v3; conviene validar las salidas en producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse.
- El recuento de parámetros está marcado como no verificado en la información de Hugging Face; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/onkanat/qwen35-ajan
- Conjunto de datos: onkanat/qwen35-ajan-veri (referenciado en la model card)
- Modelo base: Qwen/Qwen3.5-4B (referenciado en la model card)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
