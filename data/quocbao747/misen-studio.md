# quocbao747/misen-studio

## Resumen

Misen Studio es un repositorio de pesos de inferencia publicado por el usuario quocbao747 en Hugging Face, que agrupa todos los modelos utilizados por el servidor de inferencia de la aplicación Misen Studio (github.com/baonq-me/misen-studio). No se trata de un modelo entrenado por el autor, sino de una distribución empaquetada de pesos de terceros con una estructura de directorios concreta (equivalente a `~/misen-runtime`) pensada para restaurarse con `huggingface-cli download` y arrancar la aplicación sin configuración adicional.

El repositorio contiene 96 archivos y unos 450 GB de datos, entre los que se incluyen checkpoints de difusión (SDXL, FLUX.2-dev, Z-Image, Kandinsky), modelos 3D (Hunyuan3D 2.1), modelos de restauración facial (GFPGAN, GPEN-BFR), upscalers (Real-ESRGAN), codificadores de texto, VAE, LoRAs, motores TensorRT precompilados y un modelo de reconocimiento de voz en streaming (Nemotron 3.5 ASR 0.6B). El dato de parámetros totales reportado en safetensors (9.078.581.248) corresponde a la suma agregada de los pesos del repositorio, no a un único modelo.

Su relevancia es práctica: actúa como espejo reproducible de un stack de inferencia multimodal completo, con verificación por sha256 cuando es posible y una model card individual por archivo que documenta origen, uso y licencia. La licencia es mixta (`mixed-third-party`), de modo que cada peso conserva su licencia original y el usuario final es responsable de cumplirla. Varios checkpoints son capaces de generar contenido NSFW, lo que se refleja en el tag `not-for-all-audiences`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agregado heterogeneo: difusion (SDXL, FLUX.2-dev, Z-Image, Kandinsky ImageSR), 3D (Hunyuan3D 2.1), restauracion facial (GFPGAN, GPEN-BFR), upscaling (Real-ESRGAN), ASR (Nemotron 3.5 Streaming 0.6B), VAE y text encoders |
| Parametros totales | 9.078.581.248 (suma agregada de safetensors del repo; no corresponde a un unico modelo) |
| Parametros activos | no disponible (no es un modelo MoE unico) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (Q8_0 en Kandinsky ImageSR 2.0), FP16/BF16 en safetensors, motores TensorRT precompilados (sm89) |
| Idiomas soportados | no disponible (el ASR Nemotron 3.5 Streaming 0.6B esta orientado a ingles; el resto son modelos de imagen/3D) |
| Licencia | mixed-third-party (FLUX.2-dev no comercial, MiniMax H3 Community License, Tencent Hunyuan Community License, InsightFace research non-commercial, CreativeML Open RAIL++-M para SDXL) |
| Formato de pesos | safetensors, GGUF, .pth, .ckpt, .engine (TensorRT) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura propia: es un contenedor de pesos de terceros organizado por carpetas funcionales. La carpeta `comfyui/models/` agrupa checkpoints SDXL (RealVisXL V5.0 y su variante Lightning, Juggernaut XL Ragnarok, Animagine XL 4.0, CyberRealistic Pony v18, WAI-illustrious-SDXL v17, LUSTIFY Zenith V9, Z-Image Turbo Zenith 2.1 AIO), modelos de difusion (117,6 GB en 10 archivos, incluyendo FLUX.2-dev), LoRAs, text encoders (54,7 GB), VAE y upscalers. La carpeta `h3/models/` contiene modelos de difusion (98,1 GB), LoRAs, text encoders, VAE, el upscaler de video SeedVR2 (32,7 GB) y VibeVoice (5,0 GB).

La carpeta `comfyui-3d/` aloja Hunyuan3D 2.1 para generacion de forma 3D (6,86 GB) y Real-ESRGAN x4plus para superresolucion. `cache/deepcam-trt/` incluye tres motores TensorRT compilados para SM89 (probablemente GFPGAN 1024, GPEN-BFR 256 y GPEN-BFR 512, identificados por tamano), y `cache/stt/` contiene los pesos extraidos de Nemotron 3.5 ASR Streaming 0.6B (2,38 GB). No hay informacion sobre datasets de entrenamiento, tokens procesados ni tecnicas de alineacion (RLHF/DPO), ya que el autor no entrena estos modelos: solo los redistribuye. La innovacion tecnica relevante es la ingenieria de empaquetado (layout reproducible, alias de archivos duplicados, motores TensorRT precompilados para evitar compilacion en el primer arranque).

## Capacidades

- Generacion de imagenes fotorrealistas y estilizadas mediante checkpoints SDXL y modelos de difusion (RealVisXL, Juggernaut, Animagine, FLUX.2-dev, Z-Image Turbo).
- Generacion de imagenes anime/ilustracion con Animagine XL 4.0 y WAI-illustrious-SDXL v17.
- Superresolucion y mejora de imagen con Kandinsky ImageSR 2.0 (GGUF Q8_0 y BF16), Real-ESRGAN x4plus y SeedVR2 para video.
- Restauracion y mejora facial con motores TensorRT de GFPGAN y GPEN-BFR (Deep Cam).
- Generacion de malla 3D a partir de imagen con Hunyuan3D 2.1 (shape).
- Reconocimiento de voz en streaming con Nemotron 3.5 ASR 0.6B.
- Control fino mediante LoRAs (20 en `comfyui/models/loras/`, 7 en `h3/models/loras/`).
- Integracion con ComfyUI como backend de grafo de nodos.
- Soporte de tool calling / function calling: no disponible (no es un LLM).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el modulo ASR esta orientado a ingles.

## Casos de uso

