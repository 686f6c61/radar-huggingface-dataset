# rawanai966/BigVGAN-v2-44khz-128band-512x-ONNX

## Resumen

BigVGAN v2 44 kHz 128-band 512x ONNX es una exportación a formato ONNX del vocoder neuronal BigVGAN v2 de NVIDIA, en su variante de generador capada a 128 bandas de mel y factor de sobremuestreo 512x. El modelo original fue desarrollado por investigadores de NVIDIA (Sang-gil Lee, Wei Ping, Boris Ginsburg, Bryan Catanzaro y Sungroh Yoon) y presentado en el artículo "BigVGAN: A Universal Neural Vocoder with Large-Scale Training" (arXiv:2206.04658). Su función es convertir un espectrograma log-mel de 128 bandas en una forma de onda de audio a 44,1 kHz, actuando como etapa final de cualquier pipeline de síntesis de voz o generación de audio.

La relevancia de esta publicación concreta radica en que el autor (cuenta rawanai966) ha realizado la conversión a ONNX y ha publicado seis grafos distintos: float32 con eje de frames dinámico, float32 con entrada fija de 256 frames, float16 y tres variantes cuantizadas solo en pesos (int8, int4 con escalas agrupadas e int4 por canal). Esto permite desplegar el vocoder en entornos donde no hay PyTorch disponible, incluyendo dispositivos móviles y runtimes de inferencia ligeros. El modelo cuenta con 122,2 millones de parámetros y licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red generativa convolucional (vocoder neuronal BigVGAN v2, generador) |
| Parametros totales | 122.152.752 (122,2 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de espectrograma log-mel de 128 bandas, 256 frames fijos en la mayoría de variantes (2,97 s de audio) |
| Tipos de cuantizacion | float32, float16, int8 weight-only (una escala por canal de salida), int4 weight-only con escalas agrupadas (una escala float16 por cada 32 pesos), int4 weight-only por canal |
| Idiomas soportados | No disponible (modelo de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17) |

## Arquitectura y entrenamiento

BigVGAN v2 es un vocoder neuronal basado en convoluciones con modulación periódica de activaciones (anti-aliased multi-periodicity activation) y filtros anti-aliasing, diseñado para generar audio de alta fidelidad a partir de espectrogramas mel. La variante exportada aquí corresponde al checkpoint `bigvgan_v2_44khz_128band_512x`, que opera sobre espectrogramas de 128 bandas mel y aplica un factor de sobremuestreo de 512x para alcanzar los 44,1 kHz de frecuencia de muestreo. El modelo exportado contiene únicamente el generador; el discriminador y los estados del optimizador del repositorio original son exclusivos de entrenamiento y no forman parte de esta exportación.

La conversión a ONNX se realizó con `torch.onnx` en opset 17, utilizando el exportador legacy sobre CPU con `use_cuda_kernel=False` (el kernel CUDA fusionado no es trazable). Antes de la exportación se plegó el weight norm en los pesos de las convoluciones, de modo que los pesos resultantes son idénticos byte a byte al checkpoint original. Se aplicaron dos parches en el lado del exportador que no alteran la matemática: la reescritura de `F.pad(..., mode="replicate")` como una concatenación explícita de frames repetidos en los bordes, y la conversión del `.expand()` en tiempo de ejecución del filtro anti-aliasing en un búfer estático. Las variantes cuantizadas son weight-only: almacenan los pesos de convolución a 8 o 4 bits y los desempaquetan a float dentro del grafo ONNX antes de cada convolución; las activaciones permanecen en float.

## Capacidades

- Generación de audio a 44,1 kHz a partir de espectrogramas log-mel de 128 bandas.
- Actúa como etapa final (vocoder) en pipelines de text-to-speech (TTS) y de generación de audio.
- Admite entrada de longitud variable en la variante `dynamic` y entrada fija de `(1, 128, 256)` frames (2,97 s de audio) en el resto.
- Ejecución en runtime ONNX (onnxruntime) sin dependencia de PyTorch.
- Variantes cuantizadas para reducir huella de memoria en dispositivos con recursos limitados.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto (es un modelo de audio puro).

## Casos de uso

- Síntesis de voz en pipelines TTS: se sitúa como última etapa de un sistema que produzca espectrogramas log-mel de 128 bandas, convirtiéndolos en audio de 44,1 kHz. La variante float16 mantiene calidad transparente (WER 0.000 frente a float32 y distancia espectral inferior a 1 dB), adecuada para producción en servidor.
- Despliegue en dispositivos móviles: la variante `bigvgan_fp16.onnx` (247 MB) está pensada para telefonía, ya que el vocoder requiere precisión y la variante int8, aunque más pequeña (125 MB), no es la opción por defecto para calidad de audio móvil según el autor.
- Integración en runtimes sin PyTorch: al estar en ONNX (opset 17), puede cargarse en onnxruntime, TensorRT, OpenVINO u otros motores que consuman grafos ONNX, simplificando el despliegue en entornos C++/Rust/Java.
- Aceleradores con formas estáticas: la variante `fixed256` (entrada exacta `(1, 128, 256)`) está pensada para runtimes o aceleradores que exijan formas estáticas, evitando recompilaciones por cambios en la longitud de entrada.
- Evaluación de compromisos tamaño/calidad: las variantes int4 (con escalas agrupadas y por canal) sirven como referencia de tamaño y calidad, no como ruta de despliegue recomendada.
- Prototipado de investigación en generación de audio: permite reproducir resultados de BigVGAN v2 en entornos donde instalar PyTorch y compilar el kernel CUDA fusionado no es viable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor sí reporta métricas cualitativas de fidelidad para las variantes cuantizadas frente a float32:

| Variante | Tamano | Distancia log-mel frente a float32 | WER frente a float32 |
|---|---|---|---|
| `bigvgan_fp16.onnx` | 247 MB | < 1 dB | 0.000 |
| `bigvgan_int8_weightonly.onnx` | 125 MB | 0,27 a 0,61 dB | 0.000 |
| `bigvgan_int4g_weightonly.onnx` | 72 MB | No disponible | No disponible |
| `bigvgan_int4_weightonly.onnx` | No disponible | No disponible | No disponible |

## Requisitos de hardware

- Huella de memoria en disco según variante: 492 MB (float32 dynamic), 491 MB (float32 fixed256), 247 MB (float16), 125 MB (int8 weight-only), 72 MB (int4 weight-only con escalas agrupadas). Tamaño total del repositorio: 2,0 GB.
- VRAM estimada para inferencia: no disponible explícitamente; en la práctica depende del runtime y del grafo elegido, pero las variantes float16 e int8 caben holgadamente en GPUs de consumo actuales.
- GPU recomendadas: no disponible. El export se realizó en CPU con `use_cuda_kernel=False`; el modelo no usa el kernel CUDA fusionado.
- Cabe en GPU de consumo: sí, especialmente las variantes float16 e int8; la variante float32 también es viable en GPUs con varios GB de VRAM.
- Opciones de despliegue: onnxruntime (runtime de referencia del repo), TensorRT u otros motores que acepten ONNX opset 17.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Frecuencia de salida | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BigVGAN v2 44kHz 128-band 512x (original NVIDIA) | 122,2 M | 44,1 kHz | PyTorch (.pt) | MIT | Hugging Face (nvidia/bigvgan_v2_44khz_128band_512x) |
| BigVGAN v2 44kHz 128-band 512x ONNX (esta ficha) | 122,2 M | 44,1 kHz | ONNX (float32, float16, int8, int4) | MIT | Hugging Face (rawanai966) |
| BigVGAN v2 44kHz 128-band 512x PyTorch (rawanai966) | 122,2 M | 44,1 kHz | PyTorch (.pt) | MIT | Hugging Face (rawanai966) |

No se dispone de datos de benchmarks para comparar el rendimiento frente a otros vocoders neuronales (HiFi-GAN, StyleMelGAN, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Es un vocoder, no un modelo de texto: no genera texto ni espectrogramas; requiere que otro modelo produzca la entrada log-mel de 128 bandas.
- La variante `fixed256` (y las derivadas float16, int8, int4) impone exactamente 256 frames de entrada (2,97 s de audio); no admite audio más largo en una sola llamada sin recortar o usar la variante `dynamic`.
- Las variantes int4 solo se ofrecen como referencia de tamaño y calidad; el propio autor advierte de que deben tratarse con cautela antes de considerarlas una ruta de despliegue.
- La cuantización es weight-only: las activaciones permanecen en float y el grafo debe materializar pesos float antes de cada convolución, por lo que parte de la ganancia de tamaño no se traduce necesariamente en ganancia equivalente de memoria en tiempo de ejecución.
- No se incluyen el discriminador ni los estados del optimizador del repositorio original; el modelo no es directamente reentrenable sin recuperar esos ficheros (véase `TRAINABLE.txt` en el repositorio PyTorch del mismo autor).
- El export se realizó sin el kernel CUDA fusionado (`use_cuda_kernel=False`), por lo que no se garantiza el rendimiento del kernel optimizado de NVIDIA en inferencia.
- El modelo no soporta tool calling, agentes ni razonamiento multietapa; su única capacidad es la generación de audio a partir de espectrogramas.
- Licencia MIT permisiva: permite redistribución y uso comercial siempre que se conserve el aviso de copyright de NVIDIA.
- Sesgos y riesgo de alucinación no aplicables en el sentido habitual de modelos de lenguaje; la calidad del audio depende íntegramente de la calidad del espectrograma de entrada.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/rawanai966/BigVGAN-v2-44khz-128band-512x-ONNX
- Repositorio PyTorch del mismo autor: https://huggingface.co/rawanai966/BigVGAN-v2-44khz-128band-512x-PyTorch
- Modelo original de NVIDIA: https://huggingface.co/nvidia/bigvgan_v2_44khz_128band_512x
- Repositorio de código fuente (NVIDIA): https://github.com/NVIDIA/BigVGAN
- Artículo (arXiv): https://arxiv.org/abs/2206.04658
- Licencia MIT (texto en el repo de NVIDIA): https://github.com/NVIDIA/BigVGAN/blob/main/LICENSE
