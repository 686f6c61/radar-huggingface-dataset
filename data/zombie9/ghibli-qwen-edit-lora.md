# zombie9/ghibli-qwen-edit-lora

## Resumen

`zombie9/ghibli-qwen-edit-lora` es un LoRA de edición de imagen (paired image-edit) entrenado sobre el modelo base `Qwen/Qwen-Image-Edit-2511`, que redibuja una fotografía en un estilo anime de inspiración Ghibli (pintura manual, cel shading suave) preservando personas, pose, ropa y composición. Lo publica el usuario `zombie9` en Hugging Face con librería `diffusers` y licencia `other`.

El adaptador se entrenó con 400 pares foto original / foto estilizada (200 paisajes de viaje y 200 fotos de personas en plano frontal) usando `musubi-tuner` en modo paired edit, 1600 pasos, rango/alpha 32/32 y learning rate 5e-5. Se distribuye en dos checkpoints: uno en bf16 (590 MB) y otro cuantizado en FP8 e4m3 (295 MB), con un repo total de 0,9 GB.

Es relevante porque demuestra un flujo reproducible de destilación de estilo sobre un modelo de edición de imagen grande: una única instrucción fija funciona como prompt de edición, y el LoRA puede aplicarse tanto en `diffusers` como en `stable-diffusion.cpp` (validado en una RTX 4060 Ti de 8 GB) o ComfyUI, lo que permite ejecutarlo en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusión de edición de imagen (Qwen-Image-Edit-2511) |
| Parametros totales | No disponible (LoRA de rango 32, alpha 32; tamaño de fichero 590 MB en bf16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de texto; resolución de trabajo 768x1024) |
| Tipos de cuantizacion | bf16 y FP8 (e4m3) en el LoRA; el modelo base se usa en FP8 o GGUF Q4_K_M |
| Idiomas soportados | No disponibles (la instrucción de edición está en inglés) |
| Licencia | other (uso personal / no comercial según la model card) |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El artefacto es un LoRA de edición de imagen por pares, no un modelo completo. Se aplica sobre `Qwen/Qwen-Image-Edit-2511` con rango 32 y alpha 32, entrenado con `musubi-tuner` en modo paired edit (`--model_version edit-2511`), con el dataset de control/target y una instrucción fija como caption. La configuración de entrenamiento fue: learning rate 5e-5, 4 épocas equivalentes a 1600 pasos, precisión bf16, semilla 42, bucket de 768, resolución de control 1024, base en FP8 con `blocks_to_swap 16` y optimizador `adamw8bit`. La pérdida media final (`avr_loss`) fue de 0,0448.

El dataset consta de 400 pares foto -> estilizada: 200 paisajes de viaje y 200 fotos de viaje con personas (1-2 personas, frontal). Los objetivos estilizados se generaron con un modelo de edición de imagen usando una instrucción fija, que después se reutiliza literalmente en inferencia. La receta de inferencia validada es: fuerza de LoRA 1.0, 20 pasos, `true_cfg_scale` 3.0, semilla 7 y la instrucción fija como prompt, con negative prompt `pale colors, washed out, oversaturated, neon, dull, grey, blurry`.

## Capacidades

- Edición de imagen por pares: redibuja una foto de entrada manteniendo personas, pose, ropa y composición.
- Transferencia de estilo a anime de inspiración Ghibli (colores planos suaves, cel shading, luz cálida).
- Funciona con una instrucción fija en inglés, validada de forma literal.
- Soporta negative prompt para controlar saturación, palidez y desenfoque.
- Integración con `diffusers` (`QwenImageEditPlusPipeline` + `load_lora_weights`).
- Integración con `stable-diffusion.cpp` (GGUF del base + LoRA) para VRAM baja.
- Integración con ComfyUI (`LoraLoaderModelOnly` + `TextEncodeQwenImageEditPlus` + `KSampler`).
- No es un modelo de texto: no tiene tool calling, agentes ni capacidades multilingües propias.

## Casos de uso

