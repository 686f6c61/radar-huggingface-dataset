# stella-sh/stella-imagesr2

## Resumen

Stella ImageSR 2.0 es un paquete de pesos para el motor de inferencia nativo en C++20/CUDA desarrollado por Stella (FROMYOU, LLC), orientado a la superresolucion de imagenes mediante el modelo Kandinsky ImageSR 2.0. El repositorio no contiene un modelo entrenado desde cero, sino pesos "stock" (sin reentrenamiento) del transformer de Kandinsky ImageSR 2.0 y del VAE de FLUX.1-schnell, empaquetados y cuantizados para su uso con el motor propietario de Stella. El objetivo es acelerar drasticamente la inferencia de superresolucion en GPUs NVIDIA, eliminando PyTorch y Python de la ruta critica.

El modelo resuelve el problema del coste computacional de la superresolucion de imagenes de alta resolucion (2K y 4K). Segun la model card, en una RTX 5090 a 575 W el preset `fast` genera una imagen de 2048x2048 en 0,51 s y una de 4096x4096 en 1,79 s, frente a los 4,30 s y 12,04 s del pipeline oficial en PyTorch BF16. Esto supone una aceleracion de 3,0x y 2,5x respectivamente, con un arranque en frio de 5,15 s frente a 25,0 s.

La relevancia actual radica en que ofrece un camino de despliegue de altisimo rendimiento para upscaling de imagenes en produccion, con soporte para arquitecturas `sm_86` (RTX 3090), `sm_89` (RTX 4090), `sm_90` (H100) y `sm_120` (RTX 5090), y con cuantizaciones nativas NVFP4, FP8 e INT8 segun la GPU. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (Kandinsky ImageSR 2.0) con VAE de FLUX.1-schnell; motor de inferencia nativo C++20/CUDA |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | NVFP4 (RTX 5090), FP8 (H100, RTX 4090), INT8 (RTX 3090), BF16/FP16-acc (preset `original`) |
| Idiomas soportados | no disponible (modelo de imagen, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4, BF16, FP16-acc); VAE en safetensors |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: redistribuye los pesos del transformer de `kandinskylab/Kandinsky-ImageSR-2.0` (licencia MIT) y del VAE de `black-forest-labs/FLUX.1-schnell` (licencia Apache 2.0), empaquetados para el motor de Stella. La innovacion no esta en el entrenamiento sino en la optimizacion de inferencia: cuantizacion zero-shot a NVFP4 del DiT stock para RTX 5090, uso de FP8 en H100 y RTX 4090, INT8 en RTX 3090, y atencion SageAttention dispersa en el preset `fast`. El preset `original` mantiene los pesos sin cuantizar (BF16 o FP16-acc) y usa el tileado oficial exacto de 1024 px con solapamiento de 0,25.

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni procesos de RLHF/DPO, ya que el autor no entrena el modelo base. La model card indica que la optimizacion y cuantizacion son independientes y no estan afiliadas ni respaldadas por Kandinsky Lab ni Black Forest Labs.

## Capacidades

- Superresolucion de imagenes (image-to-image upscaling) hasta 4K (4096x4096) y mas alla.
- Generacion de pixeles RGB finales en RAM de host, con salida lista para uso.
- Dos presets: `fast` (cuantizado, maxima velocidad) y `original` (sin cuantizar, fidelidad maxima, 44,4-45,6 dB PSNR y 0,0037-0,0043 LPIPS frente al BF16 oficial).
- Soporte multi-GPU en el motor de Stella.
- Seleccion automatica de backend segun GPU (NVFP4, FP8, INT8).
- Cache de planes cuBLASLt/cuDNN para arranque en frio casi instantaneo en RTX 5090.
- No soporta tool calling, agentes, texto, vision semantica ni audio: es exclusivamente un modelo de upscaling de imagen.

## Casos de uso

- Restauracion y ampliacion de fotografia en produccion: el preset `fast` permite procesar lotes de imagenes 2K en ~0,5 s por imagen en RTX 5090, adecuado para pipelines de e-commerce que necesitan reescalar catalogos completos.
- Upscaling de fotogramas en postproduccion de video: con 1,79 s por imagen 4K en RTX 5090, se pueden procesar secuencias cortas o keyframes con latencia baja.
- Mejora de imagenes medicas o satelitales de baja resolucion: el preset `original` ofrece 44-45 dB PSNR, preservando detalle fino sin artefactos de cuantizacion.
- Generacion de assets para impresion: la salida 4K con VAE de FLUX.1-schnell permite obtener material listo para impresion de gran formato.
- Integracion en servicios web de upscaling bajo demanda: el arranque en frio de 5,15 s y el bajo consumo de VRAM (8,99 GiB en RTX 5090 fast) permiten despliegues serverless con GPUs consumer.
- Restauracion de archivos historicos o escaneos: el modo `original` sin cuantizar maximiza la fidelidad para material delicado donde los artefactos de cuantizacion son inaceptables.
- Prototipado en estaciones de trabajo con RTX 3090 o 4090: el preset `fast` con INT8/FP8 mantiene tiempos de 4,41 s (2K) y 12,84 s (4K) en RTX 3090, viable para iteracion interactiva.

