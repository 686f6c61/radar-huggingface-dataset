# Serqan/MotionSmith-LensArt-ThirdParty

## Resumen

MotionSmith-LensArt-ThirdParty es un repositorio de Hugging Face publicado por el usuario Serqan que no contiene un modelo de IA generativa en sentido estricto, sino un catalogo de referencia de modelos de terceros utilizados por MotionSmith LensArt, un plugin de Unreal Engine desarrollado por MotionSmith AI. El repositorio actua como indice de dependencias: enumera checkpoints de difusion (Stable Diffusion XL, FLUX.1, FLUX.2 Klein, MiniMax H3 Image, Z-Image Turbo, Qwen-Image), codificadores de texto (T5-XXL, CLIP-L, Qwen 2.5 VL 7B, Qwen 3.5 9B), VAE y ControlNets, junto con la licencia de cada uno y su pagina de origen.

El proposito del repositorio es documentar que modelos descarga opcionalmente la Model Library del plugin hacia las carpetas de ComfyUI del usuario, de modo que este pueda revisar y aceptar las licencias individuales antes de la descarga. El plugin no incluye ninguno de estos pesos; ComfyUI, ejecutandose como proceso separado, es quien los carga. La relevancia actual radica en la trazabilidad legal: el repositorio agrupa bajo una unica ficha las condiciones de licencia de mas de treinta artefactos, incluyendo varios de uso exclusivamente no comercial.

No se dispone de informacion sobre arquitectura propia, numero de parametros, longitud de contexto ni idiomas soportados, ya que el repositorio no define un modelo entrenado por su autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de catalogo, no de un modelo unico) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los artefactos listados incluyen fp8 e4m3fn, fp16, int8, nf4, nvfp4, w4a8 gptq segun el nombre de fichero) |
| Idiomas soportados | no disponible |
| Licencia | other (cada artefacto del catalogo mantiene su propia licencia) |
| Formato de pesos | safetensors (todos los ficheros listados) |

## Arquitectura y entrenamiento

El repositorio no describe un modelo entrenado por su autor. Su contenido es una tabla de 35 entradas (algunas truncadas en la model card) que clasifica artefactos en cinco grupos: Checkpoints, FLUX.2 Klein (2D / HDRI), MiniMax H3 Image (2D), Text Encoders, VAE y ControlNet. Cada fila indica el nombre del fichero `.safetensors`, el host (huggingface.co en todos los casos visibles), la URL de la pagina del modelo y la licencia declarada por Hugging Face o Civitai en la fecha indicada (2026-12-18).

Las arquitecturas subyacentes de los artefactos catalogados corresponden a modelos de difusion latente y codificadores de texto de la familia transformer, pero el repositorio no aporta detalles de entrenamiento, numero de tokens, composicion de datasets ni tecnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones tecnicas propias.

## Capacidades

