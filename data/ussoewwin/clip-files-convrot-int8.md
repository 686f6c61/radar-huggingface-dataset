# ussoewwin/Clip-files-ConvRot-INT8

## Resumen

Clip-files-ConvRot-INT8 es una colección de pesos cuantizados publicada por el usuario ussoewwin bajo el marco HSWQ (Hybrid Sensitivity Weighted Quantization), orientada a los codificadores de texto y modelos CLIP que consumen los flujos de Stable Diffusion 1.5, SDXL y FLUX.1 en ComfyUI. No se trata de un modelo único entrenado desde cero, sino de un paquete de ocho artefactos derivados de modelos upstream conocidos: CLIP ViT-L/14 de OpenAI, variantes de zer0int (CLIP-SAE, CLIP-GmP, LongCLIP), CLIP ViT-bigG/14 y ViT-H/14 de LAION, Flan-T5 XXL de Google, un Qwen3 0.6B abliterado de Goekdeniz-Guelmez y WeVisOne-VL 4B de Tencent.

El problema que aborda es el coste de memoria y almacenamiento de los codificadores de texto en pipelines de difusión: Flan-T5 XXL en FP16 ocupa unos 22,53 GB y el repositorio completo alcanza 72,9 GB. La cuantización propuesta reduce cada archivo entre un 27,2 % y un 69,9 % respecto a su origen, con la mayor parte de los pesos en INT8 y un pack concreto en W4A8 (4 bits en pesos, 8 bits en activaciones, grupo de 16 y ConvRot de grupo 256).

