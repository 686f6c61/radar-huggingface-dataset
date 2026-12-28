# SpurX-ai/Wan2.1-VACE-1.3B-ID-V2V

## Resumen

Wan2.1-VACE-1.3B-ID-V2V es un ajuste fino (fine-tune) del modelo de difusion Wan-AI/Wan2.1-VACE-1.3B-diffusers, desarrollado por SpurX-ai, orientado a edicion de video video-to-video (ID-V2V). El modelo permite fijar el aspecto visual de un plano a partir de un primer fotograma editado y guiar la apariencia, orientacion de superficie y posicion de sujetos y objetos a lo largo del video mediante tres pistas de control sincronizadas (apariencia, normales y profundidad). Se trata de un diffusion transformer (DiT) con bloques de control VACE, con aproximadamente 1.3B de parametros segun el nombre del checkpoint.

El modelo es relevante ahora porque aplica tecnicas de preservacion de identidad y apariencia propias de ID-V2V al dominio de videos publicitarios, extendiendolas a multiples sujetos y objetos rastreados, no solo a rostros humanos. Fue entrenado durante 10.000 pasos de optimizador con flow matching en el espacio latente del VAE de Wan, ajustando conjuntamente el DiT y los bloques VACE, por lo que el checkpoint se carga sin LoRA separado.

