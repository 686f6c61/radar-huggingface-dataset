# vladmandic/MicroDecoder

## Resumen

MicroDecoder es un decodificador VAE ligero desarrollado por Vlad Mandic (vladmandic, autor del frontend de Stable Diffusion sd.next) que sustituye al VAE oficial de un modelo de difusion para ofrecer una reconstruccion rapida y de baja calidad de latentes a RGB. Su proposito no es generar imagenes finales, sino servir como vista previa en vivo durante la inferencia de modelos generativos, donde el coste del VAE completo (decenas de milisegundos por paso) resulta prohibitivo para mostrar progreso al usuario.

El modelo se entrena sobre los latentes del VAE base de cada arquitectura, de modo que infiere automaticamente formas y canales a partir de ese VAE: no requiere cambios de configuracion entre modelos distintos. Segun la model card, el entrenamiento completo tarda entre 5 y 15 minutos y la inferencia ronda los 0,01 segundos por reconstruccion, incluyendo correccion de ruido segun el timestep actual, correcciones de desenfoque e interpolacion de upscale.

El repositorio incluye pesos preentrenados para SD, SDXL, Flux.1, Flux.2, Qwen, Qwen-21, Wan-21 y MiniMax-H3. Es relevante ahora porque el ecosistema de difusion ha crecido en numero y variedad de arquitecturas (Flux, Qwen-Image, Wan, MiniMax), y disponer de un decodificador de preview reutilizable y entrenable en minutos simplifica la experiencia de herramientas como sd.next. El repo ocupa 0,2 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE decodificador ligero (MicroDecoder) sobre latentes de un VAE base de difusion; dimension interna 256 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; pesos en safetensors (fp) segun los ejemplos de entrenamiento |
| Idiomas soportados | no disponible (no aplica; modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (p. ej. `microdecoder-minimaxh3.safetensors`, `MicroVAE-qwen21.safetensors`) |

## Arquitectura y entrenamiento

MicroDecoder es un decodificador VAE compacto que se entrena para mapear los latentes producidos por el VAE base de un modelo de difusion concreto a espacio RGB. La definicion del modelo esta en `modules/vae/sd_vae_micro_model.py` del repositorio sd.next, y el entrenamiento en `sd_vae_micro_train.py`. La configuracion de referencia usa `dim 256`, `epochs 350-400`, `resolution 512`, `scale 4`, `lr 0.0003`, `batch 16` y EMA 0.999, con `AdamW` y `CosineAnnealingLR`. Las formas y canales se infieren del VAE base indicado por `--vae` y `--repo`, por lo que el mismo codigo sirve para arquitecturas distintas sin reconfiguracion.

El entrenamiento se realiza sobre un conjunto de imagenes codificadas con el VAE base (en el ejemplo, 400 imagenes de 512x512, 360 de entrenamiento y 40 de validacion). La perdida es una combinacion ponderada (`EnhancedQualityLoss`) de PSNR, SSIM, LPIPS, L1, LAB, gradiente, saturacion y FFT. En el log de ejemplo para MiniMax-H3, tras 400 epocas se alcanza PSNR de validacion de 30,61 dB y SSIM de 0,927, con un tiempo total de entrenamiento de unos 394 segundos (1,02 epocas por segundo). La inferencia incorpora correccion de ruido en funcion del timestep actual, correcciones de desenfoque e interpolacion de upscale para mantener coherencia con cualquier nivel de ruido.

## Capacidades

- Reconstruccion rapida de latentes a RGB para vista previa en vivo durante la inferencia de modelos de difusion.
- Compatibilidad con multiples arquitecturas: SD, SDXL, Flux.1, Flux.2, Qwen, Qwen-21, Wan-21 y MiniMax-H3.
- Inferencia de formas y canales a partir del VAE base, sin cambios de configuracion entre modelos.
- Correccion de ruido basada en el timestep actual, pensada para previews coherentes en cualquier fase del sampling.
- Correcciones de desenfoque e interpolacion de upscale para mejorar la legibilidad de la preview.
- Entrenamiento rapido (5-15 minutos) sobre un conjunto pequeno de imagenes codificadas con el VAE base.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Vista previa en vivo en interfaces de generacion de imagen: integrar MicroDecoder en herramientas como sd.next para mostrar una reconstruccion aproximada de la imagen en cada paso del sampling, con latencia de ~0,01 s frente al coste del VAE completo.
- Barrido de parametros y seeds: al permitir previews casi instantaneas, facilita explorar rapidamente configuraciones de sampler, CFG y seeds antes de lanzar la generacion final con el VAE oficial.
- Depuracion de pipelines de difusion: inspeccionar los latentes intermedios en RGB para detectar problemas de convergencia, ruido o saturacion durante el sampling.
- Herramientas interactivas de bajo consumo: en entornos con GPU limitada, usar MicroDecoder para feedback visual mientras el modelo base y el VAE completo se ejecutan en hardware mas potente o en segundo plano.
- Entrenamiento de decodificadores especificos: adaptar MicroDecoder a una nueva arquitectura de difusion entrenando durante 5-15 minutos sobre un conjunto de imagenes codificadas con su VAE base.
- Investigacion sobre VAEs y latentes: comparar la fidelidad de reconstruccion (PSNR, SSIM, LPIPS) entre el VAE oficial y el decodificador ligero para estudiar el contenido informativo de los latentes.
- Demos y prototipos: mostrar progreso de generacion en notebooks o aplicaciones web sin penalizar el throughput del pipeline.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de entrenamiento del log de ejemplo para MiniMax-H3 (400 epocas, 400 imagenes de 512x512):

| Metrica | Entrenamiento (epoca 400) | Validacion (epoca 400) |
|---|---|---|
| PSNR | 21,03 dB | 30,61 dB |
| SSIM | 0,6402 | 0,9266 |
| L1 | 0,089 | 0,0204 |
| LAB | 0,156 | 0,0465 |
| LPIPS | 2,784 | 1,242 |
| Total | 4,5365 | 1,9644 |

No se han publicado resultados de benchmarks comparativos con otros decodificadores o VAEs en la informacion disponible. La model card indica inferencia de ~0,01 s y entrenamiento de 5-15 minutos, pero no ofrece tablas comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 0,2 GB y el modelo es un decodificador ligero con dimension interna 256, por lo que se espera un consumo muy bajo (inferior a 1 GB en la mayoria de configuraciones).
- GPU recomendadas: cualquier GPU CUDA con suficiente memoria para el modelo de difusion base; el decodificador en si no es el cuello de botella. El log de entrenamiento usa `device='cuda'`.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer moderna (RTX 3060 en adelante), aunque no se especifican minimos.
- Opciones de despliegue: integracion nativa en sd.next; el codigo de inferencia de ejemplo esta en `modules/vae/sd_vae_micro.py`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplican a un decodificador de imagen).
- Latencia y throughput: ~0,01 s por reconstruccion segun la model card; entrenamiento de ~394 s para 400 epocas en el ejemplo (1,02 epocas/s).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MicroDecoder | Decodificador VAE ligero para preview | no disponible (dim 256) | no aplica | PSNR val. 30,61 dB / SSIM 0,927 (MiniMax-H3) | Apache 2.0 | Hugging Face, integrado en sd.next |
| VAE oficial del modelo base (p. ej. Flux, SDXL) | VAE completo | no disponible | no aplica | Reconstruccion de alta fidelidad, mayor coste por paso | Segun modelo base | Incluido con cada modelo |
| TAESD (Tiny AutoEncoder for Stable Diffusion) | Decodificador ligero para preview | no disponible | no aplica | Preview rapida de baja calidad | MIT (tipicamente) | Hugging Face, difundido en el ecosistema |

