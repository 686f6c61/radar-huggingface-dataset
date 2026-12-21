# TensorForger/Steppe-AyVAE-2D

## Resumen

Steppe-AyVAE-2D es un modelo de reescalado (upscaling) de imágenes en espacio latente, desarrollado por TensorForger, que duplica la anchura y altura de una imagen en una sola pasada trabajando sobre los códigos latentes de 48 canales del códec AyVAE-2D. A diferencia de los upscalers clásicos en espacio de píxeles, genera detalle directamente en el latente, incluyendo los bordes de capas transparentes, lo que permite tratar imágenes RGB y RGBA (con canal alfa) sin pasos adicionales de muestreo ni prompt de texto.

El repositorio distribuye cuatro variantes de pesos con arquitectura de flow matching rectificado: un modelo base de 502,3 M de parámetros entrenado con 6 pasos, y tres modelos destilados para inferencia en un solo paso (502,7 M, 102,6 M y 20,3 M). Todas comparten el mismo espacio latente `ayvae_v1`, por lo que son intercambiables entre sí y compatibles con el códec AyVAE-2D.

Su relevancia práctica radica en la integración con ComfyUI mediante el nodo Steppe Upscale Latent y en la posibilidad de encadenar dos pasadas para obtener un factor 4×. El modelo está pensado para flujos de trabajo de generación de imágenes donde el reescalado debe preservar transparencia y fidelidad de bordes, un caso habitual en pipelines de diseño gráfico y assets con alfa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching rectificado en espacio latente (operando sobre códigos `ayvae_v1` de 48 canales); no se detalla la topología interna de la red |
| Parametros totales | 502,7 M (variante 500M 1-step); 502,3 M (500M base); 102,6 M (100M 1-step); 20,3 M (20M 1-step) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en safetensors |
| Idiomas soportados | No aplica (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo opera como un upscaler latente que genera un residuo sobre la entrada alineada mediante flow matching rectificado. El modelo base de 502,3 M de parámetros requiere 6 pasos de muestreo, mientras que las tres variantes restantes están destiladas para inferencia en una sola llamada. Todos los ficheros leen los mismos códigos latentes de 48 canales del códec AyVAE-2D y funcionan únicamente sobre imágenes; el upscaler lee la calibración de opacidad del VAE, incluso para entradas RGB opacas, lo que permite tratar correctamente el canal alfa.

No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La documentación menciona que el modelo 500M base obtiene el menor patch FID sobre el conjunto Axis-V1, pero no se detallan las características de dicho conjunto. Tampoco se especifica la topología interna de la red (transformer, U-Net u otra).

## Capacidades

- Reescalado de imágenes RGB y RGBA en espacio latente, duplicando anchura y altura en una sola pasada (2×), con opción de encadenar dos pasadas para 4×.
- Generación de detalle directamente en el latente, incluyendo los bordes de capas transparentes (canal alfa).
- Funcionamiento sin prompt de texto y sin necesidad de volver a muestrear con el generador original.
- Compatibilidad con imágenes generadas por otros modelos (la documentación cita FLUX.1 Schnell, FLUX.2 Klein 4B, MOSS-Image SFT y Ming-Image 0.2 Design) y con fotografías.
- Integración con ComfyUI mediante los nodos AyVAE Encode, Steppe Upscale Latent, AyVAE Decode y Steppe Translate Latent para partir de latentes de otros VAE.
- Cuatro variantes de pesos intercambiables (500M base de 6 pasos, 500M 1-step, 100M 1-step y 20M 1-step) para ajustar calidad y coste computacional.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling, agentes ni procesamiento de audio o vídeo.

## Casos de uso

- Reescalado de assets con transparencia en pipelines de diseño gráfico: el modelo trata el canal alfa de forma nativa mediante `encode_alpha` y `decode_alpha`, generando los bordes de las capas transparentes directamente en el latente, lo que evita halos y artefactos típicos de los upscalers en espacio de píxeles.
- Ampliación de imágenes generadas por modelos de difusión: al partir de un PNG o de un latente traducido con Steppe Translate Latent, se duplica la resolución sin volver a muestrear con el generador original, preservando la composición y el estilo de la imagen fuente.
- Superresolución de fotografías: la documentación incluye ejemplos con fotografías reales, donde el modelo reconstruye texturas finas (tejidos, pelo, detalles de la piel) en una sola pasada con la variante 500M 1-step.
- Flujos de trabajo en ComfyUI: el nodo Steppe Upscale Latent se inserta entre AyVAE Encode y AyVAE Decode, y se pueden encadenar dos nodos para obtener 4×, lo que facilita su uso en grafos existentes sin reentrenar ni cambiar el modelo generador.
- Generación de versiones de alta resolución para impresión o producción: con la variante 20M 1-step, pensada para salidas grandes, se puede aplicar un 2× o 4× con un coste de memoria reducido al operar sobre latentes de 48 canales en lugar de píxeles.
- Procesado por lotes de catálogos de imágenes: al ser un modelo pequeño (20,3 M a 502,7 M de parámetros) y de un solo paso en tres de sus variantes, es adecuado para reescalar lotes grandes de imágenes en entornos con recursos limitados.
- Integración en cadenas de postprocesado tras modelos de imagen: la compatibilidad con latentes de otros VAE mediante el traductor permite insertar el upscaler al final de pipelines que ya generan imágenes con FLUX u otros modelos citados.

## Benchmarks y rendimiento

La documentación menciona que el modelo 500M base obtiene el menor patch FID sobre el conjunto Axis-V1, y que el ejemplo de la babosa marina sobre coral se midió con velocidades comparadas entre las cuatro variantes. Sin embargo, no se publican en la información disponible tablas con valores numéricos de benchmarks (FID, PSNR, SSIM u otros) ni comparaciones cuantitativas con modelos similares.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 2,5 GB e incluye los cuatro ficheros de pesos; la variante más grande tiene 502,7 M de parámetros, lo que en precisión de 16 bits supone aproximadamente 1 GB de pesos, más el códec AyVAE-2D y los latentes de 48 canales.
- GPU recomendadas: no disponible. Por el tamaño de los pesos, el modelo es susceptible de ejecutarse en GPU de consumo, pero la documentación no especifica modelos concretos.
- Cabe en GPU de consumo: previsiblemente sí para todas las variantes, dado que el mayor de los upscalers tiene 502,7 M de parámetros, aunque no se confirma en la información disponible.
- Opciones de despliegue: ComfyUI (mediante ComfyUI-Steppe 2.0, instalable con `comfy node install steppe` o desde ComfyUI-Manager), con loaders que descargan los ficheros en el primer uso. La documentación menciona instalación manual en `ComfyUI/models/latent_upscale_models/` para el upscaler y `ComfyUI/models/vae/` para `ayvae_2d.safetensors`. También se ofrece una demo en Hugging Face Spaces. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de imagen.
- Latencia y throughput estimados: la documentación indica que se compararon las velocidades medidas de las cuatro variantes en el ejemplo de la babosa marina, pero los valores no están incluidos en la información disponible.

## Comparativa con modelos similares

No se dispone de datos cuantitativos de modelos comparables en la información proporcionada. Como referencia cualitativa, dentro del propio repositorio se comparan cuatro variantes del mismo modelo:

| Variante | Pasos | Parámetros | Uso previsto |
|---|---:|---:|---|
| `steppe_ayvae_2d_500M_1step.safetensors` | 1 | 502,7 M | Predeterminada para imágenes finales |
| `steppe_ayvae_2d_500M_base.safetensors` | 6 | 502,3 M | Menor patch FID en Axis-V1 |
| `steppe_ayvae_2d_100M_1step.safetensors` | 1 | 102,6 M | Modelo de un paso más pequeño |
| `steppe_ayvae_2d_20M_1step.safetensors` | 1 | 20,3 M | El más pequeño, útil para salidas grandes |

No se identifican en la información disponible alternativas externas de la misma categoría (upscalers latentes con soporte RGBA) con las que establecer una comparación de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- El modelo funciona únicamente sobre imágenes y sobre los códigos latentes del códec AyVAE-2D; no es un modelo de texto y no admite prompts.
- El reescalado es de 2× por pasada; para 4× es necesario encadenar dos pasadas, lo que acumula posibles artefactos.
- La documentación advierte de que las diferencias entre las tres variantes más grandes (20M, 100M y 500M one-step) son sutiles, por lo que la elección entre ellas depende más del coste computacional que de la calidad percibida.
- El modelo 500M base requiere 6 pasos, frente a 1 paso de las variantes destiladas, lo que implica mayor coste de inferencia a cambio de un menor patch FID en Axis-V1.
- No se dispone de información sobre sesgos, tasas de alucinación ni comportamiento en dominios fuera de los ejemplos mostrados (imágenes generadas y fotografías).
- La licencia MIT permite uso comercial sin restricciones conocidas, pero no se documentan condiciones adicionales ni avisos sobre datos de entrenamiento.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el repositorio se creó y actualizó el 21 de diciembre de 2026, por lo que no hay evidencia pública de uso en producción.
- No se especifican requisitos de VRAM ni latencias medidas en la información disponible, lo que dificulta planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TensorForger/Steppe-AyVAE-2D
- Códec AyVAE-2D: https://huggingface.co/TensorForger/AyVAE-2D
- Galería interactiva: https://huggingface.co/spaces/TensorForger/Steppe-2-Gallery
- Demo de reescalado: https://huggingface.co/spaces/TensorForger/Steppe
- Colección Steppe 2: https://huggingface.co/collections/TensorForger/steppe-2-6b28d25d42795f912a66bdd2
- Repositorio ComfyUI-Steppe: https://github.com/TensorForger/ComfyUI-Steppe
