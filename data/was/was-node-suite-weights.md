# WAS/was-node-suite-weights

## Resumen

WAS Node Suite weights no es un modelo entrenado, sino un repositorio espejo de pesos de terceros que el conjunto de nodos WAS Node Suite para ComfyUI necesita en tiempo de ejecución. El autor, WASasquatch, mantiene aquí copias byte a byte de checkpoints upstream, conversiones a safetensors y cuantizaciones de familias de modelos de difusión, con el objetivo de que ningún nodo se rompa cuando una copia alojada en un tercero se mueva o se elimine. El repositorio ocupa 303,7 GB y agrupa más de treinta familias de pesos distintas.

El contenido abarca modelos de restauración y mejora de imagen (SCUNet, NAFNet, HVI-CIDNet, Retinexformer, DarkIR, HDRCNN), segmentación y eliminación de fondo (BiRefNet, BEN2), flujo óptico (FlowSeek), generación y superresolución de vídeo (Kandinsky 6), edición de imagen 4K (BluePixel-Turbo), un modelo de lenguaje multimodal (Gemma 4 12B instruct con torres de visión y audio), puentes de codificadores de texto (MiniMax H3, MOSS-Image) y un parche de referencia para MiniMax H3.

Su relevancia es práctica: estandariza el aprovisionamiento de pesos heterogéneos para un ecosistema de nodos de ComfyUI, ofreciendo variantes cuantizadas (int8 ConvRot, W6A8, W4A8) que reducen el consumo de VRAM frente a los pesos originales. No hay arquitectura propia, ni datos de entrenamiento, ni benchmarks asociados al repositorio en sí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio agregado de pesos de terceros; incluye CNN, transformers de difusion, ViT y modelos multimodales) |
| Parametros totales | no disponible (depende de cada archivo; Gemma 4 12B instruct es el mayor componente identificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a los modelos de vision; para Gemma 4 12B no se especifica en la informacion disponible) |
| Tipos de cuantizacion | int8 ConvRot, W6A8, W4A8, bf16, safetensors sin cuantizar, checkpoints .pth/.pt originales |
| Idiomas soportados | no disponible |
| Licencia | per-file: Apache-2.0, MIT, BSD-3-Clause, y otras especificas por archivo; Kandinsky 6 audio VAE y transformadores BluePixel solo uso no comercial; MiniMax H3 sujeto a sus terminos territoriales |
| Formato de pesos | safetensors, .pth, .pt |
| Tamano del repositorio | 303,7 GB |
| Libreria declarada | diffusion-single-file |
| Descargas / likes | 3132 / 4 |

## Arquitectura y entrenamiento

El repositorio no entrena nada: es un contenedor de artefactos. Cada carpeta corresponde a una familia upstream y conserva su licencia original junto al archivo. Las carpetas `denoise/`, `low_light/`, `hdr/`, `birefnet/`, `ben2/` y `optical_flow/` contienen checkpoints de modelos de vision (SCUNet, NAFNet, HVI-CIDNet, Retinexformer, DarkIR, HDRCNN, BiRefNet, BEN2 y FlowSeek), algunos convertidos a safetensors para inferencia nativa en ComfyUI sin alterar tensores. FlowSeek incluye además los pesos de Depth Anything V2 Small que utiliza para leer profundidad, y conserva los archivos `LICENSE-FlowSeek` y `NOTICE-FlowSeek.md` del proyecto original.

La carpeta `models/` replica la estructura de `ComfyUI/models` y contiene conversiones y cuantizaciones propias: Kandinsky 6 (vídeo con sonido, con transformadores int8 ConvRot y W6A8, codificadores de texto y VAE de audio; y superresolución de vídeo con int8 ConvRot, W6A8 y W4A8, K-VAE y upscalers latentes x2 y x4), BluePixel-Turbo 4K (bf16, int8 ConvRot, W6A8 y W4A8, más su autoencoder DC-AE), Gemma 4 12B instruct en int8 ConvRot con torres de visión y audio, puentes de codificador de texto (MiniMax H3 desde Qwen3-VL-8B, MOSS-Image desde Qwen3-VL-4B, Qwen3.5-9B empaquetado para MiniMax H3) y el parche DopeRef de 2,4 GB para el transformador fl2va de MiniMax H3 Ref2VA.

