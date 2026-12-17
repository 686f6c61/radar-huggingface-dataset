# Spreadsheet-RL/Spreadsheet-RL-4B

## Resumen

Spreadsheet-RL-4B es un checkpoint de 4.411.424.256 parámetros derivado de `Qwen/Qwen3-4B-Thinking-2507` y post-entrenado mediante aprendizaje por refuerzo con recompensas basadas en resultados (GRPO) para actuar como agente especializado en tareas de hoja de cálculo (Excel). Lo desarrolla el grupo Spreadsheet-RL y se publica bajo licencia Apache-2.0, con fecha de creación en el Hub el 23 de mayo de 2026 y actualización el 17 de diciembre de 2026.

El modelo resuelve la brecha entre un LLM conversacional genérico y un agente operativo dentro de un entorno real de Microsoft Excel: no solo genera fórmulas, sino que interactúa con herramientas nativas de hoja de cálculo, ejecuta código en sandbox y recibe recompensas calculadas por el propio motor de recálculo de Excel. Su relevancia radica en que demuestra que el RL con recompensas ancladas al entorno (en lugar de recompensas basadas en texto) mejora de forma medible el rendimiento en tareas de hoja de cálculo del mundo real, pasando de 12,0 a 23,4 de Pass@1 en SpreadsheetBench.

