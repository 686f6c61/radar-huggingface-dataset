# NTRanch/stable-diffusion-v1-5

## Resumen

Este repositorio es un espejo sin modificaciones del archivo `v1-5-pruned-emaonly.safetensors` de Stable Diffusion v1.5, publicado originalmente por Runway ML y CompVis. No se trata de un modelo nuevo ni de un ajuste fino: el autor, NTRanch, lo describe explicitamente como una copia byte a byte del original, verificada por hash SHA-256 contra el repositorio de origen, con el objetivo de servir como archivo de re-descarga. Cualquier evaluacion tecnica debe remitirse, por tanto, al modelo upstream Stable Diffusion 1.5.

Stable Diffusion 1.5 es un modelo de difusion latente texto-a-imagen de aproximadamente 860 millones de parametros en el UNet, con un codificador de texto CLIP ViT-L/14 y un autoencoder VAE, capaz de generar imagenes de 512x512 pixeles a partir de prompts en lenguaje natural. Su relevancia actual es fundamentalmente historica y de ecosistema: sigue siendo la base de una enorme cantidad de ajustes finos (LoRA, DreamBooth, ControlNet) y de herramientas de generacion local.

Dado que el repositorio no aporta documentacion tecnica propia, los datos de esta ficha proceden del conocimiento publico del modelo upstream. El repositorio en si no incluye pipeline declarado ni informacion de idiomas, y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (UNet + VAE + codificador de texto CLIP ViT-L/14) |
| Parametros totales | Aproximadamente 860 M en el UNet; alrededor de 1,0-1,1 G sumando VAE y CLIP (cifra no declarada en el repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 77 tokens de prompt (limite del codificador CLIP) |
| Tipos de cuantizacion | El archivo distribuido es safetensors en fp16; admite conversion a fp32 y a formatos de 8 bits para difusion (no documentado en el repositorio) |
| Idiomas soportados | No disponible en el repositorio; el codificador CLIP esta entrenado principalmente en ingles |
| Licencia | CreativeML Open RAIL-M (declarada como openrail en el repositorio) |
| Formato de pesos | safetensors (`v1-5-pruned-emaonly.safetensors`) |

## Arquitectura y entrenamiento

Stable Diffusion 1.5 emplea una arquitectura de difusion latente: un autoencoder variational comprime la imagen a un espacio latente de menor dimension, un UNet aprende a eliminar ruido en ese espacio latente condicionado por el texto, y un codificador CLIP ViT-L/14 convierte el prompt en embeddings. El archivo `pruned-emaonly` contiene unicamente los pesos EMA del UNet, sin el modulo de seguridad ni los pesos no EMA, lo que reduce el tamano del archivo.

El entrenamiento upstream se realizo sobre el dataset LAION-2B (en ingles) con aproximadamente 512x512 pixeles de resolucion. No se dispone en el repositorio de detalles sobre numero exacto de pasos, composicion del dataset ni uso de RLHF o DPO; estos datos deben consultarse en la model card y el paper de Stable Diffusion. El presente repositorio no introduce ninguna innovacion tecnica: es un espejo sin modificaciones.

## Capacidades

- Generacion de imagenes texto-a-imagen a 512x512 pixeles a partir de prompts en lenguaje natural.
- Generacion condicionada por imagen (img2img) y por mascaras (inpainting) si se usa con los pipelines adecuados, aunque el archivo es solo el UNet.
- Base para ajuste fino: al ser el checkpoint canonico de SD 1.5, es punto de partida habitual de LoRA, DreamBooth y textual inversion.
- Compatibilidad con ControlNet, IP-Adapter y otros modulos de control desarrollados para la familia SD 1.x.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo generativo de imagenes, no un modelo de lenguaje.
- Capacidad multilingue limitada: el codificador CLIP responde principalmente a prompts en ingles.

## Casos de uso

- Archivo y re-descarga fiable: el proposito declarado del repositorio es conservar una copia verificada por hash del checkpoint original, util si el repositorio upstream cambia o desaparece.
- Generacion de imagenes local en hardware de consumo: el UNet de ~860 M permite inferencia en GPU con 4-8 GB de VRAM, adecuado para prototipado en equipos modestos.
- Punto de partida para ajustes finos: investigadores que necesitan el checkpoint canonico de SD 1.5 para entrenar LoRA o DreamBooth sobre un estilo o sujeto concreto.
- Reproducibilidad de experimentos: al ser byte-identico al original, sirve para replicar resultados publicados que citan `v1-5-pruned-emaonly.safetensors`.
- Integracion en pipelines de difusion: puede cargarse con Diffusers, ComfyUI o Automatic1111 como UNet base para flujos con ControlNet.
- Docencia y experimentacion con difusion latente: su tamano moderado y su condicion de referencia lo hacen util para explicar el funcionamiento de los modelos de difusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas (FID, CLIP score ni similares) y, al ser un espejo, no aporta evaluacion propia.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB en fp16 para generar a 512x512; en torno a 2-3 GB con cuantizacion a 8 bits o con optimizaciones de atencion.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 4-8 GB de VRAM.
- Opciones de despliegue: Diffusers (PyTorch), ComfyUI, Automatic1111 WebUI, InvokeAI; tambien existen conversiones a GGUF para llama.cpp/stable-diffusion.cpp.
- Latencia y throughput: no disponibles en el repositorio; dependen en gran medida de la GPU y del scheduler empleado.

## Comparativa con modelos similares

| Modelo | Parametros (UNet) | Resolucion nativa | Contexto de prompt | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stable Diffusion 1.5 (este espejo) | ~860 M | 512x512 | 77 tokens | CreativeML Open RAIL-M | Hugging Face (upstream y espejo) |
| Stable Diffusion 2.1 | ~865 M | 768x768 | 77 tokens | CreativeML Open RAIL++-M | Hugging Face |
| SDXL 1.0 | ~2,6 G | 1024x1024 | 77 tokens (con pooling adicional) | CreativeML Open RAIL++-M | Hugging Face |
| SD 3.5 Medium | ~2,5 G | 1024x1024 | hasta 512 tokens (segun variante) | Stability AI Community License | Hugging Face |

La comparativa se basa en datos publicos de los modelos upstream; el repositorio consultado no aporta mediciones propias. SD 1.5 sigue siendo el mas ligero y el de mayor ecosistema de ajustes finos, pero ofrece menor resolucion nativa y menor calidad que SDXL o SD 3.5.

## Limitaciones y advertencias

- Es un espejo sin modificaciones: no incorpora mejoras, correcciones ni ajustes de seguridad respecto al original.
- Riesgo de sesgos: el entrenamiento sobre LAION-2B en ingles puede reproducir sesgos de genero, etnia y cultura, y degrada la calidad con prompts en otros idiomas.
- Alucinacion visual: puede generar anatomias incorrectas, texto ilegible y composiciones incoherentes, especialmente con prompts complejos.
- Limite de contexto: 77 tokens de prompt, insuficiente para instrucciones largas o detalladas.
- Restricciones de licencia: CreativeML Open RAIL-M permite uso comercial pero impone restricciones de uso (no generar contenido ilegal, danino o de vigilancia no consentida); estas restricciones se heredan a los destinatarios.
- El repositorio no declara pipeline ni idiomas, y no registra descargas ni likes, por lo que su mantenimiento y trazabilidad futura no estan garantizados.
- Para produccion se recomienda usar el repositorio upstream o un checkpoint con model card completa y evaluacion de seguridad.

## Enlaces

- Repositorio del espejo: https://huggingface.co/NTRanch/stable-diffusion-v1-5
- Repositorio upstream: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Paper de Stable Diffusion (High-Resolution Image Synthesis with Latent Diffusion Models): https://arxiv.org/abs/2112.10752
- Repositorio de Diffusers: https://github.com/huggingface/diffusers
- Licencia CreativeML Open RAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
