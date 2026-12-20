# SarthakRawool/Krea-2-Turbo-MLX-8bit

## Resumen

Krea-2-Turbo-MLX-8bit es una conversion cuantizada a 8 bits en formato MLX del modelo de generacion de imagenes Krea 2 Turbo, empaquetada por SarthakRawool para su uso en Apple Silicon a traves del runtime Shuttrr. El modelo original lo desarrolla Krea y es un Diffusion Transformer (DiT) de flujo continuo (flow matching) de 28 bloques, condicionado por los estados ocultos de un codificador de texto Qwen3-VL-4B y decodificado por el VAE de Qwen-Image.

La relevancia de este paquete reside en que hace viable la inferencia local de un modelo de generacion de imagenes de gran tamano en equipos con memoria unificada de Apple Silicon, mediante pesos cuantizados a int8 afino (grupo 64) repartidos en shards safetensors que MLX mapea en memoria bloque a bloque. El bundle completo ocupa 18,7 GB (17,4 GiB) e incluye el DiT, el codificador de texto, el VAE, el tokenizador, un manifiesto de compilacion con hashes sha256 y el script de conversion para reproducibilidad.

Al tratarse de una conversion y no del modelo original, las capacidades, la arquitectura y el rendimiento subyacentes corresponden a Krea 2 Turbo; esta ficha documenta tanto el modelo base como las particularidades del empaquetado MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) de flujo continuo (flow matching), single-stream, 28 bloques; codificador de texto Qwen3-VL-4B; VAE Qwen-Image |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine int8 con grupo 64 en DiT y text encoder; VAE en fp32 |
| Idiomas soportados | no disponible |
| Licencia | krea-2-community-license |
| Formato de pesos | safetensors (shards por bloque, con model.safetensors.index.json) |

## Arquitectura y entrenamiento

Krea 2 Turbo es una variante destilada por pasos (step-distilled) de Krea 2, el modelo de generacion de imagenes de pesos abiertos de Krea. Internamente es un Diffusion Transformer single-stream de 28 bloques que opera con formulacion de flow matching y se condiciona con los estados ocultos de un modelo de lenguaje Qwen3-VL-4B; la imagen latente se decodifica con el VAE de Qwen-Image. El paquete MLX conserva las capas 0 a 34 del codificador Qwen3-VL-4B (36 capas en el original), descartando la capa 35, la normalizacion final y la torre de vision, que no son necesarias para el pipeline de generacion.

La conversion aplicada en este bundle parte de los pesos int8 ConvRot de Comfy-Org/Krea-2 (reempaquetado de krea/Krea-2-Turbo), los desrotaciona y recuantiza como MLX affine int8 con grupo 64 en el layout (weight uint32, scales, biases) usado por mflux/Shuttrr. El VAE se almacena en fp32 y solo se incluye el decodificador, omitiendo los tensores del codificador. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de imagenes texto-a-imagen mediante flow matching con un DiT de 28 bloques.
- Variante Turbo destilada por pasos, pensada para inferencia rapida con pocos pasos de muestreo (los ejemplos del autor usan 8 pasos y guidance 0).
- Condicionamiento por prompt en lenguaje natural a traves del codificador Qwen3-VL-4B.
- Soporte de LoRAs opcionales en la carpeta `loras/`: LoRAs de estilo oficiales de Krea (darkbrush, dotmatrix, kidsdrawing, neondrip, rainywindow, retroanime, softwatercolor, sunsetblur, vintagetarot) y LoRAs de comunidad como RealPics v2 (no redistribuida en el repo).
- Ejecucion nativa en Apple Silicon mediante MLX, con carga de pesos por bloques mapeados en memoria.
- No disponible: tool calling, function calling, razonamiento multi-paso, capacidades de agente, vision de entrada o audio. Es un modelo exclusivamente de generacion de imagenes.

## Casos de uso