- Estilización de fotos de viaje: aplicar el LoRA sobre fotos de paisajes para obtener ilustraciones estilo anime manteniendo la composición original; el entrenamiento incluyó 200 paisajes de viaje, por lo que es el dominio mejor cubierto.
- Retratos y fotos familiares estilizados: redibujar fotos de 1-2 personas en plano frontal conservando pose y ropa; la model card indica que funciona mejor con sujetos claros y que la identidad es aproximada.
- Generación de avatares e ilustraciones para perfiles: usar la receta validada (20 pasos, CFG 3.0, semilla 7) para producir variantes consistentes de una misma foto.
- Prototipado de pipelines de edición de imagen en `diffusers`: cargar el LoRA sobre el base en FP8 con `enable_sequential_cpu_offload()` para experimentar en una sola GPU de consumo.
- Despliegue en hardware limitado: ejecutar el flujo con `stable-diffusion.cpp` y GGUF Q4_K_M del base, validado en una RTX 4060 Ti de 8 GB con ~6 minutos por imagen.
- Flujos en ComfyUI: incorporar el LoRA en un grafo de edición de imagen con `LoraLoaderModelOnly` a fuerza 1.0 para producción creativa iterativa.
- Investigación de destilación de estilo: reutilizar la receta (400 pares, 1600 pasos, rango 32) como plantilla para entrenar LoRAs de estilo sobre otros modelos de edición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento (`avr_loss` final de 0,0448) y un tiempo de inferencia aproximado de ~6 minutos por imagen en una RTX 4060 Ti de 8 GB con `stable-diffusion.cpp` y base GGUF Q4_K_M.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el flujo con `diffusers` usa el base en FP8 con `enable_sequential_cpu_offload()`, lo que reduce el pico de VRAM.
- GPU recomendadas: no disponibles; la model card valida una RTX 4060 Ti de 8 GB con `stable-diffusion.cpp` y `--offload-to-cpu`.
- Cabe en GPU de consumo: sí, al menos en una RTX 4060 Ti de 8 GB usando el base GGUF Q4_K_M y el LoRA.
- Opciones de despliegue: `diffusers` (`QwenImageEditPlusPipeline`), `stable-diffusion.cpp` (`sd-cli`) y ComfyUI.
- Latencia y throughput: ~6 minutos por imagen en RTX 4060 Ti 8 GB con `stable-diffusion.cpp` y Q4_K_M; no se reportan latencias para `diffusers` ni ComfyUI.
- Resolución de trabajo validada: 768x1024 (alto x ancho) con 20 pasos y CFG 3.0.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia estructural, el LoRA se apoya en `Qwen/Qwen-Image-Edit-2511` como modelo base, pero no se han encontrado en la información disponible alternativas comparables con métricas para contrastar.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zombie9/ghibli-qwen-edit-lora` | LoRA de edición de imagen | No disponible (rango 32) | No aplica | other (no comercial) | Hugging Face |
| `Qwen/Qwen-Image-Edit-2511` | Modelo base de edición de imagen | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas de LoRA de estilo | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia `other` con uso personal / no comercial según la model card; revisar los términos antes de cualquier uso comercial.
- Estilo inspirado en anime pintado a mano clásico; el autor declara no estar afiliado a Studio Ghibli.
- La identidad de las personas es aproximada: las caras se estilizan y no se garantiza un parecido fiel.
- Funciona mejor en fotos de viaje y familiares con sujetos claros; el dataset de entrenamiento se limitó a 1-2 personas en plano frontal.
- El prompt de edición está en inglés y la receta validada usa una instrucción fija literal; no se documenta comportamiento con instrucciones variables ni en otros idiomas.
- Riesgo de artefactos en escenas complejas, grupos grandes o sujetos no frontales, dado el dominio acotado del dataset (400 pares).
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de robustez en producción.
- No se han publicado benchmarks cuantitativos de calidad de edición ni de fidelidad de identidad.

## Enlaces

- Hugging Face: https://huggingface.co/zombie9/ghibli-qwen-edit-lora
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- Base FP8 en diffusers citado en la model card: https://huggingface.co/milan33/Qwen-Image-Edit-2511-FP8-Diffusers
