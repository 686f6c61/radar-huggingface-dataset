# raghunath1/aptivra-200m-tiered-memory

## Resumen

Aptivra 200M tiered-memory es un checkpoint de investigación de un modelo causal de nivel de byte (byte-level) publicado por el autor raghunath1 bajo el paraguas del proyecto Aptivra. Con 271.361.024 parámetros totales, el artefacto se presenta explícitamente en su model card como "no un modelo de lenguaje utilizable": sus métricas de bits por byte (BpB) sobre conjuntos de validación no superan la línea base unigrama, por lo que no debe describirse como un modelo de lenguaje general. El nombre del repositorio (200M) es anterior al recuento real de parámetros medido.

El modelo resuelve un problema de auditoría y reproducibilidad: sirve para inspeccionar y verificar el código base de Aptivra y su pipeline de exportación, no para tareas de generación en producción. La model card indica que el autor está reconstruyendo el modelo sobre una base preentrenada, que se publicará en un nuevo repositorio, y que este quedará como archivo del modelo byte-level bajo la etiqueta `v0-byte-level`.

Es relevante ahora como caso de transparencia radical en publicación de modelos: la propia tarjeta documenta hashes SHA-256 de pesos y conjuntos de evaluación, parámetros desglosados (backbone, router, expertos) y una lista explícita de capacidades no medidas. La licencia es Apache 2.0, pero el uso previsto se restringe a auditoría e investigación del código.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal byte-level con backbone legacy y componentes MoE (router y expertos presentes pero MoE desactivado durante la evaluación) |
| Parámetros totales | 271.361.024 |
| Parámetros activos | no disponible (MoE desactivado en evaluación; desglose: backbone 269.255.680, router 8.192, expertos 2.097.152) |
| Longitud de contexto | 512 |
| Tipos de cuantización | no disponible (solo se publican pesos safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible (tokenizador byte-level, sin lista de idiomas declarada) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, SHA-256 c834e55c1b055a05f68cac4237deeb0359b2297284d2e293b2d2c452986b8935) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal que opera directamente sobre bytes, con embeddings posicionales absolutos aprendidos (`learned_absolute`). El checkpoint incorpora una estructura de mezcla de expertos (MoE) con un router de 8.192 parámetros y 2.097.152 parámetros de expertos, pero la evaluación publicada se realizó con MoE desactivado, por lo que el comportamiento efectivo medido corresponde al backbone de 269.255.680 parámetros. El tokenizador es byte-level, con byte 0 como padding y fin de secuencia, y byte 10 (salto de línea) como parada adicional.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. La model card menciona que el repositorio incluye prompts de ajuste fino de identidad en `aptivra/tasks/identity.py` y objetivos de chat canónicos en `aptivra/inference/chat_canonical.py`, y que una auditoría encontró afirmaciones no respaldadas en esas cadenas de entrenamiento. No se declaran innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto a nivel de byte: el modelo predice el siguiente byte, sin vocabulario de subpalabras.
- No se ha medido seguimiento de instrucciones, uso de herramientas, planificación de llamadas a API, control de acciones físicas ni comportamiento de agente autónomo.
- No se ha medido retención en aprendizaje continuo ni prevención de olvido catastrófico.
- No se ha medido capacidad de síntesis de código ni razonamiento matemático.
- Capacidades multilingües: no medidas; el tokenizador byte-level es agnóstico al idioma en teoría, pero no hay evaluación al respecto.
- La generación no se detiene por sí sola: el checkpoint no aprendió a emitir un byte de fin, por lo que es obligatorio fijar `max_new_tokens`.

## Casos de uso

