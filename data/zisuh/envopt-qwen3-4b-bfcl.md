# zisuh/EnvOpt-Qwen3-4B-BFCL

## Resumen

EnvOpt-Qwen3-4B-BFCL es un checkpoint de ajuste fino de Qwen/Qwen3-4B-Instruct-2507 publicado por el usuario zisuh, entrenado con la metodología EnvOpt para la categoría multi-turno de BFCL (Berkeley Function Calling Leaderboard). El modelo parte de un transformer denso de 4.022 millones de parámetros y se centra en la mejora de agentes con uso de herramientas, función de llamada y razonamiento multi-paso.

La metodología EnvOpt evoluciona los entornos de entrenamiento del agente: en cada iteración se analizan las trayectorias del modelo sobre un conjunto de desarrollo, se planifican las capacidades a atacar, se construyen entornos y tareas ejecutables y se entrena con aprendizaje por refuerzo. En esta ejecución se generaron 62 versiones de entorno y 758 tareas de entrenamiento a lo largo de diez iteraciones.

El modelo es relevante como ejemplo de entrenamiento por refuerzo dirigido por entornos para mejorar la fiabilidad de la llamada a funciones en modelos pequeños (4B), una capacidad crítica para integrar LLM en flujos de agentes. La licencia Apache 2.0 y el formato safetensors lo hacen directamente desplegable, aunque el repositorio ocupa 80,5 GB por incluir los nueve checkpoints intermedios y los registros de experimento completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), modelo base Qwen/Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en metadatos; la evaluación usa hasta 24.576 tokens de entrada y 8.192 de salida |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; las cuantizaciones GGUF/AWQ dependen de terceros) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Tamaño del repositorio | 80.5 GB (incluye checkpoints intermedios y logs) |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Pipeline | text-generation |
| Fecha de creación | 2026-12-26 |
| Descargas / likes | 85 / 0 |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 4.022 millones de parámetros derivado de Qwen/Qwen3-4B-Instruct-2507. El ajuste fino se realizó con EnvOpt, un procedimiento iterativo de aprendizaje por refuerzo en el que el entorno de entrenamiento no es fijo: en cada ronda se analizan las trayectorias del checkpoint sobre un conjunto de desarrollo de BFCL multi-turno, se seleccionan las capacidades deficitarias, se planifican y construyen entornos y tareas ejecutables, y se aplica entrenamiento por refuerzo sobre esas tareas. El proceso produjo 62 versiones de entorno y 758 tareas de entrenamiento en diez iteraciones.

La curva de desarrollo muestra una mejora sostenida desde 21,92 % en la iteración 0 hasta 39,25 % en la iteración 10, con un salto intermedio notable en la iteración 5 (30,08 %) y en la 6 (34,17 %). El avance no es monotónico en todas las fases (por ejemplo, cae de 29,33 % en la iteración 1 a 26,83 % en la 2), lo que indica que el refuerzo sobre nuevos entornos puede degradar temporalmente el rendimiento antes de consolidar mejoras. Se conservan los checkpoints de las iteraciones 1 a 9 en `checkpoints/iter_01` a `checkpoints/iter_09`, con la misma estructura que la raíz (iteración 10).

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo base instruct.
- Llamada a funciones (tool calling / function calling) con soporte para herramientas ausentes y parámetros ausentes, dos de las categorías evaluadas en BFCL.
- Razonamiento multi-paso y gestión de contexto largo: la evaluación cubre la categoría específica de contexto largo de BFCL con hasta 24.576 tokens de entrada.
- Comportamiento de agente orientado a entornos ejecutables, entrenado con refuerzo sobre tareas construidas para BFCL.
- Idiomas: no disponible; la model card no enumera idiomas soportados, aunque el modelo base Qwen3-4B-Instruct-2507 está orientado a un uso multilingüe.
- Modo thinking: no disponible en la información proporcionada; no se confirma si el checkpoint conserva las etiquetas think del modelo base.

## Casos de uso

- Atención al cliente automatizada con herramientas: el modelo puede gestionar conversaciones multi-turno y ejecutar llamadas a funciones (búsqueda de pedidos, modificación de reservas) gracias a su entrenamiento específico en BFCL multi-turno y su capacidad de contexto largo en la evaluación.
- Orquestación de agentes en producción: para pipelines donde un agente de 4B decide qué función invocar y con qué parámetros, el ajuste específico en categorías de función ausente y parámetro ausente reduce fallos cuando la herramienta solicitada no existe o faltan argumentos.
- Automatización de tareas con API externas: usar el modelo como planificador de llamadas en flujos de trabajo con varias herramientas registradas, evaluando su comportamiento en contexto largo (hasta 24.576 tokens de entrada según la configuración de evaluación).
- Despliegue en entornos con recursos limitados: al ser un modelo de 4B en safetensors, puede servirse en una única GPU de gama media con cuantización de 8 o 4 bits, útil para prototipos de agentes en local.
- Investigación reproducible en entrenamiento por refuerzo con entornos: los registros completos de cada iteración (`experiment_logs`) y los checkpoints intermedios permiten reproducir la curva de aprendizaje y analizar qué entornos aportaron cada mejora.
- Evaluación comparativa de modelos pequeños para el leaderboard BFCL: el checkpoint puede usarse como referencia de hasta dónde llega un 4B tras diez iteraciones de EnvOpt (40,00 de media en el conjunto de test de 400 tareas).

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de test de BFCL multi-turno (400 tareas, tres repeticiones; temperatura 0, hasta 24.576 tokens de entrada y 8.192 de salida):

