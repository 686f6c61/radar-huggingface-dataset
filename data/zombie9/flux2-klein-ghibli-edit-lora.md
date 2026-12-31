# zombie9/flux2-klein-ghibli-edit-lora

## Resumen

`zombie9/flux2-klein-ghibli-edit-lora` es un adaptador LoRA para edición de imagen (image-to-image) entrenado sobre el modelo base `black-forest-labs/FLUX.2-klein-base-4B`. Su función es convertir una fotografía de entrada en una versión redibujada con estética de anime pintado a mano al estilo de Studio Ghibli, manteniendo la composición original y, en el caso de retratos, la identidad, la pose y la ropa de las personas presentes.

El adaptador lo publica el usuario `zombie9` y se entrenó con musubi-tuner sobre 415 pares de imágenes (foto de control y versión Ghibli como objetivo) durante 4 épocas y 1660 pasos. La versión publicada es el checkpoint del paso 1600, que sustituye a una versión anterior del 16 de diciembre de 2026. El repositorio pesa 0,3 GB e incluye el peso LoRA en float32 (92,4 MB), un script de inferencia independiente de ComfyUI y los ficheros de entrenamiento.

Es relevante porque demuestra un flujo de edición de imagen con preservación estricta de composición y sin añadir personas inventadas en paisajes, un fallo habitual en este tipo de adaptadores. La licencia Apache 2.0 y la disponibilidad de un script reproducible con parámetros fijos (40 pasos, CFG 4.0, seed 42) facilitan su evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion FLUX.2-klein-base-4B (DiT + VAE + codificador de texto Qwen3-4B) |
| Parametros totales | No disponible para el LoRA (peso en disco de 92,4 MB en float32); el modelo base tiene 4B |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El LoRA se distribuye en float32; en inferencia se recomienda fp8 para el DiT y para el codificador de texto (`--fp8_text_encoder`, `--fp8_scaled`) |
| Idiomas soportados | Ingles y chino (prompts de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`ghibli_klein4b_edit_step1600.safetensors`, 92,4 MB) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango bajo pensado para el modelo de difusión FLUX.2-klein-base-4B, que combina un DiT, un VAE (`ai-toolkit/flux2_vae`) y el codificador de texto Qwen3-4B. El LoRA se entrenó con musubi-tuner sobre 415 pares emparejados de fotos y sus versiones en estilo Ghibli, durante 4 épocas y un total de 1660 pasos. No se empleó palabra de activación (trigger word); en su lugar se usan dos prompts canónicos distintos según el escenario (paisaje vacío o retrato con personas).

Se revisaron 9 checkpoints (200, 400, 600, 800, 1000, 1200, 1400, 1600 y 1660) y se seleccionó el paso 1600 por su equilibrio entre transferencia de estilo y fidelidad a la imagen original; los pasos 1400 y 1660 dan resultados cercanos. El entrenamiento es de tipo supervisado sobre pares imagen-imagen, sin información sobre RLHF o DPO. El autor indica la ausencia de prompt negativo específico: musubi-tuner usa por defecto un espacio `" "` para este modelo base no destilado, y el CFG 4.0 es un genuino classifier-free guidance.

## Capacidades

- Edición de imagen image-to-image: redibuja una foto en estilo anime pintado a mano tipo Studio Ghibli.
- Preservación de composición: mantiene el encuadre y la disposición del original.
- Transferencia de estilo controlada: colores planos suaves, cel shading suave y luz cálida.
- Preservación de personas en retratos: misma identidad, pose, ropa y composición.
- No invención de personas en paisajes: criterio de aceptación explícito ("landscapes must not gain invented people") verificado en 9 checkpoints.
- Soporte bilingüe de prompts (inglés y chino).
- Modo por lotes mediante `--from_file` de musubi-tuner.
- Requiere clasificar previamente el escenario (paisaje o personas) y aplicar el prompt correspondiente sin mezclarlos.
- Script `infer.py` independiente de ComfyUI; no requiere negative prompt (se usa un espacio).

## Casos de uso

