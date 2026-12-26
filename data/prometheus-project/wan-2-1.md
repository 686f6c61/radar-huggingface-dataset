# Prometheus-Project/Wan-2.1

## Resumen

Prometheus-Project/Wan-2.1 es un repositorio de empaquetado (repack) de los pesos del modelo de generacion de video Wan 2.1 de Alibaba, distribuidos como archivos single-file en formato safetensors listos para su uso en ComfyUI. No se trata de un modelo nuevo entrenado por Prometheus-Project, sino de una reorganizacion de los archivos originales publicados bajo los espacios Wan-AI, alibaba-pai, MAGREF-Video, htdong y MeiGen-AI, junto con una estructura de carpetas y nombres de archivo estandarizada para nodos de difusion de ComfyUI.

El repositorio agrupa variantes de 1.3B y 14B parametros que cubren las tareas principales de la familia Wan 2.1: texto a video (T2V), imagen a video (I2V), primer-ultimo fotograma a video (FLF2V), control de camara y control general (Fun V1.1), VACE para control de video e inpainting, MAGREF, Wan-Alpha con canal alfa e InfiniteTalk para animacion de retrato. El tamano total del repositorio es de 493,1 GB, coherente con incluir pesos en fp16, bf16, fp8 e int8.

Su relevancia es practica: centraliza en un solo lugar los pesos y el VAE y el text encoder UMT5-XXL necesarios para ejecutar los flujos de trabajo oficiales de Wan 2.1 en ComfyUI, con nombres de archivo consistentes y versiones cuantizadas que reducen los requisitos de VRAM frente a los pesos originales en precision completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para generacion de video (variantes de 1.3B y 14B) |
| Parametros totales | 1.3B y 14B segun variante |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16, bf16, fp8 (e4m3fn y scaled), int8 |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (single-file) |

## Arquitectura y entrenamiento

El repositorio es un repack de pesos, no una model card tecnica del modelo entrenado. Las variantes incluidas corresponden a la familia Wan 2.1, un modelo de difusion para video que se distribuye en dos escalas (1.3B y 14B) y en multiples tareas: T2V, I2V a 480P y 720P, FLF2V a 720P, VACE (control de video e inpainting), Fun V1.1 Control y Control-Camera, InP, MAGREF y Wan-Alpha con canales alfa. Ademas se incluyen parches y LoRAs de terceros (InfiniteTalk, Wan-Alpha).

No se proporciona informacion sobre el proceso de entrenamiento (numero de tokens, dataset, uso de RLHF/DPO) ni sobre innovaciones tecnicas especificas en la informacion disponible. El repositorio se limita a ofrecer los archivos necesarios para ejecutar estos modelos en ComfyUI: pesos de difusion, VAE (`wan_2.1_vae.safetensors` y variantes alfa), text encoder UMT5-XXL, clip vision (`clip_vision_h.safetensors`), LoRA y parches de modelo.

## Capacidades

- Generacion de video a partir de texto (T2V) en variantes de 1.3B y 14B.
- Generacion de video a partir de una imagen (I2V) en resoluciones 480P y 720P (14B).
- Generacion de video entre primer y ultimo fotograma (FLF2V, 14B 720P).
- Control de movimiento de camara mediante los modelos Fun V1.1 Control-Camera (1.3B y 14B).
- Control condicionado general mediante Fun V1.1 Control (1.3B) e inpainting de video con Fun V1.1 InP (1.3B).
- Control de video e inpainting con la familia VACE (1.3B y 14B).
- Generacion con canal alfa (transparencia) mediante Wan-Alpha y su LoRA y VAE especificos.
- Animacion de retrato con habla mediante el parche InfiniteTalk (single y multi).
- Reinterpretacion/referencia visual mediante MAGREF (14B).
- Integracion directa en ComfyUI con workflows oficiales de texto a video, VACE control video y VACE inpainting.

## Casos de uso

