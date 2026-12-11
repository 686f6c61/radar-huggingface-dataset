# WAS/was-node-suite-weights

## Resumen

WAS Node Suite weights no es un modelo entrenado por su autor, sino un repositorio agregador de pesos que la suite de nodos personalizados [WAS Node Suite](https://github.com/WASasquatch/was-node-suite-comfyui) utiliza dentro de ComfyUI. Su funcion es centralizar checkpoints de terceros (denoising, restauracion de imagen, eliminacion de fondo, flujo optico y generacion de video) para que los nodos no se rompan cuando una copia externa se mueve o desaparece. El repositorio agrupa tanto pesos upstream byte a byte como conversiones a safetensors y cuantizaciones propias de las familias de modelos bajo `models/`.

El contenido es heterogeneo: incluye desde pequenos modelos de vision como SCUNet, NAFNet, HVI-CIDNet, Retinexformer, DarkIR, BiRefNet, BEN2 o HDRCNN, hasta checkpoints de gran tamano como Kandinsky 6 (video con audio y superresolucion), BluePixel-Turbo 4K, Gemma 4 12B instruct con torres de vision y audio, y puentes de text encoder para MiniMax H3 y MOSS-Image. El repositorio ocupa aproximadamente 303,7 GB y se distribuye con licencia `other` a nivel de repo, con licencia especifica por archivo.

Su relevancia actual radica en que actua como capa de compatibilidad y distribucion para un ecosistema de nodos ComfyUI orientados a edicion, restauracion y generacion de video, incluyendo conversiones a cuantizaciones int8 ConvRot, W6A8 y W4A8 que reducen requisitos de VRAM en GPUs de consumo. No debe confundirse con un modelo unico: es una coleccion curada de artefactos de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | heterogenea: CNN (SCUNet, NAFNet, HDRCNN), transformers de restauracion (HVI-CIDNet, Retinexformer, DarkIR), segmentacion (BiRefNet, BEN2), flujo optico (FlowSeek), difusion (Kandinsky 6, BluePixel-Turbo), LLM multimodal (Gemma 4 12B), text encoders (Qwen3-VL-8B, Qwen3-VL-4B, Qwen3.5-9B) |
| Parametros totales | no disponible (repositorio con multiples modelos; el mayor referenciado es Gemma 4 12B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, int8 ConvRot, W6A8, W4A8 (en las familias bajo `models/`) |
| Idiomas soportados | no disponible |
| Licencia | per-file (`license: other`); Apache-2.0, MIT, BSD-3-Clause segun archivo; Kandinsky 6 audio VAE y BluePixel transformers solo uso no comercial; MiniMax H3 con terminos territoriales propios |
| Formato de pesos | safetensors, .pth, .pt |
| Tamano del repositorio | 303,7 GB |
| Libreria | diffusion-single-file |
| Descargas / likes | 2773 / 4 |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Cada carpeta contiene artefactos de inferencia de proyectos upstream, en algunos casos convertidos a safetensors para inferencia nativa en ComfyUI y en otros cuantizados por el proyecto (int8 ConvRot, W6A8, W4A8). La organizacion replica la estructura de carpetas de ComfyUI (`denoise/`, `low_light/`, `hdr/`, `birefnet/`, `ben2/`, `optical_flow/`, `models/`), de modo que cada subcarpeta de `models/` se copia manualmente a la carpeta correspondiente bajo `ComfyUI/models`.

Las familias bajo `models/` incluyen Kandinsky 6 (video con sonido y superresolucion de video, con transformers int8 ConvRot, W6A8 y W4A8, text encoders, audio VAE, K-VAE y upscalers latentes x2 y x4), BluePixel-Turbo 4K para edicion de imagen (bf16, int8 ConvRot, W6A8, W4A8 y su autoencoder DC-AE), Gemma 4 12B instruct en int8 ConvRot con torres de vision y audio, puentes de text encoder (MiniMax H3 desde Qwen3-VL-8B, MOSS-Image desde Qwen3-VL-4B, Qwen3.5-9B empaquetado para MiniMax H3) y el parche DopeRef de 2,4 GB para el transformer fl2va de MiniMax H3 Ref2VA. No se dispone de informacion sobre volumen de tokens, composicion de datasets ni fases de RLHF/DPO, ya que el autor no entrena estos pesos.

La innovacion tecnica relevante es la capa de conversion y cuantizacion: los formatos W6A8 y W4A8 permiten ejecutar transformers de difusion de gran tamano con menor huella de VRAM, y el modo `features.network: true` en `config.yaml` permite que la suite descargue automaticamente el archivo necesario de cada carpeta fuera de `models/` la primera vez que un nodo lo requiere.

## Capacidades

- Restauracion y denoising de imagen mediante SCUNet y NAFNet (variantes width32 y width64).
- Mejora de imagenes con poca luz mediante HVI-CIDNet (generalization, SICE, Sony total dark, FiveK), Retinexformer (ocho checkpoints: NTIRE, LOL v1, LOL v2 real y sintetico, FiveK, SID, SMID, SDSD indoor y outdoor) y DarkIR.
- Reconstruccion HDR con HDRCNN convertido a safetensors.
- Eliminacion de fondo y matting con BiRefNet (diez variantes: General, General-HR, General-dynamic, General-reso_512, DIS, DIS-TR_TEs, COD, HRSOD, Matting-HR, Portrait) y BEN2 base.
- Estimacion de flujo optico con FlowSeek (checkpoint `flowseek_t_ct`), que incorpora los pesos de Depth Anything V2 Small para lectura de profundidad.
- Generacion de video con audio y superresolucion de video mediante Kandinsky 6.
- Edicion de imagen 4K con BluePixel-Turbo.
- Razonamiento y comprension multimodal (texto, vision y audio) con Gemma 4 12B instruct.
- Puentes de text encoder para MiniMax H3 y MOSS-Image, y encoder empaquetado Qwen3.5-9B.
- Parche Ref2VA (DopeRef) para el transformer fl2va de MiniMax H3.
- Integracion con nodos ComfyUI: Power Preprocessor, HDR Reconstruct, Image Remove Background, Video Motion Model Loader, Load Diffusion Model, BluePixel Model Loader, BluePixel VAE Loader, Language Model Loader, Text Encoder Bridge, Load Packed Text Encoder y H3 Ref2VA Patch.

## Casos de uso

- Restauracion de fotografia antigua o degradada: encadenar SCUNet o NAFNet en Power Preprocessor para eliminar ruido y artefactos de compresion antes de un upscaling o de un pipeline de difusion, con la ventaja de que los pesos se descargan automaticamente desde el repositorio.
- Mejora de imagenes nocturnas o de vigilancia: aplicar Retinexformer (variantes LOL v2 real, SID o SDSD outdoor) o HVI-CIDNet para recuperar detalle en escenas con muy poca luz, seleccionando el checkpoint segun el dominio de la captura.
- Reconstruccion HDR en postproduccion: usar HDRCNN mediante el nodo HDR Reconstruct para expandir el rango dinamico de tomas de una sola exposicion antes de un etalonaje.
- Segmentacion y recorte automatizado de producto o retrato: emplear BiRefNet Portrait o Matting-HR en Image Remove Background para generar mascaras de alta calidad en catalogos de ecommerce o flujos de diseno grafico.
- Estabilizacion y analisis de movimiento en video: cargar FlowSeek con Video Motion Model Loader para obtener flujo optico y profundidad, util en interpolacion de fotogramas, seguimiento o correccion de movimiento.
- Generacion y superresolucion de video con audio: desplegar Kandinsky 6 con sus transformers cuantizados W6A8 o W4A8 en ComfyUI para producir clips con sonido o escalar video existente x2/x4 con K-VAE y los upscalers latentes.
- Edicion de imagen en 4K: utilizar BluePixel-Turbo con su DC-AE para tareas de edicion de alta resolucion en un solo paso, con variantes bf16 o cuantizadas segun la VRAM disponible.
- Asistente multimodal local dentro de ComfyUI: cargar Gemma 4 12B instruct int8 ConvRot con Language Model Loader para tareas de captioning, respuesta sobre imagen o audio y descripcion de escenas dentro de un grafo.
- Compatibilidad de pipelines con MiniMax H3 o MOSS-Image: usar los puentes de text encoder (Qwen3-VL-8B, Qwen3-VL-4B, Qwen3.5-9B empaquetado) para alimentar esos modelos sin depender de copias externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; depende del modelo concreto. Los denoisers y modelos de restauracion (SCUNet, NAFNet, HVI-CIDNet, Retinexformer, DarkIR, HDRCNN, BiRefNet, BEN2) son los mas ligeros y caben en GPUs de consumo con 8-12 GB. Gemma 4 12B en int8 ConvRot requiere del orden de 12-16 GB segun overhead, y las torres de vision y audio anaden consumo adicional. Kandinsky 6 y BluePixel-Turbo en bf16 exigen GPUs de 24 GB o superiores; las variantes W6A8 y W4A8 reducen la huella.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para restauracion y segmentacion; RTX 4090 24 GB para Gemma 4 12B y para Kandinsky 6 o BluePixel en cuantizaciones agresivas; A100 40/80 GB o H100 para bf16 sin cuantizar y para lotes grandes de video.
- Cabe en GPU de consumo: si, para la mayoria de modelos de restauracion, segmentacion y flujo optico; tambien Gemma 4 12B int8 en GPUs de 16 GB o mas.
- Opciones de despliegue: ComfyUI con WAS Node Suite (ruta principal); los safetensors de restauracion y segmentacion pueden cargarse con PyTorch directamente; los transformers de difusion cuantizados se gestionan con los nodos Load Diffusion Model y BluePixel Model Loader. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio completo ocupa 303,7 GB; conviene descargar solo las carpetas necesarias, ya que `models/` se copia manualmente a `ComfyUI/models`.

## Comparativa con modelos similares

| Aspecto | WAS Node Suite weights | Repositorios upstream individuales (SCUNet, BiRefNet, Kandinsky, etc.) | Colecciones de modelos ComfyUI de terceros |
|---|---|---|---|
| Naturaleza | Agregador curado de pesos con conversiones y cuantizaciones | Un modelo por repositorio | Agregadores no oficiales, sin curacion declarada |
| Parametros | Multiples modelos, hasta 12B (Gemma 4) | Variable | Variable |
| Contexto | no disponible | no disponible | no disponible |
| Licencia | per-file (Apache-2.0, MIT, BSD-3-Clause, no comercial para algunos) | La de cada proyecto | Habitualmente sin trazabilidad clara |
| Formato | safetensors, .pth, .pt; bf16, int8 ConvRot, W6A8, W4A8 | Generalmente .pth o safetensors sin cuantizar | Variable |
| Disponibilidad | Hugging Face, 2773 descargas | GitHub y Hugging Face de cada autor | Hugging Face, calidad variable |
| Ventaja principal | Trazabilidad de licencia por archivo y compatibilidad con nodos WAS | Pesos originales y documentacion de entrenamiento | Comodidad de descarga |

## Limitaciones y advertencias

- No es un modelo entrenado: no dispone de model card con datos de entrenamiento, evaluacion ni sesgos para la mayoria de sus componentes.
- La licencia es por archivo; el uso comercial requiere revisar cada entrada. Kandinsky 6 audio VAE y los transformers de BluePixel son exclusivamente para uso no comercial, y el puente MiniMax H3 arrastra terminos territoriales propios.
- El repositorio completo ocupa 303,7 GB; la descarga indiscriminada es costosa en disco y ancho de banda.
- Los archivos bajo `models/` no se descargan automaticamente: deben copiarse a mano en la carpeta correspondiente de `ComfyUI/models`, lo que introduce riesgo de errores de instalacion.
- Las conversiones y cuantizaciones (int8 ConvRot, W6A8, W4A8) pueden degradar la calidad respecto a los pesos originales en bf16; no se publican metricas de esa perdida.
- Dependencia de un unico mantenedor y de la continuidad del proyecto WAS Node Suite; la fecha de actualizacion del repositorio es 2026-12-11 y la de creacion 2026-08-27.
- Riesgo de alucinacion y sesgos: aplicable a Gemma 4 12B y a los text encoders, no evaluado en la informacion disponible.
- No se documentan idiomas soportados ni limites de contexto para los componentes linguisticos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WAS/was-node-suite-weights
- WAS Node Suite (GitHub): https://github.com/WASasquatch/was-node-suite-comfyui
- SCUNet: https://github.com/cszn/SCUNet
- NAFNet: https://github.com/megvii-research/NAFNet
- HDRCNN: https://github.com/gabrieleilertsen/hdrcnn
- HVI-CIDNet: https://github.com/Fediory/HVI-CIDNet
- Retinexformer: https://github.com/caiyuanhao1998/Retinexformer
- DarkIR: https://github.com/cidautai/DarkIR
- BiRefNet: https://github.com/ZhengPeng7/BiRefNet
- BEN2: https://huggingface.co/PramaLLC/BEN2
- FlowSeek: https://github.com/mattpoggi/flowseek
