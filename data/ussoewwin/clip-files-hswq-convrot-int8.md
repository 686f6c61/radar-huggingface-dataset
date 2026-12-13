# ussoewwin/Clip-files-HSWQ-ConvRot-INT8

## Resumen

Clip-files-HSWQ-ConvRot-INT8 es una colección de pesos cuantizados para codificadores de texto y modelos CLIP empleados en flujos de difusión (SD 1.5, SDXL y FLUX.1), publicada por el usuario ussoewwin. No se trata de un modelo único, sino de un paquete de ocho artefactos derivados de modelos upstream bien conocidos (CLIP ViT-L/14, CLIP ViT-bigG/14, Flan-T5 XXL, Qwen3 0.6B y WeVisOne-VL 4B), reempaquetados con el esquema de cuantización propietario HSWQ (Hybrid Sensitivity Weighted Quantization) en variantes ConvRot INT8 y ConvRot W4A8.

El objetivo es reducir el peso en disco y la huella de memoria de los componentes auxiliares de los pipelines de generación de imágenes, que en muchos casos suponen una fracción significativa del consumo total de VRAM y del tiempo de carga. El repositorio declara reducciones de tamaño que van del 27,2 % al 69,9 % respecto a los ficheros de referencia en FP16 o FP32, con un total de 72,9 GB en el repositorio.

La relevancia es práctica: permite mantener en memoria codificadores como Flan-T5 XXL (11B) en aproximadamente 14,74 GB en lugar de 22,53 GB, o el codificador CLIP-L de FLUX.1 en unos 142 MB. La integración se plantea mediante nodos personalizados para ComfyUI, y la model card advierte explícitamente de que varias rutas de carga estándar no aplican realmente los pesos INT8, por lo que la ganancia depende del loader utilizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección heterogénea: CLIP ViT-L/14 y ViT-bigG/14 (transformer visual y de texto), T5 encoder-decoder (Flan-T5 XXL), Qwen3 0.6B (transformer decoder), WeVisOne-VL 4B (Qwen3-VL con decodificador alpha-matte) |
| Parametros totales | No disponible como cifra única; por componente: CLIP ViT-L/14 ~428M, CLIP ViT-bigG/14 ~1,8B (visión), Flan-T5 XXL ~11B, Qwen3 0.6B ~0,6B, WeVisOne-VL 4B ~4B |
| Parametros activos | No disponible (ninguno de los componentes es MoE) |
| Longitud de contexto | No disponible de forma agregada; LongCLIP emplea texto extendido, sin cifra publicada en la información disponible |
| Tipos de cuantizacion | HSWQ ConvRot INT8 (mayoría de ficheros); HSWQ ConvRot W4A8 (`asym_w4a8_int8`, peso 4 bits, group size 16, ConvRot group 256) para WeVisOne-VL 4B |
| Idiomas soportados | No disponible (los modelos base tienen cobertura multilingüe parcial, pero no se detalla) |
| Licencia | other (heredada de los modelos upstream; requiere revisión individual) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: aplica cuantización post-entrenamiento sobre pesos ya publicados. Los componentes abarcan tres familias arquitectónicas. Por un lado, CLIP en variantes ViT-L/14 y ViT-bigG/14, con torre de texto y torre de visión, incluyendo los fine-tunes de zer0int (GmP, SAE y LongCLIP) que modifican el comportamiento del codificador textual. Por otro, Flan-T5 XXL, un encoder-decoder denso de unos 11B parámetros usado como codificador de texto en FLUX.1. Finalmente, Qwen3 0.6B en su variante abliterated y WeVisOne-VL 4B, que combina un backbone tipo Qwen3-VL con un decodificador orientado a matting alfa.

La innovación declarada es el esquema HSWQ, que asigna precisión de forma ponderada por sensibilidad por capa o por grupo en lugar de aplicar una escala uniforme, combinado con ConvRot (rotaciones convolucionales aplicadas antes de la cuantización para redistribuir valores atípicos). Los packs W4A8 combinan pesos de 4 bits con activaciones de 8 bits y cuantización asimétrica por grupos de 16. No se documentan en la información disponible el número de tokens de entrenamiento ni procesos de RLHF o DPO, ya que no hay entrenamiento involucrado en esta publicación.

## Capacidades

