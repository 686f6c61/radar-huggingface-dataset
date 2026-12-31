# sahalshajim/mmbu-cvmbzuai-track2

## Resumen

`mmbu-cvmbzuai-track2` es un ajuste fino (finetune) de `Qwen/Qwen3-VL-8B-Instruct` publicado por el usuario `sahalshajim` para la competicion MMBU Challenge, Track 2, bajo el equipo CV_MBZUAI. Se trata de un modelo multimodal de tipo imagen-texto-a-texto (image-text-to-text) orientado a tareas medicas, con la misma arquitectura y el mismo numero de parametros que su modelo base: 8.767.123.696 parametros en BF16.

El modelo hereda del Qwen3-VL-8B-Instruct la capacidad de procesar imagenes y texto de forma conjunta y generar respuestas conversacionales, y anade un ajuste especifico para el dominio medico del reto MMBU. Requiere `trust_remote_code=True` porque incorpora un pequeno procesador de imagen que anade el tamano original de la imagen a la entrada.

Su relevancia es acotada: es un modelo de investigacion con licencia research-only, explicitamente no apto para uso clinico, y con cero descargas y cero likes en el momento de la consulta. Resulta util como referencia para reproducir la participacion en el track 2 del MMBU Challenge y como ejemplo de finetune multimodal medico sobre Qwen3-VL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal vision-language), finetune de Qwen/Qwen3-VL-8B-Instruct |
| Parametros totales | 8.767.123.696 (BF16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other / research-only (uso exclusivo en investigacion; no para uso clinico) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un finetune directo de `Qwen/Qwen3-VL-8B-Instruct`, por lo que conserva su arquitectura multimodal vision-language y su numero exacto de parametros (8.767.123.696 en BF16). La model card indica que la arquitectura es identica a la del modelo base y que se anade un procesador de imagen que incorpora el tamano original de la imagen, lo que obliga a cargar el modelo con `trust_remote_code=True`.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset del finetune, ni si se emplearon tecnicas como RLHF, DPO o SFT. Tampoco se detallan innovaciones tecnicas adicionales mas alla de la herencia del modelo base Qwen3-VL. La model card remite a los ficheros `mmbu_eval.yaml` y `MMBU_EVAL.md` para la evaluacion, pero su contenido no esta incluido en la informacion proporcionada.

## Capacidades

- Generacion de texto e imagen-texto-a-texto (pipeline `image-text-to-text`).
- Razonamiento multimodal sobre imagenes y texto, heredado de Qwen3-VL-8B-Instruct.
- Conversacion multi-turno (tag `conversational`).
- Procesamiento de imagenes con metadatos de tamano original mediante el procesador personalizado incluido.
- Capacidades de codigo, matematicas y tool calling: no disponibles de forma explicita en la informacion proporcionada (se heredarian del modelo base, pero no se confirman en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no indicados).
- Modo thinking, vision adicional o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en el MMBU Challenge, Track 2: el modelo esta disenado especificamente para participar en este reto, por lo que su uso principal es la evaluacion reproducible con `mmbu_eval.yaml` y la comparacion de resultados frente a otros participantes.
- Analisis de imagenes medicas en entornos de investigacion: al ser un finetune multimodal sobre Qwen3-VL-8B, permite experimentar con tareas de descripcion y pregunta-respuesta sobre imagenes medicas, siempre fuera de cualquier uso clinico.
- Reproduccion de experimentos academicos: sirve como punto de partida para estudiar el efecto del finetune sobre un modelo base Qwen3-VL-8B-Instruct en un dominio especifico.
- Generacion de lineas base (baselines) para comparativas: su tamano de 8.767 millones de parametros en BF16 lo hace manejable en una GPU de investigacion, por lo que puede emplearse como referencia en estudios comparativos de modelos multimodales medicos.
- Desarrollo de pipelines de evaluacion multimodal: el procesador de imagen que anade el tamano original permite probar flujos de preprocesado que conservan metadatos de resolucion.
- Experimentacion con cuantizacion y despliegue en transformers: al estar en formato safetensors y usar la libreria transformers, puede integrarse en entornos de investigacion con `trust_remote_code=True` para validar tecnicas de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona los ficheros `mmbu_eval.yaml` y `MMBU_EVAL.md` para la evaluacion, pero no se incluyen cifras en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 17,5 GB solo para pesos (8.767 millones de parametros x 2 bytes), mas memoria para activaciones y el procesador de imagen; se recomienda al menos 24 GB de VRAM en BF16.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs de consumo de gama alta con 24 GB o mas (RTX 3090, RTX 4090) para BF16 con margen limitado.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en BF16 con margen ajustado; en GPUs con menos VRAM requeriria cuantizacion, aunque no se documentan tipos de cuantizacion disponibles.
- Opciones de despliegue: transformers (requiere `trust_remote_code=True` por el procesador de imagen personalizado). No se documentan soportes para vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sahalshajim/mmbu-cvmbzuai-track2 | 8.767.123.696 (BF16) | no disponible | research-only | Hugging Face (0 descargas) |
| Qwen/Qwen3-VL-8B-Instruct (modelo base) | 8B aprox. (no confirmado en la informacion) | no disponible | no disponible en la informacion | Hugging Face (modelo base referenciado) |
| Otros finetunes del MMBU Challenge Track 2 | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base referenciado en la model card, ya que no se proporcionan datos de otros modelos comparables ni sus especificaciones detalladas.

## Limitaciones y advertencias

- Licencia research-only: uso exclusivamente en investigacion; no se permite uso comercial ni clinico.
- Advertencia explicita de la model card: "Not for clinical use" (no apto para uso clinico).
- Riesgo de alucinacion: no se documenta, pero es inherente a los modelos generativos multimodales; en dominio medico el riesgo es especialmente sensible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles (idiomas no indicados, longitud de contexto no indicada).
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo remoto del autor del modelo; debe revisarse antes de su uso en produccion o entornos sensibles.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- El procesador de imagen personalizado anade el tamano original de la imagen, lo que puede afectar a la reproducibilidad si no se usa exactamente el mismo preprocesado.

## Enlaces

- Hugging Face: https://huggingface.co/sahalshajim/mmbu-cvmbzuai-track2
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Ficheros de evaluacion mencionados en la model card: `mmbu_eval.yaml` y `MMBU_EVAL.md` (en el repositorio del modelo)
