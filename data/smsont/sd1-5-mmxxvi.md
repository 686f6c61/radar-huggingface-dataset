# smsont/sd1.5-MMXXVI

## Resumen

sd1.5-MMXXVI es un ajuste fino (fine-tune) completo del U-Net de Stable Diffusion 1.5, publicado por el usuario smsont en Hugging Face. Parte del checkpoint AnalogMadness-realistic-model-v6 de digiplay, un derivado de SD 1.5 orientado a fotorrealismo, y se entrena especificamente para la generacion de personas y retratos fotorrealistas. El modelo se distribuye como un checkpoint completo en formato safetensors de aproximadamente 2,1 GB, no como un LoRA, y esta pensado para usarse con el pipeline text-to-image de Diffusers o con interfaces compatibles con SD 1.5.

El entrenamiento se realizo con el script `fine_tune.py` de kohya sobre un conjunto de 503 imagenes, durante 8 epocas (unos 1008 pasos de optimizacion), con el text encoder congelado y el U-Net ajustado a un learning rate muy bajo de 3e-06. El resultado es un modelo de la familia SD 1.5 con el mismo espacio latente, la misma tokenizacion CLIP y la misma ventana de contexto de 77 tokens que el modelo original, por lo que hereda todas sus limitaciones estructurales (resolucion nativa de 512 px, texto deficiente, composiciones complejas fragiles) y solo mejora el estilo y la calidad en el dominio concreto de retratos y figuras humanas.