- Extracción de características de texto e imagen (pipeline declarado: feature-extraction).
- Codificación de prompts para modelos de difusión SD 1.5, SDXL y FLUX.1, incluyendo rutas duales y triples de CLIP.
- Codificación de texto extendida mediante las variantes LongCLIP, orientadas a prompts más largos.
- Representaciones visuales con CLIP ViT-bigG/14 para tareas de image-to-image y control visual.
- Codificación encoder-decoder con Flan-T5 XXL, con capacidad de generación de texto además de codificación.
- Modelo de lenguaje compacto (Qwen3 0.6B abliterated) para generación de texto y prompts auxiliares.
- Procesamiento visión-lenguaje con WeVisOne-VL 4B, incluyendo salida de matting alfa.
- Integración con ComfyUI mediante loaders estándar y nodos personalizados HSWQ.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Generación de imágenes con FLUX.1 en GPU de gama alta: sustituir el codificador T5 en FP16 (22,53 GB) por el pack INT8 (14,74 GB) libera aproximadamente 7,8 GB de VRAM, lo que permite subir la resolución de trabajo o el tamaño de batch en una A100 de 40 GB.
- SDXL en tarjetas de consumo: el pack `clip_l` de 142 MB frente a 246 MB en FP16 reduce la presión de memoria en el arranque del pipeline, útil en GPUs de 8 GB donde cada centenar de megabytes cuenta.
- Flujos image-to-image y control visual: el codificador ViT-bigG/14 cuantizado a 1,85 GB (frente a 3,69 GB) permite mantener la torre visual cargada de forma persistente en una RTX 4090 sin desalojar el UNet.
- Procesamiento de matting y segmentación con salida alfa: WeVisOne-VL 4B en W4A8 ocupa 4,70 GB frente a 9,70 GB en BF16, lo que hace viable ejecutarlo junto a un modelo de difusión en una GPU de 24 GB.
- Investigación sobre cuantización: el repositorio y sus herramientas permiten comparar la degradación de calidad entre INT8 uniforme y HSWQ ConvRot sobre los mismos codificadores, con mediciones de ruta de carga publicadas.
- Generación de prompts auxiliares: el pack de Qwen3 0.6B abliterated (687 MB) puede emplearse como modelo ligero para expandir o reescribir prompts antes de pasarlos al codificador principal.
- Despliegue en pipelines de ComfyUI en producción: los nodos HSWQ permiten gestionar la precisión por ruta y evitar que los loaders estándar descarten silenciosamente los pesos cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta mediciones de tamaño de fichero y porcentaje de reducción respecto al baseline de cada componente:

| Fichero | Tamano cuantizado | Baseline | Reduccion |
|---|---|---|---|
| `clip_l_hswq_convrot_int8.safetensors` | ~142,0 MB | ~246,1 MB (FP16) | ~42,3 % |
| `CLIP-SAE-ViT-L-14-hswq_convrot_int8.safetensors` | ~690,9 MB | ~1,71 GB (FP32) | ~59,6 % |
| `Long-ViT-L-14-BEST-GmP-smooth-ft-full_hswq_convrot_int8.safetensors` | ~514,4 MB | ~1,71 GB (FP32) | ~69,9 % |
| `ViT-L-14-BEST-smooth-GmP-HF-format_hswq_convrot_int8.safetensors` | ~678,1 MB | ~931,4 MB (FP16) | ~27,2 % |
| `clip_vision_g_hswq_convrot_int8.safetensors` | ~1,85 GB | ~3,69 GB (FP16) | ~49,8 % |
| `flan_t5_xxl_hswq_convrot_int8.safetensors` | ~14,74 GB | ~22,53 GB (FP16) | ~34,6 % |
| `Josiefied-Qwen3-0.6B-abliterated-v1_hswq_convrot_int8.safetensors` | ~687,0 MB | ~1,19 GB (BF16) | ~42,4 % |
| `wevisone_vl_4b_hswq_convrot_w4a8.safetensors` | ~4,70 GB | ~9,70 GB (BF16) | ~51,5 % |

No se aportan métricas de calidad (similitud CLIP, FID, precisión en tareas downstream) que permitan evaluar la pérdida introducida por la cuantización.

## Requisitos de hardware

