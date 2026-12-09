# telvenes/qwen4-35b-a3b-bokmal-lora

## Resumen

El modelo `telvenes/qwen4-35b-a3b-bokmal-lora` es un adaptador LoRA de rango 16 desarrollado por el usuario telvenes sobre el modelo base Qwen/Qwen4-35B-A3B. Su objetivo es mejorar el rendimiento del modelo en noruego bokmål, reduciendo la aparición de palabras en inglés intercaladas, la generación de pseudo-palabras y la deriva hacia nynorsk o danés en las respuestas. Es un proyecto de carácter personal (hobby) que aborda un problema concreto y bien documentado: la baja calidad del noruego generado por modelos multilingües de gran tamano.

El adaptador no modifica `lm_head` y se entrena con SFT más un término SimPO sobre pares de preferencia. Según la model card, en una comparación ciega de 40 tareas en bokmål, la puntuación media pasó de 2,38 a 3,40 sobre 5, y los duelos ganados por el adaptador fueron 27 frente a 2 del modelo base (11 empates). El adaptador está pensado para combinarse con el Multilingual-Fix-LoRA de LPFchan, que corrige la aparición de caracteres chinos en respuestas noruegas.

El modelo base Qwen4-35B-A3B es una arquitectura MoE (mezcla de expertos) de 35 mil millones de parámetros totales y 3 mil millones activos, según la nomenclatura del identificador, con soporte multilingüe y capacidades de visión y tool calling. La licencia del adaptador es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre modelo base MoE Qwen4-35B-A3B |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base es 35B-A3B) |
| Parametros activos | 3B (heredado del modelo base, segun nomenclatura A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors BF16) |
| Idiomas soportados | Noruego bokmål (no, nb); hereda el multilingueismo del modelo base |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre las capas de atención, atención lineal (linear-attention) y expertos compartidos (shared-expert) del modelo base Qwen4-35B-A3B. No modifica la cabeza de salida (`lm_head`), lo que permite combinarlo con otros adaptadores que sí operen sobre esa capa. El entrenamiento se realizó en BF16 sobre una única GPU H200 durante aproximadamente 85 minutos, con SFT más un término SimPO sobre pares de preferencia.

Los datos de entrenamiento principales provienen del dataset `telvenes/bokmal-sft`, compuesto por tareas de corrección y escritura basadas en Wikipedia, preguntas y respuestas ancladas de NorQuAD y ejemplos de "no lo sé" derivados de hechos de Wikidata. Además, se utilizaron textos corregidos de estudiantes de `ltg/ask-gec` (CC-BY-4.0), pares de preferencia contra errores léxicos sobre prompts de EuroMultiSynth (Apache-2.0) y unas 400 filas sintéticas con tareas estructuradas (extracción JSON, moderación, tool calling) para evitar el olvido catastrófico de esas capacidades. La model card documenta explícitamente las lecciones aprendidas, como no entrenar sobre el propio noruego generado por el modelo, evitar tareas de corrección sin errores reales y comparar siempre de forma ciega el modelo base contra el candidato.

## Capacidades

- Generación de texto en noruego bokmål con menor tasa de palabras en inglés intercaladas (de 17 de 40 respuestas a 4 de 40 en la evaluación ciega).
- Reducción de pseudo-palabras y errores graves de lenguaje (colapso total del 22,5 % al 7,5 %).
- Mantenimiento de capacidades de agente: tool calling, extracción de JSON de recibos y facturas, y moderación, sin degradación según la model card.
- Razonamiento matemático preservado: GSM8K de 0,97 según la información proporcionada.
- Comprensión de imágenes preservada (heredada del modelo base).
- Capacidad de responder "no lo sé" ante preguntas factuales, entrenada explícitamente para reducir alucinaciones.
- Soporte multilingüe heredado del modelo base, aunque el adaptador está especializado en bokmål.
- Compatible con el Multilingual-Fix-LoRA de LPFchan para eliminar la aparición de caracteres chinos en respuestas noruegas.

## Casos de uso

