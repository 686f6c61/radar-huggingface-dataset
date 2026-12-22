# Xylolabs/Qwen-Image-2.1-Turbo-GGUF

## Resumen

Qwen-Image-2.1-Turbo-GGUF es una versión cuantizada en formato GGUF del modelo de generación y edición de imágenes Qwen-Image-2.1-Turbo, publicado por Xylolabs. Se trata de un checkpoint acelerado del modelo base de Qwen (7B de parámetros en su transformer de imagen) que genera o edita imágenes en 8 pasos de denoising, con CFG=1 por defecto y caché KV de prefijo que reutiliza el contexto de texto e imagen de referencia entre pasos. El repositorio contiene únicamente el transformer de imagen en GGUF; el codificador de texto (Qwen3-VL-8B-Instruct) y el VAE se descargan por separado.

La relevancia de esta ficha radica en que permite ejecutar un modelo de difusión de alta calidad en hardware de consumo mediante cuantización con imatrix, con métricas de fidelidad publicadas frente al modelo BF16 (error de predicción, LPIPS y PSNR). El modelo está pensado para flujos de trabajo con stable-diffusion.cpp y ComfyUI, y su licencia Qwen Research restringe el uso comercial sin licencia adicional de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión para generación de imagen (7B en el transformer de imagen) |
| Parametros totales | 7.115.124.736 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q8_0, Q5_K_M, Q4_K_M (con imatrix) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Qwen Research License Agreement (uso no comercial; uso comercial requiere licencia aparte de Qwen) |
| Formato de pesos | GGUF (safetensors para VAE y codificador de texto) |

## Arquitectura y entrenamiento

El modelo es un transformer de difusión de 7B de parámetros para generación y edición de imágenes, derivado de Qwen-Image-2.1 y acelerado en un checkpoint "Turbo" entrenado para 8 pasos de denoising. La generación utiliza CFG=1 por defecto y una caché KV de prefijo que reutiliza el contexto de texto y de imagen de referencia a lo largo de los pasos de denoising, lo que reduce el coste computacional por paso. El checkpoint incluye su programación de muestreo recomendada (sigmas `qwen-image-2.1-turbo`), de modo que no es necesario configurar manualmente el scheduler.

