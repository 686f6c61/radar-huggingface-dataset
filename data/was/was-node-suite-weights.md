# WAS/was-node-suite-weights

## Resumen

WAS Node Suite weights no es un modelo de lenguaje, sino un repositorio agregador de pesos para el ecosistema de nodos personalizados [WAS Node Suite](https://github.com/WASasquatch/was-node-suite-comfyui) de ComfyUI. Lo mantiene el desarrollador conocido como WAS (WASasquatch) y su funcion es centralizar en un unico lugar los checkpoints que necesitan los nodos de dicho pack, de modo que estos no se rompan cuando una copia de terceros se mueve o se elimina. Algunos ficheros son checkpoints upstream byte a byte, otros estan convertidos a safetensors y las familias bajo `models/` son conversiones y cuantizaciones para ComfyUI de releases upstream.

El repositorio cubre un abanico muy amplio de tareas de vision por computador y generacion: eliminacion de ruido (SCUNet, NAFNet), mejora de escenas con poca luz (HVI-CIDNet, Retinexformer, DarkIR), reconstruccion HDR (HDRCNN), eliminacion de fondo (BiRefNet, BEN2), flujo optico (FlowSeek), generacion de video con audio (Kandinsky 6), edicion de imagen 4K (BluePixel-Turbo) y un modelo de lenguaje multimodal (Gemma 4 12B instruct) con torres de vision y audio. El tamano total del repositorio es de 301,2 GB, lo que refleja la acumulacion de decenas de checkpoints de distinta naturaleza.

Su relevancia es practica mas que investigadora: para quien despliega flujos de trabajo en ComfyUI, este repositorio actua como dependencia de pesos versionada y con licencias declaradas por fichero. Es importante subrayar que el proyecto no entrena nada; cada fichero conserva la licencia de la obra de origen, y hay restricciones relevantes como el uso exclusivamente no comercial del VAE de audio de Kandinsky 6 y de los transformers de BluePixel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Heterogenea: multiples arquitecturas (CNN para denoising, restauracion y matting; transformers de difusion para generacion; VLM con torres de vision y audio para Gemma 4) |
| Parametros totales | no disponible (repositorio con decenas de checkpoints de tamanos dispares; el mayor referenciado es Gemma 4 12B instruct) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 ConvRot, W6A8, W4A8, bf16 (en las familias bajo `models/`); checkpoints upstream en .pth y .pt; conversiones a safetensors |
| Idiomas soportados | no disponible |
| Licencia | per-file (`license: other`); cada fichero conserva la licencia de origen: Apache-2.0, MIT, BSD-3-Clause; Kandinsky 6 audio VAE y BluePixel transformers solo uso no comercial; MiniMax H3 sujeto a terminos territoriales de MiniMax H3 |
| Formato de pesos | safetensors, .pth, .pt; libreria declarada `diffusion-single-file` |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura propia ni entrena pesos: agrega checkpoints de terceros y, en algunos casos, los convierte o cuantiza para su uso nativo en ComfyUI. Las familias incluidas abarcan varios paradigmas. En restauracion y vision de bajo nivel hay redes convolucionales y basadas en transformers: SCUNet y NAFNet para denoising, HVI-CIDNet, Retinexformer y DarkIR para mejora con poca luz, HDRCNN para reconstruccion HDR, BiRefNet y BEN2 para segmentacion y matting, y FlowSeek para flujo optico (con pesos de Depth Anything V2 Small para la lectura de profundidad). En generacion hay modelos de difusion: Kandinsky 6 para video con sonido y superresolucion de video, y BluePixel-Turbo para edicion de imagen 4K con autoencoder DC-AE.

La parte mas cercana a un modelo de lenguaje es `models/gemma4/`, que contiene Gemma 4 12B instruct en int8 ConvRot junto con sus torres de vision y audio, y `models/encoder_bridges/`, con puentes de codificador de texto (MiniMax H3 desde Qwen3-VL-8B, MOSS-Image desde Qwen3-VL-4B y un Qwen3.5-9B empaquetado para MiniMax H3). No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni procesos de alineacion (RLHF/DPO) para ninguna de las familias, ya que esa informacion pertenece a los proyectos upstream. La innovacion tecnica destacable aqui es de ingenieria de distribucion: conversiones a safetensors para inferencia nativa, cuantizaciones int8 y de pesos y activaciones (W6A8, W4A8) orientadas a reducir huella de memoria, y un mecanismo de descarga bajo demanda mediante `features.network: true` en `config.yaml`.

## Capacidades

- Eliminacion de ruido en imagenes en color con SCUNet y NAFNet (variantes width32 y width64).
- Mejora de imagenes con poca luz o subexpuestas con HVI-CIDNet (generalization, SICE, Sony total dark, FiveK), Retinexformer (ocho variantes: NTIRE, LOL v1, LOL v2 real y sintetica, FiveK, SID, SMID, SDSD indoor y outdoor) y DarkIR.
- Reconstruccion HDR a partir de imagenes de bajo rango dinamico con HDRCNN.
- Eliminacion de fondo y matting con BiRefNet (General, General-HR, General-dynamic, General-reso_512, DIS, DIS-TR_TEs, COD, HRSOD, Matting-HR, Portrait) y BEN2 base.
- Estimacion de flujo optico con FlowSeek (variantes T-CT y T-TSKH), incluyendo lectura de profundidad mediante Depth Anything V2 Small.
- Generacion de video con audio mediante Kandinsky 6, con transformers int8 ConvRot y W6A8, codificadores de texto y VAE de audio.
- Superresolucion de video con Kandinsky 6 (transformers int8 ConvRot, W6A8 y W4A8, K-VAE y upscalers latentes x2 y x4).
- Edicion de imagen 4K con BluePixel-Turbo (bf16, int8 ConvRot, W6A8, W4A8) y autoencoder DC-AE.
- Instruccion multimodal texto, vision y audio con Gemma 4 12B instruct (torres de vision y audio incluidas).
- Puentes de codificador de texto para MiniMax H3 y MOSS-Image, y empaquetado de Qwen3.5-9B.
- Integracion nativa en ComfyUI mediante nodos: Power Preprocessor, HDR Reconstruct, Image Remove Background, Video Motion Model Loader, Load Diffusion Model, nodos de Kandinsky 6, BluePixel Model Loader, BluePixel VAE Loader, Language Model Loader, Text Encoder Bridge y Load Packed Text Encoder.

## Casos de uso

- Restauracion de fotografia nocturna en produccion: encadenar Retinexformer o HVI-CIDNet en un nodo Power Preprocessor para levantar imagenes de camaras de vigilancia o moviles con poca luz antes de pasarlas a un pipeline de deteccion, eligiendo la variante entrenada en el dominio mas cercano (LOL, SID, SMID, SDSD).
- Limpieza de imagen previa a generacion: aplicar SCUNet o NAFNet sobre material de archivo con ruido para mejorar la fidelidad del condicionamiento en flujos de img2img, ya que el denoising convolucional no introduce artefactos generativos.
- Reconstruccion HDR de bracketing: usar HDRCNN en el nodo HDR Reconstruct para recomponer una imagen HDR a partir de tomas de distinta exposicion, util en postproduccion de fotografia de interiores y arquitectura.
- Automatizacion de recorte de producto y retrato: emplear BiRefNet General-HR o Portrait en Image Remove Background para generar mascaras de alta resolucion en catalogos de ecommerce, con BEN2 base como alternativa ligera.
- Edicion de imagen 4K asistida: cargar BluePixel-Turbo con BluePixel Model Loader y su DC-AE para retoque de imagenes de gran formato en un flujo ComfyUI, teniendo en cuenta la restriccion no comercial de sus transformers.
- Generacion de video con banda sonora: usar Kandinsky 6 con Load Diffusion Model y sus nodos para producir clips con audio sincronizado, y aplicar despues sus upscalers latentes x2 o x4 para entregar en mayor resolucion.
- Postproceso de video y estabilizacion: calcular flujo optico con FlowSeek en Video Motion Model Loader para interpolacion de fotogramas, estimacion de movimiento o alineacion temporal en pipelines de restauracion de metraje.
- Asistente multimodal local en ComfyUI: desplegar Gemma 4 12B instruct int8 con Language Model Loader para tareas de captioning, respuesta sobre imagenes o transcripcion y comprension de audio dentro del mismo grafo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas (PSNR, SSIM, LPIPS, FID, MMLU, HumanEval u otras) para ninguna de las familias incluidas; esos datos, en su caso, corresponderian a las publicaciones upstream de cada checkpoint.

## Requisitos de hardware

- VRAM: no disponible de forma agregada. Como referencia, el repositorio completo ocupa 301,2 GB en disco, por lo que el almacenamiento es el primer requisito practico; conviene descargar solo las carpetas necesarias.
- Los checkpoints de restauracion y matting (SCUNet, NAFNet, HVI-CIDNet, Retinexformer, DarkIR, HDRCNN, BiRefNet, BEN2, FlowSeek) son redes de vision de menor tamano y en principio aptos para GPU de consumo, aunque no se especifica VRAM exacta por fichero.
- Gemma 4 12B instruct en int8 ConvRot requiere del orden de una decena de GB de VRAM solo para los pesos del modelo de lenguaje, mas las torres de vision y audio; no se dispone de cifras oficiales en la informacion proporcionada.
- Kandinsky 6 y BluePixel-Turbo, con variantes W6A8 y W4A8, estan pensados para reducir huella de memoria frente a bf16, pero no se publican requisitos minimos.
- GPU recomendadas: no disponible. Para las familias de difusion de mayor tamano se asume el uso de GPU de datacenter (A100, H100) o GPU de consumo de gama alta, sin confirmacion en la documentacion.
- Despliegue: ComfyUI es el entorno de referencia; la libreria declarada es `diffusion-single-file`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se trata de un modelo unico sino de un repositorio agregador, por lo que la comparacion natural seria contra los repositorios upstream de cada checkpoint (SCUNet, NAFNet, HVI-CIDNet, Retinexformer, DarkIR, HDRCNN, BiRefNet, BEN2, FlowSeek, Kandinsky 6, BluePixel-Turbo, Gemma 4), para los que la informacion proporcionada no incluye datos comparativos de rendimiento.

## Limitaciones y advertencias

- No es un modelo entrenado por el proyecto: cualquier limitacion, sesgo o comportamiento de los pesos corresponde a los proyectos upstream, y no se documentan sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion: aplicable a los componentes generativos (Kandinsky 6, BluePixel-Turbo, Gemma 4) en la medida en que lo esten en sus modelos de origen; no hay evaluacion propia en este repositorio.
- Licencia por fichero: es imprescindible revisar la licencia de cada archivo antes de usarlo. El Kandinsky 6 audio VAE y los transformers de BluePixel son solo para uso no comercial, y el puente de MiniMax H3 arrastra los terminos territoriales de MiniMax H3.
- El resto de ficheros se distribuyen bajo Apache-2.0, MIT o BSD-3-Clause segun la tabla de la model card, con la salvedad de NAFNet, que es MIT con Apache-2.0 para BasicSR.
- El repositorio pesa 301,2 GB: la descarga completa es impractical para la mayoria de entornos; las carpetas bajo `models/` deben descargarse a mano y colocarse en la carpeta correspondiente de `ComfyUI/models`.
- La descarga automatica de ficheros fuera de `models/` requiere activar `features.network: true` en `config.yaml`, lo que implica dependencia de red en el primer uso de cada nodo.
- Idiomas soportados: no disponible. La cobertura linguistica de Gemma 4 o de los codificadores de texto no se detalla aqui.
- No se documentan longitudes de contexto ni limites de resolucion de entrada para los componentes de vision y video.
- Fechas del repositorio llamativas (creado 2026-08-27, actualizado 2026-12-06): conviene verificar la vigencia y procedencia de los pesos antes de integrarlos en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WAS/was-node-suite-weights
- WAS Node Suite (ComfyUI): https://github.com/WASasquatch/was-node-suite-comfyui
- SCUNet: https://github.com/cszn/SCUNet
- NAFNet: https://github.com/megvii-research/NAFNet
- HDRCNN: https://github.com/gabrieleilertsen/hdrcnn
- HVI-CIDNet: https://github.com/Fediory/HVI-CIDNet
- Retinexformer: https://github.com/caiyuanhao1998/Retinexformer
- DarkIR: https://github.com/cidautai/DarkIR
- BiRefNet: https://github.com/ZhengPeng7/BiRefNet
- BEN2: https://huggingface.co/PramaLLC/BEN2
- FlowSeek: https://github.com/mattpoggi/flowseek
