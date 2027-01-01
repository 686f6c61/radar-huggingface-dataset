# rootonchair/MAGI-2-preview-nunchaku-lite-nvfp4

## Resumen

MAGI-2-preview-nunchaku-lite-nvfp4 es una version cuantizada en NVFP4 (W4A4) del transformer de video y audio con arquitectura de mezcla de expertos (MoE) de 114.000 millones de parametros desarrollado por SandAI, publicado en el repositorio sand-ai/MAGI-2-preview (revision `2dea51b`). El modelo original resuelve la generacion de video con audio sincronizado a partir de texto (text-to-video con sonido), y esta variante reduce el peso en memoria GPU de los expertos a 4 bits tanto en pesos como en activaciones mediante kernels CUDA propios incluidos en el repositorio.

La cuantizacion la firma el usuario rootonchair dentro del ecosistema nunchaku-lite, una herramienta de cuantizacion para modelos de difusion que aqui aplica NVFP4 a los expertos y SVDQuant NVFP4 de rango 32 a las capas lineales compartidas y por modalidad, dejando en precision original la atencion, las capas sin expertos y los routers. El resultado ocupa 69,0 GB en memoria GPU para el transformer y 16 GB adicionales para el codificador de texto Qwen3.5 27B en NF4, lo que permite ejecutar el modelo en una unica GPU NVIDIA de 96 GB de la generacion RTX 50 (compute capability 12.0). Es relevante ahora porque demuestra que un MoE de video de 114B puede servirse en hardware de estacion de trabajo de gama alta con perdida visual limitada, aunque con caveats importantes: requiere codigo propio, no es compatible con Diffusers ni ComfyUI estandar, y solo se ha validado con un prompt y una semilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) de video y audio, 40 capas con expertos en 36 de ellas; capas 0, 1, 38 y 39 sin expertos |
| Parametros totales | 114B (modelo base); parametros activos no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A4 (grupos de 16) en expertos; SVDQuant NVFP4 W4A4 rango 32 en capas compartidas y por modalidad; precision original en atencion, split_linear, routers, normas y capas sin expertos; NF4 (bitsandbytes) en el codificador de texto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos modificados/cuantizados respecto al original) |
| Formato de pesos | safetensors (repo de 88,8 GB) mas kernel CUDA `moe_w4a4.cu` compilado a `moe4.so` |

## Arquitectura y entrenamiento

El modelo base es un transformer de difusion con arquitectura MoE de 114B especializado en generacion conjunta de video y audio. La variante cuantizada conserva la estructura completa de 40 capas, pero reparte la cuantizacion de forma selectiva: los expertos de 36 capas (la mayor parte del peso) se comprimen a NVFP4 W4A4 con grupos de 16, las capas lineales compartidas y las especificas de cada modalidad usan SVDQuant NVFP4 W4A4 con rango 32, y la atencion, las capas `split_linear`, los routers, las normas y las cuatro capas sin expertos permanecen en precision original. El autor justifica esta excepcion porque cuantizar la atencion y las capas sin expertos en W4A4 provocaba parpadeo visible en el video.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si hubo fases de RLHF o DPO en el modelo base. La cuantizacion se realizo sin datos de calibracion, un detalle tecnico relevante: los metodos habituales de cuantizacion de activaciones requieren un conjunto de calibracion, y aqui el autor reporta que no se uso ninguno. El codificador de texto es Qwen3.5 27B cuantizado a NF4 con bitsandbytes, que pasa de 56 GB a 16 GB y solo se carga durante la codificacion del prompt. Las capas ordinarias se cuantizaron con la herramienta diffuse-compressor del mismo autor.

## Capacidades

- Generacion de video a partir de texto (text-to-video) con resolucion 540p en la etapa preview incluida.
- Generacion de audio sincronizado con el video: el modelo produce video y sonido de forma conjunta, segun el ejemplo publicado.
- Inferencia en 32 pasos de difusion con el configurador `1gpu_preview.json`.
- Ejecucion en una sola GPU de 96 GB mediante el kernel CUDA incluido (`moe_w4a4.cu`, compilado con `sm_120a`).
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta soporte multilingue ni lista de idiomas.
- No hay modo thinking, vision de entrada ni otras capacidades adicionales documentadas.

## Casos de uso

- Generacion de clips de video con audio para prototipado creativo: el modelo produce video 540p de hasta 10 s con pista de audio sincronizada, adecuado para equipos que necesitan material preliminar sin contratar simulacion fisica ni rodaje.
- Investigacion en cuantizacion de modelos de difusion: el repositorio sirve como referencia reproducible de NVFP4 W4A4 sin calibracion sobre un MoE de 114B, con codigo de kernel y scripts de ejecucion incluidos.
- Evaluacion de despliegue en hardware RTX 50: permite medir el pico de memoria (82,4 GB reportado a 540p y 10 s) y el rendimiento real de NVFP4 en una GPU Blackwell de 96 GB.
- Pipeline de postproduccion asistida: los clips generados pueden alimentar etapas posteriores de edicion o reescalado, teniendo en cuenta que el refinador 1080p no esta cuantizado ni probado.
- Banco de pruebas de estabilidad temporal: util para comparar el parpadeo residual en hojas y cabello frente a otras configuraciones de cuantizacion (por ejemplo, la version INT4 del mismo autor para GPUs anteriores).
- Demostraciones tecnicas y articulos de blog: el ejemplo incluido (`examples/nvfp4.mp4`) y el prompt de referencia permiten reproducir el resultado con un comando documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una validacion cualitativa con un prompt y una semilla (540p, 10 s, 32 pasos), sin comparacion lado a lado con el modelo original, y un pico de memoria de 82,4 GB en esa configuracion.

