# NekoPatsu/Krea-2-Dynamic-Quant

## Resumen

Krea-2 Dynamic Quant es un conjunto de cuantizaciones mixtas de precisión para los checkpoints Krea-2 Turbo (destilado a 8 pasos) y Krea-2 Raw (base), modelos de generación de imagen texto-a-imagen de 12,2 mil millones de parámetros y 24,48 GiB en BF16 nativo. Lo publica el usuario NekoPatsu en Hugging Face como derivado cuantizado de krea/Krea-2-Raw y Comfy-Org/Krea-2, con el objetivo de ejecutar el modelo completo sin descarga de capas a memoria (zero-offload) en GPU de 12 GB de VRAM.

La propuesta técnica evita dos degradaciones habituales en cuantización de difusión: no usa capas W3 ni activaciones A4 con recorte destructivo, y mantiene todas las activaciones en INT8 (A8) en las 224 capas lineales de los bloques DiT. La asignación de precisión por capa se decide con una medida de sensibilidad extremo a extremo sobre la salida Δv y Δv_cfg, no con heurísticas locales.

Es relevante ahora porque el repositorio ofrece variantes listas para ComfyUI (comfy-kitchen) y para Forge-Neo mediante ExLlamaV3/EXL3 Trellis, con cifras de PSNR frente al BF16 nativo y tiempos de inferencia medidos en una RTX 4070, lo que permite evaluar el compromiso entre tamaño, fidelidad y velocidad antes de desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) de Krea-2 con atención GQA 4:1; cuantización mixta GPTQ con rotación Hadamard ConvRot-256 |
| Parametros totales | 12,2 mil millones (modelo base) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta W8A8, W6A8(g=64), W5A8(g=64), W4A8(g=32) con activaciones A8; variantes EXL3 Trellis (mul1) con asignación MCKP |
| Idiomas soportados | no disponible (modelo texto-a-imagen; los prompts de evaluación son en inglés) |
| Licencia | other |
| Formato de pesos | safetensors (comfy-kitchen); checkpoints EXL3 para ExLlamaV3 |

## Arquitectura y entrenamiento

El modelo base es un diffusion transformer (DiT) de Krea-2 con 12,2 mil millones de parámetros y 224 bloques lineales en el DiT, con atención de tipo GQA en proporción 4:1 en las proyecciones wk/wv. Esta publicación no entrena el modelo desde cero: cuantiza los checkpoints Krea-2 Turbo (destilado a 8 pasos) y Krea-2 Raw por separado. El proceso combina rotación Hadamard ConvRot-256, GPTQ calibrado en BF16 (SafeD008) y una asignación de precisión guiada por la sensibilidad medida de cada capa sobre las salidas Δv y Δv_cfg, con reproducción de cola de 28 bloques. Las capas más sensibles (wk/wv, wo, mlp.down) se preservan en W8A8 o W6A8, y solo las menos sensibles bajan a W4A8 con grupo 32. No se emplean ramas de bajo rango SVDQ ni recorte de activaciones A4.