- El repositorio no implementa capacidades de inferencia por si mismo; actua como indice de modelos de terceros.
- Los artefactos catalogados cubren generacion de imagen (checkpoints SDXL, FLUX.1 dev y schnell, FLUX.2 Klein 4B, MiniMax H3 Image, Z-Image Turbo, Qwen-Image), codificacion de texto (T5-XXL, CLIP-L, Qwen 2.5 VL 7B, Qwen 3.5 9B, Qwen 3 4B) y decodificacion latente (VAE de SDXL, SD 1.5, FLUX, Qwen-Image, SeedVR2).
- Los ControlNets listados habilitan condicionamiento por profundidad, canny, openpose y normalbae sobre SDXL y SD 1.5.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues propias.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Gestion de dependencias en produccion de videojuegos: un estudio que use MotionSmith LensArt en Unreal Engine puede consultar este repositorio para auditar que modelos descarga la Model Library antes de aprobar su uso en pipeline interno.
- Cumplimiento de licencias en pipelines ComfyUI: el repositorio permite identificar de un vistazo que checkpoints (por ejemplo `Juggernaut-XI-v11` con cc-by-nc-nd-4.0 o `flux1-dev` con flux-1-dev-non-commercial-license) no son aptos para uso comercial y separarlos de los de licencia permisiva (apache-2.0, mit, openrail++).
- Reproducibilidad de entornos: al fijar versiones concretas de ficheros `.safetensors` y sus origenes, un equipo puede reconstruir el conjunto exacto de pesos empleado en una produccion de imagen o HDRI.
- Seleccion de codificadores de texto para generacion condicionada: el catalogo agrupa T5-XXL en fp8 y fp16, CLIP-L, Qwen 2.5 VL 7B en fp8 y Qwen 3 4B, lo que facilita elegir variante segun presupuesto de VRAM.
- Integracion con ControlNet para control estructural: el listado de ControlNets SDXL y SD 1.5 (union promax, depth, canny, openpose, normalbae) sirve como referencia para configurar condicionamiento de imagen en ComfyUI.
- Auditoria legal de plugins de terceros: un responsable de compliance puede usar el repositorio como evidencia de que el plugin no distribuye pesos y de que la descarga es optativa y bajo aceptacion del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma agregada; depende del artefacto seleccionado. A modo orientativo, los ficheros en fp8 e int8 del catalogo (por ejemplo `flux1-dev-fp8.safetensors`, `qwen_image_fp8_e4m3fn.safetensors`) reducen el requisito frente a sus equivalentes fp16.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el catalogo incluye variantes cuantizadas (nf4, nvfp4, int8) que suelen emplearse en GPU de consumo, pero el repositorio no lo confirma.
- Opciones de despliegue: ComfyUI como proceso separado, invocado desde el plugin MotionSmith LensArt en Unreal Engine. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo comparable con alternativas de la misma categoria, sino un catalogo de dependencias. Como referencia, los artefactos individuales que lista tienen sus propias fichas comparativas (por ejemplo, FLUX.1 dev frente a SDXL base 1.0 o Qwen-Image), pero dicha comparacion queda fuera del alcance de este repositorio.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni codigo de inferencia; no es utilizable directamente como modelo.
- Las licencias de los artefactos catalogados son heterogeneas y algunas restringen el uso comercial: `Juggernaut-XI-v11` (cc-by-nc-nd-4.0), `flux1-dev` y variantes (flux-1-dev-non-commercial-license), `flux2-vae` (flux-non-commercial-license), MiniMax H3 Image (minimax-h3-image-community-license-agreement) y MiniMax H3 (minimax-h3-community-license-agreement).
- Varias entradas figuran como "not stated on model page" (por ejemplo `wildcardxXL_LIGHTNING.safetensors` y los ControlNets SD 1.5 de comfyanonymous), lo que impide verificar su licencia.
- El listado de licencias refleja el estado de Hugging Face y Civitai en la fecha indicada (2026-12-18); puede quedar desactualizado si los autores cambian sus terminos.
- La model card aparece truncada en la entrada 35, por lo que el catalogo podria estar incompleto en la informacion disponible.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma porque el repositorio no describe un modelo propio.
- El uso de estos artefactos requiere aceptar individualmente cada licencia en su pagina de origen; el plugin no sustituye dicha aceptacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Serqan/MotionSmith-LensArt-ThirdParty
- WildCardX-XL-LIGHTNING: https://huggingface.co/moonshotmillion/WildCardX-XL-LIGHTNING
- Juggernaut-XI-v11: https://huggingface.co/RunDiffusion/Juggernaut-XI-v11
- Stable Diffusion XL base 1.0: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- DreamShaper: https://huggingface.co/Lykon/DreamShaper
- FLUX.1 dev (Comfy-Org): https://huggingface.co/Comfy-Org/flux1-dev
- FLUX.1 fp8 (Kijai): https://huggingface.co/Kijai/flux-fp8
- FLUX.1 dev bnb-nf4 (lllyasviel): https://huggingface.co/lllyasviel/flux1-dev-bnb-nf4
- Z-Image Turbo: https://huggingface.co/Comfy-Org/z_image_turbo
- Qwen-Image ComfyUI: https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI
- FLUX.2 Klein 4B (VAE y text encoder): https://huggingface.co/Comfy-Org/vae-text-encorder-for-flux-klein-4b
- FLUX.2 Klein 9B (VAE y text encoder): https://huggingface.co/Comfy-Org/vae-text-encorder-for-flux-klein-9b
- LoRA outpaint 360 ERP FLUX.2 Klein 4B: https://huggingface.co/nomadoor/flux-2-klein-4B-360-erp-outpaint-lora
- MiniMax H3 Image: https://huggingface.co/Comfy-Org/MiniMax-H3-Image
- MiniMax H3: https://huggingface.co/Comfy-Org/MiniMax-H3
- Qwen3.5: https://huggingface.co/Comfy-Org/Qwen3.5
- Text encoders FLUX: https://huggingface.co/comfyanonymous/flux_text_encoders
- SDXL VAE: https://huggingface.co/stabilityai/sdxl-vae
- SD VAE ft-mse: https://huggingface.co/stabilityai/sd-vae-ft-mse-original
- Lumina Image 2.0 Repackaged (ae.safetensors): https://huggingface.co/Comfy-Org/Lumina_Image_2.0_Repackaged
- SeedVR2: https://huggingface.co/Comfy-Org/SeedVR2
- ControlNet Union SDXL 1.0: https://huggingface.co/xinsir/controlnet-union-sdxl-1.0
- Control-LoRA (depth y canny): https://huggingface.co/stabilityai/control-lora
- ControlNet v1.1 fp16 safetensors: https://huggingface.co/comfyanonymous/ControlNet-v1-1_fp16_safetensors
