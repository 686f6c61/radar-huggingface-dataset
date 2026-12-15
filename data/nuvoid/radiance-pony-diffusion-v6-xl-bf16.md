# nuvoid/radiance-pony-diffusion-v6-xl-bf16

## Resumen

Radiance Pony Diffusion V6 XL BF16 es una conversión al contenedor RAD2 del modelo de generación de imágenes Pony Diffusion V6 XL, un finetune de SDXL publicado originalmente por LyliaEngine. El repositorio, mantenido por nuvoid, distribuye el modelo en un único fichero `.rad` de 6,39 GiB (6.859.939.872 bytes) con arquitectura `sdxl` y precisión bf16, pensado para ser servido por el motor de inferencia Radiance 2.9.0 a través de su módulo `arch/sdxl`.

El modelo resuelve generación de imágenes texto-a-imagen (text-to-image) con soporte de prompts negativos, etiquetas de puntuación específicas de Pony (`score_9`, `score_8_up`, etc.) y resolución de hasta 1536x1536 en múltiplos de 32. Es relevante porque empaqueta un checkpoint SDXL popular en un formato de despliegue ligero con métricas de carga y latencia medidas, orientado a flotas de producción.

No se dispone de información sobre el número de parámetros, la longitud de contexto textual ni los idiomas soportados en la documentación proporcionada; el modelo es un difusor de imágenes, no un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SDXL (difusor latente, finetune de Pony Diffusion V6 XL) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no de texto) |
| Tipos de cuantizacion | bf16 unicamente |
| Idiomas soportados | no disponible |
| Licencia | CDLA-Permissive-2.0 |
| Formato de pesos | RAD2 (`.rad`, contenedor Radiance), checkpoint unico |
| Tamano del fichero | 6,39 GiB (6.859.939.872 bytes) |
| SHA256 | `62597c65e1faa1620adf8b0fb03a908972c4c5201cf3589808546017da0eb4f5` |
| Motor de inferencia | Radiance 2.9.0 (`arch/sdxl`) |
| Resoluciones | Multiplos de 32 hasta 1536x1536 |
| Samplers | Euler, Euler ancestral, DPM++ 2M |
| Pasos por defecto | 28 |
| Guidance por defecto | 6.0 |

## Arquitectura y entrenamiento

El modelo es un finetune de SDXL (Stable Diffusion XL) denominado Pony Diffusion V6 XL, convertido desde el checkpoint original de LyliaEngine (`14885f1c`) mediante la herramienta `rad-convert` de la imagen `stilldeadcode/radiance:2.9.0`, aplicando la receta `sdxl-bf16.recipe` con casteo de VAE. El resultado es un checkpoint único en formato RAD2 con arquitectura declarada `sdxl`, acompañado del `tokenizer.json` procedente de `openai/clip-vit-large-patch14`.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste por preferencias; al tratarse de un modelo de difusión, la información relevante sería el dataset de imágenes y el procedimiento de finetune, que no está documentada en la model card. La innovación destacable es el propio formato RAD2 y su integración con Radiance 2.9.0, que sirve SDXL y sus finetunes (Pony, Illustrious, NoobAI) mediante el módulo `arch/sdxl`.

## Capacidades

- Generación de imágenes texto-a-imagen (text-to-image) en resoluciones de hasta 1536x1536, en múltiplos de 32.
- Soporte de prompts negativos.
- Requiere etiquetas de puntuación de Pony (`score_9`, `score_8_up`, etc.) en el prompt para obtener resultados correctos.
- Samplers soportados: Euler, Euler ancestral y DPM++ 2M.
- Valores por defecto: 28 pasos y guidance 6.0.
- Solo bf16; no se documentan otras precisiones.
- No soporta edición con imagen de referencia (reference edits): únicamente texto-a-imagen.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Generación de ilustraciones para contenido editorial o de blog: el modelo produce imágenes a 1024x1024 en 6-9 segundos por imagen en una AMD R9700, lo que permite generar lotes de ilustraciones en pipelines editoriales con prompts etiquetados con `score_9`.
- Creación de assets para videojuegos o prototipado visual: la resolución configurable hasta 1536x1536 en múltiplos de 32 permite generar sprites, fondos o concept art a distintas proporciones sin reescalado posterior.
- Servicio de generación de imágenes en producción: el formato RAD2 y la integración con Radiance 2.9.0 permiten desplegar el modelo en una flota con configuración `fleet.yaml` (prioridad, TTL, `tp: 1`, `max-num-seqs: 2`), con carga medida de 3,2 s y 10,15 GiB en una tarjeta.
- Generación de avatares y retratos estilizados: el estilo Pony, orientado a personajes, encaja con la producción de avatares consistentes mediante prompts con etiquetas de calidad.
- Exploración creativa con prompts negativos: la exclusión explícita de elementos no deseados mediante prompt negativo permite refinar resultados en flujos de diseño iterativo.
- Integración en herramientas de diseño asistido: al ser un checkpoint único con tokenizer incluido, puede embeberse en aplicaciones internas que llamen al motor Radiance mediante su API de servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (FID, CLIP score, etc.) en la información disponible. Los únicos datos de rendimiento medidos son de inferencia en hardware concreto:

