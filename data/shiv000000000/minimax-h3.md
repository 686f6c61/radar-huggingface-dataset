# Shiv000000000/MiniMax-H3

## Resumen

MiniMax-H3 es un modelo de generacion de video y audio (video-audio conjunto) de la familia MiniMax, distribuido en este repositorio como un repackaging en archivos unicos para ComfyUI. El repositorio `Shiv000000000/MiniMax-H3` no es el desarrollo original, sino una recopilacion de pesos derivados del modelo base `MiniMaxAI/MiniMax-H3`, con variantes de cuantizacion (bf16, int8_convrot, w6a8, fp8_scaled, nvfp4_awq), LoRAs de turbo/few-step, VAEs de video y audio, patches de ControlNet y embeddings de efectos.

El modelo resuelve la generacion condicionada de video con audio sincronizado en tres modalidades principales: texto a video (t2v), imagen a video (i2v) y referencia a video (r2v), ademas de variantes con audio (fl2va y ref2va). Emplea un text encoder basado en Qwen3-VL-32B (en variantes bf16, int8_convrot y nvfp4_awq) y una arquitectura de difusion con VAE separados para video y audio.

Su relevancia actual radica en que ofrece un pipeline completo y empaquetado para ComfyUI, con cuantizaciones que reducen los requisitos de VRAM (int8_convrot, fp8_scaled, nvfp4_awq) y LoRAs de aceleracion (4 y 8 pasos), lo que facilita su uso en entornos de produccion y en GPUs de gama alta consumer. El repositorio ocupa 534,7 GB, lo que refleja la inclusion de multiples variantes y componentes auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (video y audio) con text encoder Qwen3-VL-32B |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, int8_convrot, w6a8, fp8_scaled, nvfp4_awq (text encoder) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement |
| Formato de pesos | safetensors (single-file para ComfyUI) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo de difusion mas alla de que se trata de un sistema de generacion de video y audio con VAE separados (`minimax_h3_video_vae` y `minimax_h3_audio_vae`) y un text encoder Qwen3-VL-32B. El pipeline incluye variantes `fl2va` (frame/image to video with audio) y `ref2va` (reference to video with audio), lo que indica condicionamiento multimodal sobre imagen de referencia y audio.

El repositorio incluye LoRAs de aceleracion (`minimax_h3_fl2v_turbo_4step`, `minimax_h3_fl2v_turbo_8step`, `minimax_h3_ref2v_turbo_4step`) y LoRAs `pika_h3_flex`, lo que sugiere que el modelo base admite destilacion por pasos reducidos. Tambien se incluye un ControlNet Union (`MiniMax-H3-Fun-Controlnet-Union`) para control estructural adicional. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de video a partir de texto (t2v).
- Generacion de video a partir de imagen (i2v / fl2v).
- Generacion de video a partir de una referencia (r2v / ref2v).
- Generacion conjunta de video y audio (variantes `fl2va` y `ref2va`).
- Control estructural mediante ControlNet Union.
- Aceleracion por LoRAs de 4 y 8 pasos.
- Efectos y estilos predefinidos mediante embeddings (explosiones, flores, bullet time, magia, aliento de fuego, cuatro estaciones, etc.).
- Condicionamiento por texto con text encoder Qwen3-VL-32B, que aporta comprension visual y de lenguaje.
- No disponible: tool calling, agentes, razonamiento multi-paso, modo thinking, capacidades multilingues documentadas.

## Casos de uso

