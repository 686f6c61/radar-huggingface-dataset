# Xylolabs/Kandinsky-ImageSR-2.0-NVFP4

## Resumen
Kandinsky-ImageSR-2.0-NVFP4 es una cuantizacion NVFP4 de 4 bits del modelo de superresolucion Kandinsky-ImageSR-2.0, desarrollado originalmente por KandinskyLab y empaquetado por Xylolabs. El modelo resuelve la mejora de resolucion nativa (x1) y el reescalado x2/x4 de imagenes mediante un transformer de difusion (DiT) con 2.238 millones de parametros. Esta version concreta usa el formato `nvfp4-pack-quantized` de la libreria `compressed-tensors`, con pesos empaquetados en `uint8`, escalas en `float8_e4m3fn` con group size 16 y escalas globales en `float32`.

La relevancia de esta build radica en la reduccion de tamano: pasa de los aproximadamente 7,39 GiB del transformer en BF16 a 2,278 GB en disco, manteniendo los 26 pasos de tiempo precalculados (timesteps "baked") para las tres escalas (x1, x2, x4). Es una opcion orientada a entornos con memoria limitada o aceleradores que soportan NVFP4, aunque con una perdida de calidad medible frente a las versiones de 8 bits.

El modelo base emplea acondicionamiento de texto cero precalculado y modulacion visual, por lo que no requiere un codificador de texto en tiempo de inferencia. La licencia es MIT y se distribuye en formato safetensors para la libreria diffusers.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) para superresolucion, con 26 timesteps precalculados |
| Parametros totales | 2.238.631.576 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4-W4A16 (pesos 4 bits, activaciones 16 bits); formato `nvfp4-pack-quantized`, group size 16 |
| Idiomas soportados | No disponible (modelo de imagen, sin entrada de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (empaquetado `compressed-tensors`) |

## Arquitectura y entrenamiento
El modelo base es un transformer de difusion (DiT) disenado para superresolucion de imagenes. Incorpora acondicionamiento de texto cero precalculado y modulacion visual para 26 pasos de tiempo, lo que elimina la necesidad de un codificador de texto durante la inferencia. El transformer en BF16 ocupa 7,39 GiB en disco. La build NVFP4 aplica cuantizacion de pesos a 4 bits mediante Full-Hessian Block-OBS y Schur-CD, con escalas por grupo de 16 elementos, manteniendo las activaciones en 16 bits (W4A16).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que el modelo es de imagen y la model card no detalla el proceso de entrenamiento del modelo base. La innovacion tecnica destacable de esta build es la preservacion de los 26 timesteps "baked" en las tres escalas (x1, x2, x4) tras la cuantizacion, junto con el uso del formato estandar `compressed-tensors` para su integracion en diffusers.

## Capacidades
- Superresolucion de imagenes a resolucion nativa (x1) sin reescalado.
- Reescalado x2 y x4 de imagenes de entrada.
- Generacion image-to-image mediante pipeline `KandinskyImageSRPipeline` de diffusers.
- Inferencia sin codificador de texto (acondicionamiento cero precalculado).
- Soporte de los 26 timesteps precalculados en las tres escalas.
- Compatibilidad con el ecosistema `compressed-tensors` y diffusers.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente visual).

## Casos de uso
- Restauracion de fotografias antiguas o de baja resolucion: el modelo puede aplicar x2 o x4 para recuperar detalle en imagenes historicas o escaneos, aprovechando los timesteps precalculados para una inferencia estable.
- Mejora de imagenes medicas o satelitales: el reescalado x2 permite aumentar la resolucion de capturas sin requerir el modelo en BF16, reduciendo el consumo de VRAM en estaciones de trabajo con GPUs de gama media.
- Preprocesado en pipelines de vision por computador: se puede integrar como paso previo para aumentar la resolucion de imagenes antes de tareas de deteccion o segmentacion, gracias a su formato diffusers.
- Upscaling en produccion web: el tamano de 2,278 GB y la cuantizacion W4A16 permiten desplegar el modelo en servidores con GPUs consumer para generar versiones de alta resolucion de imagenes subidas por usuarios.
- Restauracion de contenido audiovisual: el modo x1 permite mejorar la resolucion nativa de fotogramas sin reescalado, util en procesos de remasterizacion.
- Prototipado e investigacion: al estar en formato `compressed-tensors` estandar, sirve para evaluar el impacto de NVFP4 en tareas de superresolucion frente a BF16 o GGUF, con metricas de PSNR y SSIM ya publicadas.

## Benchmarks y rendimiento
La model card incluye una tabla comparativa de la familia Xylolabs con metricas de calidad. Los resultados de la build NVFP4-W4A16 son los siguientes:

| Metrica | NVFP4-W4A16 |
|---|---|
| DiT MSE | 0.027288 |
| Cosine | 0.995242 |
| PSNR (dB) | 32.41 |
| SSIM | 0.96370 |
| LPIPS | 0.01202 |

Comparativa con otras builds de la misma familia:

| Build | Formato | Tamano (GB) | PSNR (dB) | SSIM | LPIPS |
|---|---|---:|---:|---:|---:|
| Tensix-bfp8 | Tenstorrent-Tensix | 4.260 | 45.19 | 0.99772 | 0.00077 |
| Q8_0 | GGUF | 4.244 | 45.41 | 0.99787 | 0.00072 |
| MLX-8bit | MLX | 4.244 | 45.35 | 0.99780 | 0.00075 |
| Q6_K | GGUF | 3.296 | 41.43 | 0.99460 | 0.00184 |
| Q5_K_M | GGUF | 2.774 | 37.66 | 0.98777 | 0.00419 |
| Q4_K_M | GGUF | 2.283 | 33.41 | 0.97082 | 0.00973 |
| NVFP4-W4A16 | NVFP4 | 2.278 | 32.41 | 0.96370 | 0.01202 |
| MLX-4bit | MLX | 2.278 | 32.01 | 0.96225 | 0.01246 |
| NVFP4-W4A4 | NVFP4 | 2.278 | 28.18 | 0.91985 | 0.02588 |
| IQ4_XS | GGUF | 2.155 | 32.93 | 0.96778 | 0.01054 |

Los datos completos, graficas y condiciones de medicion estan en `BENCHMARKS.md` y `accuracy-by-size.csv` del repositorio.

## Requisitos de hardware
- VRAM estimada para inferencia: al menos 2,3 GB para los pesos en NVFP4, mas el overhead de activaciones y buffers del pipeline diffusers (estimacion orientativa de 4-6 GB en total, no confirmada en la model card).
- GPU recomendadas: aceleradores con soporte NVFP4 (arquitecturas Blackwell de NVIDIA, como B200 o RTX 50 series); en GPUs sin soporte nativo NVFP4 el formato puede requerir descompresion o no ser compatible.
- Cabe en GPU consumer: si la GPU soporta NVFP4, si; en GPUs Ampere o Ada sin soporte nativo, la compatibilidad no esta garantizada.
- Opciones de despliegue: diffusers con `compressed-tensors`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (son para modelos de texto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Calidad (PSNR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kandinsky-ImageSR-2.0-NVFP4 (esta build) | 2.238 M | No aplica | 32.41 dB | MIT | Hugging Face |
| Kandinsky-ImageSR-2.0-GGUF Q8_0 | 2.238 M | No aplica | 45.41 dB | MIT | Hugging Face |
| Kandinsky-ImageSR-2.0-MLX-8bit | 2.238 M | No aplica | 45.35 dB | MIT | Hugging Face |
| Kandinsky-ImageSR-2.0-GGUF Q4_K_M | 2.238 M | No aplica | 33.41 dB | MIT | Hugging Face |

La build NVFP4-W4A16 ofrece un equilibrio entre tamano (2,278 GB) y calidad (32,41 dB PSNR), ligeramente por debajo de Q4_K_M (33,41 dB) pero con un formato optimizado para aceleradores NVFP4. Las builds de 8 bits mantienen una calidad muy superior (45 dB) a costa de duplicar el tamano.

## Limitaciones y advertencias
- Perdida de calidad frente a BF16 y builds de 8 bits: el PSNR cae de 45,41 dB (Q8_0) a 32,41 dB, con un aumento notable de LPIPS (0,01202 frente a 0,00072).
- Dependencia de hardware: NVFP4 requiere soporte nativo en la GPU; en arquitecturas anteriores puede no ser ejecutable directamente.
- Sin capacidades de texto: no procesa prompts ni instrucciones, solo imagenes.
- Riesgo de artefactos en imagenes con mucho detalle fino debido a la cuantizacion agresiva de pesos a 4 bits.
- Licencia MIT permite uso comercial, pero se recomienda verificar la licencia del modelo base y de los datos de entrenamiento originales.
- La model card no documenta sesgos ni limitaciones especificas del dataset de entrenamiento.
- No se han publicado datos de latencia ni throughput, lo que dificulta estimar costes de produccion.

## Enlaces
- Hugging Face (esta build): https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-NVFP4
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Demo: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Repositorio GitHub: https://github.com/kandinskylab/kandinsky-image-sr
- Web de KandinskyLab: https://kandinskylab.ai/
- Build GGUF: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- Build INT8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot
- Builds de la familia Xylolabs: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix, https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-GGUF, https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit, https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-6bit, https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-4bit