El mecanismo de aprovisionamiento es doble: con `features.network: true` en `config.yaml` de WAS Node Suite, el paquete descarga automáticamente el archivo de cada carpeta fuera de `models/` la primera vez que un nodo lo necesita; las carpetas bajo `models/` deben descargarse y colocarse a mano en la ruta correspondiente de `ComfyUI/models`.

## Capacidades

- Restauración y eliminación de ruido en imagen: SCUNet y NAFNet (anchos 32 y 64) para denoising real y sintético.
- Mejora de imágenes con poca luz: variantes de HVI-CIDNet (generalización, SICE, Sony total dark, FiveK), Retinexformer (Ntire, LOL v1/v2 real y sintético, FiveK, SID, SMID, SDSD indoor/outdoor) y DarkIR-M.
- Reconstrucción HDR: HDRCNN convertido a safetensors para inferencia nativa en ComfyUI.
- Eliminación de fondo y matting: diez variantes de BiRefNet (General, General-HR, General-dynamic, General-reso_512, DIS, DIS-TR_TEs, COD, HRSOD, Matting-HR, Portrait) y BEN2-base.
- Flujo óptico: FlowSeek T-CT con pesos de profundidad Depth Anything V2 Small integrados.
- Generación y superresolución de vídeo con audio: familia Kandinsky 6 en varias precisiones.
- Edición de imagen 4K: BluePixel-Turbo con autoencoder DC-AE.
- Modelo de lenguaje multimodal: Gemma 4 12B instruct con visión y audio, cargable mediante Language Model Loader.
- Puentes de codificador de texto entre arquitecturas (Qwen3-VL hacia MiniMax H3 y MOSS-Image) y carga de codificadores empaquetados.
- Parche de referencia a vídeo/audio para MiniMax H3 (DopeRef sobre fl2va).

## Casos de uso

- Restauración de fotografía antigua o dañada: encadenar SCUNet o NAFNet en un flujo de ComfyUI para eliminar ruido y artefactos de compresión antes de un upscaling, aprovechando que los pesos ya están en safetensors y no requieren conversión.
- Revelado de imágenes nocturnas: aplicar Retinexformer o HVI-CIDNet sobre capturas de móvil o cámaras de vigilancia con poca luz; las variantes SID, SMID y SDSD cubren dominios de sensor concretos y permiten elegir la más adecuada al ruido real de la escena.
- Reconstrucción HDR en pipelines de vídeo: usar HDRCNN para recuperar detalle en altas luces y sombras antes de un tone mapping, integrándolo en un grafo de nodos que procese fotogramas de forma secuencial.
- Eliminación de fondo en producción gráfica: BiRefNet Portrait o Matting-HR para recortes con bordes finos (pelo, transparencias) y BEN2-base como alternativa ligera; útil en generación de catálogos y material de marketing automatizado.
- Edición de imagen a 4K con instrucciones: BluePixel-Turbo con su DC-AE permite retoques guiados por texto sobre imágenes de alta resolución, con variantes W4A8 para reducir VRAM en GPUs de gama alta de consumo.
- Generación de vídeo con pista de audio: la familia Kandinsky 6 en el nodo Load Diffusion Model permite crear clips con sonido y aplicar después la superresolución x2 o x4 con su K-VAE y upscalers latentes.
- Análisis de movimiento entre fotogramas: FlowSeek con Depth Anything V2 Small para estimar flujo óptico y profundidad en postproducción, interpolación o estabilización.
- Asistente multimodal local: Gemma 4 12B instruct en int8 ConvRot con torres de visión y audio, cargado desde Language Model Loader para tareas de descripción de imagen, transcripción y razonamiento dentro del mismo entorno ComfyUI.
- Migración de codificadores de texto: los puentes MiniMax H3 y MOSS-Image permiten reutilizar un Qwen3-VL-8B o Qwen3-VL-4B ya descargado en lugar de mantener copias específicas por familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible de forma agregada. El repositorio completo son 303,7 GB en disco; la VRAM depende del archivo cargado. Los modelos de denoising y restauración (SCUNet, NAFNet, HVI-CIDNet, Retinexformer, DarkIR) son CNN de tamaño moderado y suelen caber en GPUs de consumo de 8-12 GB en las variantes incluidas.
- Gemma 4 12B instruct en int8 ConvRot: requiere aproximadamente 12 GB solo para pesos, más overhead de las torres de visión y audio y de la caché KV; se recomienda GPU de 24 GB o superior para margen operativo.
- Kandinsky 6 y BluePixel-Turbo en bf16 o W6A8: pensados para GPUs de 24 GB en adelante; las variantes W4A8 e int8 ConvRot reducen el requisito y permiten su uso en RTX 4090.
- GPUs recomendadas: RTX 4090 (24 GB) para BluePixel W4A8 y Gemma 4 int8; A100 40/80 GB o H100 para bf16 de vídeo y superresolución x4.
- Despliegue: ComfyUI es el entorno de destino; los archivos fuera de `models/` se descargan automáticamente con `features.network: true`. Los nodos específicos son Power Preprocessor, HDR Reconstruct, Image Remove Background, Video Motion Model Loader, Load Diffusion Model, BluePixel Model Loader, BluePixel VAE Loader, Language Model Loader, Text Encoder Bridge, Load Packed Text Encoder y H3 Ref2VA Patch.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Repositorio | Contenido | Tamano | Licencia | Enfoque |
|---|---|---|---|---|
| WAS/was-node-suite-weights | Agregado de pesos de terceros y conversiones propias para ComfyUI | 303,7 GB | per-file (Apache-2.0, MIT, BSD-3-Clause, no comercial en algunos archivos) | Aprovisionamiento de nodos ComfyUI |
| ZhengPeng7/BiRefNet (upstream) | Solo los pesos de segmentación BiRefNet | no disponible | MIT | Segmentación de imagen |
| PramaLLC/BEN2 (upstream) | Solo BEN2-base | no disponible | MIT | Eliminación de fondo |
| cszn/SCUNet (upstream) | Solo los checkpoints SCUNet | no disponible | Apache-2.0 | Denoising |

