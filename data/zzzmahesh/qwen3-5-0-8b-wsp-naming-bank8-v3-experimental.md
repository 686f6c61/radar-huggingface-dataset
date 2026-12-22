# zzzmahesh/Qwen3.5-0.8B-WSP-Naming-Bank8-v3-experimental

## Resumen

Qwen3.5-0.8B-WSP-Naming-Bank8-v3-experimental es un checkpoint experimental derivado de Qwen/Qwen3.5-0.8B, publicado por el usuario zzzmahesh, que aplica tecnicas de weight-space programming (edicion directa de pesos) para modificar el comportamiento del modelo en dos tareas concretas: la seleccion de nombres de funciones Python y la clasificacion de intents sobre un subconjunto de ocho etiquetas del dataset Banking77.

El checkpoint parte de una edicion previa (Qwen3.5-0.8B-weight-edited) que modificaba seis tensores para la tarea de nombrado, y anade una nueva proyeccion de salida feed-forward con una diferencia supervisada para la tarea de etiquetado. Los pesos se almacenan en su precision nativa y el modelo se carga con Transformers sin hooks adicionales ni codigo remoto.

El propio autor declara que el checkpoint **no supera los criterios exploratorios de composicion**: aunque mejora la tarea de etiquetado (de 41/320 a 300/320 en precision de siguiente token), degrada ligeramente la precision de nombrado decodificado (de 32/32 a 29/32) y cambia 8 de 96 canary winners. Es, por tanto, un artefacto de investigacion sobre edicion de pesos, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), no disponible el detalle exacto de capas y dimensiones |
| Parametros totales | 873.438.784 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en precision nativa del checkpoint base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base Qwen/Qwen3.5-0.8B (transformer de 873 millones de parametros) y no ha sido reentrenado de forma convencional. La modificacion consiste en weight-space programming: se retienen seis tensores editados de la version previa para la tarea de nombrado de funciones y se sustituye una proyeccion de salida feed-forward final con una diferencia supervisada obtenida a partir de estados de la capa final del modelo WSP anterior. Los pesos resultantes se guardan en su precision nativa y los cambios y checksums de tensores estan documentados en el archivo wsp.json del repositorio.

No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset, ni uso de RLHF o DPO, ya que no hubo un entrenamiento completo sino una edicion supervisada de pesos. No se mencionan innovaciones como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation).
- Clasificacion de intents sobre ocho etiquetas adaptadas de Banking77: activate, age, delivery, exchange, lost, pin, refund y duplicate.
- Seleccion de nombres de funciones Python tras un prefijo de codigo con fence y `def`, evaluada hasta el parentesis de apertura.
- Capacidad multimodal declarada en los tags del Hub (image-text-to-text), heredada del modelo base; no se detalla su alcance en la model card.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- El autor advierte explicitamente que no se reclama mejora en codificacion agentica ni en fiabilidad financiera.

## Casos de uso

- Investigacion sobre edicion de pesos: el checkpoint sirve como caso de estudio reproducible de composicion de ediciones WSP, con registros de comparacion en comparison.json y checksums en wsp.json para validar la metodologia.
- Clasificacion de tickets de soporte bancario en ocho categorias: el modelo alcanza 300/320 de precision de siguiente token en la tarea Bank8, lo que lo hace util como banco de pruebas para routing de intents en prototipos, siempre validando con datos propios.
- Evaluacion de tecnicas de model editing: permite comparar el efecto de una proyeccion supervisada adicional frente al modelo base y frente a la edicion previa, usando los mismos conjuntos de prompts.
- Estudio de efectos colaterales de la edicion: los canary winners (8/96 cambiados) permiten analizar como una edicion localizada afecta a decisiones no relacionadas del modelo.
- Prototipado de generacion de nombres de funciones Python: aunque la precision decodificada baja a 29/32, sigue siendo alta en el panel de 32 items, util para experimentos controlados con teacher forcing.
- Base para experimentos de rollback y comparacion: el autor recomienda conservar el checkpoint original para revertir, lo que facilita pipelines de evaluacion A/B entre versiones editadas y base.
- Docencia y divulgacion sobre weight-space programming: el repositorio documenta el proceso completo (tensores modificados, criterios de exito y fallo) de forma verificable.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (precision de siguiente token bajo las reglas de puntuacion indicadas):