- Despliegue local de un estudio de generacion de imagen: restaurar el repo en `~/misen-runtime` y arrancar Misen Studio permite disponer de ocho checkpoints SDXL seleccionables desde la pestana Photo sin descargar pesos uno a uno.
- Restauracion de retratos antiguos o danados: los motores TensorRT de GFPGAN y GPEN-BFR en `cache/deepcam-trt/` se cargan ya compilados para SM89, lo que elimina la compilacion JIT en el primer uso y reduce la latencia de arranque.
- Pipeline de upscaling de video: SeedVR2 (32,7 GB) y Real-ESRGAN x4plus permiten escalar fotogramas o clips en un flujo ComfyUI, util para remasterizacion de material de baja resolucion.
- Prototipado de assets 3D: Hunyuan3D 2.1 genera mallas a partir de una sola imagen, adecuado para previsualizacion rapida en videojuegos o diseno de producto antes de modelado manual.
- Transcripcion en tiempo real: Nemotron 3.5 ASR Streaming 0.6B (2,38 GB) esta pensado para dictado o subtitulado en directo con baja huella de memoria, integrable en la pestana Speech to text de la aplicacion.
- Generacion de imagen con control estilistico: los 20 LoRAs de `comfyui/models/loras/` permiten fijar estilos concretos sobre los checkpoints base sin reentrenar, util para produccion de contenido con identidad visual consistente.
- Investigacion sobre difusion y evaluacion comparativa: al reunir varios checkpoints SDXL y FLUX.2-dev con sus fichas y hashes, el repo sirve como base reproducible para comparar calidad y velocidad entre modelos bajo el mismo entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada. Los checkpoints SDXL en FP16 (6,46 GB cada uno) requieren del orden de 8-10 GB de VRAM para inferencia a 1024x1024; FLUX.2-dev y Z-Image Turbo Zenith 2.1 AIO (19,11 GB) exigen bastante mas. Hunyuan3D 2.1 (6,86 GB) y SeedVR2 (32,7 GB) son los componentes mas pesados.
- GPU recomendadas: los motores TensorRT incluidos estan compilados para SM89, es decir, arquitectura Ada Lovelace (RTX 4090, RTX 4080, L4, L40S). Para el resto de componentes no se especifica GPU recomendada.
- Cabe en GPU de consumo: si, los checkpoints SDXL y los LoRAs caben en RTX 4090/4080; los modelos de mayor tamano (SeedVR2, Z-Image AIO) requieren GPUs profesionales o cuantizacion.
- Opciones de despliegue: la aplicacion Misen Studio con backend ComfyUI; los pesos GGUF (Kandinsky ImageSR Q8_0) pueden cargarse con runners compatibles GGUF; los motores TensorRT se ejecutan via TensorRT Execution Provider (ONNX Runtime).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Misen Studio (este repo) | Paquete de pesos de terceros para un stack multimodal | 9.078.581.248 agregados | no disponible | mixed-third-party | Hugging Face, 111 descargas |
| Repositorio ComfyUI oficial / Comfy-Org | Pesos y nodos para ComfyUI | no disponible | no disponible | varía por modelo | Hugging Face |
| Checkpoint SDXL individual (p. ej. RealVisXL V5.0) | Modelo de difusion de imagen | ~2.600 M (UNet) + VAE + text encoders | no disponible | CreativeML Open RAIL++-M | Hugging Face |
| FLUX.2-dev | Modelo de difusion de imagen | no disponible | no disponible | no comercial | Hugging Face / BFL |

La comparativa directa es limitada porque Misen Studio no es un modelo sino una distribucion. Frente a descargar cada checkpoint por separado, la ventaja es la reproducibilidad del layout y la inclusion de motores TensorRT precompilados; la desventaja es el tamano del repo (483,1 GB) y la mezcla de licencias.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: todos los pesos son de terceros y cada uno conserva su licencia original; el usuario debe revisar cada ficha individual antes de uso comercial.
- FLUX.2-dev es no comercial; InsightFace es de investigacion no comercial; MiniMax H3 y Tencent Hunyuan tienen licencias comunitarias con restricciones propias; los checkpoints SDXL usan CreativeML Open RAIL++-M.
- Varios checkpoints son capaces de generar contenido NSFW (tag `not-for-all-audiences`); su uso en produccion exige moderacion y cumplimiento normativo.
- El repositorio ocupa 483,1 GB, lo que impide descargas parciales sencillas sin usar patrones de `hf download`; el espacio en disco y el ancho de banda son un cuello de botella real.
- Los motores TensorRT estan compilados para SM89 (Ada Lovelace); en GPUs de otras arquitecturas habra que recompilarlos, perdiendo la ventaja de arranque.
- No hay informacion sobre sesgos, alucinacion o limitaciones de contexto porque no es un modelo de lenguaje; esos riesgos aplican a los componentes individuales segun su propia model card.
- La fecha de creacion (2026-11-24) y actualizacion (2026-11-30) son las reportadas por Hugging Face; no hay historial de versiones documentado en la informacion disponible.
- Solo 111 descargas y 0 likes: la validacion comunitaria es practicamente nula, por lo que conviene verificar los hashes sha256 antes de usar los pesos en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/quocbao747/misen-studio
- Repositorio de la aplicacion Misen Studio: https://github.com/baonq-me/misen-studio
- Documentacion de infraestructura de inferencia (referenciada en la model card): `docs/inference-infrastructure.md` dentro del repositorio de la aplicacion
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- Hunyuan3D 2.1: https://huggingface.co/tencent/Hunyuan3D-2.1
- FLUX.2-dev: https://huggingface.co/black-forest-labs/FLUX.2-dev
- Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- InsightFace: https://github.com/deepinsight/insightface
- Nemotron 3.5 ASR Streaming 0.6B: https://huggingface.co/nvidia (buscar la ficha especifica del modelo)