- VRAM estimada: depende del componente. El codificador CLIP-L de FLUX.1 requiere unos 142 MB; el ViT-bigG/14 unos 1,85 GB; Flan-T5 XXL unos 14,74 GB; WeVisOne-VL 4B unos 4,70 GB; Qwen3 0.6B unos 687 MB. A estas cifras hay que sumar el modelo de difusión y el VAE del pipeline.
- GPU recomendadas: para Flan-T5 XXL cuantizado, A100 40/80 GB, H100 o RTX 4090 24 GB (dejando margen escaso para el resto del pipeline); para ViT-bigG/14 y WeVisOne-VL, RTX 4090, RTX 3090 o A6000; para los packs CLIP-L y Qwen3 0.6B, cualquier GPU con 8 GB o más.
- Cabe en GPU de consumo: sí, todos los componentes por separado en tarjetas de 8-24 GB; el pipeline completo con Flan-T5 XXL y un UNet grande exige 24 GB o más.
- Opciones de despliegue: ComfyUI con loaders estándar (`CLIPLoader`, `DualCLIPLoader`, `TripleCLIPLoader`) y con el nodo personalizado ComfyUI-HSWQ-Loader-and-Tools. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clip-files-HSWQ-ConvRot-INT8 (esta colección) | Variable por componente (0,6B a 11B) | No disponible | safetensors INT8 / W4A8 | other | Hugging Face, 0 descargas |
| comfyanonymous/flux_text_encoders | CLIP-L y T5-XXL | No disponible | safetensors FP16 | Según upstream | Hugging Face, ampliamente usado |
| google/flan-t5-xxl | ~11B | 512 tokens (T5 original) | safetensors FP16/BF16 | Apache 2.0 | Hugging Face |
| laion/CLIP-ViT-bigG-14-laion2B-39B-b160k | ~1,8B (visión) | 77 tokens | safetensors FP16 | MIT (según upstream) | Hugging Face |

La ventaja diferencial de esta colección es la reducción de tamaño y la posibilidad de ejecutar codificadores grandes en menos VRAM; la desventaja es la ausencia de métricas de calidad publicadas, el esquema de cuantización no estándar y la necesidad de nodos personalizados para aprovechar los pesos en varias rutas.

## Limitaciones y advertencias

- La model card indica que los packs de la familia CLIP no se aplican en las rutas `CLIPLoader` simple ni en `DualCLIPLoader` de SDXL; en esos casos hay que usar el fichero original en coma flotante, por lo que la reducción de tamaño no se traduce en ahorro real.
- Solo el pack de Flan-T5 XXL se aplica en la ruta `clip_text` de FLUX y el de Qwen3 0.6B en `CLIPLoader` con tipo `boogu`.
- No se publican métricas de degradación de calidad (similitud CLIP, fidelidad de reconstrucción, impacto en el resultado generado).
- El modelo base Qwen3 0.6B es una variante abliterated, lo que implica la eliminación deliberada de mecanismos de rechazo; esto reduce las salvaguardas frente a contenido dañino y debe tenerse en cuenta en producción.
- La licencia es "other" y se hereda de cada modelo upstream; es imprescindible verificar la licencia de cada componente (Apache 2.0 para Flan-T5, MIT para CLIP de LAION, condiciones específicas para los fine-tunes de zer0int y para WeVisOne) antes de un uso comercial.
- El repositorio declara una auditoría de backdoors con veredictos y cobertura de pesos, pero los resultados no se detallan en la información disponible; conviene consultar el documento enlazado antes de desplegar.
- Riesgo de alucinación: aplicable principalmente al componente Qwen3 0.6B y a la generación de texto de Flan-T5; no es un riesgo relevante en los codificadores CLIP puros.
- El repositorio tiene 0 descargas y 1 like, por lo que no existe validación comunitaria amplia del comportamiento en producción.
- El tamaño total del repositorio (72,9 GB) obliga a descargar ficheros individuales, no la totalidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ussoewwin/Clip-files-HSWQ-ConvRot-INT8
- Framework de cuantización HSWQ: https://github.com/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization
- Loader y herramientas para ComfyUI: https://github.com/ussoewwin/ComfyUI-HSWQ-Loader-and-Tools
- Mediciones de rutas de carga INT8: https://github.com/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization/blob/main/md/ClipFiles_INT8_TextEncoder_Load_Path_2026-10-28.md
- Veredictos de auditoría de backdoors: https://github.com/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization/blob/main/md/backdoor/Backdoor_Audit_Verdicts.md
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