Las ediciones EXL3 Trellis se construyen con YAQA y asignación de bitrate mixto MCKP, con metadatos incrustados de protección A16. El repositorio incluye además un plugin de carga para Forge-Neo (sd-forge-neo-EXL-Loader) con kernels fusionados en Triton y un cargador de esqueleto `meta` de 0 bytes que evita el consumo de memoria de compromiso de CPU en Windows. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de imagen texto-a-imagen en resolución 1024×1024 con Krea-2 Turbo en 8 pasos (Euler + Simple, CFG 1.0, Shift 1.15).
- Ejecución completa del modelo en 12 GB de VRAM sin descarga de capas, con picos medidos de 7,53 a 9,20 GiB según la variante.
- Cuantización mixta con activaciones INT8 en el 100 % de las capas lineales del DiT (sin capas W3 ni W4A4).
- Compatibilidad con ComfyUI mediante el formato nativo comfy-kitchen y con Forge-Neo mediante el plugin EXL Loader.
- Variantes diferenciadas por fidelidad: `int-compact` (7,500 GiB) como opción diaria para 12 GB y `int-compact_plus` (8,900 GiB) como opción casi BF16.
- Ediciones EXL3 Trellis Compact y CompactPlus para Turbo y Raw (6,78 y 8,98 GiB).
- Evaluación cuantitativa frente al BF16 nativo con PSNR, MAE, similitud coseno latente y mínimo por muestra.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Generación de imágenes en equipos con GPU de 12 GB: usar `krea2_turbo-int-compact.safetensors` (7,500 GiB, pico de 8,10 GiB) permite inferencia completa sin offload a unos 7,3-7,7 s por imagen en RTX 4070, frente a los 13,45 s en streaming del BF16 de 24,48 GiB.
- Flujos de trabajo en ComfyUI: los checkpoints en safetensors con formato comfy-kitchen se cargan directamente en el nodo de difusión sin plugins adicionales, lo que simplifica pipelines de producción con nodos estándar.
- Flujos en Forge-Neo: las ediciones EXL3 Compact/CompactPlus con el plugin sd-forge-neo-EXL-Loader permiten cargar el modelo de 12,8B sin compilación C++ y sin hinchazón de memoria de CPU en Windows.
- Iteración rápida de prompts y semillas: con 8 pasos de muestreo y ~7 s por imagen, es viable generar lotes de variaciones para selección de estilo o composición en sesiones interactivas.
- Evaluación de calidad frente a BF16: las métricas publicadas (EN-16 PSNR, Unseen-8, MAE, coseno latente) permiten decidir entre `int-compact` (20,33 dB), `int-compact_plus` (24,00 dB) y EXL3 CompactPlus (24,64-25,43 dB en Turbo) según el margen de fidelidad exigido.
- Despliegue en estaciones de trabajo con RTX 4070 o similar: el modelo cabe completo con margen (pico de 8,10-9,51 GiB) y deja VRAM libre para el codificador de texto (Qwen3-VL-4B cuantizado en el ejemplo de portada) y el VAE.
- Prototipado de integraciones de generación de imagen en servicios internos: las variantes Raw (base, no destilada) y Turbo permiten comparar fidelidad y latencia antes de fijar una versión para producción.

## Benchmarks y rendimiento

Resultados publicados por el autor frente al Turbo BF16 nativo (1024×1024, 8 pasos Euler + Simple, CFG 1.0, Shift 1.15, PyTorch SDPA, 16 prompts en inglés: 8 vistos y 8 estrictamente no vistos):

| Variante | Tamano | Velocidad 8 pasos (RTX 4070) | VRAM pico | EN-16 PSNR vs BF16 (Unseen-8) | MAE |
|---|---|---|---|---|---|
| Turbo BF16 (referencia) | 24,478 GiB | 13,45 s (streaming) | no disponible | infinito | 0,00 |
| SVDQ-Turbo-r64 (W4A4) | 7,904 GiB | 6,25 s | 7,99 GiB | 16,13 dB (15,34) | 25,13 |
| SVDQ-Turbo-r256-act (W4A4) | 9,104 GiB | 6,02 s | 9,23 GiB | 16,77 dB (16,58) | 22,45 |
| krea2_turbo-int-compact | 7,500 GiB | 7,26-7,71 s | 8,10 GiB | 20,33 dB (19,29) | 13,01 |
| krea2_turbo-int-compact_plus | 8,900 GiB | 7,22 s | 9,28-9,51 GiB | 24,00 dB (22,02) | 8,37 |

Resultados EXL3 Trellis (Turbo y Raw) publicados en la model card:

| Variante | Tamano | EN-16 PSNR | Significado |
|---|---|---|---|
| krea2_turbo-WQ-EXL-Compact / CompactPlus | 6,78 / 8,98 GiB | 24,64-25,43 dB | Turbo |
| krea2_raw-WQ-EXL-Compact / CompactPlus | 6,78 / 8,98 GiB | 28,37-28,93 dB | Raw; All-20 = 29,13 dB; Min = 20,70-21,33 dB |

