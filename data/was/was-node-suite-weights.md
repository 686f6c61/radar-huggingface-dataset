# WAS/was-node-suite-weights

## Resumen

`WAS/was-node-suite-weights` es un repositorio de pesos de terceros mantenido por WASasquatch para el proyecto WAS Node Suite, un conjunto de nodos personalizados para ComfyUI. No contiene ningún modelo entrenado por el autor: es un espejo centralizado de checkpoints de código abierto (denoising, mejora de baja luminosidad, HDR, eliminación de fondo, flujo óptico, seguimiento de ritmo, superresolución y edición/generación de vídeo e imagen) junto con conversiones y cuantizaciones propias a safetensors para inferencia nativa en ComfyUI.

Su relevancia es operativa: evita que los nodos de WAS Node Suite dejen de funcionar cuando una copia de terceros se mueve o desaparece, y ofrece variantes cuantizadas (int8 ConvRot, W6A8, W4A8) de familias como Kandinsky 6, BluePixel-Turbo, Gemma 4 12B instruct y SPAN-F. El repositorio ocupa 303,8 GB y cada archivo conserva la licencia de su obra original, con restricciones específicas para algunos componentes.

No es un modelo único con arquitectura y parámetros propios, sino un paquete heterogéneo de artefactos de distintos modelos, por lo que las especificaciones de abajo describen el repositorio en conjunto y no una arquitectura concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio agregado de múltiples modelos (difusión, transformers, CNN de restauración, modelos de flujo óptico y de beat tracking) |
| Parametros totales | No disponible (varía por archivo; el repo suma 303,8 GB) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 ConvRot, W6A8, W4A8 (en `models/`); bf16; checkpoints originales sin cuantizar en carpetas de terceros |
| Idiomas soportados | No disponibles (los modelos de texto/encoder incluidos heredan los de su upstream) |
| Licencia | `other` / `per-file`: cada archivo mantiene la licencia de origen (Apache-2.0, MIT, BSD-3-Clause); Kandinsky 6 audio VAE y BluePixel transformers solo uso no comercial; MiniMax H3 con términos territoriales |
| Formato de pesos | safetensors (conversiones y cuantizaciones), `.pth` y `.pt` (checkpoints originales) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos. Agrupa artefactos de familias muy distintas: denoisers SCUNet y NAFNet; mejoradores de baja luminosidad HVI-CIDNet, Retinexformer y DarkIR; HDRCNN; segmentación de fondo BiRefNet y BEN2; flujo óptico FlowSeek; beat tracking Beat This!; superresolución SPAN-F (entrada eficiente de NTIRE 2025, factor 4x); y, bajo `models/`, conversiones y cuantizaciones de Kandinsky 6 (vídeo con sonido y superresolución de vídeo), BluePixel-Turbo 4K (edición de imagen), Gemma 4 12B instruct con torres de visión y audio, puentes de text encoder (MiniMax H3 desde Qwen3-VL-8B, MOSS-Image desde Qwen3-VL-4B, Qwen3.5-9B empaquetado) y un parche Ref2VA de MiniMax H3 (DopeRef, 2,4 GB).

Las innovaciones técnicas del paquete son de formato y despliegue, no de entrenamiento: conversión a safetensors para inferencia nativa en ComfyUI, cuantizaciones int8 ConvRot y W6A8/W4A8 para reducir huella de memoria, y un mecanismo de descarga automática (`features.network: true` en `config.yaml`) que recupera archivos de las carpetas fuera de `models/` la primera vez que un nodo los necesita. Las carpetas de `models/` deben colocarse manualmente replicando la estructura de `ComfyUI/models`.

## Capacidades

- Restauración de imagen: denoising (SCUNet, NAFNet), mejora de baja luminosidad (HVI-CIDNet, Retinexformer, DarkIR) y reconstrucción HDR (HDRCNN).
- Eliminación de fondo y matting: BiRefNet (variantes General, General-HR, General-dynamic, DIS, COD, HRSOD, Matting-HR, Portrait) y BEN2 base.
- Superresolución: SPAN-F 4x para imágenes.
- Flujo óptico para vídeo (FlowSeek) y seguimiento de beat/downbeat en audio (Beat This!).
- Generación de vídeo con audio y superresolución de vídeo mediante Kandinsky 6 (transformers int8 ConvRot, W6A8 y W4A8, K-VAE y upscalers latentes x2 y x4).
- Edición de imagen 4K con BluePixel-Turbo (bf16, int8 ConvRot, W6A8, W4A8 y autoencoder DC-AE).
- Modelo de lenguaje multimodal Gemma 4 12B instruct (int8 ConvRot) con torres de visión y audio, cargable con Language Model Loader.
- Puentes de text encoder para MiniMax H3 y MOSS-Image, y parche Ref2VA para el transformer fl2va de MiniMax H3.
- No se documentan tool calling, function calling ni capacidades de agentes multi-paso en la información disponible.

## Casos de uso