- Generacion de clips publicitarios a partir de una imagen de producto: usando la modalidad i2v (`minimax_h3_fl2va`) con un LoRA turbo de 4 pasos, se puede producir un video corto animado en pocas iteraciones, adecuado para prototipado rapido de anuncios.
- Creacion de videos con audio sincronizado para redes sociales: las variantes `fl2va` y `ref2va` generan video y audio conjuntamente, lo que permite crear piezas con sonido sin un pipeline separado de doblaje o musica.
- Animacion de personajes a partir de una referencia: la modalidad r2v permite mantener la identidad visual de un personaje entre planos, util para series cortas o contenido de marca.
- Control de movimiento y composicion con ControlNet Union: en produccion de video generativo, el patch `minimax_h3_fun_controlnet_union` permite imponer estructura (pose, profundidad, bordes) sobre la generacion, reduciendo la imprevisibilidad del resultado.
- Efectos visuales rapidos con embeddings: los embeddings incluidos (`minimaxh3_art_is_explosion`, `minimaxh3_bullet_time`, `minimaxh3_four_seasons`, etc.) permiten invocar efectos complejos desde el prompt de texto, utiles para prototipos de VFX.
- Integracion en flujos ComfyUI existentes: al ser un repackaging single-file con workflows oficiales (t2v, i2v, r2v), se puede insertar en pipelines de ComfyUI para automatizar generacion de video por lotes.
- Experimentacion en investigacion de difusion video-audio: la disponibilidad de cuantizaciones int8_convrot, fp8_scaled y nvfp4_awq permite ejecutar el modelo en GPUs sin Blackwell, facilitando pruebas comparativas de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 534,7 GB en total, pero incluye multiples variantes y componentes; cada variante individual (bf16, int8_convrot, fp8_scaled) tiene un peso distinto no cuantificado en la informacion.
- GPU recomendadas: no disponible. La model card menciona que la cuantizacion `nvfp4_awq` del text encoder no requiere GPU Blackwell, y que `int8_convrot` requiere PyTorch con CUDA 13.0.
- Cabe en GPU consumer: no confirmado; la existencia de cuantizaciones int8 y fp8 sugiere que se busca reducir requisitos, pero no se especifican minimos.
- Opciones de despliegue: ComfyUI (formato single-file con carpetas `diffusion_models`, `text_encoders`, `loras`, `vae`, `model_patches`, `embeddings`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Los LoRAs turbo de 4 y 8 pasos indican reduccion de pasos de muestreo, pero sin cifras de tiempo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de generacion de video-audio.

## Limitaciones y advertencias

- La licencia `minimax-h3-community-license-agreement` es una licencia comunitaria con terminos especificos; es necesario revisar el enlace de licencia antes de uso comercial.
- El repositorio es un repackaging de terceros (`Shiv000000000`), no el repositorio oficial; la trazabilidad y el soporte dependen del autor del repackaging.
- El tamano del repo (534,7 GB) implica requisitos de almacenamiento muy elevados y descargas largas.
- No se documentan idiomas soportados ni sesgos conocidos.
- No hay datos de benchmarks que permitan evaluar la calidad frente a alternativas.
- El uso de cuantizaciones agresivas (w6a8, fp8_scaled) puede degradar la calidad respecto a bf16; la model card recomienda `int8_convrot` sobre `fp8_scaled` cuando sea posible.
- La cuantizacion `nvfp4_awq` del text encoder se indica como compatible sin GPU Blackwell, pero no se detallan requisitos minimos de VRAM.
- Riesgo de alucinacion visual y artefactos propios de modelos de difusion de video; no se documentan metricas de fidelidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Shiv000000000/MiniMax-H3
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Variante Turbo: https://huggingface.co/lightx2v/Minimax-h3-Turbo
- ControlNet Union: https://huggingface.co/alibaba-pai/MiniMax-H3-Fun-Controlnet-Union
- Repositorio experimental: https://huggingface.co/Kijai/MiniMax-H3-experimental
- Text encoder Qwen3-VL-32B NVFP4: https://huggingface.co/cybermotaz/Qwen3-VL-32B-Instruct-NVFP4
- Workflow Image to Video: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_minimax_h3_i2v.json
- Workflow Reference to Video: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_minimax_h3_r2v.json
- Workflow Text to Video: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_minimax_h3_t2v.json
- Workflow Pika H3 Flex Reference to Video: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_pika_h3_flex_ref2va.json