Los pesos de este repositorio han sido convertidos a GGUF por Xylolabs, fusionando el `gate_layer` y el `proj` de cada bloque en un único tensor antes de cuantizar con imatrix. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en la información proporcionada. El modelo se carga en Diffusers mediante `QwenImage21Pipeline` (requiere Diffusers con soporte de sigmas configuradas en el pipeline, añadido en el PR #14950) o se ejecuta con stable-diffusion.cpp.

## Capacidades

- Generación de texto a imagen (text-to-image) en 8 pasos de denoising con CFG=1.
- Edición de imágenes (image-editing) usando imagen de referencia como contexto.
- Soporte de múltiples relaciones de aspecto (el benchmark interno evalúa cuatro aspect ratios).
- Generación en inglés y chino.
- Integración con stable-diffusion.cpp mediante `sd-cli` y con ComfyUI.
- Caché KV de prefijo para reutilizar contexto de texto e imagen entre pasos.
- No se menciona soporte de tool calling, agentes, visión, audio ni modo de razonamiento en la información disponible.

## Casos de uso

- Generación de ilustraciones en local para prototipado rápido: con Q4_K_M (4,20 GB) el modelo cabe en GPUs de consumo y permite iterar sobre prompts en 8 pasos, adecuado para diseñadores que necesitan borradores sin depender de servicios en la nube.
- Edición de imágenes con referencia: el modelo acepta una imagen de referencia como contexto, lo que permite tareas de edición guiada (cambios de estilo, composición o fondo) en flujos de trabajo con ComfyUI.
- Automatización de assets para documentación técnica: generación de diagramas, pósters o ilustraciones de apoyo en inglés y chino con una ventana de pasos reducida que acelera la producción por lotes.
- Investigación en cuantización de modelos de difusión: los archivos Q8_0, Q5_K_M y Q4_K_M con métricas de error de predicción, LPIPS y PSNR publicadas permiten estudiar el impacto de la cuantización en la fidelidad de la generación.
- Despliegue en entornos con recursos limitados: la versión Q4_K_M (4,20 GB) y Q5_K_M (5,39 GB) permiten ejecutar el transformer en GPUs consumer, con el codificador de texto Qwen3-VL-8B-Instruct y el VAE como descargas separadas.
- Evaluación comparativa de publishers de GGUF: el repositorio incluye BENCHMARKS.md y accuracy-by-size.csv con métricas de otros publishers, útil para seleccionar la cuantización adecuada según el presupuesto de VRAM.

## Benchmarks y rendimiento

Los datos publicados comparan cada cuantización con el modelo BF16 usando 16 prompts, el mismo ruido inicial y cuatro relaciones de aspecto. El error de predicción mide la distancia de un paso de denoising respecto a BF16 partiendo del mismo latente; LPIPS y PSNR comparan las imágenes finales.

| Cuantizacion | Tamano | Error de prediccion | LPIPS | PSNR |
|---|---:|---:|---:|---:|
| Xylolabs Q8_0 | 7,61 GB | 0,8% | 0,014 | 35,3 dB |
| Xylolabs Q5_K_M | 5,39 GB | 1,5% | 0,043 | 29,9 dB |
| Xylolabs Q4_K_M | 4,20 GB | 3,1% | 0,118 | 23,8 dB |

El autor advierte que, con 16 imágenes, LPIPS y PSNR son demasiado ruidosos para ordenar archivos de tamaño similar. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al tratarse de un modelo de generación de imagen.

## Requisitos de hardware

- VRAM estimada para el transformer de imagen: aproximadamente 4,2 GB (Q4_K_M), 5,4 GB (Q5_K_M) y 7,6 GB (Q8_0), a lo que hay que sumar el codificador de texto Qwen3-VL-8B-Instruct (en Q4_K_M) y el VAE en bf16.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; por tamaño de pesos, el transformer Q4_K_M cabe en GPUs consumer de 8 GB o más, mientras que Q8_0 requiere alrededor de 8 GB solo para el transformer.
- Cabe en GPU consumer: sí, en el caso de Q4_K_M y Q5_K_M, siempre que se sume la memoria del codificador de texto y el VAE.
- Opciones de despliegue: stable-diffusion.cpp (`sd-cli`), ComfyUI y Diffusers (`QwenImage21Pipeline`, con pesos en safetensors del modelo base).
- Latencia y throughput estimados: no disponibles; el modelo está entrenado para 8 pasos de denoising con CFG=1, lo que reduce el número de pasos frente a modelos de difusión convencionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Turbo-GGUF (este) | 7,1B (transformer) | No disponible | Error de prediccion 0,8-3,1% frente a BF16 | Qwen Research (no comercial) | GGUF en Hugging Face |
| Qwen-Image-2.1-Turbo (BF16) | 7B | No disponible | Referencia BF16 | Qwen Research (no comercial) | safetensors en Hugging Face |
| Qwen-Image-2.1 | No disponible | No disponible | No disponible | No disponible | Hugging Face, ModelScope |

No se dispone de datos de otros modelos de generación de imagen comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia Qwen Research: solo permite uso no comercial; el uso comercial requiere una licencia separada de Qwen.
- El repositorio contiene únicamente el transformer de imagen en GGUF; el codificador de texto y el VAE deben descargarse por separado, lo que complica el despliegue.
- Idiomas limitados a inglés y chino; no se garantiza calidad en otros idiomas.
- La cuantización Q4_K_M introduce un error de predicción del 3,1% y un PSNR de 23,8 dB frente a BF16, con posible pérdida de detalle en imágenes finales.
- Las métricas LPIPS y PSNR se basan en 16 imágenes y el propio autor indica que son demasiado ruidosas para ordenar archivos de tamaño similar.
- Riesgo de alucinación visual y sesgos inherentes al dataset de entrenamiento del modelo base: no disponibles en la información proporcionada.
- Requiere Diffusers con soporte de sigmas configuradas en el pipeline (PR #14950) o stable-diffusion.cpp actualizado.
- No se especifican limitaciones de longitud de contexto ni de resolución máxima en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen-Image-2.1-Turbo-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Modelo Qwen-Image-2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- GitHub de Qwen-Image-2.1: https://github.com/QwenLM/Qwen-Image-2.1
- Blog de Qwen-Image-2.1: https://qwen.ai/blog?id=qwen-image-2.1
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
- ModelScope: https://modelscope.cn/models/Qwen/Qwen-Image-2.1-Turbo
- Diffusers PR #14950: https://github.com/huggingface/diffusers/pull/14950
- Discord de Qwen: https://discord.gg/BEYSk3pkSu
