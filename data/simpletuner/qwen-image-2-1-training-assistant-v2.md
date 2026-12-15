# SimpleTuner/Qwen-Image-2.1-training-assistant-v2

## Resumen

SimpleTuner/Qwen-Image-2.1-training-assistant-v2 es un adaptador LoRA experimental de tipo "training assistant" desarrollado por SimpleTuner para el modelo de generacion de imagenes Qwen/Qwen-Image-2.1. No es un modelo generativo autonomo: es un asistente que se mantiene congelado y activo durante el entrenamiento de otros LoRA (conceptos, estilos, personajes) sobre Qwen-Image-2.1, con el objetivo de preservar la coherencia y la calidad de imagen mientras se aprende el nuevo concepto. En inferencia final se desactiva.

El adaptador se entreno desde cero durante 1.000 actualizaciones en una NVIDIA H100 con precision BF16, rango y alpha de LoRA de 32, y un total de 33.554.432 parametros entrenables. La version v2 se distingue de la v1 por mezclar imagenes generadas por el propio modelo con imagenes reales de CC12M y e621 durante el entrenamiento del asistente, lo que reduce el sesgo hacia la distribucion sintetica.

Es relevante porque aborda un problema practico del fine-tuning de modelos de difusion: la perdida de coherencia y calidad al entrenar LoRA de conceptos con datasets pequenos. El repositorio ocupa 0,1 GB y se distribuye bajo licencia qwen-research, por lo que su uso comercial esta restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Qwen/Qwen-Image-2.1; proyecciones de atencion `to_q`, `to_k`, `to_v`, `to_out.0` |
| Parametros totales | 33.554.432 parametros entrenables (rango 32, alpha 32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en BF16) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (etiqueta `license: other`) |
| Formato de pesos | no disponible (repositorio de 0,1 GB; se usa con SimpleTuner) |

## Arquitectura y entrenamiento

El adaptador es un LoRA estandar de rango 32 y alpha 32 aplicado a las proyecciones de atencion `to_q`, `to_k`, `to_v` y `to_out.0` del modelo base Qwen-Image-2.1. Se entreno durante 1.000 actualizaciones con batch 1 y acumulacion 1 en una H100, en BF16, con el optimizador corregido `adamw_bf16`, learning rate constante de 1e-4 tras 25 pasos de warmup, clipping de norma global en 1.0 y gradient checkpointing con intervalo 2. El VAE utilizado fue el original de Qwen-Image-2.1 con codificacion de fotograma completo y batch 1.

Los datos de entrenamiento se repartieron en tres grupos de igual peso: imagenes generadas por Qwen-Image-2.1 con 40 pasos nativos de inferencia, CFG 1 y BF16 usando captions de CC12M (338 lotes); imagenes reales de CC12M accedidas mediante indices de captions estructurados y `long_caption` (331 lotes); e imagenes reales de e621 accedidas mediante indices Webshart (331 lotes). Los backends sinteticos se limitaron a 128 muestras por bucket de aspecto y los reales a 256 por backend de resolucion; no son pasadas completas sobre los datasets. Las resoluciones de entrenamiento cubrieron 512, 1024, 1536 y 2048, con buckets cuadrados, verticales y horizontales para datos sinteticos y buckets de area que preservan el aspecto para datos reales.

## Capacidades

- Actua como asistente de entrenamiento: se mantiene congelado y activo durante el fine-tuning de LoRA de conceptos sobre Qwen-Image-2.1 para preservar coherencia y calidad de imagen.
- No es un adaptador de personaje ni de generacion en pocos pasos; no tiene palabra de activacion (trigger word).
- Se desactiva en inferencia final: las imagenes generadas con el asistente activo no representan el resultado previsto.
- Integracion con SimpleTuner mediante los campos `assistant_lora_path`, `disable_assistant_lora`, `assistant_lora_strength` y `assistant_lora_inference_strength`.
- No dispone de capacidades de texto, vision, audio, tool calling ni razonamiento conversacional; su unica funcion es regular el entrenamiento de adaptadores de imagen.
- No se ha probado con versiones anteriores de Qwen Image.

## Casos de uso

