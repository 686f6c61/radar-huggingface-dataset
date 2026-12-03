# SimpleTuner/hdit-plus-512px

## Resumen

SimpleTuner/hdit-plus-512px es un modelo de difusion texto-a-imagen entrenado desde cero por el equipo de SimpleTuner, la herramienta de entrenamiento de modelos de difusion del ecosistema open source. Se distribuye en formato diffusers y safetensors, con un total de 143.162.688 parametros, y esta especializado en generar imagenes de 512x512 pixeles a partir de descripciones textuales, ademas de soportar image-to-image. El modelo forma parte de la familia HDiT+ (HDiT Plus) y esta pensado como un banco de pruebas reproducible para el propio pipeline de SimpleTuner: la model card documenta con detalle los ajustes de entrenamiento, el sampler y los datasets empleados.

La relevancia de este checkpoint es doble. Por un lado, es un ejemplo completo de entrenamiento a gran escala con SimpleTuner: 222.920 pasos, batch efectivo de 1024, 32 GPUs y precision BF16 pura, con prediccion de tipo flow matching en lugar de la formulacion DDPM clasica. Por otro, su tamano compacto (unos 143 millones de parametros, 11,9 GB de repositorio) lo convierte en un candidato manejable para experimentacion, fine-tuning y despliegue en hardware modesto, algo poco habitual en modelos de difusion de calidad.

El modelo usa el sampler FlowMatchEulerDiscreteScheduler y, segun la model card, el codificador de texto no fue entrenado, por lo que puede reutilizarse el original para inferencia. El checkpoint incluye una variante EMA en safetensors orientada a inferencia y un fichero .pt para continuar el fine-tuning. La licencia es "other" y el repositorio esta etiquetado como no apto para todas las audiencias (not-for-all-audiences), lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (HDiT+), prediccion flow matching, pipeline text-to-image e image-to-image |
| Parametros totales | 143.162.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de difusion) |
| Tipos de cuantizacion | no disponible de forma explicita; el pipeline carga en bfloat16 y admite pesos completos (full) |
| Idiomas soportados | no disponible (el prompts de validacion esta en ingles) |
| Licencia | other |
| Formato de pesos | safetensors (variante EMA para inferencia) y .pt (para continuar fine-tuning); libreria diffusers |

## Arquitectura y entrenamiento

HDiT+ es una arquitectura de difusion entrenada desde cero, con prediccion de tipo flow matching y un scheduler FlowMatchEulerDiscreteScheduler en inferencia. El entrenamiento se realizo durante 222.920 pasos (0 epocas declaradas, es decir, entrenamiento por pasos sobre datasets preprocesados) con learning rate 0,0002, schedule constant_with_warmup y 100 pasos de warmup, max grad value 2,0, gradient checkpointing activado y optimizador adamw_bf16 con configuracion muP (max_eps=1e-8). El batch efectivo fue de 1024 (micro-batch 32, sin acumulacion de gradientes) repartido en 32 GPUs, con precision BF16 pura para los parametros entrenables y sin cambio de precision en el modelo base.

Los datos de entrenamiento combinan ocho conjuntos a resolucion 512: recap-datacomp-512, midjourney-v6-512, dalle3-512, cc12m-json-512, e621-2024, photo-aesthetics, photo-anatomy y laion-aesthetics-512. La model card no especifica el numero de muestras aceptadas por dataset ni el total de tokens de imagen. Se aplico caption dropout del 10 %. El codificador de texto no se entreno y puede reutilizarse el original. La model card tambien documenta la generacion de una variante EMA en safetensors para inferencia y un fichero .pt para continuar el entrenamiento, advirtiendo que el modelo EMA suele dar resultados mas equilibrados pero aparenta estar menos entrenado que el modelo completo.

## Capacidades

- Generacion de imagenes texto-a-imagen a resolucion 512x512 con prompts descriptivos en ingles.
- Image-to-image mediante el mismo pipeline diffusers.
- Control de generacion mediante prompt negativo y guidance scale (CFG recomendado de 4,0 en validacion).
- Inferencia con 30 pasos y sampler FlowMatchEulerDiscreteScheduler.
- Carga directa en bfloat16 con `torch_dtype=torch.bfloat16` y ejecucion en CUDA, MPS o CPU.
- Reutilizacion del codificador de texto original sin reentrenamiento.
- No dispone de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades de audio o video.
- Capacidad multilingue no documentada; los ejemplos y ajustes de validacion estan en ingles.

## Casos de uso