- Generacion de imagenes en local en Mac con Apple Silicon: el bundle MLX permite ejecutar Krea 2 Turbo sin GPU dedicada, cargando los shards safetensors bloque a bloque gracias al mapeo de memoria de MLX.
- Prototipado rapido de prompts e ideas visuales: la variante Turbo con 8 pasos y guidance 0 permite iterar sobre prompts con baja latencia en un portatil con memoria unificada suficiente.
- Ilustracion y assets para proyectos personales o creativos: los LoRAs de estilo oficiales (acuarela suave, anime retro, tarot vintage, etc.) permiten adaptar la estetica sin reentrenar.
- Fotografia realista simulada: con el LoRA comunitario RealPics v2 (a fuerza 1.0, 8 pasos, 640x864 segun los ajustes del autor), orientado a resultados de aspecto fotografico.
- Integracion en pipelines de generacion dentro del ecosistema Shuttrr: el bundle incluye manifiesto `krea2.json` con receta de cuantizacion y hashes, lo que facilita la trazabilidad y la reproducibilidad en entornos de investigacion.
- Evaluacion comparativa de cuantizacion: al incluir el script `convert_krea2.py`, sirve como referencia reproducible para estudiar el impacto de int8 affine grupo 64 frente a los pesos originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el bundle pesa 18,7 GB (17,4 GiB) en disco; en inferencia se necesita al menos esa cantidad de memoria unificada mas el overhead del runtime y de los latentes, por lo que se recomienda un Mac con 32 GB o mas de memoria unificada.
- GPU recomendadas: Apple Silicon (series M con memoria unificada amplia). No esta pensado para GPU NVIDIA/AMD, ya que usa el framework MLX.
- Cabe en consumer GPU: no en el sentido habitual; requiere Apple Silicon con memoria unificada suficiente (no se especifica el minimo exacto en la informacion disponible).
- Opciones de despliegue: runtime Shuttrr (motor objetivo, colocar la carpeta en `~/.shutter/models/`); el layout MLX affine int8 grupo 64 es compatible con mflux. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Los ejemplos del autor usan 8 pasos de muestreo y guidance 0 a 640x864, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea-2-Turbo-MLX-8bit (este) | DiT flow matching + Qwen3-VL-4B + VAE Qwen-Image, cuantizado int8 MLX | no disponible | no disponible | krea-2-community-license | Hugging Face (SarthakRawool) |
| krea/Krea-2-Turbo (original) | DiT flow matching, pesos completos | no disponible | no disponible | krea-2-community-license | Hugging Face (gated) |
| Comfy-Org/Krea-2 | Reempaquetado para ComfyUI (int8 ConvRot) | no disponible | no disponible | krea-2-community-license | Hugging Face |

No se dispone de datos de rendimiento ni de parametros exactos para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es una conversion de terceros, no el modelo oficial: la fidelidad respecto a los pesos originales depende de la receta de desrotacion y recuantizacion documentada en `krea2.json`.
- La cuantizacion int8 affine grupo 64 puede introducir perdida de calidad respecto a los pesos originales; no se publican metricas de degradacion.
- El codificador de texto omite la capa 35, la normalizacion final y la torre de vision de Qwen3-VL-4B; no sirve para tareas de vision o lenguaje, solo para condicionar la generacion.
- El VAE solo incluye el decodificador; no se puede usar para codificar imagenes de entrada (img2img o inpainting) sin el codificador.
- La licencia krea-2-community-license impone restricciones que deben revisarse antes de uso comercial; el LoRA RealPics v2 tiene ademas una instruccion explicita de no redistribucion y no se incluye en el repositorio.
- El modelo esta disenado para Apple Silicon con MLX; no es directamente desplegable en GPU NVIDIA ni en frameworks estandar de servidor.
- Riesgo de sesgos y alucinacion visual propio de los modelos de difusion; no se documentan evaluaciones de sesgo ni de seguridad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/SarthakRawool/Krea-2-Turbo-MLX-8bit
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Reempaquetado ComfyUI: https://huggingface.co/Comfy-Org/Krea-2
- Runtime Shuttrr: https://github.com/sarthakrawool/shuttrr
- LoRA RealPics v2 (Civitai): https://civitai.com/models/3058415?modelVersionId=3484601
- LoRAs oficiales de Krea: https://huggingface.co/krea/Krea-2-LoRA-darkbrush y https://huggingface.co/Comfy-Org/Krea-2/tree/main/loras
- Codificador de texto de referencia: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- VAE de referencia: https://huggingface.co/Qwen/Qwen-Image