El autor indica que la edición Raw EXL3 supera a `int-compact_plus` (8,90 GiB) en 2,35-2,91 dB y a SVDQ-Base-r256 (9,10 GiB) en 8,34 dB. No se han publicado resultados de MMLU, HumanEval ni GSM8K por no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: 8,10 GiB pico para `int-compact` (7,500 GiB de pesos), 9,28-9,51 GiB para `int-compact_plus` (8,900 GiB), y 7,53-9,20 GiB para las ediciones EXL3 Compact/CompactPlus (6,78-8,98 GiB). Los picos se midieron con el espacio de trabajo `COMFY_KITCHEN_INT4_INT8_WEIGHT_CHUNK_N=4096` y se pueden reducir unos 100 MB usando 1024 o 2048.
- GPU recomendadas: RTX 4070 (12 GB) verificada por el autor para Turbo, EXL3 y todas las variantes con carga completa sin offload. No se detallan pruebas en A100, H100 ni otras GPUs de mayor VRAM.
- Cabe en GPU de consumo: sí, en cualquier GPU con 12 GB o más, incluidas RTX 4070, RTX 3060 de 12 GB (esta última no verificada en la información disponible) y superiores.
- Opciones de despliegue: ComfyUI con comfy-kitchen para los safetensors; Forge-Neo con el plugin sd-forge-neo-EXL-Loader (kernels Triton, sin compilación C++) para los checkpoints EXL3/ExLlamaV3. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en RTX 4070, 7,26-7,71 s por imagen de 1024×1024 a 8 pasos (int-compact), 7,22 s (int-compact_plus) y 6,02-6,25 s para las variantes SVDQ de referencia. Throughput no disponible como cifra de imágenes por segundo agregada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | EN-16 PSNR vs BF16 | VRAM pico | Licencia |
|---|---|---|---|---|---|---|
| Krea-2 Turbo BF16 (referencia) | 12,2B | BF16 safetensors | 24,478 GiB | referencia | no disponible | other |
| SVDQ-Turbo-r64 | 12,2B | W4A4 + rama rango 64 | 7,904 GiB | 16,13 dB | 7,99 GiB | no disponible |
| SVDQ-Turbo-r256-act | 12,2B | W4A4 + rama rango 256 | 9,104 GiB | 16,77 dB | 9,23 GiB | no disponible |
| Krea-2 Dynamic Quant int-compact | 12,2B | W8A8/W6A8/W5A8/W4A8 | 7,500 GiB | 20,33 dB | 8,10 GiB | other |
| Krea-2 Dynamic Quant int-compact_plus | 12,2B | W8A8/W6A8/W5A8/W4A8 | 8,900 GiB | 24,00 dB | 9,28-9,51 GiB | other |

No se dispone en la información proporcionada de comparativas con otros modelos texto-a-imagen de distinto autor.

## Limitaciones y advertencias

- Licencia `other`: no se detallan los términos concretos en la información disponible; es imprescindible revisar los términos de Krea-2 y del repositorio antes de uso comercial.
- Las cifras de calidad se miden como PSNR, MAE y coseno latente frente al BF16 nativo con 16 prompts en inglés; el comportamiento en otros dominios, idiomas o resoluciones no está verificado.
- Los picos de VRAM dependen del tamaño del bloque de carga (`COMFY_KITCHEN_INT4_INT8_WEIGHT_CHUNK_N`); con el valor por defecto de 4096 la variante `int-compact_plus` llega a 9,28-9,51 GiB y puede acercarse al límite de 12 GB si se suman codificador de texto y VAE en memoria.
- Las ediciones EXL3 requieren instalar el plugin externo sd-forge-neo-EXL-Loader; sin él no cargan en Forge-Neo.
- Los tiempos medidos son de una única GPU (RTX 4070) con PyTorch SDPA; no se garantiza el rendimiento en otras arquitecturas o backends de atención.
- No hay información sobre sesgos del modelo base, riesgo de alucinación visual, ni limitaciones de idioma en los prompts.
- El repositorio agrupa varios checkpoints y ocupa 69,0 GB; seleccionar solo la variante necesaria evita descargas innecesarias.
- La model card está también en chino (README_zh.md); no se detalla si hay más documentación traducida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NekoPatsu/Krea-2-Dynamic-Quant
- Plugin EXL Loader para Forge-Neo: https://huggingface.co/NekoPatsu/sd-forge-neo-EXL-Loader
- Modelo base Krea-2 Raw: https://huggingface.co/krea/Krea-2-Raw
- Modelo base Krea-2 (Comfy-Org): https://huggingface.co/Comfy-Org/Krea-2
- Versión en chino de la model card: ./README_zh.md (dentro del repositorio)