- Restauración de fotografía en flujos ComfyUI: aplicar SCUNet o NAFNet como preprocesado antes de un pipeline de difusión para eliminar ruido de sensores reales sin perder detalle.
- Mejora de imágenes nocturnas o de baja luminosidad: HVI-CIDNet y Retinexformer (variantes LOL, SID, SMID, SDSD, FiveK) permiten normalizar exposición y color en lotes de fotografía antes de publicación o análisis.
- Reconstrucción HDR: HDRCNN, convertido a safetensors, se integra en el nodo HDR Reconstruct para fusionar exposiciones y generar mapas de alto rango dinámico.
- Segmentación y matting automatizado: BiRefNet (incluidas variantes Portrait y Matting-HR) y BEN2 permiten recortar producto, retrato o material de archivo para catálogos de e-commerce y composición publicitaria.
- Superresolución de material de archivo: SPAN-F 4x escala imágenes de baja resolución en flujos de restauración documental o preparación de assets antes de vídeo.
- Generación y posproducción de vídeo con audio: los nodos Kandinsky 6 permiten generar vídeo con sonido y aplicar superresolución de vídeo con sus upscalers latentes x2/x4 en cuantizaciones int8/W6A8/W4A8 para ajustar memoria.
- Edición de imagen 4K: BluePixel-Turbo con DC-AE permite retoque y edición de alta resolución en ComfyUI, con variantes cuantizadas para GPUs de gama media.
- Análisis de movimiento y sincronización musical: FlowSeek para estimar flujo óptico en vídeo y Beat This! para detectar beats y downbeats en pistas de audio dentro de pipelines de edición automática.
- Asistente multimodal local: Gemma 4 12B instruct con torres de visión y audio, cargado con Language Model Loader, para descripción de imagen, transcripción o razonamiento multimodal dentro de ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no disponible de forma agregada; depende del archivo cargado. El repositorio completo ocupa 303,8 GB en disco. Los modelos de restauración (SCUNet, NAFNet, HVI-CIDNet, Retinexformer, BiRefNet) son ligeros y caben en GPUs consumer; los transformers de Kandinsky 6 y BluePixel en bf16 requieren GPUs de gama alta, mientras que las variantes int8 ConvRot, W6A8 y W4A8 reducen la huella para GPUs con menos memoria.
- GPUs recomendadas: no disponible en la documentación. Por tamaño de los componentes, Gemma 4 12B en int8 ConvRot y los transformers bf16 de vídeo/imagen 4K apuntan a GPUs de 24 GB o superiores (RTX 4090, A100, H100); los modelos de restauración y segmentación funcionan en GPUs de 8-12 GB.
- Despliegue: ComfyUI con WAS Node Suite. Las carpetas de `models/` se copian manualmente a `ComfyUI/models`; el resto puede descargarse automáticamente con `features.network: true` en `config.yaml`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | WAS/was-node-suite-weights | Repositorios upstream individuales (SCUNet, BiRefNet, Retinexformer, etc.) | ComfyUI Manager / descarga directa de checkpoints |
|---|---|---|---|
| Contenido | Agregado de muchos modelos con conversiones y cuantizaciones propias | Un solo modelo por repositorio | Sin agregación; cada nodo descarga su archivo |
| Formato | safetensors, `.pth`, `.pt` | Formatos originales del autor | Variable |
| Licencia | Per-file, con restricciones no comerciales en algunos componentes | La del autor original | La del autor original |
| Mantenimiento | Centralizado por WASasquatch | Por cada autor | Sin garantía de disponibilidad |
| Tamaño | 303,8 GB | Variable, pequeño por repo | Variable |
| Ventaja | Evita roturas por enlaces caídos y ofrece cuantizaciones listas para ComfyUI | Fuente canónica y actualizada | Simplicidad de instalación |

## Limitaciones y advertencias

- No es un modelo entrenado: no debe evaluarse como un LLM ni como un modelo de difusión único; las capacidades dependen del archivo concreto que se cargue.
- Licencias heterogéneas: aunque la mayoría de componentes son MIT, Apache-2.0 o BSD-3-Clause, el audio VAE de Kandinsky 6 y los transformers de BluePixel son solo para uso no comercial, y el puente de MiniMax H3 arrastra términos territoriales. Verificar archivo por archivo antes de uso comercial.
- Riesgo de alucinación: aplica a los componentes generativos (Kandinsky 6, BluePixel-Turbo, Gemma 4); los modelos de restauración y segmentación pueden producir artefactos o máscaras incorrectas en escenas complejas.
- Tamaño del repositorio: 303,8 GB dificultan la descarga completa; conviene bajar solo las carpetas necesarias.
- Las carpetas de `models/` requieren colocación manual y estructura correcta; un error de ruta rompe los nodos.
- No se documentan idiomas soportados ni longitud de contexto para los componentes de lenguaje.
- La información disponible no incluye benchmarks ni requisitos de hardware verificados; las estimaciones de VRAM son orientativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WAS/was-node-suite-weights
- Proyecto WAS Node Suite: https://github.com/WASasquatch/was-node-suite-comfyui
- SCUNet: https://github.com/cszn/SCUNet
- NAFNet: https://github.com/megvii-research/NAFNet
- HDRCNN: https://github.com/gabrieleilertsen/hdrcnn
- HVI-CIDNet: https://github.com/Fediory/HVI-CIDNet
- Retinexformer: https://github.com/caiyuanhao1998/Retinexformer
- DarkIR: https://github.com/cidautai/DarkIR
- BiRefNet: https://github.com/ZhengPeng7/BiRefNet
- BEN2: https://huggingface.co/PramaLLC/BEN2