## Requisitos de hardware

- VRAM estimada: 69,0 GB para el transformer NVFP4 en memoria GPU, mas 16 GB del codificador de texto Qwen3.5 27B en NF4 solo durante la codificacion del prompt; pico medido de 82,4 GB a 540p y 10 s.
- GPU recomendada: una unica GPU NVIDIA de 96 GB de la generacion RTX 50 (compute capability 12.0), por ejemplo B200 o RTX PRO 6000 Blackwell. NVFP4 exige generacion RTX 50 o superior.
- GPUs anteriores: no compatibles con NVFP4; el autor remite a la version INT4 (rootonchair/MAGI-2-preview-nunchaku-lite-int4).
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en A100 (80 GB) por el requisito de compute capability 12.0 y el pico de 82,4 GB.
- Despliegue: exclusivamente con el codigo del repositorio (`code/run_magi2.py`), el fork `comfyui-magi2-native` en el commit `dc3b745` y la libreria `nunchaku-lite`. Diffusers, ComfyUI estandar y el codigo original de MAGI-2 no pueden cargar estos archivos.
- Toolchain: CUDA toolkit 12.8 o superior (`nvcc`), compilacion del kernel con `-gencode arch=compute_120a,code=sm_120a`, y dependencias `kernels>=0.14,<0.15`, `transformers>=5.5`, triton, accelerate, bitsandbytes, diffusers, einops, pydantic, scipy, soundfile, imageio[ffmpeg], av y sentencepiece.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2-preview-nunchaku-lite-nvfp4 (este) | 114B MoE (activos no disponibles) | no disponible | NVFP4 W4A4 + kernel CUDA propio | Apache 2.0 | Hugging Face, requiere codigo nunchaku-lite |
| sand-ai/MAGI-2-preview (original) | 114B MoE | no disponible | precision original | Apache 2.0 | Hugging Face |
| rootonchair/MAGI-2-preview-nunchaku-lite-int4 | 114B MoE | no disponible | INT4 | Apache 2.0 | Hugging Face, para GPUs anteriores a RTX 50 |

No se dispone de datos de rendimiento comparativos entre estas variantes; la unica diferencia documentada es el formato de cuantizacion y la generacion de GPU soportada.

## Limitaciones y advertencias

- Validacion muy limitada: solo se comprobo un prompt y una semilla (540p, 10 s, 32 pasos) y no hubo comparacion lado a lado con el modelo original, por lo que la fidelidad frente al modelo sin cuantizar no esta cuantificada.
- Artefactos visuales: persiste cierto parpadeo (shimmer) en hojas finas y cabello.
- Solo se incluye la etapa preview a 540p; el refinador 1080p no esta cuantizado ni se ha probado.
- Compatibilidad restringida: los archivos solo cargan con el codigo del repositorio y nunchaku-lite; Diffusers, ComfyUI estandar y el codigo original de MAGI-2 fallan al cargarlos.
- Requisito de hardware estricto: NVFP4 necesita GPU RTX 50 o superior con compute capability 12.0 y CUDA 12.8 o superior; no hay soporte para A100, H100 ni GPUs de consumo.
- Sin datos de calibracion: la cuantizacion W4A4 se hizo sin conjunto de calibracion, lo que puede afectar la estabilidad en prompts fuera de la distribucion del ejemplo.
- Licencia Apache 2.0: permite uso comercial, pero los pesos son modificados respecto al original y el autor original (SandAI) no ha validado esta cuantizacion.
- Idiomas y sesgos: no hay informacion sobre idiomas soportados, sesgos del modelo base ni evaluaciones de seguridad.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin comunidad que haya reportado resultados independientes.

## Enlaces

- Hugging Face: https://huggingface.co/rootonchair/MAGI-2-preview-nunchaku-lite-nvfp4
- Modelo base: https://huggingface.co/sand-ai/MAGI-2-preview
- Version INT4: https://huggingface.co/rootonchair/MAGI-2-preview-nunchaku-lite-int4
- Codigo nunchaku-lite: https://github.com/rootonchair/nunchaku-lite
- Fork de inferencia: https://github.com/Colnb83/comfyui-magi2-native
- Herramienta de cuantizacion: https://github.com/rootonchair/diffuse-compressor
- Ejemplo de video: https://huggingface.co/rootonchair/MAGI-2-preview-nunchaku-lite-nvfp4/resolve/main/examples/nvfp4.mp4