La distribucion se realiza en formato diffusers con pesos safetensors, bajo licencia Apache 2.0, con soporte declarado para coreano (ko) e ingles (en) como idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) con bloques de control VACE, y VAE Wan autoencoder |
| Parametros totales | ~1.3B (segun nombre del checkpoint; no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de generacion de 81 fotogramas por clip |
| Tipos de cuantizacion | No disponible (entrenamiento e inferencia en BF16; VAE en FP32) |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, integrado en pipeline diffusers (WanVACEPipeline) |

## Arquitectura y entrenamiento

El modelo se basa en el diffusion transformer de Wan2.1 VACE en su variante de 1.3B, al que se incorporan bloques de control VACE capaces de procesar hasta tres pistas de control (apariencia relightada, normales de superficie y profundidad). En cada una de las 15 capas de control, las tres senales se promedian por igual antes de sumarse al DiT. El entrenamiento se realizo durante 10.000 pasos de optimizador con flow matching en el espacio latente del VAE de Wan, actualizando de forma conjunta el DiT y los bloques VACE. La inferencia emplea el scheduler FlowMatchEulerDiscreteScheduler.

El dataset de entrenamiento procede de 200 anuncios de video obtenidos de YouTube, divididos en 1.172 clips (1.052 de entrenamiento y 120 de validacion), con 4.710 ventanas de 81 fotogramas en total (4.250 de entrenamiento y 460 de validacion). Los videos se redimensionaron a 512 pixeles en el lado largo preservando aspect ratio. Las anotaciones se generaron de forma automatica: Qwen genero descripciones de escena e identifico personas, productos y logos; SAM 3.1 rastreo las regiones; IC-Light relighto los objetos enmascarados; DSINE produjo las normales de superficie; y Depth Anything V2 Large genero la pista de profundidad. No se verifico manualmente cada mascara ni cada trayectoria de identidad.

## Capacidades

- Edicion de video video-to-video guiada por un primer fotograma editado y un prompt de texto.
- Control sincronizado de apariencia, normales de superficie y profundidad de multiples sujetos y objetos rastreados.
- Generacion y edicion de videos de hasta 81 fotogramas por ventana.
- Inferencia con las tres pistas de control o, alternativamente, con una unica pista RGB de video fuente.
- Soporte de prompts en coreano e ingles.
- Compatibilidad con el pipeline WanVACEPipeline de diffusers.
- No dispone de capacidades de audio, tool calling ni razonamiento agentico: es un modelo de generacion de video.

## Casos de uso

- Edicion de anuncios publicitarios: aplicar un primer fotograma con nuevo aspecto (iluminacion, color, branding) y conservar la posicion y apariencia de productos y personas a lo largo del plano gracias a las tres pistas de control.
- Sustitucion de etiquetas y logos de producto: reemplazar el diseno de packaging manteniendo el movimiento y la geometria del objeto original mediante la pista de apariencia rastreada.
- Relighting de video comercial: cambiar la iluminacion de una escena y preservar la identidad de las personas y productos mediante las pistas de normales y profundidad.
- Creacion de variantes creativas de un mismo spot: generar multiples versiones de un anuncio a partir de distintos primeros fotogramas editados sin volver a rodar.
- Prototipado rapido de VFX y look development: aplicar un look visual concreto sobre metraje existente para previsualizacion antes de produccion.
- Reutilizacion de metraje de archivo: adaptar clips antiguos a un nuevo estilo visual manteniendo la composicion espacial proporcionada por la pista de profundidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamano en disco del checkpoint: 19.10 GiB segun la model card (tamano del repo en Hugging Face: 20.5 GB).
- La VRAM necesaria depende de la resolucion, el numero de fotogramas y el numero de pistas de control; no se indica un valor concreto en la model card.
- GPU con soporte BF16 de NVIDIA; el codigo de referencia usa torch.bfloat16 en CUDA.
- El VAE se carga en FP32 y se recomienda habilitar tiling (pipe.vae.enable_tiling()) para reducir memoria.
- Entorno de referencia: Python 3.11 o 3.12, diffusers 0.40.0, transformers 5.17.0, accelerate 1.15.0, huggingface_hub 1.33.0.
- Despliegue mediante pipeline WanVACEPipeline de diffusers; no se documentan opciones para vLLM, llama.cpp, Ollama o TGI (no son aplicables a un modelo de difusion de video).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| SpurX-ai/Wan2.1-VACE-1.3B-ID-V2V | ~1.3B (seg. nombre) | 81 fotogramas por ventana | apache-2.0 | Hugging Face (diffusers, safetensors) |
| Wan-AI/Wan2.1-VACE-1.3B-diffusers (base) | ~1.3B (seg. nombre) | 81 fotogramas por ventana | Apache 2.0 (seg. modelo base) | Hugging Face, diffusers |
| Otros modelos ID-V2V de difusion de video | no disponible | no disponible | no disponible | no disponible |

El modelo es un fine-tune del Wan2.1 VACE 1.3B, por lo que las diferencias frente al modelo base se concentran en el ajuste conjunto del DiT y los bloques VACE con datos de anuncios y pistas de control para multiples sujetos. No se dispone de datos de comparacion con otros modelos ID-V2V en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion visual en logos pequenos, texto fino y sujetos que se ocultan tras otros objetos; la model card recomienda revision manual en esos casos.
- Las anotaciones de entrenamiento son automaticas y no se verifico manualmente cada mascara ni trayectoria de identidad, lo que puede introducir sesgos o errores en los controles.
- Datos de entrenamiento limitados a anuncios de video de YouTube (200 anuncios, 1.172 clips), lo que puede sesgar el dominio hacia contenido publicitario.
- Idiomas declarados solo coreano e ingles; el soporte para prompts en otros idiomas no esta garantizado.
- Ventana de generacion de 81 fotogramas por clip; videos mas largos requieren procesamiento por ventanas solapadas.
- Cualquier uso comercial esta sujeto a la licencia apache-2.0; conviene revisar tambien las condiciones del modelo base Wan2.1 VACE.
- El codigo de entrenamiento del repositorio GitHub usa por defecto una ejecucion de 14B con backbone congelado; reproducir el ajuste del checkpoint 1.3B requiere cambiar la configuracion.
- Requiere GPU NVIDIA con soporte BF16 y 19.10 GiB de disco para los pesos; no se documenta soporte para ejecucion en CPU.

## Enlaces

- Hugging Face: https://huggingface.co/SpurX-ai/Wan2.1-VACE-1.3B-ID-V2V
- Archivos del modelo: https://huggingface.co/SpurX-ai/Wan2.1-VACE-1.3B-ID-V2V/tree/main
- Codigo de entrenamiento en GitHub: https://github.com/SpurX-ai/id-v2v-training
- Configuraciones de entrenamiento: https://github.com/SpurX-ai/id-v2v-training#training-configurations
- Paper ID-V2V (arXiv:2607.22830): https://arxiv.org/abs/2607.22830
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-VACE-1.3B-diffusers
