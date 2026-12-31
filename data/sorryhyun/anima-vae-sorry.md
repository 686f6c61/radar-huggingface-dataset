# sorryhyun/anima-vae-sorry

## Resumen

anima-vae-sorry es un VAE (autoencoder variacional) ajustado por el usuario sorryhyun a partir del VAE de Qwen-Image, el modelo de generacion de imagen de Qwen. El autor lo ha afinado para que el codificador y el decodificador conserven las texturas finas que el VAE original difumina: tramas de semitono (screentone), mallas, tejidos y grano. El espacio latente es identico al del VAE original, por lo que tanto el DiT de Qwen-Image como las LoRA existentes cargan sin cambios.

El modelo se distribuye como un unico archivo safetensors en fp32 con los mismos nombres de clave y formas 3D que `qwen_image_vae.safetensors`, y esta pensado para usarse en ComfyUI y en el repositorio `anima_lora` del mismo autor. Es relevante para quienes entrenan LoRA sobre latentes de Qwen-Image (o de modelos que usan su VAE, como Anima): el autor documenta mejoras medidas en correlacion de alta frecuencia, distancia de textura DINOv3 y fidelidad de detalles en LoRA entrenadas con sus latentes.

No es un producto oficial del equipo de Qwen ni de CircleStone Labs, y no cuenta con respaldo de ninguno de los dos. El repositorio tiene un tamano de 0,5 GB y, en el momento de la consulta, cero descargas y cero likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE (autoencoder variacional) para imagenes, compatible con el VAE de Qwen-Image |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible; el peso se publica en fp32 y puede ejecutarse en bf16 con nodos estandar de ComfyUI o en fp16 mediante el nodo Optimized Sorry |
| Idiomas soportados | no disponible (no aplica como modelo de texto; las tags de modelo base son Qwen/Qwen-Image) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`anima_vae_sorry.safetensors`), fp32, un unico archivo con encoder y decoder, mismas claves y formas 3D que `qwen_image_vae.safetensors` |

## Arquitectura y entrenamiento

Se trata de un VAE de dos componentes (encoder y decoder) derivado del VAE de Qwen-Image mediante ajuste fino. Mantiene el mismo espacio latente que el VAE original, de modo que el DiT de Qwen-Image y las LoRA entrenadas sobre latentes del VAE liberado se pueden reutilizar sin reentrenar. El autor indica que el ajuste se centra en las texturas de alta frecuencia: screentone, mallas, tejido y grano. No se detallan en la model card el numero de pasos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO, por lo que esos datos no estan disponibles.

La model card incluye una demostracion geometrica sobre el encoder: un token latente cubre una malla que se desplaza un periodo completo y describe una trayectoria circular en el espacio latente (64 dimensiones proyectadas a 2). Cuanto menor es el periodo de la malla, mas se encoge el anillo; con este encoder el anillo se encoge menos, lo que el autor interpreta como una mayor capacidad para registrar la posicion de los hilos. El modelo esta entrenado y validado solo para imagenes individuales; no se ha entrenado ni probado con video.

## Capacidades

- Reconstruccion y compresion de imagenes a traves de un espacio latente compatible con el VAE de Qwen-Image.
- Decodificacion de latentes generados por el DiT de Qwen-Image para text-to-image, sin necesidad de reentrenamiento.
- Codificacion de imagenes para entrenar LoRA sobre latentes (requiere regenerar la cache de latentes en una carpeta nueva y no mezclarla con la del VAE liberado).
- Preservacion de texturas finas: tramas de semitono, mallas, tejido, grano y bordes de patrones.
- Reduccion de artefactos del decoder original, como el patron tenue de 2 px de periodo que el VAE liberado superpone a la imagen.
- Integracion con ComfyUI mediante el nodo Load VAE y VAE Decode, y con el flujo de `anima_lora`.
- No soporta video ni secuencias; no es un modelo de texto ni tiene tool calling, agentes o capacidades multilingues.

## Casos de uso

- Entrenamiento de LoRA sobre latentes de Qwen-Image: usando este encoder, las LoRA aprenden a reproducir mejor la textura de referencia (el autor mide una distancia de textura DINOv3 de 0,921 +/- 0,016 y 0,901 +/- 0,007 frente a 1,0 con el encoder liberado, en dos artistas y 8 imagenes por artista).
- Generacion de ilustracion con trama de semitono o manga: el decoder conserva las tramas que el VAE original difumina, lo que resulta adecuado para estilos que dependen de patrones finos.
- Renderizado de tejidos y denim en moda o producto: el ajuste esta orientado a mallas, grano y tejido; el autor advierte, no obstante, que los renders salen algo mas suaves (0,945 de la fuerza de detalle fino del decoder liberado).
- Postprocesado y reconstruccion de imagenes en ComfyUI: se sustituye el VAE en el flujo existente (Load VAE) sin cambiar el checkpoint del DiT ni las LoRA, por compatibilidad del espacio latente.
- Redibujado y variaciones controladas de obras de un artista: el autor muestra que, partiendo del mismo latente con ruido (sigma 0,5), las LoRA entrenadas sobre estos latentes conservan mejor patrones como cenefas y dibujos.
- Integracion en pipelines de investigacion sobre autoencoders de imagen: la model card ofrece metricas reproducibles (correlacion de alta frecuencia, distancia DINOv3, PSNR) utiles para comparar encoders y decoders.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Metrica | VAE liberado | Este VAE |
|---|---:|---:|
| Encode y decode, ventanas danadas por el VAE liberado: correlacion de alta frecuencia con el original | 0,622 | 0,684 |
| Las mismas ventanas: fuerza de alta frecuencia (original = 1) | 0,788 | 0,767 |
| Encode y decode: distancia de textura DINOv3 al original (menor es mejor) | 0,146 | 0,126 |
| Encode y decode, ventanas faciles: PSNR | 40,46 dB | 41,20 dB |
| 24 renders: pixeles brillantes aislados por megapixel | 1.495 | 1.239 |