- Atención al cliente en noruego: el adaptador reduce la mezcla de inglés y la deriva hacia nynorsk, lo que permite gestionar conversaciones multi-turno en bokmål con mayor coherencia lingüística.
- Generación de correos electrónicos profesionales: la model card evalúa tareas de e-mail y el adaptador muestra una mejora sustancial en la calidad percibida (puntuación media de 3,40 frente a 2,38).
- Traducción y adaptación de contenido al bokmål: útil para localizar documentación o materiales que requieran noruego estándar, con menor riesgo de interpolaciones en inglés.
- Resumen de documentos en noruego: el adaptador mantiene la capacidad de síntesis del modelo base y mejora la fluidez del texto generado.
- Extracción estructurada de datos (JSON) de facturas y recibos: la model card confirma que no hay regresión en tareas de tool calling y extracción JSON, por lo que puede integrarse en pipelines de automatización documental.
- Moderación de contenido en noruego: se mantiene la capacidad de moderación según las pruebas de regresión del autor.
- Asistencia educativa en bokmål: el adaptador se entrenó con textos corregidos de estudiantes y tareas de escritura, lo que lo hace adecuado para herramientas de corrección y mejora de redacción.
- Despliegue en entornos con recursos limitados: al ser un adaptador LoRA sobre un MoE de 3B activos, el coste de inferencia es menor que el de un modelo denso de 35B.

## Benchmarks y rendimiento

| Metrica | Modelo base (con Multilingual-Fix) | Con adaptador |
|---|---|---|
| Puntuacion media (1-5) en 40 tareas bokmål | 2,38 | 3,40 |
| Respuestas buenas (4-5) | 15 % | 55 % |
| Colapso total (puntuacion 1) | 22,5 % | 7,5 % |
| Duelos ganados | 2 | 27 (11 empates) |
| Respuestas con palabras en ingles intercaladas | 17 de 40 | 4 de 40 |
| Errores de genero gramatical (en/et) | ~9 de 40 | ~12 de 40 |
| Preguntas en bokmål respondidas en nynorsk (25 pruebas con system prompt) | 0 de 25 | 3 de 25 |
| GSM8K | 0,97 | 0,97 (sin degradacion) |

## Requisitos de hardware

- El adaptador LoRA en sí ocupa aproximadamente 0,1 GB en safetensors, por lo que el requisito real depende del modelo base Qwen4-35B-A3B.
- Al ser un MoE con 3B parámetros activos, la inferencia es más ligera que un modelo denso de 35B, pero los pesos totales (35B) requieren VRAM considerable.
- VRAM estimada para el modelo base en BF16: no disponible en la información proporcionada; para un modelo de 35B en BF16 se necesitarían del orden de 70 GB, aunque no se confirma en la documentación.
- GPU recomendadas: H200 (utilizada para el entrenamiento), A100 80GB, H100. Para cuantizaciones de 4 bits podría caber en GPUs consumer de gama alta como RTX 4090 (24 GB) si el modelo base lo permite, aunque no se confirma.
- Opciones de despliegue: PEFT (carga del adaptador sobre el modelo base), vLLM, TGI y llama.cpp si el modelo base dispone de conversión GGUF. No se especifica en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| telvenes/qwen4-35b-a3b-bokmal-lora | LoRA rango 16 sobre 35B-A3B | No disponible | Apache 2.0 | Especialización en bokmål |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | No disponible | No disponible | Modelo multilingüe general |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA sobre 35B-A3B | No disponible | Apache 2.0 | Corrección de deriva lingüística (caracteres chinos) |
| NorQuAD / modelos noruegos especializados | No disponible | No disponible | No disponible | QA en noruego |

No se dispone de datos de benchmarks comparativos con otros adaptadores noruegos en la información proporcionada.

## Limitaciones y advertencias

- Los errores de género gramatical (en/et) no se han corregido e incluso aumentan ligeramente (de ~9 a ~12 de 40), aunque quedan enmascarados por la reducción de errores más graves.
- Persisten palabras en inglés intercaladas, aunque con menor frecuencia (4 de 40 frente a 17 de 40).
- Se observa una ligera mayor deriva hacia nynorsk en comparación con el modelo base (3 de 25 frente a 0 de 25 con system prompt).
- El conocimiento cultural y geográfico noruego no ha mejorado; ambos modelos inventan topónimos.
- El adaptador está entrenado sobre bokmål y no debe esperarse un rendimiento equivalente en nynorsk u otros idiomas.
- Es un proyecto de hobby sin garantías de soporte ni actualizaciones regulares.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener sus propias restricciones que deben verificarse.
- Requiere combinarse con el Multilingual-Fix-LoRA para obtener los resultados reportados; sin él, pueden aparecer caracteres chinos en respuestas noruegas.
- El adaptador no modifica `lm_head`, por lo que no corrige problemas derivados de esa capa.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/telvenes/qwen4-35b-a3b-bokmal-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Multilingual-Fix-LoRA: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Dataset de entrenamiento: https://huggingface.co/datasets/telvenes/bokmal-sft
- Dataset de textos corregidos: https://huggingface.co/datasets/ltg/ask-gec
- Dataset NorQuAD: no disponible como enlace directo en la información proporcionada
- Modelo combinado futuro: https://huggingface.co/telvenes/qwen4-35b-a3b-bokmal (anunciado, no disponible aún)
