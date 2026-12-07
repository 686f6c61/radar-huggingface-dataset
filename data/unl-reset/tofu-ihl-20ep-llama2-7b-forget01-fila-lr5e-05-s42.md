# unl-reset/tofu-ihl-20ep-llama2-7b-forget01-fila-lr5e-05-s42

## Resumen

El modelo `unl-reset/tofu-ihl-20ep-llama2-7b-forget01-fila-lr5e-05-s42` es un derivado de Llama 2 7B publicado por el grupo de investigación `unl-reset`. Se trata de un modelo obtenido mediante un proceso de *machine unlearning* (desaprendizaje) sobre el conjunto de datos TOFU (Task of Fictitious Unlearning), orientado a eliminar selectivamente el conocimiento asociado a un subconjunto de autores ficticios (el denominado `forget01`). El nombre codifica la configuración experimental: 20 épocas, arquitectura Llama 2 7B, conjunto de olvido `forget01`, variante `fila`, tasa de aprendizaje `5e-05` y semilla `42`.

La relevancia de este modelo es fundamentalmente metodológica: sirve como artefacto reproducible para evaluar técnicas de desaprendizaje, comparar la retención de conocimiento frente al olvido y analizar el equilibrio entre utilidad general y supresión de información objetivo. No está pensado como modelo de propósito general, sino como objeto de estudio en investigación sobre privacidad, cumplimiento del derecho al olvido y edición de conocimiento en modelos de lenguaje.

Arquitectónicamente es un transformer decoder-only de 6.738.415.616 parámetros (aproximadamente 6,7 mil millones), heredado directamente de Llama 2 7B, sin modificaciones estructurales conocidas más allá del ajuste fino aplicado durante el desaprendizaje. La información pública disponible es muy limitada: la model card únicamente indica que es un derivado de Llama 2 desaprendido sobre TOFU y remite a los ficheros LICENSE.txt y Notice.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 2 7B: 4096 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama 2 7B, un transformer decoder-only con atención multi-cabeza estándar, normalización RMSNorm y activación SwiGLU. No se documenta en la información disponible ningún cambio estructural respecto al modelo base. El proceso de entrenamiento consiste en un ajuste fino de desaprendizaje sobre el dataset TOFU, con los hiperparámetros indicados en el nombre del repositorio: 20 épocas, tasa de aprendizaje 5e-05, semilla 42 y variante `fila`. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de regularización, RLHF o DPO.

TOFU es un benchmark sintético de desaprendizaje que construye un corpus de 200 autores ficticios con 20 preguntas y respuestas cada uno, dividido en conjuntos de olvido (`forget`) y retención (`retain`). El sufijo `forget01` sugiere que este modelo corresponde a la primera partición de olvido. La variante `fila` y el resto de la nomenclatura experimental no están descritos en la model card. No se dispone de información sobre la innovación técnica concreta del método de desaprendizaje aplicado.

## Capacidades

- Generación de texto en inglés (idioma de Llama 2 y de TOFU), con capacidad multilingüe residual heredada del modelo base, aunque no documentada.
- Razonamiento y respuesta a preguntas, condicionados por el proceso de desaprendizaje aplicado.
- Capacidad de código y matemáticas heredada de Llama 2 7B, potencialmente degradada tras el ajuste de olvido.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso.
- No se documenta modo de razonamiento (thinking), visión ni audio.
- Capacidad principal de interés: servir como sujeto de evaluación de retención y olvido en experimentos de unlearning.

## Casos de uso

- Evaluación de técnicas de desaprendizaje: el modelo se emplea como artefacto de referencia para medir la eficacia del olvido sobre el conjunto `forget01` de TOFU mediante métricas de probabilidad y calidad de respuesta.
- Análisis de equilibrio olvido-utilidad: permite comparar la degradación en tareas de retención (`retain`) frente a la supresión del conocimiento objetivo, usando el modelo base Llama 2 7B como control.
- Reproducibilidad de experimentos: la semilla y los hiperparámetros codificados en el nombre permiten replicar la configuración exacta en estudios comparativos.
- Investigación en privacidad y derecho al olvido: sirve para estudiar hasta qué punto un ajuste fino selectivo elimina información concreta de un modelo entrenado.
- Auditoría de filtración de conocimiento: permite comprobar si el modelo aún puede recuperar información supuestamente olvidada mediante prompting adversarial.
- Estudio de robustez del unlearning: útil para analizar si técnicas de reajuste o *jailbreak* recuperan el conocimiento eliminado.
- Docencia y formación en IA responsable: ejemplo práctico de flujo de desaprendizaje sobre un modelo abierto con licencia Llama 2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 13,5 GB (6,74 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: en torno a 7-8 GB; en 4 bits: en torno a 4-5 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas para fp16: A100 40 GB, H100, L40S o RTX 4090 24 GB.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 24 GB en fp16, y en GPUs de 8-12 GB con cuantización.
- Opciones de despliegue: transformers, vLLM, TGI, llama.cpp y Ollama (previa conversión a GGUF, no incluida en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Propósito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unl-reset/tofu-ihl-20ep-llama2-7b-forget01-fila-lr5e-05-s42 | 6,74 B | no disponible | Desaprendizaje TOFU | Llama 2 | Hugging Face |
| meta-llama/Llama-2-7b-hf | 6,74 B | 4096 | Modelo base general | Llama 2 | Hugging Face |
| locuslab/tofu_llama2_7b | 6,74 B | 4096 | Modelo base ajustado en TOFU (referencia del benchmark) | Llama 2 | Hugging Face |
| locuslab/tofu_llama2_7b (variantes de unlearning) | 6,74 B | 4096 | Desaprendizaje TOFU | Llama 2 | Hugging Face |

## Limitaciones y advertencias

- Modelo de investigación: no está diseñado ni validado para uso en producción.
- No se documentan sesgos conocidos; hereda los sesgos de Llama 2 7B y los del corpus TOFU.
- Riesgo de alucinación: presente como en cualquier modelo de lenguaje; el desaprendizaje puede incrementar respuestas erróneas o evasivas sobre el dominio olvidado.
- El olvido puede no ser completo: la información objetivo podría recuperarse mediante prompting adversarial o reajuste.
- Idiomas soportados no documentados; el entrenamiento TOFU es en inglés.
- Licencia Llama 2: restricciones de uso comercial y obligaciones de atribución según la Llama 2 Community License; revisar LICENSE.txt y Notice incluidos en el repositorio.
- Sin pipeline declarado ni descargas ni likes: no hay evidencia de validación por parte de la comunidad.
- El repositorio ocupa 148,2 GB, muy por encima de los ~13,5 GB esperados para los pesos en fp16, lo que sugiere la presencia de múltiples checkpoints u otros artefactos; conviene revisar el contenido antes de descargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/unl-reset/tofu-ihl-20ep-llama2-7b-forget01-fila-lr5e-05-s42
- Paper de TOFU (Task of Fictitious Unlearning): https://arxiv.org/abs/2401.06121
- Repositorio de referencia TOFU (locuslab): https://github.com/locuslab/tofu
- Modelo base Llama 2 7B: https://huggingface.co/meta-llama/Llama-2-7b-hf
- Licencia Llama 2: https://ai.meta.com/llama/license/
