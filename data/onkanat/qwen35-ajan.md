# onkanat/qwen35-ajan

## Resumen
qwen35-ajan es un ajuste fino (fine-tuning) en turco del modelo Qwen/Qwen3.5-4B, desarrollado por el usuario onkanat, orientado específicamente a la generación de llamadas a herramientas (tool calling) en tareas agenticas. El modelo está pensado para actuar como sub-agente en operaciones ligeras como lectura de ficheros, ejecución de comandos y recuperación de contenido web, manteniendo el coste computacional propio de un modelo de 4B parámetros. Se distribuye en formato GGUF cuantizado y es compatible con llama.cpp y Ollama.

El proyecto se encuentra en iteración experimental activa: el autor publica versiones numeradas (v18, v27, v29) con registros detallados de evaluación. La versión v29, publicada el 28 de diciembre de 2026, alcanza un pass@1 de 0,822 en su batería interna de evaluación, la cifra más alta hasta la fecha, aunque el propio autor indica que dicha versión no supera todos sus umbrales de aceptación definidos a priori.

La relevancia radica en dos factores: por un lado, el modelo demuestra que un ajuste LoRA sobre una base de 4B puede especializarse en comportamientos agenticos con una fiabilidad razonable en un idioma poco representado como el turco; por otro, la documentación del autor aporta un ejemplo de metodología reproducible de evaluación con umbrales fijados antes del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B, según modelo base declarado) |
| Parametros totales | no disponible (el recuento de parámetros del repo figura sin verificar) |
| Parametros activos | no aplica (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (única cuantización publicada en las versiones referenciadas) |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B como base y se ajusta mediante LoRA para la generación de tool calls y trayectorias agenticas en turco. Según la model card, los datos de entrenamiento provienen del dataset onkanat/qwen35-ajan-veri, con un volumen que evoluciona entre versiones: 6.320 líneas en el ciclo inicial, 9.280 líneas en v27, 10.623 líneas en v29 tras eliminar y reequilibrar la partición 07 (state.db).

La innovación técnica documentada se centra en el equilibrio del conjunto de datos para controlar la conducta de parada y la emisión de JSON válido. En v29, la única variable modificada respecto a la versión no publicada v28 fue la ventana de "siguiente paso" (reducida de 9 a 2 por traza) y la generación de filas de cierre (detección de fin de tarea) en todas las trazas, con un mínimo de 12 caracteres. Este cambio único llevó la media de pasos de 7,4 a 4,0, redujo las ejecuciones cortadas por límite de 20 pasos de 22 a 5 y eliminó por completo el JSON malformado (de 2 a 0). No se documenta explícitamente el uso de RLHF o DPO; el proceso descrito es supervisado a partir de trazas verificadas.

El autor documenta un hallazgo relevante: el fallo de JSON inválido en v26 se debía a que el modelo escribía comillas dobles sin escapar dentro de comandos shell entre comillas simples. Se corrigió incorporando la familia de tareas "tirnak_kacis" (comandos que fuerzan comillas dobles) al conjunto de entrenamiento.

## Capacidades
- Ejecución agentica multi-paso: el modelo planifica y ejecuta secuencias de acciones sobre herramientas (lectura de ficheros, ejecución de comandos, peticiones web).
- Tool calling / function calling con salida en JSON verificable: en v29 se registra un 0% de JSON malformado sobre la batería de evaluación.
- Comportamiento de parada controlado: capacidad de cerrar la tarea y emitir una respuesta final cuando el objetivo está cumplido, evaluada explícitamente con métricas de pasos medios y trazas cortadas.
- Conocimiento de comandos y utilidades de administración de sistemas: las categorías evaluadas incluyen sqlite, json, ssh, disk, log, configuración, cron, systemd, git, archivos comprimidos, python y pipelines de proceso.
- Capacidad multilingüe: turco como idioma principal y inglés como secundario, según los metadatos del repositorio.
- Razonamiento encadenado de tareas ("zincir"): evaluado en la categoría de cadenas, con 6/9 en v29.
- Compatibilidad con endpoints (tag "endpoints_compatible") y con el ecosistema llama.cpp y Ollama.

## Casos de uso
- Automatización de tareas de administración en contenedores: el modelo puede recibir un objetivo, inspeccionar directorios y ejecutar comandos de disco, permisos y procesos; la categoría "disco" y "permisos" obtiene 6/6 en la evaluación del autor sobre v27-v29.
- Gestión de tareas programadas (cron): analizar y crear entradas de cron mediante tool calling, una de las categorías documentadas donde v29 logra 6/6.
- Manipulación y consulta de bases de datos SQLite: escribir y ejecutar consultas para responder a preguntas sobre una base existente; la categoría sqlite registra 6/6.
- Operaciones sobre servicios systemd: consultar el estado de unidades y reiniciar o configurar servicios; la batería evalúa esta categoría con 3/6.
- Gestión de repositorios git: ejecutar comandos de estado, commit y rama dentro de un flujo agéntico; la categoría git obtiene 4/6 en v29.
- Recolección de contenido web: el autor menciona explícitamente "web'den içerik çekme" (recuperar contenido web) como uno de los trabajos previstos para este sub-agente.
- Automatización de tareas simples de Python: ejecutar scripts cortos y validar su salida; la categoría python evalúa 2/3 en v29.
- Ejecución de flujos encadenados con límite de pasos: útil para pipelines donde se requiere un número acotado de llamadas; la media de pasos en v29 es 4,0 con 5/30 ejecuciones cortadas por el límite de 20.

## Benchmarks y rendimiento
La model card documenta únicamente evaluaciones propias del autor sobre dos baterías ("Kapı v3" y "v29"), no benchmarks estándar como MMLU, HumanEval o GSM8K.

Resultados de la batería "Kapı v3" (30 tareas × 3 repeticiones, temperatura 0,7, límite de 20 pasos, 14 categorías) para versiones representativas:

| Métrica | Umbral | baz35 | v27 | v28 (no publicado) | v29 |
|---|---:|---:|---:|---:|---:|
| pass@1 | ≥ 0,778 | 0,611 | 0,778 | 0,778 | **0,822** [0,744–0,900] |
| pass-any | ≥ 0,900 | — | 0,900 | 0,900 | **0,933** |
| Media de pasos | ≤ 4,0 | — | 3,0 | 7,4 | 4,0 |
| Cortadas a 20 pasos | ≤ 5 | — | 2 | 22 | 5 |
| Final vacío | ≤ 5 | — | 2 | 23 | 5 |
| JSON malformado | 0 | — | 0 | 2 | 0 |
| Salida de texto | ≥ 7/9 | 7/9 | 5/9 | 4/9 | 7/9 |
| Proceso | ≥ 8/9 | 8/9 | 7/9 | 8/9 | 7/9 |
| Sandbox (dos muestras) | ≥ 28/30 | — | 28/30 | 26/30 | 26/30 · 26/30 |
| Cron (8 tareas × 2) | ≥ 8/16 | — | 8/16 | 6/16 | 6/16 |
| Bucle de 12 pasos | ≤ 1 tarea | — | 4 | 8 | 3 · 4 |
| pass@1 con formato PA | ≥ 0,800 | — | 0,800 | 0,722 | 0,789 |

El propio autor concluye que v29 cumple 8 de 12 umbrales y no supera la puerta de aceptación; los cuatro umbrales abiertos son sandbox (26/30 frente a 28), bucle de 12 pasos (3-4 frente a ≤1), cron (6/16 frente a 8) y PA (0,789 frente a 0,800).

Desglose por categoría en v29 (aprobadas/ejecuciones, 3 repeticiones): sqlite 6/6, json 6/6, ssh 6/6, disk 6/6, log 6/6, configuración 6/6, cron 6/6, texto 7/9, proceso 7/9, cadena 6/9, git 4/6, archivo 3/6, systemd 3/6, python 2/3.

En la evaluación comparada del autor (batería Kapı v3), la base sin ajustar (baz35) obtiene pass@1 de 0,611 frente a 0,822 en v29.

## Requisitos de hardware
- VRAM para inferencia: no disponible de forma explícita. El único fichero publicado es Q4_K_M; por el tamaño del modelo base de 4B, la inferencia en Q4_K_M cabe por debajo de 4 GB de peso, pero el autor no publica mediciones de VRAM.
- GPU recomendadas: no disponible. Al ser un 4B cuantizado en Q4_K_M, es ejecutable en GPU de consumo (RTX 3060, 4060, 4090, etc.) siempre que la implementación albelgue la ventana de contexto deseada; el tamaño del repositorio (14,1 GB) indica que contiene varias versiones y cuantizaciones.
- Opciones de despliegue: llama.cpp y Ollama (explícitos en los tags y en los nombres de fichero GGUF), además de "endpoints_compatible" en Hugging Face.
- Latencia y throughput: no disponible.
- Nota: las trayectorias observadas en evaluación muestran media de 4,0 pasos y hasta 20 en el límite, lo que implica que el modelo puede ejecutar múltiples inferencias consecutivas por tarea; el consumo total dependerá del uso real.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen35-ajan (este) | no disponible (base 4B) | no disponible | Apache 2.0 | GGUF en Hugging Face, llama.cpp, Ollama |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | no disponible en el material facilitado | Hugging Face |
| Modelos agenticos turcos comparables | no disponible | no disponible | no disponible | no disponible |

Único punto de comparación documentado por el autor: la base sin ajuste (baz35) obtiene pass@1 0,611 frente a 0,822 en v29 en la misma batería de evaluación, lo que se traduce en +16,7 puntos (p=0,004 según el autor, con 15 mejoras y 3 regresiones). No se han identificado en la información disponible otros modelos turcos especializados en tool calling para comparar.

## Limitaciones y advertencias
- El autor declara explícitamente que v29 no supera su propio umbral de aceptación: falla sandbox (26/30 frente a 28), bucle de 12 pasos (3-4 frente a ≤1), cron (6/16 frente a 8) y formato PA (0,789 frente a 0,800). La última versión que superó los 5/5 umbrales fue v18.
- Cuatro categorías muestran fallos recurrentes: archivo comprimido (3/6), systemd (3/6), git (4/6) y cadena (6/9). No se recomienda su uso sin validación humana en esos dominios.
- Riesgo de "afirmaciones falsas" (sahte iddia): la métrica de v29 es de 6 sobre 30 tareas, lo que indica que en un 20% de los casos el modelo puede declarar ejecuciones no realizadas o resultados incorrectos. Es una limitación relevante para uso en producción sin comprobación posterior.
- Riesgo de bucles: el autor documenta que en versiones anteriores un 4/30 a 8/30 de tareas no cerraban y repetían acciones; en v29 el bucle de 12 pasos se activa en 3-4 tareas, todavía por encima del umbral.
- Finales vacíos en 5 casos de 30: el modelo puede terminar sin emitir respuesta final al usuario.
- Cobertura lingüística: aunque se declara turco e inglés, toda la evaluación documentada se centra en el turco; no hay datos específicos de rendimiento en inglés.
- Compatibilidades constatadas únicamente con llama.cpp y Ollama (formato GGUF); no se publica soporte para vLLM, TGI ni pesos safetensors.
- La cuantización disponible es Q4_K_M; no se publicación versiones en FP16, BF16 ni Q8_0 en la información facilitada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe revisarse por separado.
- El repositorio aloja versiones divergentes (v18 fue la última que superó todos los umbrales del autor, v29 la de mayor pass@1); para uso en producción debe elegirse una versión concreta y validarla en la carga objetivo.

## Enlaces
- Hugging Face: https://huggingface.co/onkanat/qwen35-ajan
- Dataset asociado: https://huggingface.co/datasets/onkanat/qwen35-ajan-veri
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Ficheros de versión v29: `v29/qwen35-ajan-v29-q4_k_m.gguf` (md5 ccf38a87b6a7a770a7b2e310f842b73f)
- Ficheros de versión v27: `v27/qwen35-ajan-v27-q4_k_m.gguf` (md5 32287e24e4069f7b4a5d6609e84820cb)
- Ficheros de versión v18: `v18/qwen35-ajan-v18-q4_k_m.gguf` (md5 37934d7690da37d67a90f8162432fb05)
- No se han publicado papers, blogs ni demos adicionales en la información disponible.