| Test | Base original | WSP previo | Composicion (este checkpoint) | Ganado / perdido vs previo |
|---|---:|---:|---:|---:|
| Excepcion Python, siguiente token | 5/120 | 6/120 | 8/120 | 3 / 1 |
| Bank8, siguiente token | 41/320 | 41/320 | 300/320 | 260 / 1 |
| Tokens exactos de nombre hasta parentesis | 0/32 | 0/32 | 0/32 | 0 / 0 |
| Nombre decodificado hasta parentesis | 15/32 | 32/32 | 29/32 | 0 / 3 |

Criterios exploratorios de composicion: ganancia de etiqueta >= 10 puntos porcentuales (cumplido), precision de nombrado estable (no cumplido: baja de 32/32 a 29/32) y cambios de canary winners <= 10% (cumplido: 8/96). El checkpoint **falla** el criterio global de composicion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 873 millones de parametros, en fp16 rondaria aproximadamente 1,8 GB de pesos mas overhead de activaciones y KV cache, pero el dato no esta confirmado en la model card.
- GPU recomendadas: no disponible.
- Encaje en GPU consumer: no disponible de forma explicita; por tamano de parametros es plausible en GPUs consumer con suficiente VRAM, pero no hay confirmacion en la informacion.
- Opciones de despliegue: Transformers en precision original y modo evaluacion, sin hooks adicionales ni codigo remoto. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-WSP-Naming-Bank8-v3-experimental (este) | 873.438.784 | no disponible | Bank8 300/320; nombrado decodificado 29/32 | Apache 2.0 | Hugging Face, 38 descargas |
| Qwen/Qwen3.5-0.8B (base) | 873.438.784 (segun metadatos del derivado) | no disponible | Bank8 41/320; nombrado decodificado 15/32 | no disponible en la informacion | Hugging Face |
| Qwen3.5-0.8B-weight-edited (WSP previo) | no disponible | no disponible | Bank8 41/320; nombrado decodificado 32/32 | no disponible en la informacion | Hugging Face |

La comparativa se limita a los tres checkpoints de la misma familia citados en la model card; no se han identificado en la informacion proporcionada alternativas externas equivalentes en tarea y tamano.

## Limitaciones y advertencias

- El checkpoint falla los criterios exploratorios de composicion declarados por el autor: la precision de nombrado decodificado cae de 32/32 a 29/32.
- Los paneles de test ya se usaron en trabajos anteriores, por lo que los resultados no son una evaluacion limpia sobre datos no vistos.
- Las pruebas no evaluan funciones completas ni codificacion agentica; el autor no reclama mejora en esas areas.
- No se establece fiabilidad financiera ni preservacion del comportamiento en cargas de trabajo distintas a las evaluadas.
- Riesgo de alucinacion y sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la modificacion independiente no implica aval de los autores originales de Qwen.
- Los ejemplos de Banking77 se adaptaron de PolyAI Banking77 (CC BY 4.0) con filtrado de clases, eliminacion de duplicados y seleccion de subconjunto; no se automatizan decisiones de clientes.
- Se recomienda conservar el checkpoint original para rollback y validar con datos propios antes de cualquier despliegue.
- Los tags del Hub incluyen image-text-to-text, pero la model card no documenta capacidades de vision; no debe asumirse su funcionamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zzzmahesh/Qwen3.5-0.8B-WSP-Naming-Bank8-v3-experimental
- Checkpoint WSP previo: https://huggingface.co/zzzmahesh/Qwen3.5-0.8B-weight-edited/tree/e347b276ba31cdd67e6f29bcb1413ed9dbc678ec
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Licencia CC BY 4.0 de Banking77: https://creativecommons.org/licenses/by/4.0/
- Archivos de comparacion y checksums en el repo: comparison.json y wsp.json (en la raiz del repositorio del modelo)
