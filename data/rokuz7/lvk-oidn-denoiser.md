# rokuz7/lvk-oidn-denoiser

## Resumen

El modelo `lvk-oidn-denoiser` es un denoiser de imágenes para renderizado por path tracing en tiempo real, desarrollado por el usuario rokuz7. Se trata de un fine-tuning de la red U-Net `rt_hdr_alb_nrm` del proyecto Intel Open Image Denoise (OIDN) 2.5.1, adaptada específicamente a fotogramas de path tracing con una sola muestra por píxel (1 spp) generados por el motor LightweightVK, en concreto la escena `ARM_005_NeuralPathTracing`. El modelo se ha cuantizado a int8 para su despliegue eficiente en GPU.

La relevancia del modelo radica en su orientación a producción gráfica en tiempo real: opera a resolución de renderizado, por delante de un upscaler temporal, y ofrece pesos en fp16 e int8 junto con grafos TOSA precompilados para resoluciones concretas. Esto lo hace útil en pipelines de renderizado que necesitan reducir el ruido de muestras escasas sin penalizar el coste computacional.

El repositorio tiene un tamaño de 0.0 GB según los metadatos de Hugging Face, sin descargas ni likes registrados. No se dispone de información sobre arquitectura de lenguaje, parámetros de un transformer ni contexto, ya que se trata de un modelo de visión para denoising, no de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net (red `rt_hdr_alb_nrm` de Intel OIDN 2.5.1), fine-tuned |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp16, int8 (con biases int32 y multiplicadores de reescalado por canal) |
| Idiomas soportados | no aplica |
| Licencia | Apache-2.0 |
| Formato de pesos | `.tza` (fp16), `.qtza` (int8), `.scales` (escalas de activación), `.vgf` (grafo TOSA) |

## Arquitectura y entrenamiento

El modelo es una U-Net convolucional derivada de la red `rt_hdr_alb_nrm` de Intel Open Image Denoise 2.5.1. La entrada tiene forma `[1, H, W, 9]`: color en la función de transferencia perceptual de OIDN tras autoexposición, albedo y normal mapeada a `[0, 1]`, con `H` y `W` múltiplos de 16. La salida es `[1, H, W, 3]` en la misma función de transferencia. El fine-tuning se realizó sobre fotogramas de path tracing de LightweightVK con 1 muestra por píxel, usando el dataset `rokuz7/lvk-oidn-denoiser-data`.

La cuantización a int8 emplea activaciones con zero point -128 (entrada escalada por 255), pesos por canal de salida, `RESCALE` de TOSA con `scale32` y redondeo único, y salida int16 con escala 2^-14. Se aplicó entrenamiento consciente de cuantización (quantization-aware training) para generar `oidn-q8.tza` antes de la conversión final a int8. Los detalles completos del procedimiento se documentan en el archivo `RUNBOOK.md` del repositorio.

## Capacidades

- Denoising de imágenes renderizadas por path tracing con 1 muestra por píxel.
- Operación a resolución de renderizado, integrable por delante de un upscaler temporal.
- Procesamiento de color, albedo y normales como entradas auxiliares (9 canales).
- Inferencia en fp16 e int8, con grafos TOSA precompilados para resolución 960x608.
- Despliegue sobre Vulkan mediante grafos TOSA.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Renderizado en tiempo real de videojuegos: el modelo elimina el ruido de fotogramas con 1 spp antes del upscaler temporal, permitiendo mantener tasas de fotogramas altas con menor coste de muestreo.
- Previsualización interactiva en herramientas de autoría 3D: denoising a resolución de renderizado para vistas previas con calidad aceptable en GPUs de consumo.
- Pipelines de renderizado offline acelerado: reducir el número de muestras por píxel necesarias y aplicar el denoiser int8 para acortar tiempos de render sin pérdida significativa de PSNR (32.57 dB frente a 32.09 dB de OIDN 2.5.1 en la comparativa publicada).
- Integración en motores basados en Vulkan: los grafos TOSA `.vgf` permiten desplegar el modelo directamente en la pila gráfica de LightweightVK.
- Prototipado de investigación en denoising neuronal: el repositorio incluye pesos fp16 e int8 y el dataset de entrenamiento, lo que facilita reproducir y extender el fine-tuning.
- Despliegue en hardware con aceleración int8: la variante cuantizada reduce el tiempo de inferencia a 1.05 ms en RTX 4090 frente a 1.54 ms en fp16 para 960x600, adecuado para presupuestos de frame ajustados.

## Benchmarks y rendimiento

Resultados publicados en la model card para 960x600 sobre la escena Bistro, comparados contra 4096 muestras por píxel:

| Modelo | PSNR (dB) | RTX 4090 (ms) |
|---|---|---|
| OIDN 2.5.1 | 32.09 | no disponible |
| fp16 | 32.82 | 1.54 |
| int8 | 32.57 | 1.05 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: RTX 4090 (medición publicada); el uso de grafos TOSA y Vulkan sugiere compatibilidad con GPUs que soporten dichos grafos, si bien no se detallan otros modelos.
- Cabe en GPU de consumo: sí, al menos en RTX 4090 según las mediciones; no se confirma para otras GPUs de consumo.
- Opciones de despliegue: grafos TOSA (`.vgf`) sobre Vulkan mediante LightweightVK; no se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 1.54 ms (fp16) y 1.05 ms (int8) por fotograma a 960x600 en RTX 4090.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | PSNR (dB) | Latencia RTX 4090 | Licencia |
|---|---|---|---|---|---|
| lvk-oidn-denoiser (fp16) | U-Net fine-tuned | 9 canales | 32.82 | 1.54 ms | Apache-2.0 |
| lvk-oidn-denoiser (int8) | U-Net fine-tuned | 9 canales | 32.57 | 1.05 ms | Apache-2.0 |
| Intel OIDN 2.5.1 | U-Net original | 9 canales | 32.09 | no disponible | Apache-2.0 |

No se dispone de información sobre otros denoisers neuronales comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El fine-tuning está orientado a fotogramas de LightweightVK con 1 spp; su comportamiento en otros motores o distribuciones de ruido no está documentado.
- Los grafos TOSA publicados están compilados para resolución 960x608; otras resoluciones requieren recompilación.
- La entrada exige dimensiones múltiplos de 16 y el formato de 9 canales específico (color tras autoexposición, albedo, normal).
- La cuantización int8 introduce una pérdida de PSNR de 0.25 dB respecto a fp16 (32.57 frente a 32.82).
- No hay información sobre sesgos, alucinaciones o limitaciones idiomáticas, al no ser un modelo generativo de lenguaje.
- Licencia Apache-2.0 permite uso comercial; los pesos derivan de Intel OIDN (Apache-2.0) y los datos de entrenamiento de la escena Amazon Lumberyard Bistro (CC BY 4.0), cuyas condiciones de atribución deben respetarse.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rokuz7/lvk-oidn-denoiser
- Dataset de entrenamiento: https://huggingface.co/datasets/rokuz7/lvk-oidn-denoiser-data
- Intel Open Image Denoise: https://github.com/RenderKit/oidn
- LightweightVK: https://github.com/corporateshark/lightweightvk
- Runbook de entrenamiento: RUNBOOK.md (incluido en el repositorio del modelo)