El modelo está pensado para usarse junto con el arnés de agente y el entorno de herramientas de Spreadsheet-RL (Spreadsheet Gym). Cargarlo como un modelo de chat convencional permite inspeccionarlo, pero no reproduce los resultados del paper sin el conjunto de herramientas y el pipeline de recompensa/evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, base `Qwen/Qwen3-4B-Thinking-2507`) con modo de razonamiento (etiquetas think) |
| Parámetros totales | 4.411.424.256 (4B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (límite de prompt/response en entrenamiento: 4.096 / 27.648 tokens; contexto base de Qwen3-4B-Thinking-2507 no especificado en la información proporcionada) |
| Tipos de cuantización | No disponible en la model card (pesos en safetensors; cuantizaciones GGUF/AWQ/GPTQ no publicadas por el autor) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (tamaño del repo: 8,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B-Thinking-2507`, un transformer denso de 4B parámetros con modo de razonamiento explícito (etiquetas think). Sobre esa base se aplica post-entrenamiento con GRPO (Group Relative Policy Optimization) con regularización KL contra un modelo de referencia congelado. El entrenamiento se ejecuta dentro de Spreadsheet Gym, un entorno multiturno de Microsoft Excel 365 que incluye herramientas nativas de hoja de cálculo, ejecución de código en SandboxFusion y un servicio asíncrono de recálculo y recompensa basado en Excel.

Los datos de entrenamiento son el split de entrenamiento de Spreadsheet-RL: 5.928 tareas de ExcelForum filtradas. La configuración del run de 4B incluye 60 pasos de entrenamiento, límites de prompt/respuesta de 4.096/27.648 tokens, muestreo de rollouts con temperatura 0,6, top-p 0,95 y top-k 20, 64 prompts por paso con 16 rollouts por prompt (1.024 rollouts por paso), hasta 20 turnos de asistente y 20 de usuario, y longitud máxima de respuesta de herramienta de 8.192 tokens. El optimizador es AdamW con learning rate 1e-6, weight decay 0,01, betas (0,9; 0,999) y grad clip 1,0; el coeficiente de KL es 0,001 con KL de baja varianza. El entrenamiento se realizó en 1 nodo con 4 GPU NVIDIA H100 y tardó aproximadamente 40 horas de reloj.

La innovación técnica destacable no está en la arquitectura del modelo (que es la de Qwen3) sino en el diseño del entorno y de la recompensa: las recompensas se calculan recalculando la hoja en Excel real, lo que ancla la señal de RL al resultado observable en la aplicación en lugar de a juicios textuales. El paper se ha aceptado como póster en ICLR 2027.

## Capacidades

- Generación de texto y razonamiento en modo thinking (etiquetas think) heredado de Qwen3-4B-Thinking-2507.
- Manipulación de hojas de cálculo mediante herramientas nativas: creación y edición de celdas, fórmulas, rangos y operaciones propias de Excel.
- Uso de herramientas (tool calling) dentro del arnés de Spreadsheet-RL, con hasta 20 turnos de asistente y 20 de usuario por episodio.
- Ejecución de código en sandbox (SandboxFusion) como parte del bucle de agente.
- Razonamiento multiturno y multi-paso orientado a tareas de hoja de cálculo del mundo real.
- Capacidad multilingüe: limitada al inglés según los metadatos del Hub.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Automatización de tareas repetitivas en Excel: el modelo puede recibir una instrucción en lenguaje natural y ejecutar una secuencia de operaciones sobre celdas, rangos y fórmulas dentro de Spreadsheet Gym, reduciendo el trabajo manual en informes recurrentes.
- Generación y depuración de fórmulas: dado un libro y un objetivo, el agente propone fórmulas, las aplica y verifica el resultado mediante el recálculo real de Excel, lo que permite detectar errores de referencia o de rango antes de entregar.
- Limpieza y normalización de datos tabulares: el agente puede combinar herramientas de hoja de cálculo con ejecución de código en sandbox para transformar columnas, eliminar duplicados o reformatear fechas en libros existentes.
- Evaluación de agentes en entornos realistas: el checkpoint y el dataset asociado sirven como referencia para investigar RL con recompensas ancladas al entorno, comparando Pass@1 en SpreadsheetBench y Domain-Spreadsheet.
- Asistencia en análisis financiero y contable: el modelo puede construir tablas de agregación, aplicar funciones de búsqueda y generar resúmenes numéricos sobre libros existentes, siempre que se integre con el arnés de herramientas.
- Integración en pipelines de automatización de oficina: al ser un modelo de 4B con licencia Apache-2.0 y pesos safetensors, puede desplegarse en infraestructura propia y conectarse a un servicio de Excel para tareas de back-office.
- Investigación en agentes multiturno: el límite de 20 turnos de asistente y 20 de usuario, junto con la longitud máxima de respuesta de herramienta de 8.192 tokens, lo hace adecuado para estudiar planificación y recuperación de errores en entornos con estado.

## Benchmarks y rendimiento

| Benchmark | Base (Qwen3-4B-Thinking-2507) | + Native Harness | + Full Tools | Spreadsheet-RL-4B |
|---|---:|---:|---:|---:|
| SpreadsheetBench Pass@1 | 12,0 | 15,6 | 19,3 | 23,4 |

En Domain-Spreadsheet, Spreadsheet-RL mejora el Pass@1 global de 8,4 a 17,2 sobre 1.660 rollouts de evaluación. No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa para un modelo denso de 4B en safetensors (8,8 GB de repo), la inferencia en fp16 requeriría del orden de 9-10 GB de VRAM, y en cuantizaciones de 4 bits del orden de 3-4 GB; estos valores son estimaciones generales, no datos publicados por el autor.
- GPU recomendadas: el entrenamiento se realizó en 4 NVIDIA H100. Para inferencia no se especifican GPU concretas; un modelo de 4B es desplegable en GPU de gama alta (A100, H100) y, con cuantización, en GPU de consumo.
- Cabe en GPU de consumo: previsiblemente sí con cuantización (por ejemplo, RTX 4090 o GPUs con 8-16 GB), aunque el autor no publica cuantizaciones ni requisitos oficiales.
- Opciones de despliegue: la model card indica `transformers` con `trust_remote_code=True` y `device_map="auto"`; los tags del Hub incluyen `text-generation-inference` y `endpoints_compatible`. No se documentan instrucciones para vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles. El entrenamiento tardó aproximadamente 40 horas en 4 H100 para 60 pasos, pero no se publican métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spreadsheet-RL-4B | 4,41B | No disponible | Agente de hoja de cálculo con RL (GRPO) | Apache-2.0 | Hugging Face (264 descargas, 8 likes en la fecha de la ficha) |
| Qwen/Qwen3-4B-Thinking-2507 | 4B | No disponible en la información proporcionada | LLM general con modo thinking | Apache-2.0 (según el modelo base) | Hugging Face |
| Spreadsheet-RL-8B | No disponible en la información proporcionada | No disponible | Agente de hoja de cálculo con RL (variante 8B) | No disponible en la información proporcionada | Hugging Face (referenciado en la model card) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, salvo la línea base de SpreadsheetBench Pass@1 = 12,0 para Qwen3-4B-Thinking-2507 frente a 23,4 de Spreadsheet-RL-4B.

## Limitaciones y advertencias

- El checkpoint está diseñado para usarse con el arnés de agente y el entorno de herramientas de Spreadsheet-RL; cargarlo como un modelo de chat convencional no reproduce los resultados del paper.
- Idioma: los metadatos del Hub indican únicamente inglés; el rendimiento en otros idiomas no está documentado.
- Longitud de contexto: no se especifica el contexto máximo de inferencia; los límites de 4.096/27.648 tokens corresponden a la configuración de entrenamiento, no necesariamente al contexto desplegable.
- Riesgo de alucinación: no se documenta una evaluación específica de alucinación; como modelo de 4B con razonamiento, puede producir fórmulas o referencias incorrectas que solo se detectan al recalcular en Excel.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-4B-Thinking-2507 y de las herramientas de Excel/SandboxFusion utilizadas en el entorno.
- Dependencia de Microsoft Excel 365 y de un servicio de recálculo asíncrono para el bucle completo de recompensa/evaluación; en producción esto implica infraestructura adicional más allá del propio modelo.
- Número de descargas y likes reducido en el Hub en la fecha de la ficha (264 descargas, 8 likes), lo que indica una adopción todavía limitada.
- No se publican cuantizaciones oficiales ni instrucciones para motores de inferencia alternativos a `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Spreadsheet-RL/Spreadsheet-RL-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Dataset: https://huggingface.co/datasets/Spreadsheet-RL/Spreadsheet-RL
- Modelo 8B: https://huggingface.co/Spreadsheet-RL/Spreadsheet-RL-8B
- Página del proyecto: https://spreadsheet-rl.github.io/
- arXiv: https://arxiv.org/abs/2605.22642
- OpenReview (ICLR 2027): https://openreview.net/forum?id=XXce8BsDpV
- Código: https://github.com/Spreadsheet-RL/Spreadsheet-RL
