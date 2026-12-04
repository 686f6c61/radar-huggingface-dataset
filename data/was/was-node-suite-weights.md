# WAS/was-node-suite-weights

## Resumen

WAS Node Suite weights no es un modelo entrenado, sino un repositorio de agregación de pesos que la extensión [WAS Node Suite](https://github.com/WASasquatch/was-node-suite-comfyui) para ComfyUI descarga y utiliza. Su función es evitar que los nodos de la extensión se rompan cuando una copia de terceros de un checkpoint se mueve o se elimina: todos los ficheros necesarios quedan alojados en un único repositorio de 247 GB, con licencia por fichero según la obra original de la que procede cada uno.

El contenido abarca familias muy distintas: denoisedores SCUNet y NAFNet, mejoradores de baja luminosidad HVI-CIDNet, Retinexformer y DarkIR, reconstrucción HDR con HDRCNN, segmentación y eliminación de fondo con BiRefNet y BEN2, flujo óptico con FlowSeek, y conversiones y cuantizaciones de modelos generativos de gran tamaño como Kandinsky 6 (vídeo con audio y superresolución), BluePixel-Turbo 4K (edición de imagen), Gemma 4 12B instruct (con torres de visión y audio) y puentes de codificadores de texto para MiniMax H3 y MOSS-Image.

Es relevante para quien despliegue pipelines de ComfyUI en producción o en entornos reproducibles: centraliza dependencias binarias dispersas y ofrece variantes cuantizadas (int8 ConvRot, W6A8, W4A8) pensadas para reducir requisitos de VRAM. No aporta ninguna innovación arquitectónica propia ni resultados de benchmarks; su valor es operativo y de empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agregación heterogénea: CNN (SCUNet, NAFNet, HDRCNN, Retinexformer, DarkIR), transformers de difusión (Kandinsky 6, BluePixel-Turbo), transformers de segmentación (BiRefNet, BEN2), redes de flujo óptico (FlowSeek), LLM multimodal (Gemma 4 12B) |
| Parametros totales | no disponible (varía por fichero; Gemma 4 12B = 12 000 M, resto no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (Gemma 4 12B incluido, contexto no especificado en la información disponible) |
| Tipos de cuantizacion | int8 ConvRot, W6A8, W4A8, bf16 (según familia); ficheros originales en .pth/.pt y conversiones a safetensors |
| Idiomas soportados | no disponible |
| Licencia | per-file: Apache-2.0, MIT, BSD-3-Clause, otras; Kandinsky 6 audio VAE y transformers BluePixel solo uso no comercial; puente MiniMax H3 sujeto a términos territoriales de MiniMax H3 |
| Formato de pesos | safetensors, .pth, .pt |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo. Cada fichero es o bien un checkpoint upstream copiado byte a byte, o bien una conversión a safetensors, o bien una conversión/cuantización realizada por el proyecto para su uso nativo en ComfyUI. La estructura se organiza en carpetas que replican el árbol `models/` de ComfyUI: `denoise/`, `low_light/`, `hdr/`, `birefnet/`, `ben2/`, `optical_flow/`, y bajo `models/` las familias `kandinsky6/`, `bluepixel/`, `gemma4/` y `encoder_bridges/`.

Las conversiones a safetensors afectan a HDRCNN y a los checkpoints de FlowSeek (con todos los tensores sin cambios, incluyendo los pesos de Depth Anything V2 Small que FlowSeek usa para leer profundidad). Las cuantizaciones se aplican a los transformers de Kandinsky 6 y BluePixel-Turbo, con variantes int8 ConvRot, W6A8 y W4A8, además de bf16 en el caso de BluePixel. Los ficheros fuera de `models/` se descargan automáticamente la primera vez que un nodo los necesita si se activa `features.network: true` en `config.yaml`; las carpetas bajo `models/` deben descargarse y colocarse a mano en la ruta correspondiente de `ComfyUI/models`.

## Capacidades

- Eliminación de ruido de imagen con SCUNet (modelo color real PSNR) y NAFNet en anchos 32 y 64, este último entrenado sobre SIDD.
- Mejora de imágenes en condiciones de baja luminosidad con HVI-CIDNet (cuatro variantes: generalización, SICE, Sony total dark, FiveK), Retinexformer (ocho checkpoints: NTIRE, LOL v1, LOL v2 real, LOL v2 sintético, FiveK, SID, SMID, SDSD indoor y outdoor) y DarkIR-M.
- Reconstrucción HDR a partir de exposiciones múltiples con HDRCNN, convertido a safetensors para inferencia nativa en ComfyUI.
- Eliminación de fondo y segmentación con BiRefNet en diez variantes (General, General-HR, General-dynamic, General-reso_512, DIS, DIS-TR_TEs, COD, HRSOD, Matting-HR, Portrait) y BEN2 base.
- Estimación de flujo óptico con FlowSeek en dos checkpoints (T_CT y T_TartanCT_TSKH), con lectura de profundidad mediante Depth Anything V2 Small.
- Generación de vídeo con audio mediante Kandinsky 6, incluyendo superresolución de vídeo con upscalers latentes x2 y x4 y VAE específica (K-VAE).
- Edición de imagen a 4K con BluePixel-Turbo, con autoencoder DC-AE y variantes bf16, int8 ConvRot, W6A8 y W4A8.
- Instrucción multimodal (texto, visión y audio) con Gemma 4 12B instruct en int8 ConvRot, cargable mediante Language Model Loader.
- Puentes de codificador de texto: MiniMax H3 desde Qwen3-VL-8B y MOSS-Image desde Qwen3-VL-4B, usables con el nodo Text Encoder Bridge.

## Casos de uso

- Restauración de fotografía en baja luz: cargar `retinexformer-lol-v2-real.pth` o `hvi-cidnet-sony-total-dark.safetensors` en Power Preprocessor para levantar exposición en imágenes de conciertos o nocturnas sin introducir ruido adicional; la variedad de checkpoints permite elegir el dominio más cercano al material.
- Reconstrucción HDR en pipelines de vídeo o fotografía: usar HDRCNN mediante HDR Reconstruct para fusionar bracketing de exposiciones antes de un etalonaje, con inferencia nativa en ComfyUI al estar en safetensors.
- Eliminación de fondo en producción gráfica: BiRefNet Portrait o Matting-HR para recortes de personas con detalle fino de pelo, y General-dynamic o General-reso_512 para material de resolución variable; BEN2 base como alternativa ligera.
- Estabilización y retiming de vídeo: FlowSeek en Video Motion Model Loader para obtener flujo óptico denso entre fotogramas, útil en interpolación, compensación de movimiento o generación de máscaras temporales.
- Generación de vídeo con audio sincronizado: los transformers de Kandinsky 6 en int8 ConvRot o W6A8 permiten ejecutar el pipeline completo en GPUs con VRAM limitada, y los upscalers latentes x2/x4 elevan la resolución del resultado sin reejecutar el modelo base.
- Edición de imagen a 4K interactiva: BluePixel-Turbo en W4A8 o int8 ConvRot reduce el coste de memoria del transformer, mientras DC-AE gestiona la codificación a alta resolución; adecuado para herramientas de retoque asistido en ComfyUI.
- Asistente multimodal local en flujos gráficos: Gemma 4 12B instruct con torres de visión y audio permite describir imágenes o transcribir audio dentro del mismo grafo, sin salir de ComfyUI.
- Sustitución de codificadores de texto en modelos de difusión: los puentes MiniMax H3 y MOSS-Image permiten reutilizar Qwen3-VL-8B y Qwen3-VL-4B como codificadores, útil para adaptar pipelines existentes a nuevos backbones sin reentrenar.
- Despliegue reproducible en CI: fijar el repositorio como fuente única de pesos evita fallos por enlaces caídos en imágenes de contenedor o entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 247 GB; conviene descargar solo las carpetas necesarias por familia.
- Denoisedores y mejoradores (SCUNet, NAFNet, Retinexformer, HVI-CIDNet, HDRCNN, DarkIR): modelos CNN de tamaño moderado, ejecutables en GPUs de consumo con 6-12 GB de VRAM según resolución de entrada; no se especifican cifras exactas.
- BiRefNet y BEN2: segmentación a resolución alta; las variantes HR y Matting-HR requieren más memoria que General-reso_512. VRAM estimada no disponible.
- FlowSeek: dos checkpoints más Depth Anything V2 Small; VRAM no disponible.
- Kandinsky 6: las variantes int8 ConvRot, W6A8 y W4A8 están pensadas para reducir el coste frente a bf16; no se publican cifras de VRAM ni de throughput.
- BluePixel-Turbo 4K: bf16 requiere más memoria que W6A8 y W4A8; el autoencoder DC-AE añade carga adicional a 4K. Cifras no disponibles.
- Gemma 4 12B instruct en int8 ConvRot: aproximadamente 12 GB solo para pesos, más torres de visión y audio y caché KV; encaja en GPUs de 24 GB (RTX 3090/4090) con margen ajustado, y con holgura en A100 40/80 GB o H100.
- Opciones de despliegue: ComfyUI es el entorno nativo; los ficheros safetensors y las cuantizaciones W6A8/W4A8 dependen de los nodos propios de WAS Node Suite. Para los LLM y codificadores no se documentan rutas alternativas como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No existe un equivalente directo: se compara con otras fuentes de pesos para ComfyUI y con los repositorios upstream de cada familia.

| Criterio | WAS Node Suite weights | Repositorios upstream individuales (SCUNet, NAFNet, BiRefNet, Kandinsky 6, etc.) | Hugging Face Hub de ComfyUI / Comfy-Org |
|---|---|---|---|
| Función | Agregador con conversiones y cuantizaciones | Pesos originales, uno por proyecto | Pesos oficiales para ComfyUI |
| Cobertura | Denoise, low-light, HDR, matting, flujo óptico, vídeo, edición 4K, LLM multimodal | Una familia por repositorio | Principalmente difusión y codificadores |
| Formatos | safetensors, .pth, .pt; int8 ConvRot, W6A8, W4A8, bf16 | Generalmente .pth/.pt originales | safetensors |
| Licencia | per-file, con restricciones no comerciales en Kandinsky 6 audio VAE y BluePixel | La de cada proyecto | La de cada proyecto |
| Ventaja | Descarga automática y rutas estables para los nodos | Fidelidad y trazabilidad | Integración con ComfyUI |
| Inconveniente | 247 GB de repo, licencias heterogéneas, sin benchmarks propios | Enlaces frágiles, sin cuantizaciones | Menor cobertura de restauración y flujo óptico |

## Limitaciones y advertencias

- No es un modelo: no debe citarse como tal ni atribuírsele capacidades propias; los méritos corresponden a los proyectos upstream.
- Licencia heterogénea por fichero. El VAE de audio de Kandinsky 6 y los transformers de BluePixel son solo para uso no comercial; el puente MiniMax H3 arrastra los términos territoriales de MiniMax H3. Verificar cada fichero antes de un despliegue comercial.
- Tamaño del repositorio (247 GB) y descarga manual obligatoria de las carpetas bajo `models/`; la descarga automática solo cubre las carpetas fuera de `models/`.
- Las cuantizaciones int8 ConvRot, W6A8 y W4A8 pueden degradar la calidad frente a bf16; no se publican métricas de la pérdida introducida.
- Riesgo de alucinación en el componente lingüístico (Gemma 4 12B) y de artefactos en los modelos generativos; no hay evaluaciones publicadas en este repositorio.
- Sesgos: no documentados en la información disponible; dependen de los datos de entrenamiento de cada modelo upstream.
- Cobertura de idiomas no declarada; el soporte multilingüe real depende de Gemma 4 y de los codificadores Qwen3-VL.
- Dependencia de la versión de WAS Node Suite y de ComfyUI: los nombres de fichero y las rutas están acoplados a los nodos, por lo que actualizaciones de la extensión pueden exigir cambios.
- Sin garantías de mantenimiento ni de paridad byte a byte en las conversiones (salvo donde la model card lo afirma explícitamente).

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