- Generacion rapida de clips de video en local: cargar `wan2.1_t2v_1.3B_fp16.safetensors` en el nodo de difusion de ComfyUI con el text encoder UMT5-XXL para obtener clips cortos con requisitos de VRAM reducidos frente a la variante de 14B.
- Animacion de imagenes fijas para redes sociales: usar `wan2.1_i2v_480p_14B_fp8_e4m3fn.safetensors` y el VAE `wan_2.1_vae.safetensors` para convertir una fotografia en un clip en movimiento en resolucion 480P.
- Transicion entre dos fotogramas clave: emplear `wan2.1_flf2v_720p_14B_fp8_scaled.safetensors` para generar la interpolacion o transicion creative entre una imagen inicial y una final en 720P.
- Control de camara en produccion de planos: utilizar `wan2.1_fun_camera_v1.1_14B_bf16.safetensors` para definir trayectorias de camara sobre una imagen o video de partida.
- Edicion de video e inpainting: aplicar los modelos VACE (`wan2.1_vace_14B_fp16.safetensors` o `wan2.1_vace_1.3B_fp16.safetensors`) con los workflows `video_wan_vace_14B_v2v.json` y `video_wan_vace_inpainting.json` para eliminar o reemplazar elementos dentro de un clip.
- Avatar hablante: combinar los parches `wan2.1_infiniteTalk_single_fp16.safetensors` o `wan2.1_infiniteTalk_multi_fp16.safetensors` con una imagen de retrato y una pista de audio para generar video sincronizado de una persona hablando.
- Composicion con transparencias: usar Wan-Alpha, su LoRA `wan_alpha_2.1_rgba_lora.safetensors` y los VAE de canal alfa para generar clips con canal alfa directamente en el pipeline de composicion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card; depende de la variante (1.3B frente a 14B) y de la precision (fp16, bf16, fp8, int8).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible. La existencia de variantes en fp8 e int8 sugiere que el repositorio esta pensado para reducir requisitos de memoria, pero no se aportan cifras.
- Opciones de despliegue: ComfyUI es el destino oficial de estos archivos (etiqueta `comfyui` y `diffusion-single-file`). No se mencionan otras opciones como vLLM o llama.cpp.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prometheus-Project/Wan-2.1 (repack) | 1.3B / 14B | No disponible | No disponible | apache-2.0 | Hugging Face (repo de empaquetado) |
| Wan-AI/Wan2.1-T2V-14B | 14B | No disponible | No disponible | apache-2.0 (segun el repo base) | Hugging Face |
| alibaba-pai/Wan2.1-Fun-V1.1-14B-Control-Camera | 14B | No disponible | No disponible | No disponible en esta ficha | Hugging Face |
| MAGREF-Video/MAGREF | No disponible | No disponible | No disponible | No disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- El repositorio es un repack de terceros: la calidad, la vigencia y la exactitud de la cuantizacion dependen de quien lo mantiene (Prometheus-Project, 0 descargas y 0 likes en el momento de la consulta), no del equipo original de Wan.
- Los pesos deben colocarse manualmente en las carpetas exactas de ComfyUI (`clip_vision`, `diffusion_models`, `loras`, `model_patches`, `text_encoders`, `vae`); un error en la ubicacion o en el nombre de archivo impide que los workflows funcionen.
- El tamano total del repositorio (493,1 GB) exige espacio en disco considerable si se descarga completo; conviene seleccionar solo las variantes necesarias.
- No se informa de idiomas soportados ni de sesgos conocidos.
- No hay datos de benchmarks, latencias ni requisitos de VRAM documentados.
- La licencia declarada es apache-2.0, pero las licencias de los modelos base pueden variar entre repositorios conviene verificarlas individualmente antes de uso comercial.
- Riesgo de alucinacion visual y artefactos de generacion: no hay informacion sobre metricas de calidad en el repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Prometheus-Project/Wan-2.1
- Wan-AI/Wan2.1-FLF2V-14B-720P: https://huggingface.co/Wan-AI/Wan2.1-FLF2V-14B-720P
- alibaba-pai/Wan2.1-Fun-V1.1-1.3B-Control-Camera: https://huggingface.co/alibaba-pai/Wan2.1-Fun-V1.1-1.3B-Control-Camera
- alibaba-pai/Wan2.1-Fun-V1.1-14B-Control-Camera: https://huggingface.co/alibaba-pai/Wan2.1-Fun-V1.1-14B-Control-Camera
- alibaba-pai/Wan2.1-Fun-V1.1-1.3B-Control: https://huggingface.co/alibaba-pai/Wan2.1-Fun-V1.1-1.3B-Control
- alibaba-pai/Wan2.1-Fun-V1.1-1.3B-InP: https://huggingface.co/alibaba-pai/Wan2.1-Fun-V1.1-1.3B-InP
- Wan-AI/Wan2.1-I2V-14B-480P: https://huggingface.co/Wan-AI/Wan2.1-I2V-14B-480P
- Wan-AI/Wan2.1-I2V-14B-720P: https://huggingface.co/Wan-AI/Wan2.1-I2V-14B-720P
- MAGREF-Video/MAGREF: https://huggingface.co/MAGREF-Video/MAGREF
- Wan-AI/Wan2.1-T2V-1.3B: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- Wan-AI/Wan2.1-T2V-14B: https://huggingface.co/Wan-AI/Wan2.1-T2V-14B
- Wan-AI/Wan2.1-VACE-1.3B: https://huggingface.co/Wan-AI/Wan2.1-VACE-1.3B
- Wan-AI/Wan2.1-VACE-14B: https://huggingface.co/Wan-AI/Wan2.1-VACE-14B
- htdong/Wan-Alpha: https://huggingface.co/htdong/Wan-Alpha
- MeiGen-AI/InfiniteTalk: https://huggingface.co/MeiGen-AI/InfiniteTalk
- Workflow Wan2.1 VACE Control Video: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_wan_vace_14B_v2v.json
- Workflow Wan2.1 VACE Inpainting: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_wan_vace_inpainting.json
- Workflow Wan 2.1 Text to Video: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/text_to_video_wan.json
