# petlja/Qwen3-14B-sr-teaching-assistant-lora

## Resumen
`petlja/Qwen3-14B-sr-teaching-assistant-lora` es un adaptador LoRA para el modelo base Qwen3-14B, desarrollado por Petlja en el marco del proyecto TLM4EL de UNICEF. Su objetivo es asistir a docentes de primaria y secundaria en serbio en tareas como explicar contenidos de clase, preparar exámenes y deberes, planificar lecciones, generar ejemplos y adaptar materiales a distintos perfiles de alumnado. El adaptador se entrenó con ejemplos sintéticos derivados de los cursos de informática de Petlja y conserva las trazas de razonamiento generadas por el modelo base cuando se activa el modo de pensamiento de Qwen3.

El repositorio contiene solo los pesos del adaptador (0,3 GB) y los ficheros del tokenizador, no el modelo completo: para usarlo hay que cargar Qwen/Qwen3-14B y aplicar el adaptador con PEFT o vLLM. La licencia es Apache 2.0, igual que el modelo base. Es relevante dentro del ámbito educativo serbio porque demuestra un pipeline de ajuste supervisado (SFT) con LoRA sobre un modelo de 14B, validado con una evaluación comparativa ciega con 27 participantes sobre 55 solicitudes docentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3-14B (Qwen3) |
| Parametros totales | No disponible (adaptador LoRA; rango 16, alpha 32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 40.960 tokens en el ejemplo de vLLM; entrenamiento con secuencias de hasta 16.384 tokens |
| Tipos de cuantizacion | No disponible (heredados del modelo base Qwen3-14B) |
| Idiomas soportados | Serbio (sr) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento
El adaptador se aplica sobre Qwen3-14B, un transformer denso de 14.000 millones de parámetros. La configuración LoRA usa rango 16, alpha 32 y dropout 0,05 sobre los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El ajuste se realizó con TRL mediante SFT con la pérdida calculada únicamente sobre la respuesta (completion), 2 épocas (890 pasos), tamaño de lote efectivo 16, tasa de aprendizaje 1e-4 con programación coseno y 10 % de warmup, y longitud máxima de secuencia de 16.384 tokens. Se empleó 1× NVIDIA H100 NVL durante aproximadamente 9 horas; la pérdida final de entrenamiento fue 0,25.

El conjunto de datos original contenía 7.164 pares prompt–completion; tras descartar 57 ejemplos de más de 16.384 tokens quedaron 7.107 ejemplos de entrenamiento. La composición (antes del filtrado) fue: 4.984 preguntas sobre contenido de lecciones, 582 exámenes, 550 ejemplos, 478 planes de lección, 432 deberes y 138 materiales adaptados. Para cada solicitud, Qwen3-14B generó cuatro respuestas candidatas con traza de razonamiento y respuesta final; GPT-5.4 seleccionó y calificó el mejor par y refinó la respuesta final, manteniendo la traza de razonamiento sin modificar. Se excluyeron dos cursos (`os6_inf_prog` y `gim1_rac_ikt`) del entrenamiento. El ajuste se hizo con el modo de pensamiento de Qwen3 activado; el tokenizador y la plantilla de chat son los de Qwen3-14B.

## Capacidades
- Generación de texto en serbio orientada a tareas docentes: explicación de contenidos, planes de lección, exámenes, deberes y ejemplos.
- Adaptación de materiales didácticos a distintos perfiles de alumnado.
- Modo de pensamiento activable (`enable_thinking=True`), que genera una traza de razonamiento seguida de la respuesta final.
- Sigue la plantilla de chat de Qwen3-14B, por lo que hereda el formato de mensajes de sistema/usuario/asistente.
- Soporte de despliegue con vLLM (adaptadores LoRA y `--reasoning-parser qwen3`) y con Transformers + PEFT.
- Capacidades multilingües: el adaptador está entrenado solo en serbio; el comportamiento en otros idiomas no está documentado.
- Tool calling y uso de agentes: no disponible como capacidad específica del adaptador; depende del modelo base.

## Casos de uso
- Preparación de planes de lección: el docente introduce el material de la lección en el mensaje de sistema y solicita en el de usuario un plan para 45 minutos; el adaptador devuelve un plan estructurado en serbio.
- Generación de exámenes y pruebas: a partir del contenido de una lección, el modelo produce preguntas de evaluación alineadas con el curso, una de las tareas con mayor volumen de datos de entrenamiento (582 ejemplos).
- Redacción de deberes: creación de ejercicios y tareas para casa a partir del material de clase, con ejemplos y enunciados en serbio.
- Explicación de contenidos para el alumnado: el modelo responde preguntas sobre la lección usando el contexto aportado en el mensaje de sistema, útil para resolver dudas en clase o como apoyo en plataformas educativas.
- Adaptación de materiales a distintos niveles: reformulación de explicaciones y ejercicios para alumnado con necesidades diferentes (138 ejemplos de entrenamiento en esta categoría).
- Generación de ejemplos ilustrativos: creación de ejemplos concretos de programación e informática a partir de los cursos de Petlja.
- Integración en plataformas docentes mediante API compatible con OpenAI en vLLM, usando el nombre de modelo `teaching-assistant`.

## Benchmarks y rendimiento
El adaptador se evaluó como **Qwen3-14B-ft** en la evaluación comparativa del proyecto de 2026. En una comparación ciega, 27 participantes ordenaron salidas de cinco modelos sobre 55 solicitudes docentes con seis criterios: precisión, alineación con el curso, idoneidad para el alumnado, terminología de la materia, claridad y naturalidad en serbio, y preferencia práctica. Todos los modelos recibieron el mismo contexto de lección en cada caso.

Resultados cualitativos publicados:
- La variante ajustada obtuvo mayor fuerza estimada de ranking que Qwen3-14B base en los seis criterios.
- Fue el mejor modelo abierto evaluado en claridad y naturalidad del serbio.
- En el ranking global, GPT-5.2 quedó primero, seguido de Qwen3-32B y del Qwen3-14B ajustado.
- Los autores advierten de que son hallazgos descriptivos sobre preferencias de salida, no medidas de corrección absoluta ni de resultados de aprendizaje.

No se han publicado resultados de benchmarks cuantitativos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Qwen3-14B (los pesos del adaptador ocupan 0,3 GB adicionales).
- GPU recomendadas: el entrenamiento se realizó en 1× NVIDIA H100 NVL; para inferencia del modelo base de 14B se requiere una GPU con memoria suficiente para el modelo completo en el tipo de dato elegido (no se especifican cifras).
- Cabe en GPU de consumo: no disponible como dato confirmado; el adaptador en sí es ligero, pero el modelo base de 14B condiciona los requisitos.
- Opciones de despliegue: vLLM con `--enable-lora`, `--lora-modules`, `--max-lora-rank 16`, `--max-model-len 40960` y `--reasoning-parser qwen3`; Transformers + PEFT con `PeftModel.from_pretrained`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la evaluación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-14B-ft (este adaptador) | 14B + LoRA rango 16 | Hasta 40.960 tokens (ejemplo vLLM) | Mejor que Qwen3-14B base en los 6 criterios; mejor abierto en claridad del serbio; tercero global | Apache 2.0 | Hugging Face (adaptador) |
| Qwen3-14B base | 14B | Igual que el base | Inferior al ajustado en los 6 criterios | Apache 2.0 | Hugging Face |
| Qwen3-32B | 32B | No disponible | Segundo en el ranking global | Apache 2.0 | Hugging Face |
| GPT-5.2 | No disponible | No disponible | Primero en el ranking global | Propietaria | API |

## Limitaciones y advertencias
- Los comentarios de los participantes identificaron problemas pendientes en seguimiento de instrucciones, corrección, consistencia interna y adaptación al alumnado.
- La evaluación es descriptiva y basada en preferencias; no mide corrección absoluta ni impacto en el aprendizaje.
- El adaptador está entrenado solo en serbio; su comportamiento en otros idiomas no está documentado.
- Requiere cargar Qwen3-14B además del adaptador; el repositorio no contiene el modelo completo.
- El presupuesto de generación incluye la traza de razonamiento y la respuesta final; si se agota antes de cerrar la etiqueta think, la generación falla (el ejemplo de uso lanza un error si no aparece el marcador de cierre).
- Dos cursos quedaron excluidos del entrenamiento, por lo que puede haber menor cobertura en esos contenidos.
- Riesgo de alucinación y sesgos: no documentado específicamente; aplican los del modelo base.
- Licencia Apache 2.0: permite uso comercial con las condiciones de la licencia; no se documentan restricciones adicionales.

## Enlaces
- Hugging Face: https://huggingface.co/petlja/Qwen3-14B-sr-teaching-assistant-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Petlja: https://petlja.org/
- AI-Assistant-Fine-Tuning: https://github.com/Petlja/AI-Assistant-Fine-Tuning
- AI-Assistant-Task-Data: https://github.com/Petlja/AI-Assistant-Task-Data
- PLCT-AI-Data-Unifier: https://github.com/Petlja/PLCT-AI-Data-Unifier