La diferencia frente a los repositorios upstream es de alcance, no de rendimiento: este repositorio no mejora los modelos, solo los reúne, convierte y cuantiza. Cualquier comparación de calidad debe hacerse contra los proyectos originales.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: no hay garantía de calidad más allá de la del upstream, y las conversiones a safetensors o las cuantizaciones pueden introducir diferencias numéricas respecto a los pesos originales.
- Las licencias son por archivo y heterogéneas. El VAE de audio de Kandinsky 6 y los transformadores de BluePixel son solo para uso no comercial; MiniMax H3 arrastra términos territoriales. Verificar la licencia de cada archivo antes de desplegar en producción.
- El repositorio mezcla checkpoints byte a byte con conversiones propias; los nombres de archivo no siempre indican la precisión real, por lo que conviene revisar la tabla de la model card.
- Los archivos fuera de `models/` se descargan en red la primera vez que un nodo los necesita: en entornos sin salida a Internet hay que aprovisionarlos manualmente.
- Riesgo de alucinación y sesgos: aplica a los componentes generativos (Kandinsky 6, BluePixel-Turbo, Gemma 4 12B), no evaluado en la información disponible; no hay model card de evaluación para estos pesos en este repositorio.
- Idiomas soportados: no disponible. La cobertura multilingüe de Gemma 4 12B no se detalla aquí.
- El tamaño de 303,7 GB implica planificación de almacenamiento y de ancho de banda; descargar el repositorio completo no es necesario si solo se usan algunas carpetas.
- Sin benchmarks publicados en este repositorio: no se puede atribuir ningún resultado de MMLU, HumanEval o GSM8K a estos archivos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WAS/was-node-suite-weights
- WAS Node Suite (repositorio de nodos): https://github.com/WASasquatch/was-node-suite-comfyui
- SCUNet: https://github.com/cszn/SCUNet
- NAFNet: https://github.com/megvii-research/NAFNet
- HDRCNN: https://github.com/gabrieleilertsen/hdrcnn
- HVI-CIDNet: https://github.com/Fediory/HVI-CIDNet
- Retinexformer: https://github.com/caiyuanhao1998/Retinexformer
- DarkIR: https://github.com/cidautai/DarkIR
- BiRefNet: https://github.com/ZhengPeng7/BiRefNet
- BEN2: https://huggingface.co/PramaLLC/BEN2
- FlowSeek: https://github.com/mattpoggi/flowseek