| Categoría | Tareas | Media | Repetición 1 | Repetición 2 | Repetición 3 |
|---|---|---|---|---|---|
| Global | 400 | 40.00 | 40.75 | 40.50 | 38.75 |
| Base | 100 | 55.33 | 56.00 | 55.00 | 55.00 |
| Contexto largo | 100 | 42.33 | 41.00 | 43.00 | 43.00 |
| Función ausente | 100 | 30.67 | 31.00 | 34.00 | 27.00 |
| Parámetro ausente | 100 | 31.67 | 35.00 | 30.00 | 30.00 |

Curva de desarrollo (400 tareas, tres evaluaciones por checkpoint):

| Iteración | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Dev (%) | 21.92 | 29.33 | 26.83 | 27.33 | 27.33 | 30.08 | 34.17 | 35.00 | 34.17 | 35.58 | 39.25 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato oficial. Como referencia de tamaño, 4.022 millones de parámetros en BF16 requieren aproximadamente 8 GB solo para pesos; en cuantización de 8 bits, unos 4 GB; en 4 bits, unos 2 a 3 GB, más memoria para el KV cache según la longitud de contexto (la evaluación llega a 24.576 tokens de entrada).
- GPU recomendadas: no disponible. Por tamaño, un modelo de 4B en BF16 es viable en una RTX 4090 (24 GB) o una A100/H100, aunque el repositorio no publica requisitos.
- Compatibilidad con GPU de consumo: previsiblemente sí en GPU con 8 GB o más en cuantización de 8 bits, y en GPUs de 12 GB o más en BF16; no se documenta oficialmente.
- Opciones de despliegue: transformers (librería declarada), con compatibilidad indicada para text-generation-inference y endpoints_compatible. No se documenta soporte de vLLM, llama.cpp u Ollama en el repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No hay datos suficientes para una comparativa numérica, porque la model card solo publica resultados de BFCL multi-turno y no de benchmarks generales, y no se ofrece información sobre alternativas.

| Aspecto | EnvOpt-Qwen3-4B-BFCL | Qwen/Qwen3-4B-Instruct-2507 (base) | Alternativa muilti-turno BFCL |
|---|---|---|---|
| Parámetros | 4,022 M | 4,022 M | no disponible |
| Contexto | no disponible (evaluación con 24.576 de entrada) | no disponible | no disponible |
| Rendimiento BFCL test | 40,00 de media | no publicado | no disponible |
| Licencia | Apache 2.0 | Apache 2.0 (origen) | no disponible |
| Disponibilidad | Hugging Face (85 descargas) | Hugging Face (popular) | no disponible |

## Limitaciones y advertencias

- Riesgo de alucinación en llamadas a funciones: las categorías de función ausente (30,67 de media) y parámetro ausente (31,67) están por debajo de 35 puntos, lo que indica que el modelo aún falla con frecuencia cuando debe detectar herramientas inexistentes o parámetros faltantes.
- Inestabilidad entre repeticiones: la categoría de función ausente varía de 27,00 a 34,00 y la de parámetro ausente de 30,00 a 35,00, pese a usar temperatura 0, lo que sugiere sensibilidad a variaciones mínimas de ejecución.
- Rendimiento global moderado: 40,00 de media en 400 tareas de test, con la categoría base como la mejor (55,33) y las de funciones/parámetros ausentes como las más débiles.
- Idiomas no documentados: aunque el modelo base es multilingüe, no hay información sobre idiomas efectivamente soportados tras el ajuste.
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento generados por el procedimiento EnvOpt.
- Advertencia de uso en producción: el modelo está enfatizado en BFCL multi-turno; no hay evidencia de que mantenga el rendimiento del base en tareas generales de chat, código o razonamiento matemático.
- Tamaño del repositorio: 80,5 GB, dominado por checkpoints intermedios y logs; la descarga completa es pesada y conviene filtrar solo la carpeta raíz si no se necesitan los intermedios.
- Datos no disponibles: no se informa de sesgos conocidos, latencia, requisitos de VRAM ni benchmarks generales, por lo que debe validarse en el entorno de destino antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/zisuh/EnvOpt-Qwen3-4B-BFCL
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Registros de experimento: carpeta `experiment_logs/` del repositorio (includes `experiment_logs/readme.md`)
- Checkpoints intermedios: carpetas `checkpoints/iter_01` a `checkpoints/iter_09` del repositorio
- Paper de EnvOpt: no disponible
- Blog o documentación del autor: no disponible
- Demos: no disponible
