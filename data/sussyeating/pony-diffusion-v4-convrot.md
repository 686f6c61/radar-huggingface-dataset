# SUSSYEATING/Pony-Diffusion-V4-ConvRot

## Resumen

Pony Diffusion V4 ConvRot es un conjunto de checkpoints cuantizados en precision reducida (INT8, INT6 e INT4) del modelo de difusion text-to-image AstraliteHeart/pony-diffusion-v4, un fine-tuning de Stable Diffusion v1.5 orientado a la generacion de imagenes de personajes antropomorficos y estilizados. Lo publica el usuario SUSSYEATING en Hugging Face como archivos unicos en formato safetensors para ComfyUI, con el objetivo de reducir el peso en disco y mejorar el rendimiento en GPUs de gama media sin requerir nodos adicionales.

El modelo emplea una cuantizacion especifica denominada ConvRot, que mantiene las capas Conv2d, el codificador de texto CLIP ViT-L/14 y el VAE en FP16 mientras cuantiza los pesos restantes con esquemas `int8_tensorwise`, `w6a8_int8` (INT6) y `asym_w4a8_int8` (INT4). Los tres checkpoints (1.87 GB, 1.82 GB y 1.75 GB respectivamente, frente a 2.13 GB en FP16 y 4.27 GB en FP32) se cargan de forma nativa con el nodo `Load Checkpoint` de ComfyUI a partir de la version v0.45.0 mediante los kernels `comfy-kitchen`.

