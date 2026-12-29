# vukien2301/Llama-3.1-8B-twinpath-14b8b-merge-tp_kd

## Resumen

`Llama-3.1-8B-twinpath-14b8b-merge-tp_kd` es un checkpoint del estudiante dentro de una ejecución TwinPath de destilación de conocimiento entre modelos con tokenizadores distintos (destilación "cross-tokenizer"). El autor, `vukien2301`, parte de un profesor `Qwen/Qwen2.5-14B-Instruct` y destila sobre un estudiante `xsample/Llama-3.1-MIG-Tulu-3-8B-SFT`, es decir, un Llama 3.1 de 8B afinado previamente con SFT sobre Tulu 3. El checkpoint concreto corresponde a la ejecución `14b8b-merge`, semilla 0, y se describe como el "control denso" de TwinPath: el mismo entrenamiento pero con el profesor antes del ajuste DPO.

El modelo es relevante como pieza de investigación sobre destilación entre familias con vocabularios distintos (Qwen frente a Llama), un escenario habitual cuando se quiere transferir capacidad de un profesor grande a un estudiante pequeño de otra familia sin compartir embeddings. Los prompts de preferencia provienen de `HuggingFaceH4/ultrafeedback_binarized`, lo que sitúa el entrenamiento en la fase de optimización de preferencias.

