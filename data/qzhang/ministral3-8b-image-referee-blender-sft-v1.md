# qzhang/ministral3-8b-image-referee-blender-sft-v1

## Resumen

Ministral3-8b-image-referee-blender-sft-v1 es un adaptador LoRA de tipo PEFT publicado por el usuario qzhang sobre el modelo multimodal Ministral-3-8B-Instruct-2512-BF16 de Mistral AI. No se trata de un modelo generativo de proposito general, sino de un componente especializado de evaluacion (referee) para tareas de edicion de imagenes: recibe una imagen de origen, una instruccion de edicion y dos ediciones candidatas, y predice cual de las dos sigue mejor la instruccion preservando las propiedades no afectadas.

El adaptador se entrena mediante supervised fine-tuning de 120 pasos con la herramienta Halo 1.3.0, con rango LoRA 32, alpha 64 y aplicacion sobre todas las capas lineales del modelo base. El dataset utilizado es qzhang/blender-referee-training-v1, compuesto por escenas sinteticas renderizadas en Blender, lo que acota su dominio de aplicacion a un tipo concreto de fallo: la distorsion de proporciones en ediciones de imagen.

Su relevancia es metodologica mas que de producto: demuestra como un modelo base de 8B de parametros puede reconvertirse mediante un adaptador ligero (0,2 GB de repo) en un evaluador de preferencias para pipelines de edicion de imagen. El autor advierte explicitamente que no se ha validado la transferencia a fotografias reales ni a otros tipos de fallo de edicion, por lo que debe tratarse como un prototipo de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal Ministral-3-8B-Instruct-2512-BF16 |
| Parametros totales | No disponible para el adaptador; el modelo base es de 8B (segun su denominacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Ministral-3-8B-Instruct-2512-BF16, un modelo multimodal image-text-to-text de Mistral AI. La arquitectura subyacente es un transformer con encoder visual y decodificador de lenguaje; el adaptador LoRA modifica las proyecciones lineales (`all-linear`) con rango 32 y alpha 64. El entrenamiento consistio en 120 pasos de supervised fine-tuning (SFT) ejecutados con Halo 1.3.0, sobre el dataset qzhang/blender-referee-training-v1 en configuracion SFT/SMPO. La model card menciona tambien una variante SMPO (probablemente un ajuste de preferencias) cuyos resultados se comparan en el registro del proyecto.

La innovacion principal no reside en la arquitectura sino en la formulacion de la tarea: el modelo aprende a comparar pares de ediciones y emitir una preferencia, corrigiendo el sesgo de posicion del modelo base (que favorecia sistematicamente al candidato de la derecha). El autor reporta que SFT y SMPO reducen ese sesgo medido. No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset mas alla de que son escenas sinteticas de Blender.

## Capacidades

- Evaluacion comparativa de ediciones de imagen: dado un par (instruccion, imagen original) y dos candidatas, selecciona la que mejor cumple la instruccion.
- Deteccion de preservacion de propiedades no editadas: penaliza ediciones que alteran elementos ajenos a la instruccion.
- Razonamiento multimodal image-text-to-text heredado del modelo base Ministral-3-8B.
- Capacidad conversacional (tag `conversational`).
- No se documenta soporte de tool calling, function calling ni comportamiento agentico en la informacion disponible.
- No se documentan capacidades multilingues especificas; los idiomas figuran como no disponibles.
- No se documenta modo thinking ni etiquetas think en la model card.

## Casos de uso

- Control de calidad en pipelines de edicion de imagen generativa: integrar el adaptador como paso de validacion que descarte ediciones que distorsionan proporciones antes de entregarlas al usuario final.
- Seleccion de mejores candidatas (best-of-N): generar varias ediciones con un modelo de difusion y usar el referee para elegir la que mejor respeta la instruccion.
- Investigacion en evaluacion de modelos de edicion: emplear el adaptador como baseline reproducible de preferencia visual en experimentos academicos.
- Ajuste de recompensas para RLHF visual: usar las predicciones del referee como senal de recompensa en el entrenamiento de modelos de edicion.
- Deteccion de fallos de preservacion en herramientas de retoque: marcar automaticamente ediciones que alteran el fondo, la iluminacion o la identidad del sujeto cuando la instruccion no lo pedia.
- Prototipado de asistentes de edicion interactiva: combinar el referee con un modelo generador para ofrecer al usuario la mejor de dos propuestas y explicar la eleccion.
- Auditoria de datasets de edicion: filtrar pares de imagenes mal etiquetados o ediciones defectuosas en la construccion de corpus de entrenamiento.

## Benchmarks y rendimiento

| Benchmark congelado | Precision | Ambos ordenes correctos |
|---|---:|---:|
| Simple, 100 escenas | 94,0% | 90/100 |
| Furnished, 100 escenas | 99,0% | 98/100 |
| Base (simple) | 44,5% | No disponible |
| Base (furnished) | 46,5% | No disponible |

El autor advierte que las dos ordenaciones de cada escena comparten la misma escena y no son muestras independientes, que las escenas son renders sinteticos de Blender con el mismo modo de fallo (distorsion de proporciones) y que estos numeros no demuestran transferencia a fotografias reales ni a otros fallos de edicion. Tambien se registro una advertencia de tamano del procesador de imagen durante la ejecucion.

## Requisitos de hardware

- El adaptador pesa aproximadamente 0,2 GB, pero requiere cargar el modelo base Ministral-3-8B-Instruct-2512-BF16 completo para inferencia.
- VRAM estimada para el base en BF16: en torno a 16 GB solo para pesos, mas overhead de activaciones y del encoder visual; se recomienda al menos 24 GB para inferencia comoda.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) para BF16, y GPUs de 12-16 GB si se cuantiza el base.
- Despliegue: Transformers + PEFT (carga del adaptador sobre el base); el autor indica usar `AutoProcessor` con `fix_mistral_regex=True`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral3-8b-image-referee-blender-sft-v1 | Base 8B + LoRA | No disponible | Referee de edicion de imagen | Apache 2.0 | Hugging Face (0 descargas) |
| Ministral-3-8B-Instruct-2512-BF16 (base) | 8B | No disponible | Multimodal instructivo general | Apache 2.0 (segun model card citada) | Hugging Face (Mistral AI) |
| Evaluadores de preferencia visual genericos (p. ej. CLIPScore, ImageReward) | Variable | No aplica | Scoring de alineacion imagen-texto | Variable | Repos publicos |

