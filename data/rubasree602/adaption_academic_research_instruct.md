# rubasree602/adaption_academic_research_instruct

## Resumen

`adaption_academic_research_instruct` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `google/gemma-3-4b-pt`, un transformer decoder-only de 4.000 millones de parámetros desarrollado por Google. Lo publica el usuario `rubasree602` utilizando AutoScientist de Adaption Labs, una plataforma de entrenamiento automatizado que selecciona y adapta datos de instrucción para ajuste supervisado.

El adaptador está especializado en tareas de investigación académica: el 76% de los datos de entrenamiento pertenece al dominio científico, seguido de educación académica (10%), tecnología (10%) y escritura-edición-comunicación (4%). El conjunto de datos consta de únicamente 808 filas, por lo que se trata de un ajuste ligero orientado a mejorar la generación de respuestas instruccionales en el ámbito científico más que a un modelo generalista.

Su relevancia es limitada pero ilustrativa: muestra el flujo típico de adaptación de un modelo base de 4B mediante LoRA de rango 32 con pesos guardados en FP32, y sirve como ejemplo de cómo un adaptador pequeño (0,3 GB) puede modificar el comportamiento de un modelo fundacional sin necesidad de reentrenarlo por completo. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se ha publicado información sobre benchmarks estandarizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Gemma 3 4B PT); adaptador LoRA sobre proyecciones de atención y MLP |
| Parametros totales | No disponible (el adaptador LoRA tiene rango 32; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (depende del modelo base Gemma 3 4B) |
| Tipos de cuantizacion | No disponible; el adaptador se guarda en FP32 (los pesos LoRA entrenables se mantienen como master weights en FP32) |
| Idiomas soportados | Inglés (en) |
| Licencia | other (hereda las restricciones del modelo base Gemma 3) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); librería `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-4b-pt`, un transformer decoder-only de 4B parámetros. El entrenamiento se realizó con SFT (supervised fine-tuning) en precisión mixta BF16, manteniendo los pesos entrenables LoRA como master weights en FP32 y guardando el adaptador directamente en FP32 sin cuantización. La configuración LoRA emplea rango 32, alpha 64, dropout 0, y módulos entrenables `k_proj, up_proj, o_proj, q_proj, down_proj, v_proj, gate_proj`.

Los hiperparámetros de entrenamiento incluyen 3 épocas, learning rate 5e-5, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, weight decay 0,01, max_grad_norm 1 y `train_on_inputs: false`. Se realizaron 5 evaluaciones durante el entrenamiento. El conjunto de datos contiene 808 filas con formato de instrucción y la siguiente distribución por dominio: science 76%, academic-education 10%, technology 10%, writing-editing-communication 4%. No se menciona el uso de RLHF ni DPO; el método es exclusivamente SFT.

## Capacidades

- Generación de texto instruccional en inglés, orientada a consultas de investigación académica y científica.
- Respuestas a instrucciones en formato `### Instruction: ... ### Response:` (el modelo base no tiene chat template; el adaptador se entrenó con texto plano en ese marco).
- Razonamiento y explicación de conceptos científicos, dado el peso del dominio science en los datos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; el modelo base es de texto (`gemma3_text`).

## Casos de uso

- Asistencia en redacción de respuestas a preguntas científicas: el adaptador puede generar explicaciones estructuradas sobre conceptos de ciencia gracias al 76% de datos de dominio científico en el entrenamiento.
- Apoyo a la revisión de literatura académica: el modelo puede resumir o reformular fragmentos de artículos cuando se le presenta una instrucción en el formato entrenado.
- Generación de borradores de respuestas para foros o plataformas de preguntas científicas: útil como primer borrador que un investigador revisa y edita.
- Tutoría básica en educación académica: el 10% de datos de academic-education permite respuestas orientadas a explicaciones didácticas.
- Prototipado de asistentes de investigación: como adaptador ligero (0,3 GB) se puede cargar sobre el modelo base para experimentar con ajuste de dominio sin reentrenar.
- Experimentación en pipelines de fine-tuning con PEFT: sirve como referencia reproducible de configuración LoRA (r=32, alpha=64) y flujo de merge con `merge_and_unload()`.
- Evaluación comparativa de adaptadores: útil para medir el efecto de un ajuste SFT ligero frente al modelo base en tareas de dominio científico.

## Benchmarks y rendimiento

La model card reporta únicamente una métrica de win rate frente al modelo base en el dominio science:

| Dominio | Win rate vs. modelo base |
| --- | --- |
| science | 60% |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El win rate del 60% en science indica una mejora modesta pero positiva frente al modelo base en ese dominio, sin datos sobre generalización a otros dominios.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa 0,3 GB; el modelo base Gemma 3 4B en BF16 requiere aproximadamente 8-9 GB de VRAM, y en cuantización de 4 bits alrededor de 3-4 GB (estimación basada en el tamaño del modelo base, no en datos publicados del adaptador).
- GPU recomendadas: A100, H100 o L40S para inferencia en BF16; RTX 4090 (24 GB) puede alojar el modelo base en BF16 con margen.
- Cabe en GPU consumer: sí, en RTX 3090/4090 (24 GB) en BF16; en GPUs de 8-12 GB sería necesario cuantizar el modelo base.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado en la model card con `PeftModel.from_pretrained(...).merge_and_unload()`); compatible con `accelerate` para `device_map="auto"`. No se documentan opciones con vLLM, llama.cpp, Ollama o TGI para este adaptador concreto.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada. Como referencia estructural, el adaptador se apoya en Gemma 3 4B PT, pero no se han publicado métricas que permitan compararlo con otros adaptadores LoRA o modelos de 4B de la misma categoría.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_academic_research_instruct (adaptador sobre Gemma 3 4B) | 4B (base) + LoRA r=32 | No disponible | Win rate 60% en science vs. base | other | Hugging Face (0 descargas) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al heredar el modelo base Gemma 3 4B, arrastra los sesgos del corpus de entrenamiento de Google, no evaluados en la model card.
- Riesgo de alucinación: presente como en cualquier modelo de 4B; el ajuste con solo 808 filas no reduce necesariamente las alucinaciones en dominios fuera de science.
- Limitaciones de contexto o idioma: el adaptador está entrenado únicamente en inglés; no se documenta la longitud de contexto efectiva del adaptador (depende del modelo base).
- Restricciones de licencia: la licencia es `other`, heredando las condiciones de Gemma 3; es necesario revisar los términos de uso de Gemma 3 antes de cualquier uso comercial.
- Caveat para producción: el modelo base no tiene chat template y el adaptador se entrenó con el formato `### Instruction: ... ### Response:`; usar otro formato puede degradar el rendimiento. El conjunto de datos es muy pequeño (808 filas) y el repositorio no tiene descargas ni validación comunitaria, por lo que no se recomienda su uso en producción sin evaluación propia.
- No se han publicado resultados de benchmarks estandarizados ni datos de generalización fuera del dominio science.

## Enlaces

- Hugging Face: https://huggingface.co/rubasree602/adaption_academic_research_instruct
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
- Adaption Labs (plataforma de entrenamiento): https://adaptionlabs.ai