La comparativa con TAESD se ofrece como referencia de categoria (decodificador ligero para preview); no se dispone de datos de rendimiento comparativos publicados en la informacion proporcionada. MicroDecoder se diferencia por cubrir arquitecturas mas alla de SD/SDXL (Flux, Qwen, Wan, MiniMax) y por su entrenamiento rapido por arquitectura.

## Limitaciones y advertencias

- La reconstruccion es de baja calidad por diseno: no debe usarse para la imagen final, solo para previews.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni capacidades multilingues.
- Los pesos incluidos cubren solo las arquitecturas listadas (SD, SDXL, Flux.1, Flux.2, Qwen, Qwen-21, Wan-21, MiniMax-H3); para otras arquitecturas hay que entrenar un decodificador nuevo.
- Las metricas publicadas corresponden a un unico ejemplo (MiniMax-H3) y no garantizan el mismo rendimiento en el resto de arquitecturas.
- Riesgo de que la preview induzca a error sobre la calidad final de la imagen, especialmente en fases tempranas del sampling con alto ruido.
- No se documentan sesgos especificos del decodificador, pero al entrenarse sobre imagenes concretas puede heredar sesgos de ese conjunto.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del VAE base y del modelo de difusion con el que se combine.
- No se especifican requisitos minimos de hardware ni limites de VRAM; el rendimiento en produccion dependera del pipeline completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vladmandic/MicroDecoder
- Definicion del modelo: https://github.com/vladmandic/sdnext/blob/dev/modules/vae/sd_vae_micro_model.py
- Codigo de entrenamiento: https://github.com/vladmandic/sdnext/blob/dev/modules/vae/sd_vae_micro_train.py
- Codigo de inferencia de ejemplo: https://github.com/vladmandic/sdnext/blob/dev/modules/vae/sd_vae_micro.py
- Imagen de ejemplo: https://huggingface.co/vladmandic/MicroDecoder/resolve/main/MicroDecoder.jpg
