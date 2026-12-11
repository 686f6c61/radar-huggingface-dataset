# SimpleTuner/Qwen-Image-2.1-training-assistant-v3

## Resumen

SimpleTuner/Qwen-Image-2.1-training-assistant-v3 es un adaptador LoRA experimental desarrollado por SimpleTuner para el modelo de generacion de imagenes Qwen/Qwen-Image-2.1. No es un modelo generativo autonomo ni un adaptador de personaje: es un "asistente de entrenamiento" disenado para permanecer congelado y activo durante el ajuste fino (fine-tuning) de LoRAs de concepto sobre Qwen Image 2.1, con el objetivo de preservar la coherencia y la calidad de imagen durante dicho proceso. En inferencia final debe desactivarse.

El adaptador se entrena desde cero (no continua v2) durante 30.000 actualizaciones con rango/alpha 64, cuatro resoluciones base (512, 1024, 1536 y 2048) y flow schedule auto shift. Emplea el optimizador `adamw_bf16` corregido, tasa de aprendizaje `1e-4` constante tras 25 pasos de calentamiento y recorte de norma de gradiente global a 1.0. Cuenta con 67.108.864 parametros entrenables y un repositorio de 0,3 GB.

La relevancia de esta version radica en su escala: frente a v2, duplica el rango (de 32 a 64) y multiplica por 30 el entrenamiento del asistente (de 1.000 a 30.000 actualizaciones), amplia el pool de datos y el tamano de batch efectivo, y activa el desplazamiento automatico del flow schedule. Su beneficio aguas abajo y su comparacion con v2 estan pendientes de evaluacion segun la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Qwen Image 2.1 (modelo de difusion text-to-image) |
| Parametros totales | 67.108.864 parametros entrenables (adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen) |
| Tipos de cuantizacion | no disponible (entrenado en BF16; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (license: other) |
| Formato de pesos | no disponible (repositorio de 0,3 GB; se mencionan ficheros de configuracion JSON) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 64 y alpha 64 aplicado sobre las proyecciones de atencion `to_q`, `to_k`, `to_v` y `to_out.0` del modelo base Qwen Image 2.1. El entrenamiento se realizo en 8 GPU NVIDIA H100 durante 30.000 actualizaciones, con batch por proceso 2, acumulacion 1 y batch efectivo 16, en precision BF16. Se activo gradient checkpointing con intervalo 1 y se desactivaron REPA y regularizacion. El VAE utilizado es el original de Qwen Image 2.1, con tiling desactivado y codificacion en batch 1. Las resoluciones base de entrenamiento fueron 512, 1024, 1536 y 2048, con buckets de aspecto, y flow schedule auto shift habilitado.

El pool de datos consta de 30.000 imagenes unicas divididas a partes iguales: 10.000 imagenes sinteticas generadas por Qwen Image 2.1 (40 pasos de inferencia, CFG 1, BF16, con captions de CC12M), 10.000 imagenes reales de CC12M accedidas mediante indices de captions estructurados (usando `long_caption`) y 10.000 imagenes reales de e621 accedidas mediante indices Webshart. Cada grupo de origen tiene un tercio de la probabilidad de muestreo. La fase reanudada tras el checkpoint 1.000 registro 29.000 batches muestreados: 9.587 sinteticos, 9.676 de CC12M y 9.737 de e621. Los datos se muestrean repetidamente a lo largo de las 30.000 actualizaciones.

## Capacidades

- Modificacion del comportamiento de fine-tuning: al mantenerse congelado y activo durante el entrenamiento de un LoRA de concepto, absorbe cambios que de otro modo afectarian al ajuste aguas abajo, ayudando a preservar coherencia y calidad de imagen.
- Compatibilidad con SimpleTuner: se integra mediante `assistant_lora_path`, `disable_assistant_lora`, `assistant_lora_strength` y `assistant_lora_inference_strength` en la configuracion de entrenamiento de concepto.
- Soporte de `distillation_method: assistant_lora`: permite crear un asistente mediante generacion online del profesor.
- Sin trigger word: no es un adaptador de personaje ni de generacion en pocos pasos.
- Entrenamiento multi-resolucion: cubre resoluciones base de 512 a 2048 con buckets de aspecto.
- Generacion de imagenes: hereda la capacidad text-to-image del modelo base Qwen Image 2.1, aunque la model card advierte que las imagenes generadas con el asistente activado por si solo no representan el setup de inferencia previsto.
- Tool calling, agentes, razonamiento multi-paso, vision, audio y modo thinking: no disponible (no aplica a este adaptador).

## Casos de uso

- Fine-tuning de LoRAs de concepto sobre Qwen Image 2.1: se carga el asistente congelado y activo durante el entrenamiento del adaptador de concepto para reducir la degradacion de coherencia y calidad; despues se desactiva en inferencia.
- Entrenamiento con distillation_method assistant_lora: se utiliza el asistente para generar un profesor online durante el ajuste, aprovechando la integracion nativa con SimpleTuner.
- Produccion de adaptadores de estilo o personaje: al preservar la calidad durante el ajuste, resulta adecuado para pipelines que generan adaptadores reutilizables sobre Qwen Image 2.1.
- Investigacion en estabilidad de fine-tuning: sirve como referencia para estudiar como un adaptador auxiliar congelado absorbe cambios durante el entrenamiento de LoRAs.
- Experimentacion con resoluciones altas: su entrenamiento en buckets de 512 a 2048 lo hace util en flujos que ajustan LoRAs para generar a distintas resoluciones y aspectos.
- Reproduccion de recetas de entrenamiento: los ficheros `training_config.json`, `dataloader.json` y `training_details.json` permiten replicar la receta con 8 H100 y BF16.
- Evaluacion comparativa de asistentes: util para comparar v1, v2 y v3 en experimentos controlados con el mismo modelo base y semilla de validacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye comparaciones visuales entre el modelo base sin adaptador y base + asistente v3 en la actualizacion 30.000 (fuerza 1.0, 40 pasos de inferencia, CFG 1, semilla de validacion 42), pero no proporciona metricas numericas. El beneficio aguas abajo de v3 y su comparacion con v2 quedan pendientes de evaluacion segun el autor.

## Requisitos de hardware

- Entrenamiento del adaptador: 8 GPU NVIDIA H100 segun la receta publicada, con precision BF16, batch por proceso 2 y batch efectivo 16.
- VRAM estimada para inferencia: no disponible de forma especifica; depende del modelo base Qwen Image 2.1 y de la cuantizacion empleada, no documentada.
- GPU recomendadas: H100 para reproducir el entrenamiento; para inferencia, no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: SimpleTuner con soporte de Qwen Image 2.1 y assistant-LoRA; otras opciones (vLLM, llama.cpp, Ollama, TGI) no aplican a un modelo de difusion y no se documentan.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimpleTuner/Qwen-Image-2.1-training-assistant-v3 | 67.108.864 entrenables (LoRA rango 64) | no disponible | Sin metricas; validacion visual pendiente | qwen-research | Hugging Face |
| SimpleTuner/Qwen-Image-2.1-training-assistant-v2 | LoRA rango 32; 1.000 actualizaciones | no disponible | Sin metricas; referencia previa | qwen-research | Hugging Face |
| SimpleTuner/Qwen-Image-2.1-training-assistant-v1 | no disponible; solo objetivos sinteticos | no disponible | Sin metricas; referencia previa | qwen-research | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo base Qwen Image 2.1 y un flujo de entrenamiento con SimpleTuner.
- Debe permanecer congelado y activo durante el entrenamiento aguas abajo y desactivarse en inferencia; usarlo activado en inferencia no representa el setup previsto.
- No tiene trigger word ni funciona como adaptador de personaje o de generacion en pocos pasos.
- Los pesos no se han probado con otras variantes de Qwen Image anteriores a 2.1.
- El beneficio aguas abajo y la comparacion con v2 no estan evaluados; las comparaciones publicadas solo muestran el efecto del asistente por si solo.
- Licencia qwen-research: restricciones para uso comercial no detalladas en la informacion disponible; revisar el fichero LICENSE.
- Riesgo de sesgos y alucinacion: no disponible; los datasets de entrenamiento incluyen CC12M y e621, con posibles sesgos de contenido no documentados.
- Idiomas soportados: no disponibles.
- Cuantizaciones y formato de pesos: no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/SimpleTuner/Qwen-Image-2.1-training-assistant-v3
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Version v2: https://huggingface.co/SimpleTuner/Qwen-Image-2.1-training-assistant-v2
- Version v1: https://huggingface.co/SimpleTuner/Qwen-Image-2.1-training-assistant-v1
- Experimentos LoRA: https://huggingface.co/SimpleTuner/Qwen-Image-2.1-LoRA-experiments
- Dataset de imagenes generadas: https://huggingface.co/datasets/webshart/qwen-image-2.1-generated-images
- Dataset CC12M: https://huggingface.co/datasets/laion/conceptual-captions-12m-webdataset
- Indices de captions estructurados de CC12M: https://huggingface.co/datasets/webshart/cc12m-structured-captions
- Dataset e621: https://huggingface.co/datasets/NebulaeWis/e621-2024-webp-4Mpixel
- Indices Webshart de e621: https://huggingface.co/datasets/webshart/e621-2024-webp-4Mpixel-webshart-indices
- Ficheros de configuracion y provenance: training_details.json, training_config.json, dataloader.json y prompts.json (en el repositorio del modelo)