- Rotoscopia de paisajes: convertir fotos de viaje en fondos de animación manteniendo composición, con prompt de escena vacía para evitar personas inventadas.
- Retratos ilustrados para merchandising: transformar retratos de clientes preservando identidad, pose y vestuario, pensado para productos personalizados.
- Storyboarding y previsualización: generar viñetas estilizadas de localizaciones reales antes de producir anime o cómic.
- Fondos para videojuegos y animación: convertir material fotográfico en fondos con estética Ghibli a 1024 px de lado mayor.
- Prototipado editorial: portadas y artículos con imágenes estilizadas a partir de fotos de archivo bajo licencia Apache 2.0.
- Cadena de edición reproducible: pipelines con parámetros fijos (40 pasos, CFG 4.0, seed 42, fuerza 1.0) que permiten repetir resultados de forma determinista.
- Comparación entre estilificadores: el autor referencia una versión equivalente entrenada sobre Qwen-Image-Edit-2511 para validar estilo con el mismo dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El repositorio solo aporta validación cualitativa mediante imágenes de ejemplo (paisajes y retratos) y el criterio de aceptación de no añadir personas en paisajes, comprobado en 9 checkpoints.

## Requisitos de hardware

- El LoRA pesa 92,4 MB en float32; el coste de inferencia lo domina el base FLUX.2-klein-base-4B con VAE y Qwen3-4B como codificador de texto.
- Se recomienda ejecutar con `--fp8_scaled` y `--fp8_text_encoder` para reducir VRAM.
- El autor indica `--blocks_to_swap 12` como opción cuando hay VRAM insuficiente, lo que apunta a que el flujo completo requiere más memoria de la habitual en GPU de consumo.
- No se especifican cifras exactas de VRAM recomendada ni GPU concretas (A100, H100, RTX 4090, etc.) en la información disponible.
- Opciones de despliegue: musubi-tuner (`flux_2_generate_image.py`) y el script `infer.py` incluido; no se indica soporte oficial para vLLM, Ollama, llama.cpp o TGI, dado que es un modelo de difusión.
- Latencia y throughput no disponibles; el autor fija 40 pasos de inferencia por imagen como configuración de referencia.
- Resolución de salida de referencia: lado mayor de 1024 px, manteniendo el aspecto del original con lados múltiplos de 16.

## Comparativa con modelos similares

| Modelo | Base | Parametros LoRA | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| zombie9/flux2-klein-ghibli-edit-lora | FLUX.2-klein-base-4B | 92,4 MB (float32) | No aplica | Sin benchmarks; validación cualitativa en 9 checkpoints | Apache 2.0 | Hugging Face (281 descargas) |
| zombie9/ghibli-qwen-edit-lora | Qwen-Image-Edit-2511 | No disponible | No aplica | Referencia del autor para comparar estilo | No disponible | Hugging Face |
| FLUX.2-klein-base-4B (base sin LoRA) | - | - | No aplica | No disponible | No disponible en esta ficha | Hugging Face (`black-forest-labs`) |

No se dispone de más datos de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado benchmarks cuantitativos (FID, CLIP, preferencia humana) que respalden la calidad de forma objetiva.
- La edición solo cubre el estilo Ghibli; no es un adaptador generalista.
- Requiere seleccionar el prompt correcto según el escenario (paisaje frente a personas); mezclarlos puede degradar el resultado.
- El checkpoint recomendado es el paso 1600; los pasos 1400 y 1660 dan resultados similares y no se garantiza la consistencia de otros.
- Riesgo de deriva de identidad en retratos no documentado con métricas, solo con inspección visual de ejemplos.
- La licencia Apache 2.0 cubre el LoRA; las condiciones del modelo base (FLUX.2-klein-base-4B) y del VAE deben verificarse aparte antes de uso comercial en producción.
- No hay información sobre sesgos demográficos o de estilo; el umbral de seguridad recae en el modelo base.
- La model card está redactada principalmente en chino; los prompts de referencia se ofrecen en inglés.
- Depende de Qwen3-4B como codificador de texto y del VAE de `ai-toolkit/flux2_vae`; la instalación completa exige descargar varios modelos base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zombie9/flux2-klein-ghibli-edit-lora
- Modelo base FLUX.2-klein-base-4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- LoRA de referencia Ghibli sobre Qwen-Image-Edit-2511: https://huggingface.co/zombie9/ghibli-qwen-edit-lora
- Codificador de texto Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- VAE: https://huggingface.co/ai-toolkit/flux2_vae
- musubi-tuner (repositorio de entrenamiento e inferencia): https://github.com/kohya-ss/musubi-tuner