Su relevancia actual radica en que ofrece una via de despliegue ligera para un modelo SD 1.5 afinado que requiere poca VRAM (el autor reporta inferencia en una RTX 5070 de 12 GB con tiempos de 2,44 s por imagen en INT8 y 3,79 s en INT6), y en que conserva metricas de similitud razonables frente al FP16 original incluso en la variante INT4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion v1.5 (UNet + CLIP ViT-L/14 + VAE), fine-tuning pony-diffusion-v4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (resoluciones de imagen 512x512, 768x768, 512x768 y 768x512) |
| Tipos de cuantizacion | FP16 (referencia), BF16 (referencia), INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`) |
| Idiomas soportados | no disponible |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | safetensors (single-file, `diffusion-single-file`) |

Variantes publicadas en el repositorio:

| Variante | Archivo | Tamano | Reduccion vs FP16 / FP32 |
|---|---|---|---|
| INT8 ConvRot | `pony-diffusion-v4-int8-convrot.safetensors` | 1,87 GB | -12,5 % / -56,3 % |
| INT6 ConvRot | `pony-diffusion-v4-int6-convrot.safetensors` | 1,82 GB | -14,9 % / -57,4 % |
| INT4 ConvRot | `pony-diffusion-v4-int4-convrot.safetensors` | 1,75 GB | -18,0 % / -59,0 % |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Stable Diffusion v1.5: un UNet para el proceso de difusion, un codificador de texto CLIP ViT-L/14 condicionando la generacion y un VAE que decodifica el espacio latente a imagen. Sobre esa base, AstraliteHeart/pony-diffusion-v4 es un fine-tuning especifico para modelos de personajes y estilos derivados de comunidades tipo Derpibooru, e621 y Gelbooru, con etiquetas de calidad propias (`derpibooru_p_95`, `e621_p_95`, `gelbooru_p_95` como positivas; `derpibooru_p_low` como negativa) y soporte de CLIP skip 1 y 2, siendo 2 la opcion recomendada.

El trabajo de este repositorio no es entrenamiento adicional, sino cuantizacion post-entrenamiento: los pesos FP32 originales se transforman a INT8, INT6 o INT4 mediante ConvRot, manteniendo Conv2d, el CLIP ViT-L/14 y el VAE en FP16. La model card indica que todas las variantes empaquetadas son de un unico ancho de bit, sin capas de respaldo INT8 mezcladas en las versiones INT6 e INT4. No se detalla el numero de pasos de entrenamiento del modelo base, la composicion exacta del dataset derpibooru_p_95, ni si se aplico RLHF o DPO, por lo que esos datos figuran como no disponibles.

## Capacidades

- Generacion de imagenes text-to-image a partir de prompts descriptivos con etiquetas de calidad de Pony Diffusion V4.
- Soporte de resoluciones 512x512, 768x768 y las rectangulares 512x768 y 768x512.
- Compatibilidad con CLIP skip 1 y CLIP skip 2 (este ultimo recomendado por el autor).
- Carga nativa en ComfyUI mediante `Load Checkpoint` (v0.45.0 o superior, con kernels `comfy-kitchen` en GPU CUDA).
- Destaca por su precision: la cuantizacion INT8 conserva una SSIM media de 0,90821 frente a la referencia FP16, mientras que INT4 reduce el tamano a un 18 % menos que FP16 a costa de una caida significativa de calidad.
- Caveat: no hay datos publicados de soporte de tool calling, agentes ni capacidades multimodales de entrada (solo salida de imagen).

## Casos de uso

- Generacion de ilustraciones de personajes estilizados en produccion con ComfyUI: el checkpoint INT8 se carga en el nodo estandar `Load Checkpoint` y permite generar imagenes en 2,44 s por imagen en una RTX 5070 de 12 GB, lo que facilita integrarlo en pipelines de generacion por lotes con etiquetas de calidad de Pony V4.
- Despliegue en GPUs de gama media o incluso consumer con poca VRAM: al mantener Conv2d, CLIP y VAE en FP16 y cuantizar solo los pesos del UNet, la variante INT8 reduce el peso en un 12,5 % respecto a FP16 y el INT4 en un 18 %, manteniendo SSIM y PSNR aceptables en este ultimo caso.
- Prototipado de productos con tematica antropomorfica o de personajes: el modelo base esta afinado especificamente para ese nicho (tags derpibooru/e621/gelbooru), por lo que es adecuado para equipos que diseÃ±an avatares, stickers o ilustraciones de fandoms concretos.
- Pruebas comparativas de cuantizacion en pipelines de investigacion: el repositorio publica metricas JSON detalladas (cosine, SSIM, PSNR, LPIPS por caso) que permiten estudiar el impacto de INT8, INT6 e INT4 frente a FP16 y BF16 en 10 escenarios concretos, lo que es util para evaluar esquemas ConvRot antes de aplicarlos a otros modelos.
- Uso en entornos con almacenamiento limitado: los archivos de 1,87 GB (INT8), 1,82 GB (INT6) y 1,75 GB (INT4) son manipulables en repositorios y contenedores con cuotas estrictas, manteniendo la capacidad de cargarse directamente en ComfyUI sin nodos extra.
- Fine-tuning y distillation a partir del checkpoint: al conservar arquitectura SD 1.5 y formato safetensors estandar de ComfyUI, los checkpoints pueden emplearse como base cuantizada en experimentos de LoRA o adaptaciones ligeras sobre modelos pony-diffusion v4.

## Benchmarks y rendimiento

Metricas reportadas por el autor frente a la referencia FP16 de AstraliteHeart/pony-diffusion-v4, evaluadas en una RTX 5070 de 12 GB sobre 10 casos (512x512, 768x768, 512x768, 768x512, CLIP skip 1 y 2, e image-to-image):

| Variante | Cosine Mean / Min | SSIM Mean / Min | PSNR Mean / Min (dB) | LPIPS Mean / Max | Tiempo medio por imagen |
|---|---|---|---|---|---|
| FP16 Baseline | referencia | referencia | referencia | referencia | 2,74 s |
| BF16 Reference | 0,98009 / 0,91175 | 0,88591 / 0,80291 | 27,93 / 21,05 | 0,0813 / 0,1455 | 2,89 s |
| INT8 ConvRot | 0,97677 / 0,88675 | 0,90821 / 0,80068 | 28,33 / 22,09 | 0,0677 / 0,1967 | 2,44 s |
| INT6 ConvRot | 0,98196 / 0,92442 | 0,86258 / 0,74224 | 25,41 / 18,80 | 0,1022 / 0,2300 | 3,79 s |
| INT4 ConvRot | 0,97468 / 0,92471 | 0,79915 / 0,68816 | 22,13 / 17,18 | 0,1629 / 0,2773 | 3,52 s |

No se han publicado resultados de benchmarks en la informacion disponible para metricas estandar de generacion de imagenes como FID, CLIP score o evaluaciones humanas. La tabla anterior es la unica comparativa cuantitativa disponible.

## Requisitos de hardware

- VRAM estimada: el autor reporta ejecucion en una RTX 5070 de 12 GB; no se han publicado cifras exactas de VRAM pico para cada variante, pero al tratarse de checkpoints de ~1,8 GB con CLIP y VAE en FP16 se espera un consumo de VRAM sensiblemente inferior al de SD 1.5 FP16 completo.
- GPU recomendadas: cualquier GPU CUDA compatible con ComfyUI v0.45.0 o superior y kernels `comfy-kitchen`. El entorno de pruebas documentado es una RTX 5070 de 12 GB; no se han publicado resultados en A100, H100 ni otras GPU de datacenter.
- Compatibilidad con GPU consumer: si, el modelo esta diseÃ±ado para ejecutarse en GPUs consumer; la RTX 5070 de 12 GB es el caso de referencia documentado. No hay datos especificos para GPUs de 6 u 8 GB.
- Opciones de despliegue: ComfyUI (nativo, `Load Checkpoint`) como via principal. No se documentan otros backends como vLLM o llama.cpp porque el modelo no es un LLM sino un modelo de difusion; no se detalla uso en Automatic1111, Forge ni otros clientes.
- Latencia y throughput estimados: 2,74 s (FP16), 2,89 s (BF16), 2,44 s (INT8), 3,79 s (INT6) y 3,52 s (INT4) por imagen a 30 pasos con sampler `euler` y `normal` en la RTX 5070 de referencia. El autor no reporta throughput agregado ni consumo energetico.

## Comparativa con modelos similares

| Modelo | Arquitectura base | Tamano en disco | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pony Diffusion V4 ConvRot (INT8, este) | SD 1.5 fine-tuned | 1,87 GB | INT8 tensorwise | CreativeML Open RAIL-M | Hugging Face |
| Pony Diffusion V4 ConvRot (INT4, este) | SD 1.5 fine-tuned | 1,75 GB | INT4 asym_w4a8_int8 | CreativeML Open RAIL-M | Hugging Face |
| AstraliteHeart/pony-diffusion-v4 | SD 1.5 fine-tuned | no disponible | FP16 / FP32 sin cuantizar | CreativeML Open RAIL-M | Hugging Face |
| Stable Diffusion 1.5 original | SD 1.5 | ~2,13 GB (FP16) | FP16 | CreativeML Open RAIL-M | Hugging Face / RunwayML |

No se dispone de datos para comparar rendimiento especifico frente a otros modelos de difusion de tematica similar, porque la model card no publica FID, CLIP score ni evaluaciones humanas; la unica comparativa relevante es la cuantizacion interna del propio repositorio (INT8 vs INT6 vs INT4 vs FP16/BF16).

## Limitaciones y advertencias

- Licencia: CreativeML Open RAIL-M impone restricciones de uso basadas en la aplicacion (Attachment A) y obliga a propagar la licencia y el archivo NOTICE en redistribuciones; el uso comercial es posible dentro de esos limites, pero debe revisarse la licencia antes de integrar el modelo en productos.
- El modelo base esta afinado para estilos de fandom concretos (Derpibooru, e621, Gelbooru) y puede reflejar sesgos y contenidos propios de esos datasets; no se documenta una evaluacion de sesgos en la model card.
- Riesgo de alucinacion visual: al ser un modelo de difusion, los prompts ambiguos pueden producir atributos inventados (rostros, texturas, texto ilegible); no se ha publicado evaluacion cuantitativa de fidelidad al prompt.
- El checkpoint INT4 presenta perdida notable de calidad: SSIM media 0,79915 frente a 0,88591 en BF16 y 0,90821 en INT8; PSNR baja a 22,13 dB. Para produccion se recomienda INT8.
- Los numeros de tiempo por imagen (2,44 s en INT8, 3,79 s en INT6, 3,52 s en INT4) son inferiores a la referencia FP16 en el caso de INT8 pero superiores en INT6 e INT4, lo que sugiere que la ganancia de velocidad no es monotona con la reduccion de bits. No se explica la causa en la model card.
- Dependencia de version: la carga nativa requiere ComfyUI v0.45.0 o superior y kernels `comfy-kitchen` con GPU CUDA; no se documenta compatibilidad con otros clientes (Automatic1111, Forge, InvokeAI, Diffusers).
- No se publican datos del proceso de entrenamiento original de pony-diffusion-v4 (numero de imagenes, pasos, dataset exacto), lo que limita la evaluacion de riesgos de sesgo y sobreajuste.
- Repositorio con 0 likes y 360 descargas en el momento de la consulta; la ausencia de comunidad implicita limita el soporte y la validacion independiente de los resultados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SUSSYEATING/Pony-Diffusion-V4-ConvRot
- Modelo base: https://huggingface.co/AstraliteHeart/pony-diffusion-v4
- Licencia CreativeML Open RAIL-M (archivo `LICENSE.md` en el repositorio)
- Archivo `NOTICE` con atribuciones: https://huggingface.co/SUSSYEATING/Pony-Diffusion-V4-ConvRot/blob/main/NOTICE
- Metricas JSON: `metrics/pony_v4_int8.json`, `metrics/pony_v4_int6.json`, `metrics/pony_v4_int4.json` en el repositorio
- Workflow de ComfyUI: `workflows/pony_diffusion_v4_t2i.json` y `workflows/pony_diffusion_v4_t2i.png` en el repositorio
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion disponible.