## Benchmarks y rendimiento

Datos de la model card (misma RTX 5090 a 575 W, `creativity = 4`, mediana en caliente):

| Motor | 2K (2048²) | 4K (4096²) | Arranque en frio | VRAM pico | Aceleracion vs. mejor publico |
|---|---:|---:|---:|---:|---|
| Stella `fast` (NVFP4 + FP8 VAE) | 0,51 s | 1,79 s | 5,15 s | 8,99 GiB | 3,0x / 2,5x; 6,5x arranque |
| OrbitQuant W4A8 (mejor publico) | 1,54 s | 4,43 s | 33,3 s | 6,58 GiB | 1,0x |
| TensorRT 11.5 FP16 | 1,86 s | 5,25 s | 9,6 s | 13,32 GiB | 0,83x / 0,84x |
| PyTorch BF16 Eager oficial | 4,30 s | 12,04 s | 25,0 s | 13,53 GiB | 0,36x / 0,37x |

Rendimiento por GPU (preset `fast` frente a BF16 Eager oficial):

| GPU | 2K oficial | 2K Stella fast | 4K oficial | 4K Stella fast | Aceleracion |
|---|---:|---:|---:|---:|---|
| RTX 5090 (480 W) | 4,35 s | 0,525 s | 12,15 s | 1,83 s | 8,3x / 6,6x |
| H100 NVL (400 W) | 2,57 s | 0,600 s | 7,28 s | 2,17 s | 4,3x / 3,4x |
| RTX 4090 (350 W) | 5,70 s | 1,15 s | 16,08 s | 4,64 s | 5,0x / 3,5x |
| RTX 3090 (260 W) | 11,64 s | 4,41 s | 32,66 s | 12,84 s | 2,6x / 2,5x |

Calidad del preset `original`: 44,4-45,6 dB PSNR y 0,0037-0,0043 LPIPS frente al BF16 oficial.

## Requisitos de hardware

- VRAM estimada: 8,75-8,99 GiB (RTX 5090 fast), 10,19-10,44 GiB (RTX 3090/H100 fast), 10,33 GiB (RTX 4090 fast), 10,97-11,42 GiB (preset `original`).
- GPUs soportadas: RTX 5090 (`sm_120`), H100 NVL (`sm_90`), RTX 4090 (`sm_89`), RTX 3090 (`sm_86`). No se mencionan otras.
- Cabe en GPUs consumer de gama alta (RTX 3090, 4090, 5090); no se indica soporte para GPUs de menor VRAM.
- Despliegue: exclusivamente mediante el motor nativo C++20/CUDA de Stella; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de imagen).
- Tamano de descarga: 2,64 GB para el preset `fast` de RTX 5090; 10,6 GB para todos los presets y GPUs.
- Latencia y throughput: ver tabla de benchmarks (0,51-12,84 s por imagen segun GPU y resolucion).

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/resolucion | Rendimiento (2K en RTX 5090) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stella ImageSR 2.0 `fast` | Superresolucion Kandinsky + VAE FLUX | Hasta 4K+ | 0,51 s | Apache 2.0 | Hugging Face |
| OrbitQuant W4A8 | Superresolucion cuantizada | Hasta 4K | 1,54 s | no disponible | no disponible |
| TensorRT 11.5 FP16 | Superresolucion optimizada | Hasta 4K | 1,86 s | no disponible | no disponible |
| PyTorch BF16 Eager oficial | Superresolucion Kandinsky | Hasta 4K | 4,30 s | MIT (Kandinsky) | Hugging Face |

No se dispone de comparativas con otros modelos de superresolucion (p. ej. Real-ESRGAN, SwinIR) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo linguistico: no soporta texto, codigo, tool calling ni agentes; cualquier caso de uso debe ser de imagen.
- Depende exclusivamente del motor propietario de Stella (C++20/CUDA); no es ejecutable con diffusers, PyTorch ni otras herramientas estandar, pese a la etiqueta `diffusers` del repositorio.
- Solo funciona en GPUs NVIDIA de las arquitecturas listadas (`sm_86`, `sm_89`, `sm_90`, `sm_120`); no hay soporte para AMD, Intel ni Apple Silicon.
- El preset `fast` introduce cuantizacion (NVFP4/FP8/INT8) que puede degradar la fidelidad frente al preset `original`; para maxima calidad usar `original`.
- Riesgo de artefactos de upscaling y alucinacion de detalle en imagenes de entrada muy degradadas o con contenido ambiguo, inherente a los modelos de superresolucion.
- La licencia Apache 2.0 cubre el empaquetado, pero los pesos upstream de Kandinsky son MIT y los del VAE de FLUX.1-schnell son Apache 2.0; verificar atribuciones en despliegues comerciales.
- No afiliado ni respaldado por Kandinsky Lab ni Black Forest Labs.
- Sin datos publicos de sesgos, ya que no es un modelo generativo de texto ni de contenido semantico.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/stella-sh/stella-imagesr2
- Sitio del autor: https://stella.sh
- Modelo base transformer: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Modelo base VAE: https://huggingface.co/black-forest-labs/FLUX.1-schnell