| Metrica adicional | Valor |
|---|---:|
| LoRA sobre latentes de este encoder, distancia DINOv3 al original (artista A), referencia encoder liberado = 1 | 0,921 +/- 0,016 |
| LoRA sobre latentes de este encoder, distancia DINOv3 al original (artista B), referencia encoder liberado = 1 | 0,901 +/- 0,007 |
| Los mismos latentes de LoRA por ambos decoders: cercania a la textura original (LoRA entrenadas con latentes del VAE liberado, 3 artistas, 8 imagenes cada uno) | 5 a 13 % mas cerca |
| Renders: fuerza del detalle fino respecto al decoder liberado (24 renders) | 0,945 |
| Latentes del encoder liberado decodificados aqui, ventanas faciles | -0,2 dB |

En pares ciegos de imagenes completas generadas desde ruido puro, las LoRA entrenadas con ambos encoders quedaron a un nivel similar, segun el autor.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el archivo pesa 0,5 GB en fp32, por lo que la inferencia del VAE cabe con holgura en GPUs de consumo, aunque la VRAM total dependera del DiT de Qwen-Image que acompañe al VAE.
- GPU recomendadas: no disponible. El VAE por si solo no exige una GPU de datacenter; para Qwen-Image completo se necesita hardware acorde al DiT.
- GPU de consumo: si cabe; con 0,5 GB en fp32, cabe en cualquier GPU con al menos 1 GB libre, ademas del consumo del modelo de difusion.
- Opciones de despliegue: ComfyUI (nodo Load VAE nativo, en bf16; o nodo Optimized Sorry de `github.com/sorryhyun/optimized-sorry` para fp16) y flujo `anima_lora` (flag `--vae <path>` o variable `ANIMA_VAE` en `.env`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anima-vae-sorry | no disponible (archivo fp32 de 0,5 GB) | no aplica (modelo de imagen) | Distancia DINOv3 encode/decode 0,126; correlacion HF 0,684 | Apache-2.0 | Hugging Face, `sorryhyun/anima-vae-sorry` |
| VAE de Qwen-Image | no disponible | no aplica | Distancia DINOv3 encode/decode 0,146; correlacion HF 0,622 | Apache-2.0 | Hugging Face, `Qwen/Qwen-Image` |
| Anima (circlestone-labs) | no disponible | no aplica | no disponible | no disponible | Hugging Face, `circlestone-labs/Anima` |

## Limitaciones y advertencias

- Los renders del decoder salen algo mas suaves que con el VAE liberado: la fuerza del detalle fino es 0,945, apreciable sobre todo en denim, piel y punto oscuro.
- Los latentes generados por el encoder liberado y decodificados con este VAE pierden 0,2 dB en ventanas faciles.
- Los latentes del encoder nuevo y del original no deben mezclarse en la misma cache al entrenar LoRA; hay que regenerarlos en una carpeta nueva.
- El modelo esta disenado para imagenes individuales; no se ha entrenado ni probado con video.
- No es un producto oficial del equipo de Qwen ni de CircleStone Labs, y no cuenta con su respaldo.
- Las imagenes de muestra `samples/border.webp` y `samples/doodle.webp` incluyen obra de sushispin, propiedad del artista y no cubierta por la licencia Apache-2.0.
- No hay datos publicados sobre sesgos, riesgo de alucinacion (no aplica a un VAE como generador de texto) ni idiomas; el repositorio tiene 0 descargas y 0 likes, por lo que carece de validacion externa.
- La model card no documenta los datos de entrenamiento, los pasos ni el metodo de ajuste, lo que limita la reproduccion del resultado.

## Enlaces

- Hugging Face: https://huggingface.co/sorryhyun/anima-vae-sorry
- Modelo base Qwen-Image: https://huggingface.co/Qwen/Qwen-Image
- Anima: https://huggingface.co/circlestone-labs/Anima
- Nodo Optimized Sorry: https://github.com/sorryhyun/optimized-sorry
- Repositorio anima_lora: https://github.com/sorryhyun/anima_lora
- Articulo del autor: https://sorryhyunblog.vercel.app/posts/judge-a-vae-encoder-by-its-lora