- Auditoría del código base de Aptivra: cargar el checkpoint con `trust_remote_code=True` y reproducir las métricas de BpB sobre los conjuntos hasheados (`model_card_heldout_v1.json` y `model_card_heldout_text_v1.txt`) para verificar la integridad del pipeline de exportación.
- Reproducibilidad de resultados: recalcular las métricas de pérdida por byte a partir del export local exacto y comparar con los valores publicados (BpB de held-out de 12,81 frente a línea base unigrama de 3,725).
- Investigación en modelado byte-level: estudiar el comportamiento de un transformer causal sobre bytes sin tokenización de subpalabras en un contexto de 512 bytes.
- Estudio de estructuras MoE latentes: inspeccionar los componentes de router y expertos presentes en el checkpoint, aunque estén desactivados en la evaluación publicada.
- Docencia y metodología de evaluación: usar la tarjeta como ejemplo de cómo documentar líneas base (uniforme y unigrama ajustado) y hashes de conjuntos de evaluación para evitar afirmaciones no respaldadas.
- Archivo histórico de modelos: preservar la revisión `v0-byte-level` como referencia de una etapa previa del proyecto Aptivra antes de la reconstrucción sobre base preentrenada.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de pérdida en bits por byte (BpB), no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K no disponibles).

| Métrica | Modelo | Línea base uniforme | Línea base unigrama ajustada |
|---|---|---|---|
| BpB en span de respuesta, entrenamiento (7 muestras) | rango 0,00924-12,68 | media 8 | media 4,385 (rango 3,957-4,838) |
| BpB en span de respuesta, held-out (24 muestras) | media 12,81 (rango 11,14-15,54) | media 8 | media 3,725 (rango 3,085-4,252) |
| BpB texto completo, held-out (10.198 bytes) | 12,55 | 8 | 4,53 |

El modelo no supera la línea base unigrama en held-out, lo que la propia tarjeta usa como criterio para negar cualquier afirmación de modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB solo para pesos (271 M de parámetros × 4 bytes); en bf16/fp16, unos 0,55 GB.
- El tamaño del repositorio es de 9,8 GB, muy superior al de los pesos, lo que sugiere artefactos adicionales de exportación; conviene revisar el contenido antes de descargarlo completo.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente por capacidad de memoria; también CPU.
- Cabe en GPU consumer sin problema por tamaño de pesos; el cuello de botella es la longitud de contexto de 512 bytes y la ausencia de byte de parada.
- Opciones de despliegue: Transformers con `trust_remote_code=True`; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Aptivra 200M tiered-memory | 271 M | 512 | Apache 2.0 | Prototipo de investigación, no utilizable como LM general |
| Modelos causales pequeños tipo GPT-2 small | ~124 M | 1.024 | MIT | LM general entrenado y evaluado |
| Modelos byte-level de investigación (p. ej. ByT5) | variable | variable | Apache 2.0 | Encoder-decoder byte-level con evaluación publicada |

No se dispone de comparativas de rendimiento en benchmarks estándar para este checkpoint; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje utilizable: no supera la línea base unigrama en BpB de held-out.
- No se han medido sesgos; el modelo no ha sido evaluado para seguridad ni alineación.
- Riesgo de alucinación no evaluado, pero la generación sin byte de fin y sin instrucciones aprendidas hace que las salidas carezcan de garantías.
- Contexto muy limitado (512 bytes) y tokenizador byte-level, lo que encarece secuencias largas en comparación con tokenizadores de subpalabras.
- La generación no se detiene sola: es obligatorio fijar `max_new_tokens`; el byte 0 y el byte 10 actúan como parada, y el primer byte de parada se conserva en el sufijo devuelto.
- Restricciones de uso: la tarjeta prohíbe explícitamente el uso en producción, asistentes de cara al usuario, sistemas de seguridad crítica y cualquier afirmación de capacidad no respaldada por un registro de resultados fresco, pese a la licencia Apache 2.0.
- El repositorio incluye prompts de entrenamiento con afirmaciones no respaldadas según la auditoría; la tarjeta lo documenta pero no modifica los datos de entrenamiento.
- El nombre del repositorio (200M) no coincide con el recuento real de parámetros (271 M).

## Enlaces

- Hugging Face: https://huggingface.co/raghunath1/aptivra-200m-tiered-memory
- Repositorio de código referenciado en la tarjeta: módulos `aptivra/tasks/identity.py` y `aptivra/inference/chat_canonical.py` (sin URL pública en la información disponible)
- Conjuntos de evaluación referenciados: `model_card_heldout_v1.json` y `model_card_heldout_text_v1.txt` (sin URL pública en la información disponible)
- Paper, blog o demo: no disponibles
