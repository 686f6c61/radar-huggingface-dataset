# ThakiCloud/ThakiImage-FewStep-v0.2

## Resumen

ThakiImage-FewStep-v0.2 es un adaptador LoRA de destilación para generación de imágenes texto-a-imagen, desarrollado por ThakiCloud sobre el modelo base `Qwen/Qwen-Image-2.1`. Su propósito es reducir el número de pasos de muestreo de 40 a 5 sin pérdida apreciable de calidad, mediante destilación DMD2 (Distribution Matching Distillation 2). El adaptador tiene rango 64, 224 módulos y un tamaño de 335,6 MB en BF16, y se distribuye como archivo `safetensors` compatible con la librería `diffusers` y con ComfyUI.

La relevancia de este lanzamiento radica en que permite inferencia de texto-a-imagen en 5 pasos sin CFG (classifier-free guidance), lo que reduce drásticamente el coste computacional frente al modelo base de 40 pasos. Es una versión de investigación (research preview) publicada bajo licencia Qwen Research, restringida a uso no comercial y de evaluación. El adaptador fue entrenado exclusivamente con prompts de texto (33.305 prompts propios, sin imágenes externas) y evaluado en un conjunto sellado de 300 prompts con métricas automáticas (PickScore, CLIP-H, SigLIP 2, exactitud de renderizado de texto y diversidad por semilla), sin evaluación humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 64, 224 módulos) sobre el modelo de difusión `Qwen/Qwen-Image-2.1` |
| Parametros totales | 335.604.272 bytes en BF16 (adaptador LoRA); parámetros del modelo base no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo texto-a-imagen; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | BF16 (único formato publicado); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Qwen Research License (uso de investigación y evaluación, no comercial) |
| Formato de pesos | `safetensors` (`thakiimage_fewstep_5step_v0.2.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se construye como un LoRA de rango 64 con 224 módulos inyectados sobre el modelo base `Qwen/Qwen-Image-2.1`. El entrenamiento emplea destilación DMD2 en 5 pasos, con 1.200 actualizaciones, batch global de 4 y una única semilla, partiendo del checkpoint original del modelo base (sin pesos de adaptadores anteriores de ThakiCloud). El calendario de sigmas propio del adaptador es `[1.0, 0.94, 0.8571429, 0.6666667, 0.4]`, al que el scheduler añade el 0 final; la inferencia se realiza sin CFG.

Los datos de entrenamiento consisten en 33.305 prompts de texto generados por el propio esquema de categorías de ThakiCloud, prompts escritos por un modelo de lenguaje (Qwen3.8-27B, Apache-2.0) y plantillas propias de renderizado de texto. No se usaron datasets externos de prompts ni imágenes. La evaluación se realizó sobre un conjunto sellado de 300 prompts (243 de PartiPrompts y 57 de renderizado de texto), verificado contra los prompts de entrenamiento con 0 duplicados exactos y 0 casi-duplicados (Jaccard de 3-gramas >= 0,6). Cabe señalar que los prompts de renderizado de texto comparten plantillas y vocabulario con los de entrenamiento, por lo que esa parte de la evaluación no es completamente fuera de distribución.

## Capacidades

- Generación de imágenes texto-a-imagen en 5 pasos de muestreo sin CFG.
- Renderizado de texto en imagen (text rendering), evaluado con 57 prompts específicos.
- Compatibilidad con `diffusers` mediante `inference.py` y con ComfyUI mediante workflows predefinidos (grafo y formato API).
- Integración como LoRA sobre el modelo base `Qwen/Qwen-Image-2.1`, con escala de LoRA 1.0.
- Resolución evaluada de 1024x1024 en BF16.
- Soporte de prompts en inglés únicamente.
- No se documentan capacidades de edición de imagen (existe un adaptador separado, `ThakiImage-Edit-FewStep-v0.1`), tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Generación rápida de imágenes en investigación: el adaptador permite obtener imágenes en 5 pasos en lugar de 40, lo que facilita experimentación iterativa con muchos prompts en entornos de evaluación académica.
- Renderizado de texto en carteles y rótulos: el adaptador obtiene 51 de 57 aciertos exactos de texto en el conjunto sellado, frente a 44 del modelo base de 40 pasos, por lo que es adecuado para prototipos de carteles, letreros y banners con texto legible.
- Integración en ComfyUI para flujos de trabajo de diseño: los workflows incluidos (`thakiimage_fewstep_v0.2_5step.json` y su versión API) permiten desplegar el adaptador en pipelines visuales sin escribir código, cargando el LoRA en `models/loras/`.
- Evaluación comparativa de técnicas de destilación: al publicar lineage limpio, checksum SHA256 y métricas con intervalos de confianza bootstrap, sirve como referencia reproducible para estudiar DMD2 en modelos de difusión.
- Prototipado de aplicaciones de generación de imágenes con presupuesto computacional limitado: al eliminar CFG y reducir pasos, el coste por imagen disminuye, lo que resulta útil en entornos de investigación con GPUs consumer.
- Generación de conjuntos de datos sintéticos para investigación: la diversidad por semilla (LPIPS 0.575) y la calidad medida con PickScore (22.561) permiten generar variaciones controladas de un mismo prompt para estudios de percepción o aumento de datos.
- Docencia y demostraciones: la inferencia en 5 pasos y los ejemplos incluidos (grid A y grid B) facilitan demostraciones en vivo de destilación de modelos de difusión.

## Benchmarks y rendimiento

Evaluación sobre conjunto sellado de 300 prompts (243 PartiPrompts + 57 text-rendering), misma semilla por prompt, métricas automáticas:

| Arm | PickScore | CLIP-H | SigLIP 2 | Text exact (de 57) | Seed diversity (LPIPS) |
|---|---|---|---|---|
| Qwen-Image-2.1, 40 pasos (referencia) | 22.284 | 35.923 | 17.487 | 44 | 0.609 |
| Adaptador 5 pasos anterior (v0.1 5-step) | 22.373 | 35.575 | 16.875 | 52 | 0.548 |
| Este adaptador, 5 pasos | 22.561 | 36.367 | 17.243 | 51 | 0.575 |
| Delta vs. adaptador anterior | +0.188 [+0.095, +0.281] | +0.792 [+0.260, +1.287] | +0.368 [+0.061, +0.663] | -1 (-1.75 pp) | +0.027 |
| Delta vs. referencia 40 pasos (no es gate) | +0.277 [+0.179, +0.371] | +0.444 [-0.095, +0.950] | -0.245 [-0.564, +0.081] | +7 | -0.034 |

Los intervalos son IC bootstrap al 95% con 10.000 remuestreos. Frente a la referencia de 40 pasos, el adaptador supera en PickScore; las diferencias en CLIP-H y SigLIP 2 tienen intervalos que incluyen cero (no se detecta diferencia, no implica igualdad). No se ha comparado contra el modelo oficial `Qwen/Qwen-Image-2.1-Turbo` (8 pasos). No se realizó evaluación humana.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador pesa 335,6 MB en BF16, pero requiere cargar el modelo base `Qwen/Qwen-Image-2.1` completo (pesos del base no disponibles en la información proporcionada).
- GPU recomendadas: la verificación en ComfyUI se realizó en una B200 (2026-12-13, una ejecución, 24 pares prompt/semilla).
- Cabe en GPU consumer: no disponible (depende del modelo base, no documentado).
- Opciones de despliegue: `diffusers` (script `inference.py` con `--adapter`), ComfyUI (workflows `thakiimage_fewstep_v0.2_5step.json` y `thakiimage_fewstep_v0.2_5step_api.json`), con archivos base de `Comfy-Org/Qwen-Image-2.1` (revisión `aacf31a6d48e707f352ecba714cee0680da3479b`): `diffusion_models/qwen_image_2.1_bf16.safetensors`, `vae/qwen_image_2.1_vae_bf16.safetensors`, `text_encoders/qwen3vl_8b_bf16.safetensors`.
- Latencia y throughput: no disponibles. Se documenta que las salidas en ComfyUI y Diffusers no son idénticas píxel a píxel (PSNR mediano 23,5).

## Comparativa con modelos similares

| Modelo | Base | Pasos | PickScore | CLIP-H | SigLIP 2 | Text exact (de 57) | Licencia |
|---|---|---|---|---|---|---|---|
| ThakiImage-FewStep-v0.2 | Qwen-Image-2.1 | 5 | 22.561 | 36.367 | 17.243 | 51 | Qwen Research (no comercial) |
| ThakiImage-FewStep-v0.1 (5-step) | Qwen-Image-2.1 | 5 | 22.373 | 35.575 | 16.875 | 52 | Qwen Research (no comercial) |
| Qwen-Image-2.1 (base) | — | 40 | 22.284 | 35.923 | 17.487 | 44 | Qwen Research (no comercial) |
| Qwen-Image-2.1-Turbo (oficial) | Qwen-Image-2.1 | 8 | No disponible | No disponible | No disponible | No disponible | No disponible |

El adaptador v0.2 mejora al v0.1 en PickScore, CLIP-H y SigLIP 2, con un descenso de un prompt en exactitud de texto. Frente al base de 40 pasos, mejora PickScore y renderizado de texto, con diferencias no concluyentes en CLIP-H y SigLIP 2. La comparación con el Turbo oficial de 8 pasos no se ha realizado.

## Limitaciones y advertencias

- Licencia Qwen Research: uso restringido a investigación y evaluación, no comercial. Cualquier uso en producción comercial requiere licencia adicional.
- Evaluación automática únicamente: no se ha realizado evaluación humana; los resultados provienen de una única ejecución de entrenamiento (una semilla) y un único conjunto sellado usado una vez.
- Los prompts de renderizado de texto comparten plantillas y vocabulario con los de entrenamiento, por lo que esos resultados no son un test completamente fuera de distribución.
- El adaptador requiere reemplazar el scheduler del modelo base por su lista de sigmas propia; si se mantiene el scheduler base, los cinco sigmas se desplazan dos veces y el calendario de muestreo es incorrecto.
- Las salidas en ComfyUI y Diffusers no son idénticas píxel a píxel (PSNR mediano 23,5).
- Solo soporta inglés; no se documentan otros idiomas.
- No se ha comparado con el modelo oficial Turbo de 8 pasos, por lo que no hay base para afirmar superioridad frente a él.
- Riesgo de sesgos y alucinaciones visuales no evaluado en la información disponible; al ser un modelo de generación de imágenes, el riesgo de contenido sesgado o inexacto no está cuantificado.
- El adaptador no incluye el modelo base; es necesario descargar los pesos de `Qwen/Qwen-Image-2.1` (repositorio de 0,3 GB solo para el LoRA).
- En ComfyUI se verificó que los 224 módulos LoRA se aplican con fuerza 1.0 y que los sigmas coinciden con la lista de referencia con tolerancia 1e-7, pero no se documentan pruebas en otras configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/ThakiCloud/ThakiImage-FewStep-v0.2
- Adaptador anterior (v0.1): https://huggingface.co/ThakiCloud/Qwen-Image-2.1-FewStep-v0.1
- Adaptador de edición de imagen: https://huggingface.co/ThakiCloud/ThakiImage-Edit-FewStep-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Archivos base para ComfyUI: https://huggingface.co/Comfy-Org/Qwen-Image-2.1 (revisión `aacf31a6d48e707f352ecba714cee0680da3479b`)
- Ejemplos de salida: `samples/examples_grid_a.jpg`, `samples/examples_grid_b.jpg` (en el repositorio del modelo)
- Workflows ComfyUI: `comfyui/thakiimage_fewstep_v0.2_5step.json`, `comfyui/thakiimage_fewstep_v0.2_5step_api.json` (en el repositorio del modelo)
- Licencia: `LICENSE` (en el repositorio del modelo)
