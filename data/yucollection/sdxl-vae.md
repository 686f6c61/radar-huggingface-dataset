# YuCollection/sdxl-vae

## Resumen

SDXL-VAE es el autoencoder variacional (VAE) utilizado en la familia de modelos de difusion latente SDXL, desarrollado originalmente por Stability AI. Su funcion es codificar imagenes a un espacio latente comprimido y decodificarlas de vuelta a pixeles; el modelo de difusion opera sobre ese espacio latente, mientras que el VAE determina la calidad de los detalles de alta frecuencia en la imagen final. Esta ficha corresponde a un espejo subido por el usuario YuCollection al Hub de Hugging Face.

La innovacion respecto al VAE original de Stable Diffusion (kl-f8) es el entrenamiento con un tamano de lote mucho mayor (256 frente a 9) y el seguimiento de pesos mediante media movil exponencial (EMA), lo que mejora todas las metricas de reconstruccion evaluadas. El modelo contiene aproximadamente 83,6 millones de parametros y se distribuye en formato safetensors compatible con la libreria diffusers.

Es relevante porque cualquier pipeline de SDXL o de modelos derivados necesita un VAE de calidad para evitar artefactos en la decodificacion, y este modelo se puede integrar directamente como argumento `vae` en las pipelines de diffusers sin cambios adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder variacional (VAE) para difusion latente, factor de compresion f8 |
| Parametros totales | 83.653.863 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | safetensors (compatible con diffusers) |

## Arquitectura y entrenamiento

El modelo es un autoencoder variacional con factor de compresion espacial f8, la misma arquitectura empleada en el VAE original de Stable Diffusion (kl-f8), pero reentrenada con un lote de 256 imagenes frente a las 9 del entrenamiento original y con seguimiento de pesos mediante EMA. El VAE fija el espacio latente sobre el que opera el modelo de difusion SDXL; la composicion semantica la realiza el modelo de difusion, mientras que el VAE controla la fidelidad de los detalles locales y de alta frecuencia al decodificar.

No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni el uso de tecnicas de ajuste adicionales. La evaluacion publicada compara la reconstruccion del VAE frente al kl-f8 original y al f8-ft-MSE en COCO 2017 (256x256, 5000 imagenes de validacion), mostrando mejoras en rFID, PSNR, SSIM y PSIM.

## Capacidades

- Codificacion y decodificacion de imagenes en el espacio latente de SDXL (factor f8).
- Reconstruccion de imagenes con mayor fidelidad de detalle que el VAE original de Stable Diffusion.
- Integracion directa en pipelines de diffusers mediante el argumento `vae` de `StableDiffusionPipeline` y clases equivalentes.
- Uso como componente de decodificacion en flujos de generacion de imagen con modelos SDXL y derivados.
- No es un modelo de texto: no soporta generacion de lenguaje, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni capacidades de audio.

## Casos de uso

- Generacion de imagenes con SDXL: sustituir el VAE por defecto en una pipeline de diffusers para mejorar la nitidez y reducir artefactos en la decodificacion final.
- Ajuste fino de modelos de difusion: usar este VAE como espacio latente fijo al entrenar LoRA o DreamBooth sobre SDXL, garantizando coherencia con el VAE de referencia.
- Pipelines de img2img e inpainting: codificar la imagen de entrada y decodificar el resultado con un VAE de mayor calidad de reconstruccion, lo que reduce perdida de detalle en zonas no modificadas.
- Evaluacion comparativa de VAEs: emplear las metricas publicadas (rFID, PSNR, SSIM, PSIM) como referencia al comparar autoencoders alternativos en tareas de reconstruccion.
- Investigacion en difusion latente: experimentar con el espacio latente de SDXL sin necesidad de reentrenar el autoencoder.
- Despliegue en produccion de servicios de imagen: integrar el VAE en servidores de inferencia basados en diffusers para generar imagenes de mayor calidad percibida sin cambiar el modelo de difusion.

## Benchmarks y rendimiento

Resultados de reconstruccion en COCO 2017 (256x256, validacion, 5000 imagenes):

| Modelo | rFID | PSNR | SSIM | PSIM | Comentarios |
|---|---|---|---|---|---|
| SDXL-VAE | 4.42 | 24.7 +/- 3.9 | 0.73 +/- 0.13 | 0.88 +/- 0.27 | Usado en SDXL |
| Original (kl-f8) | 4.99 | 23.4 +/- 3.8 | 0.69 +/- 0.14 | 1.01 +/- 0.28 | Usado en SD |
| ft-MSE | 4.70 | 24.5 +/- 3.7 | 0.71 +/- 0.13 | 0.92 +/- 0.27 | Reentrenado con EMA, enfasis en MSE |

SDXL-VAE obtiene el mejor rFID, PSNR y SSIM de los tres, con un PSIM ligeramente inferior al original.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 83,6 millones de parametros; en precision completa (fp32) ocupa aproximadamente 335 MB de pesos, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para el VAE aislado; en una pipeline SDXL completa se recomienda RTX 3060 12 GB o superior, RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1060 6 GB en adelante) cuando se usa como componente de una pipeline.
- Opciones de despliegue: diffusers (libreria nativa), y a traves de pipelines de Stable Diffusion compatibles con safetensors; no se indica soporte especifico para llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (rFID COCO) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SDXL-VAE | 83.653.863 | no aplica | 4.42 | MIT | Hugging Face (espejo YuCollection y original Stability AI) |
| VAE original kl-f8 | no disponible | no aplica | 4.99 | no disponible | ommer-lab.com |
| f8-ft-MSE | no disponible | no aplica | 4.70 | no disponible | Hugging Face (stabilityai/sd-vae-ft-mse-original) |

## Limitaciones y advertencias

- Este repositorio es un espejo subido por un usuario (YuCollection) con 0 descargas y 0 likes; para uso en produccion se recomienda verificar la integridad de los pesos frente al repositorio oficial de Stability AI.
- No es un modelo generativo autonomo: sin un modelo de difusion que opere en su espacio latente no produce imagenes.
- La licencia MIT del repositorio no exime de revisar las condiciones de uso de los modelos SDXL con los que se combine.
- El PSIM es ligeramente peor que el del VAE original (0.88 frente a 1.01), lo que puede afectar metricas perceptuales en algunos contextos.
- No se dispone de informacion sobre sesgos, comportamiento en dominios fuera de COCO ni robustez ante imagenes fuera de distribucion.
- No hay datos de cuantizacion ni de latencia que permitan planificar despliegues de alto rendimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/YuCollection/sdxl-vae
- Repositorio oficial del VAE de SDXL: https://huggingface.co/stabilityai/sdxl-vae
- Modelo base SDXL: https://huggingface.co/stabilityai/stable-diffusion-xl-base-0.9
- Paper de difusion latente: https://arxiv.org/abs/2112.10752
- Repositorio de Stable Diffusion: https://github.com/CompVis/stable-diffusion
- VAE kl-f8 original: https://ommer-lab.com/files/latent-diffusion/kl-f8.zip
- VAE ft-MSE: https://huggingface.co/stabilityai/sd-vae-ft-mse-original/resolve/main/vae-ft-mse-840000-ema-pruned.ckpt
