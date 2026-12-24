# vanch007/Kandinsky-ImageSR-2.0-mlx-8bit

## Resumen

Kandinsky-ImageSR-2.0-mlx-8bit es una conversión nativa a MLX del modelo de superresolución de imagen `kandinskylab/Kandinsky-ImageSR-2.0`, realizada por el desarrollador independiente vanch007 (autor del repositorio `mlx-kandinsky-imagesr-2`). Es una variante cuantizada a 8 bits en formato MLX que elimina la dependencia de PyTorch y Diffusers en tiempo de inferencia, lo que permite ejecutar superresolución x2 y x4 sobre Apple Silicon de forma local.

El checkpoint ocupa 6,74 GB e incluye un transformer cuantizado a 8 bits en MLX con cuantización afín en las capas de atención y FFN, mientras que los moduladores AdaLN y las tablas de condicionamiento se mantienen en fp32 para conservar fidelidad. El VAE de 16 canales compatible con FLUX se ejecuta en fp32 con `force_upcast=true`.

Su relevancia actual radica en dos factores: por un lado, ofrece una paridad numérica verificada frente a la referencia en PyTorch (similitud coseno 0,9999965, PSNR 56,48 dB y SSIM 0,999590 en un escalado x4 de 256 a 1024 píxeles); por otro, el ecosistema MLX permite desplegar superresolución de imagen en Macs con memoria unificada sin GPU dedicada, algo que el checkpoint original no cubre de serie.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (variante Kandinsky ImageSR) con VAE de 16 canales compatible con FLUX |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantización | 8 bits (MLX afín, grupo de 64) en attention y FFN; moduladores AdaLN, tablas de condicionamiento y VAE en fp32 |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | MIT (el VAE incluido sigue la licencia Apache-2.0 de `black-forest-labs/FLUX.1-schnell`) |
| Formato de pesos | safetensors nativo de MLX (VAE en NHWC + transformer preconvertido) |
| Tamaño del checkpoint | 6,74 GB (el repo ocupa 6,7 GB) |
| Pipeline | image-to-image |
| Librería | MLX |
| Plataforma | Apple Silicon |

## Arquitectura y entrenamiento

El modelo es un transformer de difusión para superresolución de imagen derivado de `kandinskylab/Kandinsky-ImageSR-2.0`. En esta conversión a MLX, las capas de atención y de red feed-forward del transformer se cuantizan a 8 bits con cuantización afín de grupo 64, mientras que los moduladores AdaLN, las tablas de condicionamiento precomputadas y todo el cómputo del VAE permanecen en fp32 con `force_upcast=true`. El VAE tiene 16 canales y es compatible con el de `black-forest-labs/FLUX.1-schnell`.

Los pesos están en formato safetensors nativo de MLX, con los pesos del VAE en layout NHWC y el transformer ya preconvertido, de modo que la inferencia no necesita PyTorch ni Diffusers en tiempo de ejecución. El pipeline expone parámetros como `upscale_factor` (x2, x4) y `creativity` (valor 4 en el ejemplo de la model card) para controlar el nivel de detalle generado. No se han publicado en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO) ni innovaciones específicas de entrenamiento.

## Capacidades

- Superresolución de imagen con factores de escalado x2 y x4.
- Procesamiento por mosaicos (tiling) con rejillas configurables (3x3, 5x5) para escalar a resoluciones muy altas sin agotar la memoria.
- Control del nivel de creatividad en la reconstrucción de detalle mediante el parámetro `creativity`.
- Ejecución completamente local sobre Apple Silicon mediante MLX, sin dependencias de PyTorch ni Diffusers en tiempo de inferencia.
- Interfaz de línea de comandos (`mlx-kandinsky-sr`) y API de Python (`KandinskyImageSRPipeline`).
- No soporta tool calling, agentes, razonamiento multi-paso, texto ni audio: es un modelo puramente de imagen.
- No se documentan capacidades multilingües ni de visión general (no es un modelo de comprensión de imagen, sino de restauración y escalado).

## Casos de uso

- Restauración de fotografías antiguas o de baja resolución en Mac: el modelo escala de 512x512 a 2048x2048 (x4) en 121,54 s en un M3 Max con 16,17 GB de RAM Metal, lo que permite procesar álbumes completos en local sin subir imágenes a servicios en la nube.
- Ampliación de material de archivo para impresión: con un escalado de 1024x1024 a 4096x4096 (x4, rejilla 5x5) en aproximadamente 394,76 s, el modelo genera salidas de alta resolución útiles para impresión de tamaño medio.
- Preparación de datasets de imagen para entrenamiento: el escalado controlado y la paridad numérica con la referencia PyTorch (PSNR 56,48 dB) permiten normalizar y ampliar imágenes de entrenamiento manteniendo consistencia con la versión original del modelo.
- Mejora de miniaturas y capturas para catálogos de comercio electrónico: el pipeline x2 de 1024 a 2048 píxeles en tiempo razonable (117,92 s en M3 Max) sirve para reescalar fotos de producto antes de publicarlas.
- Prototipado de pipelines de restauración en investigación: al ser ejecutable con la API de Python y sin PyTorch, permite integrar superresolución en cuadernos de análisis o scripts de experimentación sobre Apple Silicon.
- Preprocesado local en flujos sensibles a la privacidad: al no requerir conexión a un servicio externo ni ejecutar código de terceros en tiempo de inferencia, el modelo encaja en entornos donde las imágenes no pueden salir del equipo.

## Benchmarks y rendimiento

El autor publica mediciones de latencia y paridad numérica, no de benchmarks estándar de imagen (no hay datos de MMLU, HumanEval ni similares porque el modelo no es de texto).

