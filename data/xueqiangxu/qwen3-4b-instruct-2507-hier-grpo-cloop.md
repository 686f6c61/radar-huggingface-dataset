# XueqiangXu/Qwen3-4B-Instruct-2507-hier-grpo-cloop

## Resumen

Qwen3-4B-Instruct-2507-hier-grpo-cloop es un repositorio de investigación publicado por XueqiangXu que contiene los checkpoints y el código de un bucle de entrenamiento de auto-destilación on-policy (OPSD) aplicado sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. El objetivo es mejorar el rendimiento en razonamiento matemático mediante un generador entrenado con GRPO que redacta problemas con pistas, un estudiante que se entrena durante 50 pasos sobre esos problemas y una renovación periódica de generador, profesor y banco de problemas.

El repositorio no es un modelo único, sino una colección de artefactos de entrenamiento: 15 checkpoints del estudiante (de los pasos 60 a 200), tres generadores de diferentes rondas, dos checkpoints iniciales y el código completo. Todas las ponderaciones están en bf16 y derivan del modelo base de Qwen de 4.000 millones de parámetros, lo que lo hace desplegable en GPUs de consumo con cuantización. Su relevancia es metodológica: documenta cómo evoluciona la precisión en AMC23, AIME24, AIME25 y HMMT25 a lo largo del bucle, con una mejora de la media de precisión de 56,96 % en el paso 50 a 59,78 % en el paso 200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-4B-Instruct-2507 (detalles internos no disponibles) |
| Parametros totales | 4.000 millones (heredados del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (evaluado con hasta 38.912 tokens) |
| Tipos de cuantizacion | Ponderaciones publicadas en bf16; cuantizaciones GGUF/AWQ no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 para las ponderaciones; MIT para el codigo |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-4B-Instruct-2507, sobre el que se aplica un bucle de entrenamiento construido a partir del pipeline OPSE. En cada ronda, un generador se entrena con GRPO para escribir problemas matemáticos con pistas, y el estudiante se entrena durante 50 pasos de auto-destilación on-policy (OPSD) sobre esos problemas. El generador, el profesor y el banco de problemas se renuevan en los pasos 50, 100 y 150 del estudiante. La recompensa del generador es una recompensa GRPO jerárquica cuya utilidad mide en qué grado una actualización de la pérdida recortada de OPSE concuerda con un estudiante futuro extrapolado.

El repositorio documenta explícitamente varias advertencias de metodología: la utilidad no aumentó durante el entrenamiento del generador en las rondas 1 a 3 y no hay ejecución de control con utilidad constante, por lo que la mejora no puede atribuirse a esa recompensa. Una ejecución comparativa con una recompensa de generador anterior alcanzó una media de 59,31 en el paso 200, con una diferencia de 0,46 ± 0,40 respecto a la ejecución principal, inferior a dos errores estándar. Los checkpoints no se seleccionaron sobre un conjunto de validación separado.

## Capacidades

- Generación de texto y razonamiento matemático: los estudiantes están entrenados y evaluados para resolver problemas de competición (AMC23, AIME24, AIME25, HMMT25).
- Generación de problemas y pistas: los checkpoints del generador producen un problema y una pista a partir de una instrucción específica incluida en `code`.
- Modo de respuesta largo: las evaluaciones permiten hasta 38.912 tokens por respuesta.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponibles de forma explícita; el entrenamiento se centra en resolución de problemas matemáticos.
- Capacidades multilingües: no disponibles.
- Capacidades especiales de visión o audio: no disponibles.

## Casos de uso

- Evaluación de métodos de auto-destilación: el repositorio permite reproducir el bucle OPSD y comparar checkpoints intermedios (pasos 60 a 200) para estudiar la dinámica del entrenamiento paso a paso.
- Investigación en recompensas GRPO jerárquicas: los checkpoints del generador y el código de utilidad permiten analizar cómo evoluciona la recompensa y si la extrapolación del estudiante futuro predice la mejora real.
- Resolución de problemas matemáticos de competición: los estudiantes (en especial `student/step_200`, con una media de 59,78 %) pueden desplegarse para resolver problemas tipo AIME, AMC y HMMT con respuestas largas.
- Generación sintética de problemas matemáticos con pistas: los checkpoints del generador escriben problemas y pistas que pueden usarse como datos de entrenamiento adicionales para otros modelos.
- Despliegue en entornos con recursos limitados: al derivar de un modelo de 4.000 millones de parámetros en bf16, un checkpoint individual puede servirse con vLLM o transformers en una sola GPU consumer o de servidor.
- Estudio de la varianza entre ejecuciones y de la selección de checkpoints: el repositorio documenta una única ejecución sin conjunto de validación separado, útil como caso de estudio sobre buenas prácticas experimentales.

## Benchmarks y rendimiento

Precisión (%) con 3 semillas × 16 respuestas por problema, temperatura 0,6, top-p 0,95, top-k 20 y hasta 38.912 tokens.

| Paso | Carpeta | AMC23 | AIME24 | AIME25 | HMMT25 | Media |
|---|---|---|---|---|---|---|
| 50 | `start/step_50` | 86,24 | 62,85 | 48,82 | 29,93 | 56,96 |
| 60 | `student/step_60` | 86,42 | 63,33 | 48,96 | 30,07 | 57,20 |
| 70 | `student/step_70` | 86,35 | 64,31 | 48,26 | 29,44 | 57,09 |
| 80 | `student/step_80` | 86,22 | 62,64 | 48,33 | 29,31 | 56,62 |
| 90 | `student/step_90` | 87,05 | 64,10 | 49,65 | 30,69 | 57,87 |
| 100 | `student/step_100` | 86,42 | 63,61 | 49,58 | 29,51 | 57,28 |
| 110 | `student/step_110` | 87,25 | 64,58 | 49,38 | 30,42 | 57,91 |
| 120 | `student/step_120` | 87,45 | 63,89 | 50,42 | 30,35 | 58,03 |
| 130 | `student/step_130` | 87,55 | 64,58 | 51,46 | 29,65 | 58,31 |
| 140 | `student/step_140` | 88,10 | 64,17 | 50,90 | 31,25 | 58,61 |
| 150 | `student/step_150` | 87,53 | 63,82 | 50,97 | 31,11 | 58,36 |
| 160 | `student/step_160` | 87,88 | 64,86 | 50,49 | 31,25 | 58,62 |
| 170 | `student/step_170` | 87,90 | 64,79 | 51,46 | 30,90 | 58,76 |
| 180 | `student/step_180` | 87,93 | 65,28 | 52,99 | 30,56 | 59,19 |
| 190 | `student/step_190` | 87,50 | 65,07 | 51,46 | 30,76 | 58,70 |
| 200 | `student/step_200` | 88,08 | 65,35 | 54,51 | 31,18 | 59,78 |

No se han publicado resultados de benchmarks frente a modelos externos en la información disponible. El autor indica que la ejecución comparativa con una recompensa de generador anterior obtuvo 59,31 de media en el paso 200 (diferencia de 0,46 ± 0,40).

## Requisitos de hardware

- VRAM estimada: las ponderaciones en bf16 de un modelo de 4.000 millones de parámetros ocupan aproximadamente 8 GB; con la caché KV para contextos de hasta 38.912 tokens, se recomienda al menos 16-24 GB para un despliegue cómodo.
- GPU recomendadas: A100, H100 o L40S para servir con vLLM en producción; RTX 4090 o A6000 para trabajo individual.
- GPU de consumo: cabe en tarjetas con 16 GB o más en bf16 (por ejemplo, RTX 4090, RTX 4080, RTX 5080/5090); con cuantizaciones de menor precisión podría caber en 8-12 GB, aunque la model card no publica cuantizaciones GGUF/AWQ.
- Opciones de despliegue: transformers (`AutoModelForCausalLM` con `torch_dtype="bfloat16"`), vLLM descargando una carpeta concreta del repositorio y sirviéndola como ruta local. Ollama, llama.cpp y TGI no están documentados, aunque deberían ser funcionales si se generan cuantizaciones GGUF o se convierte el formato.
- Latencia y throughput: no disponibles en la información proporcionada.
- Tamaño del repositorio: 216,2 GB, lo que refleja los múltiples checkpoints en bf16; descargar solo una carpeta (`student/step_200`, por ejemplo) reduce drásticamente el espacio requerido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión matemática | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 (base) | 4.000 M | No disponible | No disponible | Apache-2.0 | Hugging Face |
| XueqiangXu/Qwen3-4B-Instruct-2507-hier-grpo-cloop (step_200) | 4.000 M | No disponible | 59,78 % media (AMC23/AIME24/AIME25/HMMT25) | Apache-2.0 | Hugging Face |
| Ejecución comparativa con recompensa de generador anterior (misma base) | 4.000 M | No disponible | 59,31 % media en el paso 200 | Apache-2.0 | No publicada como modelo |

No se dispone de datos para comparar con otros modelos externos de tamaño similar; los benchmarks publicados se centran en la evolución interna del bucle de entrenamiento.

## Limitaciones y advertencias

- Los resultados provienen de una única ejecución de entrenamiento; la variación entre ejecuciones repetidas es desconocida.
- La utilidad de la recompensa GRPO jerárquica no aumentó durante las rondas 1 a 3 y no existe ejecución de control con utilidad constante, por lo que no puede atribuirse la mejora a esa recompensa.
- La diferencia con la ejecución comparativa (0,46 ± 0,40) es inferior a dos errores estándar, lo que no permite concluir superioridad estadística.
- Los checkpoints no se seleccionaron sobre un conjunto de validación separado.
- Las evaluaciones permiten hasta 38.912 tokens por respuesta, por lo que el coste de inferencia puede ser elevado en producción.
- El repositorio incluye checkpoints del generador que requieren la instrucción exacta del directorio `code`; no son modelos generalistas de chat.
- No se documentan sesgos conocidos del modelo base en esta tarjeta; al derivar de Qwen, hereda los sesgos del modelo original.
- La licencia Apache-2.0 permite uso comercial de las ponderaciones; el código está bajo MIT, con dependencias de terceros listadas en `code/NOTICE`, que deben revisarse antes de uso comercial.
- Riesgo de alucinación inherente a cualquier modelo de lenguaje de 4.000 millones de parámetros, no cuantificado en esta tarjeta.

## Enlaces

- Hugging Face: https://huggingface.co/XueqiangXu/Qwen3-4B-Instruct-2507-hier-grpo-cloop
- Código de entrenamiento y evaluación: https://huggingface.co/XueqiangXu/Qwen3-4B-Instruct-2507-hier-grpo-cloop/blob/main/code/README.md
- Repositorio OPSE (referencia del pipeline base): https://github.com/GasolSun36/OPSE
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