Se publican los pesos completos en bfloat16 junto con el tokenizador, con 8.030.261.248 parámetros almacenados (≈8B) y un repositorio de 16,1 GB. El modelo está pensado para generación de texto conversacional con la librería `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en bfloat16) |
| Idiomas soportados | no disponibles en la informacion proporcionada |
| Licencia | no disponible; uso sujeto a la licencia de `xsample/Llama-3.1-MIG-Tulu-3-8B-SFT` y de Meta Llama |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo es un Llama 3.1 de 8B denso, inicializado desde `xsample/Llama-3.1-MIG-Tulu-3-8B-SFT` (revisión `0deaf1b0b334`), que a su vez deriva del Llama 3.1 de Meta con un ajuste SFT sobre datos tipo Tulu 3. Sobre ese estudiante se aplica un procedimiento TwinPath con destilación de conocimiento desde el profesor `Qwen/Qwen2.5-14B-Instruct` (revisión `cf98f3b3bbb4`), un modelo de 14B de otra familia y con un tokenizador distinto: de ahí la etiqueta `cross-tokenizer`.

La ejecución `14b8b-merge` (semilla 0) usa prompts de preferencia extraídos de `HuggingFaceH4/ultrafeedback_binarized` y etiquetas del profesor. El checkpoint `tp_kd` se define explícitamente como el control denso de TwinPath: el mismo entrenamiento con el profesor usado antes de la etapa DPO, lo que permite comparar la contribución de la destilación frente a una referencia de preferencias. El repositorio incluye un archivo `training.json` con los hiperparámetros y la pérdida de cada actualización, lo que facilita auditar el entrenamiento.

Conviene señalar que los tags del repositorio mencionan `knowledge-distillation` y `preference-optimization`, pero la model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF/DPO posterior al checkpoint. Esos datos figuran únicamente en `training.json` y no se reproducen en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno (etiqueta `conversational`).
- Razonamiento y respuesta a instrucciones generales, heredados del linaje Tulu 3 del estudiante.
- Perfiles de preferencia ajustados con `ultrafeedback_binarized` (respuestas alineadas con preferencias humanas sintéticas).
- Capacidad de transferencia desde un profesor de otra familia con tokenizador distinto (objetivo principal del experimento TwinPath).
- Compatible con `text-generation-inference` y con endpoints compatibles según los tags del repositorio.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modos "thinking" en la información disponible.

## Casos de uso

- Evaluación de metodologías de destilación: sirve como control denso para comparar experimentos TwinPath frente a un estudiante Llama 3.1-8B afinado solo con SFT.
- Investigación en destilación cross-tokenizer: permite estudiar cómo se transfiere conocimiento entre Qwen2.5-14B y Llama 3.1-8B sin compartir vocabulario.
- Generación conversacional generalista: al derivar de Tulu 3 y estar afinado con promtas de UltraFeedback, puede emplearse en asistentes de chat de propósito general.
- Ajuste posterior (continual training): como checkpoint intermedio de una pipeline de preference optimization, sirve de base para etapas posteriores de DPO o RLHF.
- Cliente reducido para sistemas con recursos limitados: 8B en bfloat16 permite despliegue en una sola GPU de 16-24 GB, útil en entornos de prototipado.
- Replicación de experimentos: el repositorio incluye `training.json` con hiperparámetros y pérdidas, apto para reproducibilidad de estudios de destilación.
- Evaluación de sesgos y alineación: al haber sido entrenado con preferencias sintéticas de UltraFeedback, es un caso de estudio para analizar el efecto de la destilación sobre la alineación preferencial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no reporta métricas en MMLU, HumanEval, GSM8K ni similares, ni comparaciones numéricas con modelos de referencia.

## Requisitos de hardware

- VRAM para inferencia en bfloat16: ~16 GB de pesos más KV cache; con cuantización a 8 bits cabría en torno a 8-9 GB, y en 4 bits en torno a 5-6 GB (estimación, no facilitada en la información disponible).
- GPU recomendadas por capacidad: A100 40/80 GB, H100 80 GB para producción; RTX 4090 (24 GB) para bfloat16 sin problemas en cargas moderadas.
- Consumidores: cabe en GPUs de 24 GB (RTX 3090, 4090) en bfloat16; en GPUs de 16 GB (RTX 4080) es recomendable cuantizar a 8 bits.
- Despliegue: `transformers`, `text-generation-inference` (así etiquetado), y presumiblemente `vLLM` o `llama.cpp` al ser Llama 3.1, aunque la información disponible no lista recetas detalladas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han reportado comparativas en la información disponible; a continuación se señalan los modelos próximos al linaje.

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Llama-3.1-8B-twinpath-14b8b-merge-tp_kd | 8,03B | no disponible | no disponible (sujeta a licencias heredadas de Tulu 3 y Meta Llama) | Checkpoint de destilación desde Qwen2.5-14B |
| `xsample/Llama-3.1-MIG-Tulu-3-8B-SFT` | ~8B | no disponible | no disponible | Estudiante base, afinado SFT con datos Tulu 3 |
| Llama 3.1 8B Instruct (Meta) | ~8B | 128K (según documentación pública de Meta; no confirmado en esta ficha) | Llama 3.1 Community | Alternativa de referencia para el mismo tamaño |
| Qwen2.5-14B-Instruct | ~14B | no disponible en esta ficha | no disponible | Profesor empleado en esta ejecución |

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos, pero hereda los del estudiante base (Llama 3.1 Tulu 3) y del dataset `ultrafeedback_binarized`.
- Alucinaciones: al no publicar benchmarks ni evaluación de veracidad, no hay evidencia cuantitativa sobre riesgo de alucinación.
- Contexto: no se especifica la longitud de contexto efectiva del checkpoint resultante; depende del estudiante Llama 3.1 (8K/128K según Meta) pero no se confirma en la información disponible.
- Licencia: la model card indica que el uso está sujeto a la licencia de `xsample/Llama-3.1-MIG-Tulu-3-8B-SFT` y de Meta Llama, pero no se especifica la licencia concreta del repositorio (`no disponible`). Antes de uso comercial conviene consultar las condiciones heredadas.
- `training.json`: no se publica en texto en la información disponible; sin él, la reproducibilidad del entrenamiento es limitada.
- Repositorio experimental: autor individual, cero descargas registradas en el momento de la ficha y tags de investigación (twinpath, cross-tokenizer); apropiado para trabajo académico más que para producción sin evaluación previa.
- Sin documentación de tool calling, visión ni agentes; no asumir su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vukien2301/Llama-3.1-8B-twinpath-14b8b-merge-tp_kd
- Modelo base (estudiante SFT): https://huggingface.co/xsample/Llama-3.1-MIG-Tulu-3-8B-SFT
- Profesor (Qwen2.5-14B-Instruct): https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Dataset de preferencias: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Repositorio de pesos y `training.json` en el mismo enlace de Hugging Face (no se han proporcionado enlaces adicionales a papers, blogs, demos ni repositorios de código).
