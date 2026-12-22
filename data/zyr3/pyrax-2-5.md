# ZYR3/PYRAX-2.5

## Resumen

PYRAX-2.5 es un modelo de lenguaje de tipo decoder-only de aproximadamente 4.000 millones de parámetros desarrollado por ZYR3, especializado en generación y reparación de código Python. Está construido mediante ajuste fino (fine-tuning) sobre Qwen/Qwen3-4B-Instruct-2507, un modelo base de la familia Qwen3 con licencia Apache 2.0, y hereda su arquitectura de transformer causal con 36 capas y un tamaño de ocultación de 2560.

El modelo está orientado a tres tareas concretas: escribir funciones Python a partir de una descripción, localizar y corregir errores —incluidos errores repartidos en varios ficheros— y respetar reglas de formato en las respuestas. Su relevancia radica en que mejora de forma medible a su modelo base en corrección de errores multi-fichero y en seguimiento de instrucciones, sin degradar el rendimiento en matemáticas ni en pruebas de código estándar.

El entrenamiento se realizó con dos adaptadores LoRA (autodestilación con retroalimentación de tests y destilación del modelo base), combinados al 50 % y fusionados en pesos completos en fp16. El modelo se publica en formato `safetensors` y es compatible con la librería `transformers` y con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (arquitectura Qwen3) |
| Parametros totales | ~4B (4.022.468.096 según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16) |
| Idiomas soportados | inglés (prompts en inglés; código principalmente Python) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp16 fusionado) |

Detalles adicionales de arquitectura: 36 capas, tamaño de ocultación 2560. Tamaño del repositorio en el Hub: 8,1 GB.

## Arquitectura y entrenamiento

PYRAX-2.5 es un ajuste fino del modelo base Qwen/Qwen3-4B-Instruct-2507, que emplea una arquitectura de transformer causal decoder-only con 36 capas y dimensión de ocultación de 2560. No es un modelo MoE ni híbrido: todos los parámetros (~4B) están activos en cada paso de inferencia.

El proceso de construcción consistió en entrenar dos adaptadores LoRA a partir del modelo base: uno mediante autodestilación con retroalimentación de tests (self-distillation with test feedback) y otro mediante destilación del modelo base. Ambos adaptadores se combinaron al 50/50 y se fusionaron en pesos completos en fp16. El modelo forma parte de la línea PYRAX, siendo el sucesor de PYRAX-2.1 Pro (un fine-tune de 1,5B sobre Qwen2.5-Coder), aunque PYRAX-2.5 parte de un modelo base nuevo y no se entrena a partir de los pesos de 2.1 Pro. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de código Python a partir de una descripción en lenguaje natural.
- Detección y corrección de errores (bug fixing), incluidos errores distribuidos en varios ficheros de un proyecto.
- Reparación de código con formato de respuesta estructurado (devuelve los ficheros corregidos).
- Seguimiento de instrucciones de formato (evaluado con IFEval e IFBench).
- Razonamiento matemático (evaluado con GSM8K y MATH-500).
- Conversación multi-turno e instrucciones conversacionales.
- Capacidad de razonamiento en modo "thinking" heredada del modelo base Qwen3 (etiquetas think), aunque la model card no detalla su configuración.
- No se documenta soporte de tool calling / function calling, ni de agentes multi-paso, ni capacidades de visión o audio.

## Casos de uso

- Reparación automática de errores en proyectos Python multi-fichero: el modelo recibe todos los ficheros del proyecto y la salida de los tests fallidos, y devuelve los ficheros corregidos. Es el escenario donde el modelo muestra su mayor ventaja frente al base (58,3 % frente a 47,2 % en el sandbox interno de 36 errores).
- Asistente de programación integrado en el IDE: genera funciones Python a partir de descripciones y corrige errores en el código seleccionado, con un rendimiento de 88,4 % en HumanEval y 76,7 % en MBPP.
- Generación de tests y validación de código: el modelo puede escribir código que cumpla reglas de formato estrictas (78,2 % en IFEval prompt-level strict), útil en pipelines de CI/CD que exijan convenciones de estilo.
- Corrección de errores en producción con formato de parche: al devolver ficheros completos corregidos, encaja en flujos de revisión de código y propuestas de pull request automatizadas.
- Tutoría o explicación de código Python: el modelo puede razonar sobre fragmentos de código y proponer correcciones, aprovechando su capacidad matemática (93,9 % en GSM8K, 82,0 % en MATH-500) para problemas algorítmicos.
- Evaluación de calidad de código generado: puede usarse como modelo de referencia para comparar soluciones o detectar regresiones en tareas de reparación de código.
- Prototipado rápido de utilidades Python en entornos de investigación: con ~4B parámetros en fp16, puede desplegarse en una única GPU consumer de gama alta para experimentación local.

## Benchmarks y rendimiento

Todos los resultados son pass@1 con decodificación greedy, una muestra por problema, ejecutados por el autor del modelo con el mismo harness y system prompt. No son cifras oficiales de leaderboard.

Comparativa frente a PYRAX-2.1 Pro y el modelo base:

| Modelo | HumanEvalFix Python | HumanEval | MBPP (sanitized) |
|---|---|---|---|
| PYRAX-2.5 | 62,20 % (102/164) | 88,41 % (145/164) | 76,65 % (197/257) |
| PYRAX-2.1 Pro | 50,61 % (83/164) | 70,73 % (116/164) | 63,81 % (164/257) |
| Qwen3-4B-Instruct-2507 (base) | 61,59 % (101/164) | 88,41 % (145/164) | 75,49 % (194/257) |

Comparativa frente al modelo base (ejecución con vLLM en fp16):

| Area | Benchmark | PYRAX-2.5 | Qwen3-4B-Instruct-2507 |
|---|---|---|---|
| Coding | HumanEval+ (164) | 82,93 % | 82,93 % |
| Coding | MBPP+ (378) | 67,99 % | 67,20 % |
| Coding | LiveCodeBench v6 (175) | 30,86 % | 29,14 % |
| Coding | BigCodeBench-Hard (148) | 20,27 % | 20,27 % |
| Bug fixing | HumanEvalFix Python (164) | 62,20 % | 61,59 % |
| Bug fixing | HumanEvalFix Java (164) | 61,59 % | 62,20 % |
| Bug fixing | Multi-file sandbox (36, interno) | 58,33 % (21/36) | 47,22 % (17/36) |
| Instructions | IFEval (541), prompt-level strict | 78,19 % | 72,83 % |
| Instructions | IFBench (300), prompt-level strict | 30,67 % | 30,33 % |
| Math | GSM8K (1.319) | 93,86 % | 93,63 % |
| Math | MATH-500 (500) | 82,00 % | 82,00 % |

Datos adicionales: LiveCodeBench por dificultad: easy 35/43, medium 14/52, hard 5/80 (base: 35, 14 y 2). IFEval prompt-level loose: 81,89 % (base 76,34 %); instruction-level strict: 85,13 % (81,53 %). IFBench prompt-level loose: 34,33 % (33,00 %). HumanEval+ y MBPP+ sobre sus tests originales: 88,41 % y 79,10 % (base 89,02 % y 78,57 %). En BigCodeBench-Hard, las respuestas de referencia pasan en 132 de 148 tareas; sobre esas 132, ambos modelos obtienen 21,97 %.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 8-9 GB para los pesos (~4B parámetros × 2 bytes) más overhead de activaciones y KV cache.
- En cuantización de 8 bits: ~4-5 GB; en 4 bits: ~2,5-3 GB (estimación, no publicada por el autor).
- GPU recomendadas: A100, H100, L40S para producción; RTX 4090 (24 GB) para inferencia local en fp16 sin problemas.
- Cabe en GPU consumer: sí, en RTX 4090, RTX 3090 (24 GB) y, con cuantización, en GPUs de 8-12 GB.
- Opciones de despliegue: `transformers` (carga estándar con `torch_dtype="auto"` y `device_map="auto"`), vLLM (usado por el autor para la evaluación), text-generation-inference (tag `text-generation-inference` en el Hub) y endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Codigo (HumanEval) | Disponibilidad |
|---|---|---|---|---|---|
| PYRAX-2.5 | ~4B | no disponible | Apache 2.0 | 88,41 % | Hugging Face (ZYR3/PYRAX-2.5) |
| Qwen3-4B-Instruct-2507 (base) | ~4B | no disponible | Apache 2.0 | 88,41 % | Hugging Face (Qwen/Qwen3-4B-Instruct-2507) |
| PYRAX-2.1 Pro | 1,5B | no disponible | no disponible | 70,73 % | Hugging Face (zyr-AGENT/PYRAX-2.1-Pro) |

PYRAX-2.5 mantiene el mismo rendimiento que su base en HumanEval y MBPP, y mejora en corrección multi-fichero (+11,1 puntos) e IFEval (+5,4 puntos). Frente a PYRAX-2.1 Pro, la mejora es de ~18 puntos en HumanEval, ~13 en MBPP y ~12 en HumanEvalFix, a cambio de un modelo base de mayor tamaño (4B frente a 1,5B).

## Limitaciones y advertencias

- El modelo está orientado a prompts en inglés y código principalmente Python; no se documenta soporte multilingüe.
- Los benchmarks son ejecuciones propias del autor, no cifras oficiales de leaderboard; la mayoría de diferencias frente al base están dentro del ruido de una única ejecución greedy (1-3 problemas).
- El "multi-file sandbox" es un test interno del autor (12 proyectos Python con 3 errores cada uno), no SWE-bench; parte de la mejora puede deberse a que el modelo practicó el formato de respuesta durante el entrenamiento.
- En HumanEvalFix Java el modelo base es ligeramente superior (62,20 % frente a 61,59 %, un problema de diferencia).
- La longitud de contexto no está documentada en la información disponible; no se debe asumir la del modelo base sin verificarla.
- Riesgo de alucinación inherente a modelos de ~4B; en tareas de reparación de código conviene validar las soluciones con tests.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y los términos del modelo base Qwen3.
- El modelo tiene 0 descargas y 2 likes en el momento de la consulta; es un modelo reciente con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ZYR3/PYRAX-2.5
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Modelo predecesor (PYRAX-2.1 Pro): https://huggingface.co/zyr-AGENT/PYRAX-2.1-Pro
- Perfil del autor: https://huggingface.co/ZYR3