- Experimentacion en investigacion de difusion: el checkpoint sirve como referencia reproducible para comparar variantes de arquitectura HDiT+, ajustes de flow matching y schedules, ya que la model card documenta pasos, learning rate y datasets.
- Fine-tuning con SimpleTuner: el fichero .pt y la variante EMA permiten continuar el entrenamiento o adaptar el modelo a un dominio concreto (por ejemplo, producto, ilustracion o fotografia) partiendo de un modelo ya convergido.
- Generacion de imagenes de concepto a 512x512: util para prototipado rapido de escenas simples (objetos, composiciones con relaciones espaciales como el prompt de validacion "A red cube to the left of a blue sphere") en estudios de diseno.
- Image-to-image para variaciones controladas: dado un boceto o imagen base, el pipeline permite generar alternativas manteniendo la composicion, util en iteracion creativa.
- Despliegue en hardware de consumo: con 143 millones de parametros y pesos en bf16, el modelo cabe en GPUs de gama media, lo que lo hace apto para demos locales, notebooks y entornos de ensenanza.
- Benchmark de pipelines de difusion: al ser un modelo pequeno y bien documentado, sirve para medir throughput y latencia de distintas configuraciones (diffusers, simpletuner, CUDA vs MPS) antes de escalar a modelos mayores.
- Generacion de datasets sinteticos controlados: con prompts y semillas fijas se pueden producir lotes reproducibles para aumentar datos de entrenamiento de otros modelos o para pruebas de robustez.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 143 millones de parametros en bf16, el peso del modelo ronda los 0,3 GB; sumando el codificador de texto y los buffers del pipeline, se estima un consumo de VRAM de aproximadamente 2-4 GB, aunque no se dispone de una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; A100, H100, RTX 4090, RTX 3090 y RTX 4060 Ti son suficientes, y tambien se contempla ejecucion en MPS (Apple Silicon) y CPU.
- Cabe en GPU de consumo: si, incluidas tarjetas de gama media como RTX 3060 o superiores, segun la estimacion anterior.
- Opciones de despliegue: diffusers con el pipeline `HDiTPlusPipeline` de SimpleTuner, carga directa en bf16; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de difusion de este tipo).
- Latencia y throughput: no disponibles; la model card solo especifica 30 pasos de inferencia con FlowMatchEulerDiscreteScheduler y CFG 4,0.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SimpleTuner/hdit-plus-512px | 143 M | 512x512 | other | safetensors, .pt | Entrenado desde cero, flow matching, documentacion de entrenamiento completa |
| Stable Diffusion 1.5 | ~860 M | 512x512 | CreativeML OpenRAIL-M | safetensors, ckpt | Referencia de la generacion 512 px; mayor tamano y ecosistema amplio |
| Stable Diffusion XL Turbo | ~2,6 B | 512x512 (base 1024) | Stability AI Community | safetensors | Destilado para pocos pasos; mucho mayor y con licencia distinta |

La comparacion con modelos de difusion de proposito general es limitada porque no hay benchmarks publicados para hdit-plus-512px; los datos de los alternativas se incluyen solo como referencia de categoria y no permiten una comparacion de rendimiento directa.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones cuantitativas de calidad de imagen, por lo que no es posible comparar su rendimiento con modelos establecidos.
- El repositorio esta etiquetado como not-for-all-audiences y uno de los datasets es e621-2024, lo que implica riesgo de contenido no apto y requiere filtrado y moderacion en produccion.
- Licencia "other": no se especifican terminos de uso comercial; es necesario revisar las condiciones del autor antes de cualquier despliegue comercial.
- El codificador de texto no fue entrenado, por lo que las capacidades de comprension de prompts dependen del codificador original reutilizado.
- Resolucion fija de 512x512 en el entrenamiento y la validacion; no se documenta soporte para otras resoluciones.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento multilingue; los prompts de validacion estan en ingles.
- Riesgo de alucinacion visual y de composiciones incorrectas en escenas con multiples objetos o relaciones espaciales complejas, comun en modelos de difusion de este tamano.
- La variante EMA puede dar resultados menos definidos que el modelo completo, segun advierte la propia model card.
- El modelo esta pensado como checkpoint de investigacion y experimentacion; no se documenta un uso en produccion a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/SimpleTuner/hdit-plus-512px
- SimpleTuner (repositorio del framework): https://github.com/bghira/SimpleTuner
- Documentacion de SimpleTuner: https://github.com/bghira/SimpleTuner/blob/main/documentation/QUICKSTART.md