| Métrica | Valor |
|---|---|
| Paridad con PyTorch (x4, 256→1024, similitud coseno) | 0,9999965 |
| Paridad con PyTorch (x4, 256→1024, PSNR) | 56,48 dB |
| Paridad con PyTorch (x4, 256→1024, SSIM) | 0,999590 |

Rendimiento medido en Apple M3 Max (128 GB), MLX 0.32.5, `vae_dtype=float32`, `tile_batch_size=1`:

| Resolución | Escala | Rejilla de mosaicos | Tiempo (M3 Max) | Por mosaico | RAM Metal pico |
|---|---|---|---|---|---|
| 512x512 → 2048x2048 | x4 | 3x3 (9) | 121,54 s | 13,50 s | 16,17 GB |
| 1024x1024 → 2048x2048 | x2 | 3x3 (9) | 117,92 s | 13,10 s | 20,74 GB |
| 1024x1024 → 4096x4096 | x4 | 5x5 (25) | 394,76 s | 15,79 s | 20,74 GB |

No se han publicado resultados de benchmarks estándar de superresolución (por ejemplo PSNR o SSIM frente a datasets de referencia como Set5, Set14 o DIV2K) en la información disponible.

## Requisitos de hardware

- Inferencia exclusivamente sobre Apple Silicon mediante MLX; no hay soporte documentado para GPU NVIDIA, AMD o CPU de otras plataformas con este formato.
- RAM Metal pico medida: 16,17 GB para escalado x4 a partir de 512x512; 20,74 GB para salidas de 2048x2048 y 4096x4096.
- El autor recomienda al menos 24 GB de memoria unificada para la variante 8 bits, si bien ha publicado la medición en un M3 Max de 128 GB.
- Existen variantes alternativas del mismo autor: `bf16` (~10,4 GB, recomendada para 32 GB o más de memoria unificada), `8bit` (~6,7 GB, 24 GB o más) y `4bit` (~4,6 GB, 16 GB o más).
- El despliegue se hace mediante la librería `mlx-kandinsky-imagesr-2`, que expone CLI y API de Python. No se documenta en la información disponible soporte para vLLM, llama.cpp, Ollama ni TGI (no son herramientas de MLX para difusión).
- El consumo de memoria crece con la rejilla de mosaicos: pasar de 3x3 (9 mosaicos) a 5x5 (25 mosaicos) no incrementa la RAM pico en las mediciones publicadas, pero casi triplica el tiempo total.

## Comparativa con modelos similares

| Modelo | Formato / plataforma | Tamaño | Escala | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vanch007/Kandinsky-ImageSR-2.0-mlx-8bit | MLX safetensors, Apple Silicon | 6,74 GB | x2, x4 | MIT | Hugging Face |
| vanch007/Kandinsky-ImageSR-2.0-mlx-bf16 | MLX safetensors, Apple Silicon | ~10,4 GB | x2, x4 | MIT | Hugging Face |
| vanch007/Kandinsky-ImageSR-2.0-mlx-4bit | MLX safetensors, Apple Silicon | ~4,6 GB | x2, x4 | MIT | Hugging Face |
| kandinskylab/Kandinsky-ImageSR-2.0 | PyTorch / Diffusers, GPU genérica | no disponible | x2, x4 | MIT | Hugging Face |

No se dispone en la información proporcionada de comparativas cuantitativas frente a modelos de superresolución de imagen de otras familias (por ejemplo Real-ESRGAN o SwinIR), por lo que no se incluyen cifras de rendimiento comparado.

## Limitaciones y advertencias

- El modelo está diseñado exclusivamente para Apple Silicon y MLX; no puede ejecutarse en GPU NVIDIA ni en CPU sin reescritura.
- El tiempo de inferencia es elevado: escalar 512x512 a 2048x2048 requiere 121,54 s en un M3 Max, y 1024x1024 a 4096x4096 requiere 394,76 s.
- La memoria Metal pico medida es de 16,17 a 20,74 GB, por lo que no cabe en Macs con 16 GB de memoria unificada; en esos equipos habría que usar la variante de 4 bits.
- Aunque el transformer se cuantiza a 8 bits, la paridad numérica con PyTorch es alta pero no exacta; para aplicaciones con requisitos estrictos de fidelidad conviene usar la variante `bf16`.
- El VAE de 16 canales incluido sigue la licencia Apache-2.0 de `black-forest-labs/FLUX.1-schnell`, por lo que conviene verificar el cumplimiento de sus condiciones además de la licencia MIT del conjunto.
- No se han publicado sesgos conocidos ni evaluaciones de calidad subjetiva del modelo base en la información disponible.
- El modelo no es de texto ni de visión general: no genera descripciones, no acepta prompts y no tiene capacidades de razonamiento, código o matemáticas.
- No se dispone de datos de entrenamiento, dataset de evaluación ni límites conocidos de contenido, lo que limita la evaluación de riesgos de sesgo o alucinación visual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanch007/Kandinsky-ImageSR-2.0-mlx-8bit
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Repositorio de inferencia: https://github.com/vanch007/mlx-kandinsky-imagesr-2
- Variante bf16: https://huggingface.co/vanch007/Kandinsky-ImageSR-2.0-mlx-bf16
- Variante 4bit: https://huggingface.co/vanch007/Kandinsky-ImageSR-2.0-mlx-4bit
- Perfil en Hugging Face del autor: https://huggingface.co/vanch007
- Perfil del autor en X: https://x.com/vanchYe
- VAE de referencia FLUX.1-schnell: https://huggingface.co/black-forest-labs/FLUX.1-schnell