| Metrica | Valor |
|---|---|
| Carga del modelo | 3,2 s |
| Memoria en una tarjeta | 10,15 GiB |
| Generacion 1024x1024, 28 pasos (fria) | 9,2 s |
| Generacion 1024x1024, 28 pasos (caliente) | 6,0 s |
| Hardware de medida | 2x AMD R9700 |

## Requisitos de hardware

- VRAM estimada: 10,15 GiB medidos en una AMD R9700 para el modelo completo en bf16.
- GPU recomendadas: AMD R9700 (medida oficial); por tamaño de checkpoint (6,39 GiB) y VRAM observada, cabría esperar funcionamiento en GPUs con al menos 12-16 GiB, aunque no se documentan pruebas en otras tarjetas.
- Cabe en GPU de consumo: no confirmado en la documentación; el requisito medido de 10,15 GiB sugiere que GPUs de consumo con 12 GiB o más podrían ejecutarlo, pero no hay datos oficiales.
- Opciones de despliegue: Radiance 2.9.0 (motor oficial, módulo `arch/sdxl`), con configuración mediante `fleet.yaml`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un difusor en formato RAD2).
- Latencia y throughput: 6,0 s en caliente y 9,2 s en frío por imagen 1024x1024 a 28 pasos; `max-num-seqs: 2` en la configuración de ejemplo.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Pony Diffusion V6 XL (original, LyliaEngine) | SDXL finetune | no disponible | no disponible | CDLA-Permissive-2.0 | safetensors (checkpoint original) |
| Radiance Pony Diffusion V6 XL BF16 (este) | SDXL finetune | no disponible | no disponible | CDLA-Permissive-2.0 | RAD2 (`.rad`) |
| SDXL base (Stability AI) | SDXL | no disponible | no disponible | licencia Stability AI (no disponible en detalle) | safetensors |
| Illustrious / NoobAI | SDXL finetunes | no disponible | no disponible | no disponible | safetensors |

La comparativa se limita a la arquitectura y el formato, ya que no hay datos de parámetros ni benchmarks en la información disponible. La diferencia clave frente al checkpoint original es el empaquetado en RAD2 para el motor Radiance y la precisión bf16 fija.

## Limitaciones y advertencias

- Solo bf16: no hay versiones cuantizadas (fp16, fp8, int8) en este repositorio.
- Solo texto-a-imagen: no soporta edición con imagen de referencia.
- Requiere etiquetas de puntuación de Pony (`score_9`, `score_8_up`, etc.) en el prompt; sin ellas los resultados pueden degradarse.
- Formato propietario RAD2: solo utilizable con el motor Radiance 2.9.0; no es directamente cargable en difusores estándar como diffusers o ComfyUI sin conversión.
- Licencia CDLA-Permissive-2.0: permisiva, pero conviene revisar sus términos para uso comercial y atribución; el modelo original es de LyliaEngine y se basa en SDXL de Stability AI.
- Riesgo de sesgos y alucinaciones visuales inherente a los modelos de difusión: no se documentan análisis de sesgo ni evaluaciones de seguridad.
- No se documentan idiomas soportados ni comportamiento con prompts en castellano.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.
- El modelo se publica como conversión comunitaria; la precisión y fidelidad de la conversión respecto al checkpoint original no están verificadas más allá del hash SHA256.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nuvoid/radiance-pony-diffusion-v6-xl-bf16
- Modelo original Pony Diffusion V6 XL (LyliaEngine): https://huggingface.co/LyliaEngine/Pony_Diffusion_V6_XL
- Tokenizer CLIP: https://huggingface.co/openai/clip-vit-large-patch14
- Imagen del motor Radiance: `stilldeadcode/radiance:2.9.0` (no se proporciona URL)
- Paper, blog o demo: no disponibles en la información proporcionada.