No se dispone de comparativas directas con otros referees multimodales de edicion de imagen en la informacion proporcionada; los datos de la fila base corresponden a la evaluacion del propio autor (44,5%/46,5%), no a un benchmark externo.

## Limitaciones y advertencias

- Entrenado exclusivamente con renders sinteticos de Blender; no hay evidencia de transferencia a fotografias reales.
- Solo cubre el modo de fallo de distorsion de proporciones; no se ha validado en otros tipos de error de edicion.
- Las dos ordenaciones de cada escena no son independientes, lo que limita la interpretacion estadistica de los resultados.
- El modelo base mostraba un sesgo de posicion fuerte hacia el candidato derecho; el adaptador lo reduce pero no se documenta su eliminacion completa.
- Se registro una advertencia de tamano del procesador de imagen en la ejecucion; el autor pide revisar las notas del run y los informes HTML antes de considerarlo un benchmark definitivo.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.
- Solo se entreno el referee; no se mejoro ningun modelo de edicion de imagen.
- Licencia Apache 2.0, coherente con la del checkpoint base citado; verificar terminos del modelo base antes de uso comercial en produccion.
- Idiomas soportados no documentados; no asumir cobertura multilingue.
- Riesgo de alucinacion en la justificacion de la preferencia no cuantificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qzhang/ministral3-8b-image-referee-blender-sft-v1
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/qzhang/blender-referee-training-v1
- Ejecucion de entrenamiento (Hugging Face Jobs): https://huggingface.co/jobs/qzhang/6b1671fd5f905d9800642cc2
- Registro del proyecto y ejemplos de inferencia: https://github.com/qinweizhang/whitecircle-image-referee/blob/work/human-docs/image-referee-blender-training.md
- Herramienta de entrenamiento Halo: https://github.com/whitecircle/halo