La relevancia actual es práctica: permite ejecutar FLUX.1 o SDXL con codificadores T5 y CLIP en GPUs de consumo, a costa de un cargador específico. La model card advierte explícitamente de que las rutas estándar de ComfyUI (Load CLIP, DualCLIPLoader) no aplican los packs CLIP cuantizados, por lo que sin el nodo HSWQ el beneficio no se materializa en esas rutas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección heterogénea: CLIP ViT-L/14, CLIP ViT-bigG/14, CLIP ViT-H/14, T5 encoder-decoder (Flan-T5 XXL), transformer decoder-only (Qwen3 0.6B), VLM con decoder alpha-matte (WeVisOne-VL 4B) |
| Parametros totales | Variable por archivo; el mayor es Flan-T5 XXL con ~11 000 M; el menor, Qwen3 0.6B con ~600 M |
| Parametros activos | No aplica (ningún componente es MoE) |
| Longitud de contexto | No disponible de forma agregada; LongCLIP-GmP-ViT-L-14 incorpora contexto de texto extendido sin cifra publicada en la información disponible |
| Tipos de cuantizacion | INT8 (HSWQ ConvRot) en siete archivos; W4A8 asimétrico (4 bits peso, grupo 16, ConvRot grupo 256) en wevisone_vl_4b |
| Idiomas soportados | No disponible |
| Licencia | other (heredada de los modelos upstream; consultar cada base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No hay entrenamiento propio: el repositorio contiene pesos post-entrenados y posteriormente cuantizados. La técnica HSWQ asigna precisión de forma ponderada por sensibilidad por capa, combinada con una rotación tipo ConvRot aplicada antes de la cuantización para redistribuir valores atípicos. En los packs INT8 el resultado es un archivo de 8 bits por peso con metadatos de rotación; en el pack `wevisone_vl_4b_hswq_convrot_w4a8.safetensors` se emplea cuantización asimétrica de 4 bits con tamaño de grupo 16 y rotación ConvRot de grupo 256, manteniendo activaciones en INT8.

Los modelos de origen cubren funciones distintas dentro de un pipeline generativo: CLIP ViT-L/14 y ViT-bigG/14 actúan como codificadores texto-imagen y de visión; Flan-T5 XXL alimenta la rama `clip_text` de FLUX.1; Qwen3 0.6B abliterado se usa como LLM auxiliar en ComfyUI; y WeVisOne-VL 4B combina un backbone Qwen3-VL con un decoder alpha-matte para segmentación y matting. La model card incluye además una auditoría de puertas traseras (backdoor audit) con veredictos por archivo, cobertura de pesos y límites del método de detección.

## Capacidades

- Extracción de características texto-imagen con CLIP ViT-L/14 y ViT-bigG/14, incluida la variante de visión para image-to-image.
- Codificación de prompts largos mediante LongCLIP-GmP-ViT-L-14, con contexto de texto extendido respecto a CLIP estándar.
- Codificación texto a texto con Flan-T5 XXL para la rama T5 de FLUX.1 y SD3.
- Generación de texto y razonamiento ligero con Qwen3 0.6B abliterado (sin capa de rechazo).
- Segmentación y matting alfa con WeVisOne-VL 4B (texto + visión).
- Integración en grafos de ComfyUI mediante el nodo HSWQ dedicado.
- No se documentan tool calling, function calling ni modos de razonamiento extendido en la información disponible.

## Casos de uso

- Inferencia de FLUX.1 en GPU de consumo: sustituir `flan_t5_xxl` FP16 (22,53 GB) por el pack INT8 (14,74 GB) libera unos 7,8 GB de VRAM, suficiente para que el pipeline completo entre en una RTX 4090 de 24 GB con margen para el UNet cuantizado.
- SDXL con DualCLIPLoader: usar el pack `clip_l` en la ruta de carga adecuada para reducir el peso del codificador, teniendo en cuenta que la model card indica que DualCLIPLoader no aplica el pack y hay que recurrir al nodo HSWQ o al float original.
- Segmentación y matting en postproducción: WeVisOne-VL 4B en W4A8 (4,70 GB frente a 9,70 GB en BF16) permite generar máscaras alfa en estaciones con 8-12 GB de VRAM.
- Búsqueda y recuperación multimodal: CLIP ViT-bigG/14 en INT8 (1,85 GB) sirve para indexar y recuperar imágenes por texto en un servicio con muchos embeddings en memoria.
- Preprocesado de datasets de imagen: CLIP-SAE-ViT-L-14 cuantizado (690,9 MB frente a 1,71 GB en FP32) permite etiquetar y filtrar lotes grandes en CPU o GPU modesta.
- Asistente de prompts local: Qwen3 0.6B abliterado en INT8 (687 MB) puede reescribir y expandir prompts dentro del propio grafo de ComfyUI sin salir a una API.
- Prototipado de investigación en CLIP interpretable: la variante SAE conserva las características dispersas del modelo original con menos de la mitad del espacio en disco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta tamaños de archivo y porcentajes de reducción, no métricas de calidad (CLIP score, FID, precisión de recuperación ni perplejidad).

## Requisitos de hardware

- Flan-T5 XXL INT8: 14,74 GB de pesos; requiere GPU de 24 GB o más para inferencia cómoda (RTX 3090/4090, A100 40 GB, H100).
- WeVisOne-VL 4B W4A8: 4,70 GB de pesos; viable en RTX 3060 12 GB, RTX 4070 y superiores.
- CLIP ViT-bigG/14 INT8: 1,85 GB; cabe en cualquier GPU consumer con 6 GB o más.
- CLIP ViT-L/14 y variantes zer0int: entre 142 MB y 691 MB; ejecutables en CPU sin problema.
- Qwen3 0.6B INT8: 687 MB; cabe en GPUs de 4 GB e incluso en iGPU con llama.cpp si se convierte el formato.
- Despliegue: el soporte nativo está en ComfyUI mediante ComfyUI-HSWQ-Loader-and-Tools. No se documenta compatibilidad con vLLM, TGI, llama.cpp u Ollama para estos packs.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clip-files-ConvRot-INT8 (este repo) | Variable por archivo (0,6 B a 11 B) | No disponible | INT8 y W4A8 | other | Hugging Face, 0 descargas |
| comfyanonymous/flux_text_encoders | CLIP-L + T5 XXL | No disponible | FP16/BF16 | Según upstream | Hugging Face, uso extendido en ComfyUI |
| google/flan-t5-xxl | ~11 B | 512 tokens típicos | FP32/FP16 | Apache 2.0 | Hugging Face, muy extendido |
| laion/CLIP-ViT-bigG-14 | ~1,8 B (visión) | 77 tokens | FP16 | OpenCLIP (uso abierto) | Hugging Face, referencia estándar |

La ventaja diferencial es el tamaño en disco y VRAM; la desventaja, la dependencia de un cargador no estándar y la ausencia de métricas de degradación publicadas frente a los originales en float.

## Limitaciones y advertencias

- La model card reconoce que las rutas `Load CLIP` y `DualCLIPLoader` de ComfyUI no aplican los packs CLIP cuantizados; sin el nodo HSWQ se carga el modelo en float y el ahorro desaparece.
- No hay benchmarks de calidad: se desconoce la pérdida de fidelidad de los embeddings tras INT8 o W4A8, especialmente crítica en CLIP para generación de imagen.
- Licencia "other" heredada de múltiples upstreams con condiciones distintas (OpenAI CLIP, LAION OpenCLIP, Apache 2.0 de T5, licencias propias de Qwen3 y WeVisOne); verificar cada base antes de uso comercial.
- El componente Qwen3 0.6B es una variante "abliterated", es decir, con la capa de rechazo eliminada; puede producir contenido no filtrado y no es apto para aplicaciones orientadas al público sin moderación adicional.
- Repositorio de 72,9 GB con 0 descargas y 1 like: tracción nula, sin validación comunitaria independiente.
- Idiomas soportados no declarados; el comportamiento multilingüe dependerá de cada modelo base.
- Riesgo de alucinación y sesgos presente en los modelos upstream (CLIP y T5 arrastran sesgos de sus corpus de entrenamiento).
- La auditoría de puertas traseras citada es del propio autor; su alcance y límites están descritos en el repositorio, pero no constituye una garantía externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ussoewwin/Clip-files-ConvRot-INT8
- Marco de cuantización HSWQ: https://github.com/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization
- Cargador ComfyUI: https://github.com/ussoewwin/ComfyUI-HSWQ-Loader-and-Tools
- Medición de rutas de carga INT8: https://github.com/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization/blob/main/md/ClipFiles_INT8_TextEncoder_Load_Path_2026-10-28.md
- Veredictos de auditoría de puertas traseras: https://github.com/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization/blob/main/md/backdoor/Backdoor_Audit_Verdicts.md
- comfyanonymous/flux_text_encoders: https://huggingface.co/comfyanonymous/flux_text_encoders
- zer0int/CLIP-SAE-ViT-L-14: https://huggingface.co/zer0int/CLIP-SAE-ViT-L-14
- zer0int/CLIP-GmP-ViT-L-14: https://huggingface.co/zer0int/CLIP-GmP-ViT-L-14
- zer0int/LongCLIP-GmP-ViT-L-14: https://huggingface.co/zer0int/LongCLIP-GmP-ViT-L-14
- laion/CLIP-ViT-bigG-14-laion2B-39B-b160k: https://huggingface.co/laion/CLIP-ViT-bigG-14-laion2B-39B-b160k
- laion/CLIP-ViT-H-14-laion2B-s32B-b79K: https://huggingface.co/laion/CLIP-ViT-H-14-laion2B-s32B-b79K
- google/flan-t5-xxl: https://huggingface.co/google/flan-t5-xxl
- Goekdeniz-Guelmez/Josiefied-Qwen3-0.6B-abliterated-v1: https://huggingface.co/Goekdeniz-Guelmez/Josiefied-Qwen3-0.6B-abliterated-v1
- tencent/WeVisOne-VL-4B: https://huggingface.co/tencent/WeVisOne-VL-4B
- openai/clip-vit-large-patch14: https://huggingface.co/openai/clip-vit-large-patch14