Es relevante ahora porque demuestra el flujo tipico de la comunidad: un fine-tune de bajo coste (Colab T4) sobre un modelo base ya especializado, con licencia CreativeML OpenRAIL-M, que puede integrarse en cualquier herramienta que acepte checkpoints SD 1.5 (Automatic1111, ComfyUI, Diffusers, InvokeAI). No aporta innovaciones arquitectonicas ni capacidades nuevas; su valor esta en el sesgo estilistico hacia el fotorrealismo de personas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion 1.5 (U-Net + VAE + text encoder CLIP), difusion latente |
| Parametros totales | no disponible (checkpoint SD 1.5, ~860 M en U-Net + ~123 M en text encoder + ~83 M en VAE, cifras de referencia de la arquitectura base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 77 tokens de prompt (limite del text encoder CLIP de SD 1.5) |
| Tipos de cuantizacion | fp16 (pesos guardados en fp16); compatible con fp32 y con cuantizaciones de la comunidad para SD 1.5 (no especificadas por el autor) |
| Idiomas soportados | no disponible (el text encoder CLIP de SD 1.5 esta entrenado principalmente en ingles) |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | safetensors (checkpoint completo, no LoRA) |

## Arquitectura y entrenamiento

La arquitectura es la de Stable Diffusion 1.5 sin modificaciones: un autoencoder variational (VAE) que comprime imagenes a un espacio latente de 4 canales y factor de reduccion 8, un U-Net con bloques ResNet y atencion cruzada que actua como denoiser, y un text encoder CLIP ViT-L/14 que proyecta el prompt a embeddings de 77 tokens. El ajuste fino es completo sobre el U-Net; el text encoder permanece congelado, por lo que el modelo no aprende vocabulario ni conceptos nuevos en el encoder, solo la distribucion visual del dominio.

El entrenamiento se realizo con kohya `fine_tune.py` sobre 503 imagenes con captions en lenguaje natural, 8 epocas (aproximadamente 1008 pasos), learning rate de 3e-06 con scheduler constant_with_warmup y 50 pasos de calentamiento, optimizador AdamW8bit, min-SNR gamma 5, flip augmentation activado, caption dropout de 0,05 y precision mixta fp16. La resolucion de entrenamiento usa un area cap de 640 px con buckets entre 384 y 896 px y sin upscaling. El checkpoint publicado corresponde a la epoca 4 de 8. No se documenta el numero de tokens de entrenamiento (en difusion no aplica el concepto de tokens de texto), ni el uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal: es un fine-tune convencional.

## Capacidades

- Generacion de imagenes text-to-image en el dominio de personas y retratos fotorrealistas, con enfasis en caras.
- Control de pose, encuadre, iluminacion y vestimenta mediante prompts en lenguaje natural; no requiere trigger word.
- Compatible con negative prompts, guidance scale, schedulers (el autor recomienda DPMSolverMultistep con Karras y algoritmo dpmsolver++) y resoluciones no cuadradas (512x768 en el ejemplo).
- Compatible con tecnicas de la comunidad SD 1.5: hires fix, inpainting/outpainting, ADetailer, ControlNet, img2img y LoRAs adicionales (sujeto a compatibilidad con el checkpoint base).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de difusion, no un LLM.
- Capacidades multilingues no documentadas; el CLIP de SD 1.5 responde mejor a prompts en ingles.
- No tiene modo thinking, vision de entrada ni audio.

## Casos de uso

- Generacion de retratos para proyectos editoriales o de ficcion: el fine-tune esta especializado en caras y figuras, por lo que produce retratos coherentes con prompts descriptivos de iluminacion y encuadre, y con una pasada de ADetailer o hires fix se obtienen ojos nitidos.
- Creacion de avatares y personajes consistentes: combinado con img2img, ControlNet o LoRAs de personaje, sirve para mantener un estilo fotografico de persona a lo largo de una serie de imagenes.
- Prototipado rapido de storyboards con figuras humanas: a 512x768 y 28 pasos, la generacion es rapida en GPU de consumo, lo que permite iterar sobre composiciones de escena con personas.
- Ilustracion de articulos y blogs con imagenes de personas: el sesgo fotorrealista encaja en piezas que necesitan figuras humanas creibles sin recurrir a bancos de imagenes.
- Base para fine-tunes posteriores de la comunidad: al ser un checkpoint completo con licencia OpenRAIL-M, puede servir como punto de partida para LoRAs o nuevos fine-tunes de retrato.
- Generacion de material para pruebas de pipelines de vision por computador: caras y figuras sinteticas para datasets de prueba de deteccion facial o segmentacion (con las cautelas eticas y legales correspondientes).
- Experimentacion educativa con Diffusers: el snippet del autor con `from_single_file` y DPMSolverMultistep permite reproducir el flujo en pocas lineas en un notebook.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta FID, CLIP score ni comparaciones cuantitativas con otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 4-6 GB para el pipeline completo a 512x768 con 28 pasos; el checkpoint pesa 2,1 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema. El autor entreno en una Colab T4, lo que confirma que cabe en GPUs de gama media.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas en fp16; con 4 GB puede requerir `enable_attention_slicing` o `enable_model_cpu_offload`.
- Opciones de despliegue: Diffusers (recomendado por el autor con `from_single_file`), Automatic1111, ComfyUI, InvokeAI, Fooocus y otras interfaces compatibles con checkpoints SD 1.5. No se documenta soporte nativo en vLLM, TGI ni llama.cpp (no aplican a difusion).
- Latencia y throughput: no disponibles de forma oficial; en una T4 o RTX 3060, una imagen a 512x768 con 28 pasos suele tardar del orden de segundos, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (tokens de prompt) | Resolucion nativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sd1.5-MMXXVI (este) | SD 1.5 (~860 M U-Net) | 77 | 512 px | CreativeML OpenRAIL-M | Hugging Face, 0 descargas |
| digiplay/AnalogMadness-realistic-model-v6 (base) | SD 1.5 | 77 | 512 px | no disponible en la informacion | Hugging Face |
| Stable Diffusion 1.5 (RunwayML) | SD 1.5 | 77 | 512 px | CreativeML OpenRAIL-M | Hugging Face, ampliamente usado |
| Stable Diffusion XL | ~2,6 B (U-Net) | 77 por encoder, dos encoders | 1024 px | CreativeML OpenRAIL++-M | Hugging Face |

La comparacion con SDXL es relevante porque SDXL ofrece mayor resolucion nativa y mejor calidad general, a costa de mas VRAM; este fine-tune se mantiene en SD 1.5 por ligereza y compatibilidad con el ecosistema existente. No se dispone de datos de rendimiento cuantitativo para comparar calidad entre estos modelos.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre un dataset no documentado de 503 imagenes, puede reproducir sesgos de representacion (edad, etnia, genero, tipo de cuerpo) presentes en esas imagenes; el autor no publica composicion del dataset.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar anatomia incorrecta (manos, dedos, ojos), texto ilegible y artefactos en composiciones complejas; el autor recomienda no describir ojos salvo que sean inusuales y anadir una pasada de detalle facial.
- Limitaciones de contexto: el prompt esta limitado a 77 tokens de CLIP, lo que restringe la complejidad de las instrucciones; no admite prompts largos ni razonamiento.
- Limitaciones de idioma: el text encoder CLIP de SD 1.5 esta orientado al ingles; el rendimiento con prompts en castellano no esta documentado.
- Restricciones de licencia: CreativeML OpenRAIL-M permite uso comercial con restricciones de uso (prohibe usos daninos descritos en la licencia) y exige mantener el aviso de licencia; ademas, el modelo base AnalogMadness tiene su propia licencia que debe verificarse, como advierte el propio autor.
- Caveat de produccion: es un checkpoint de la epoca 4 de 8, sin evaluacion publicada; la calidad puede ser inferior a la de checkpoints mas entrenados. El safety checker se desactiva en el ejemplo del autor, lo que traslada al usuario la responsabilidad de filtrado de contenido.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad ni reportes de uso.

## Enlaces

- Hugging Face: https://huggingface.co/smsont/sd1.5-MMXXVI
- Modelo base: https://huggingface.co/digiplay/AnalogMadness-realistic-model-v6
- Repositorio de kohya para el script `fine_tune.py`: no disponible en la informacion proporcionada
- Paper de Stable Diffusion (Latent Diffusion Models): no disponible en la informacion proporcionada
- Documentacion de Diffusers: no disponible en la informacion proporcionada
