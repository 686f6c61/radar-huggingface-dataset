# omlab/VLX-Decide-1.0-27B

## Resumen

VLX-Decide-1.0-27B es un modelo de decisión multimodal desarrollado por OmAI Lab (omlab) y publicado en Hugging Face. A diferencia de los modelos generativos al uso, está diseñado como un "System One model": no produce texto libre, sino que puntúa candidatos ya proporcionados para tres tipos de tarea: selección entre opciones (`choice`), verificación binaria (`noul`) y evaluación ordinal (`score`). Acepta como entrada texto, estado en JSON, imágenes o vídeo.

El modelo tiene 26.085.330.160 parámetros reales (según los safetensors, aproximadamente 26,1 mil millones) y un repositorio de 52,2 GB. Su arquitectura interna se denomina "Mixture of Readouts" (MoR), que combina una lectura de código de respuesta con una lectura de candidato con compuerta. Usa atención completa no causal con agrupación de puntero en el último token.

Es relevante por su enfoque poco habitual: en lugar de generar respuestas, actúa como capa de decisión o enrutamiento sobre candidatos predefinidos, lo que encaja en pipelines de agentes y sistemas de clasificación zero-shot. La información pública disponible es escasa (31 descargas, 0 likes en el momento de la consulta) y no se han publicado resultados de benchmarks ni detalles de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Readouts (MoR); atención completa no causal con last-token pointer pooling |
| Parametros totales | 26.085.330.160 (aprox. 26,1 B) |
| Parametros activos | no disponible (no se describe como MoE de expertos) |
| Longitud de contexto | no disponible (la model card indica "sin truncamiento") |
| Tipos de cuantizacion | no disponible (pesos en BF16 para el backbone y FP32 para el readout) |
| Idiomas soportados | no disponible |
| Licencia | OmAI Model License v1.0 (omai-1.0) |
| Formato de pesos | safetensors |
| Precision de inferencia | BF16 backbone, FP32 readout |
| Maximo de candidatos | 255 por pregunta |
| Tamano del repo | 52,2 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

La arquitectura se basa en un transformer con atención completa no causal y agrupación de puntero en el último token (last-token pointer pooling). La innovación principal es el Mixture of Readouts (MoR), que combina un readout de código de respuesta con un readout de candidato con compuerta. El modelo procesa un estado (`state`) y un conjunto de preguntas tipadas (`choice`, `noul`, `score`) con sus criterios, y devuelve puntuaciones sobre los candidatos suministrados. El servidor oficial se carga con su propio runtime (`vlx_decide/`) y no emplea `trust_remote_code`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card no documenta el proceso de entrenamiento más allá de la configuración de inferencia. Tampoco se detalla el mecanismo exacto de la compuerta del readout de candidato ni la naturaleza del "answer-code readout".

## Capacidades

- Puntuación de candidatos para selección (`choice`): elige entre hasta 255 opciones por pregunta según criterios definidos.
- Verificación binaria (`noul`): evalúa si se cumple una condición.
- Evaluación ordinal (`score`): asigna puntuaciones ordenadas a candidatos.
- Entrada multimodal: acepta texto, estado en JSON, imágenes y vídeo (enviados como data URLs en los campos `images` y `videos`).
- Clasificación zero-shot sobre candidatos predefinidos (pipeline_tag: zero-shot-classification).
- Extracción de características (tag feature-extraction).
- No es un modelo generativo de texto libre: su salida son puntuaciones de decisión, no respuestas redactadas.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: dado un estado textual (por ejemplo, una queja de cliente) y un conjunto de equipos candidatos (facturación, técnico), el modelo puntúa y selecciona el destino adecuado, como muestra el ejemplo de la model card.
- Moderación y verificación de contenido: usar la tarea `noul` para comprobar binariamente si un texto o imagen cumple una política concreta antes de publicarlo.
- Clasificación zero-shot en pipelines de datos: puntuar documentos o registros contra categorías definidas en tiempo de inferencia sin reentrenamiento.
- Selección de respuesta en sistemas RAG: puntuar varias respuestas candidatas generadas por otro modelo y elegir la mejor según criterios, actuando como capa de reordenación o verificación.
- Evaluación ordinal de calidad: asignar puntuaciones ordenadas a candidatos (por ejemplo, ranking de resúmenes o de imágenes) en tareas de anotación asistida.
- Decisión multimodal sobre vídeo o imagen: puntuar candidatos a partir de fotogramas o clips enviados como data URLs, útil en inspección visual o verificación de escenas.
- Enrutamiento en agentes: como componente de decisión que elige la siguiente acción o herramienta entre un conjunto acotado de opciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona un evaluador denominado JevBench (con datasets `easy`, `original` y `hard` y un CLI `jevbench`), pero no incluye cifras de resultados.

## Requisitos de hardware

- VRAM estimada: aproximadamente 51 GB con el modelo cargado en el entorno probado (BF16 backbone, FP32 readout).
- GPU recomendada: una NVIDIA con al menos 80 GB de memoria (por ejemplo, H100 80 GB o A100 80 GB). La evaluación oficial se realizó con 8 x NVIDIA H100 80 GB, una réplica por GPU.
- GPU de consumo: no cabe en tarjetas consumer habituales (RTX 4090 de 24 GB) sin cuantización, y no se documentan formatos cuantizados.
- Despliegue: servidor propio incluido (`vlx_decide_server.py`) con endpoints GET /health y POST /v1/systemone; requiere el directorio completo del paquete con shards, tokenizer y configuración.
- Software: Python 3.12, PyTorch 2.10.0+cu126, torchvision 0.25.0, Transformers 5.17.0, flash-linear-attention 0.5.2, causal-conv1d 1.7.0, Triton 3.8.0.
- Tamaño de lote: 1 en la configuración probada. Latencia y throughput: no disponibles.
- Opción `--verify size` para omitir el hash SHA-256 completo de los shards en cargas repetidas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (modelos de decisión multimodal con puntuación de candidatos) en la información proporcionada.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| VLX-Decide-1.0-27B | 26,1 B | no disponible | OmAI 1.0 | Decisión multimodal, no generativo |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni respuestas redactadas; solo puntúa candidatos suministrados.
- No hay información publicada sobre sesgos, datos de entrenamiento ni evaluación de robustez.
- Riesgo de alucinación no evaluable: al no generar texto, el riesgo se traslada a decisiones incorrectas sobre candidatos, sin métricas publicadas.
- Límite de 255 candidatos por pregunta.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingüe.
- Licencia OmAI Model License v1.0 (omai-1.0): es necesario revisar el texto de LICENSE y NOTICE para conocer las restricciones de uso comercial, que no se detallan en la información disponible.
- Requiere hardware de gama alta (80 GB de VRAM) y un stack de software específico y reciente (PyTorch 2.10, Transformers 5.17), lo que puede complicar el despliegue en entornos existentes.
- Adopción muy baja (31 descargas, 0 likes) y ausencia de benchmarks públicos: la madurez y fiabilidad en producción no están contrastadas.
- El servidor no usa `trust_remote_code`, pero exige apuntar al directorio completo del paquete con todos los archivos juntos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omlab/VLX-Decide-1.0-27B
- Licencia: https://huggingface.co/omlab/VLX-Decide-1.0-27B/blob/main/LICENSE
- NOTICE: https://huggingface.co/omlab/VLX-Decide-1.0-27B/blob/main/NOTICE
- Requisitos: requirements.txt (en el repositorio del modelo)
- Organización OmAI Lab: https://huggingface.co/omlab
- Papers, blogs, repos y demos adicionales: no disponibles en la información proporcionada.