- Entrenamiento de LoRA de personajes: se activa y congela el asistente durante el fine-tuning de un adaptador de concepto para evitar que el modelo pierda coherencia o degrade la calidad de imagen con datasets pequenos.
- Entrenamiento de LoRA de estilos artisticos: se mantiene el asistente activo mientras se aprende un estilo concreto, y se desactiva al generar imagenes finales para obtener el resultado limpio.
- Experimentos de investigacion comparativa: el repositorio de experimentos asociado permite comparar entrenamiento baseline, asistentes y adaptadores downstream sobre el mismo concepto.
- Ajuste fino a multiples resoluciones: el asistente se entreno en 512, 1024, 1536 y 2048, por lo que acompana a pipelines de entrenamiento multi-escala.
- Produccion de datasets sinteticos: el asistente se entreno con imagenes generadas por Qwen-Image-2.1 con 40 pasos y CFG 1, util como referencia para pipelines que generan datos sinteticos con captions de CC12M.
- Validacion de recetas de entrenamiento: los archivos `training_details.json`, `training_config.json` y `dataloader.json` documentan la receta y la procedencia de datos para reproducir o auditar experimentos.
- Control negativo en evaluacion de leakage: permite medir si el adaptador downstream filtra caracteristicas del dataset o del concepto durante el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos en la informacion disponible. La model card solo describe evaluaciones cualitativas: comparaciones en la coleccion de experimentos, un experimento extendido de estetica fotografica con 50.000 actualizaciones downstream a 512 px y 10.000 a 1024 px, y pruebas Domokun con 2.000 actualizaciones a 512 px y 1024 px y una ejecucion multi-escala probabilistica de 4.000 actualizaciones. Estas observaciones son limitadas y cualitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende del modelo base Qwen-Image-2.1 sobre el que se aplica el adaptador.
- GPU de entrenamiento utilizada: NVIDIA H100.
- Cabe en GPU consumer: no disponible; el entrenamiento documentado se realizo en H100, por lo que no hay evidencia de que quepa en GPUs de consumo.
- Opciones de despliegue: SimpleTuner (unico entorno documentado); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un adaptador LoRA de difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimpleTuner/Qwen-Image-2.1-training-assistant-v2 | LoRA asistente sobre Qwen-Image-2.1 | 33.554.432 entrenables | no disponible | qwen-research | Hugging Face |
| SimpleTuner/Qwen-Image-2.1-training-assistant-v1 | LoRA asistente sobre Qwen-Image-2.1 | no disponible | no disponible | qwen-research | Hugging Face |
| SimpleTuner/Qwen-Image-2.1-LoRA-experiments | Coleccion de experimentos LoRA | no disponible | no disponible | no disponible | Hugging Face |
| SimpleTuner/Qwen-Image-2.1-LoRA-photo-aesthetics-50k | LoRA downstream de estetica fotografica | no disponible | no disponible | no disponible | Hugging Face |

La diferencia principal entre v1 y v2 es que v2 mezcla imagenes sinteticas con imagenes reales de CC12M y e621 durante el entrenamiento del asistente, mientras que v1 no lo hacia. No hay otros adaptadores asistentes comparables documentados en la informacion disponible.

## Limitaciones y advertencias

- Licencia qwen-research: restringe el uso comercial; es necesario revisar el archivo LICENSE antes de cualquier despliegue en produccion.
- No es un modelo autonomo: no debe usarse para generar imagenes finales con el asistente activo, ya que las imagenes resultantes no representan el resultado previsto.
- No tiene palabra de activacion ni es un adaptador de personaje o de generacion en pocos pasos.
- No se ha probado con versiones anteriores de Qwen Image.
- Los datasets de entrenamiento son subconjuntos acotados (128 muestras por bucket sintetico, 256 por backend real), no pasadas completas sobre CC12M ni e621; las imagenes pueden reutilizarse entre backends de resolucion.
- El filtrado de captions solo comprobo coincidencias de nombre/trigger de Domokun, lo que no garantiza que no aparezcan personajes sin etiquetar en las imagenes reales.
- No elimina por completo el leakage de concepto ni el sesgo del dataset.
- Las evaluaciones publicadas son cualitativas y limitadas; no demuestran que todos los learning rates, datasets o duraciones de entrenamiento se comporten igual.
- El experimento de estetica fotografica no era una fuente configurada del asistente y no se garantiza ausencia de solapamiento con CC12M o e621.
- Riesgo de alucinacion y sesgos: no disponible de forma especifica para este adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/SimpleTuner/Qwen-Image-2.1-training-assistant-v2
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Asistente v1: https://huggingface.co/SimpleTuner/Qwen-Image-2.1-training-assistant-v1
- Coleccion de experimentos LoRA: https://huggingface.co/SimpleTuner/Qwen-Image-2.1-LoRA-experiments
- Experimento de estetica fotografica: https://huggingface.co/SimpleTuner/Qwen-Image-2.1-LoRA-photo-aesthetics-50k
- Dataset de imagenes generadas: https://huggingface.co/datasets/webshart/qwen-image-2.1-generated-images
- Dataset CC12M con captions estructurados: https://huggingface.co/datasets/webshart/cc12m-structured-captions
- Dataset e621 con indices Webshart: https://huggingface.co/datasets/webshart/e621-2024-webp-4Mpixel-webshart-indices
