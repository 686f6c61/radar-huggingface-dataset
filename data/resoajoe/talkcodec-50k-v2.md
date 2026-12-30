# resoajoe/talkcodec-50k-v2

## Resumen

talkcodec-50k-v2 es un códec neuronal de vídeo orientado específicamente a secuencias de cabezas parlantes (talking-head), desarrollado por el usuario resoajoe y publicado en Hugging Face bajo licencia MIT. No es un modelo de lenguaje, sino una pareja encoder-decoder en ONNX que comprime cada fotograma en un payload de tokens de 64 bytes (int8), lo que equivale a 26,28 kbps a 30 fps en bruto y 49,51 kbps cuando se añade la capa de cifrado extremo a extremo `resoa-sframe` con procedencia Merkle. Su objetivo es permitir vídeo de muy bajo bitrate en contextos de videollamada web (WebRTC, etiqueta 4kchat) sin recurrir a codecs tradicionales como H.264 o AV1.

La versión v2 es una actualización arquitectónica de `talkcodec-50k` (v1) que mantiene el mismo formato de tokens y bitrate, pero añade pérdida de equivarianza de keypoints, una pirámide de características deformadas multiescala con máscara de oclusión aprendida y una pérdida perceptual basada en un ResNet18 congelado combinada con SSIM y L1. Según la model card, la mejora de PSNR inter-frame es marginal: pasa de 22,61 dB a 22,64 dB sobre 24 sujetos no vistos a 128×128.

Es relevante ahora porque propone un enfoque de compresión semántica específica de dominio (caras parlantes) con latencias de decodificación de 9,44 ms en GPU y 58,0 ms en CPU, aunque se trata de un prototipo de investigación entrenado sobre caras sintéticas derivadas de CelebA y no sobre vídeo webcam real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder neuronal de compresión de vídeo con pirámide de características deformadas multiescala (128/64/32), 10 keypoints 2D con jacobianos locales 2×2, máscara de oclusión aprendida y skip residual RGB |
| Parametros totales | 432.409 en total (encoder: 79.250; decoder: 353.159) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica; procesa fotogramas de 128×128 a 30 fps) |
| Tipos de cuantizacion | Tokens int8 de 64 bytes por fotograma; pesos exportados a ONNX (tamaño encoder 319,11 KB, decoder 1497,75 KB) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo sigue un esquema de códec neuronal con un encoder que comprime cada fotograma en 64 bytes de tokens int8 y un decoder que reconstruye la imagen a partir de esos tokens y de un keyframe cada 3 segundos. La arquitectura incorpora tres componentes diferenciados: una pérdida de equivarianza de keypoints supervisada de forma no supervisada con 10 puntos 2D y sus jacobianos locales 2×2 para seguir la geometría facial real; una pirámide de características deformadas a tres escalas (128, 64 y 32) con un skip residual RGB y una máscara de oclusión aprendida; y una pérdida de entrenamiento compuesta por un ResNet18 congelado como extractor perceptual, más SSIM y L1.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO, algo esperable en un códec. La model card sí indica que el entrenamiento y la evaluación se realizaron sobre caras sintéticas derivadas de CelebA con warps de pose de cabeza y de boca/expresión, a resolución 128×128. La inferencia se exporta a ONNX con una diferencia máxima de paridad de 1,00e-04.

## Capacidades

- Compresión y reconstrucción de vídeo de cabezas parlantes a 128×128 y 30 fps.
- Codificación en un payload de 64 bytes por fotograma (int8), equivalente a 26,28 kbps en bruto.
- Integración con la capa `resoa-sframe` para cifrado extremo a extremo con PQ y procedencia Merkle de 32 bytes, que eleva el bitrate a 49,51 kbps.
- Uso de keyframes cada 3 segundos para limitar la deriva de la reconstrucción.
- Seguimiento de geometría facial mediante 10 keypoints 2D con jacobianos locales.
- Reconstrucción con máscara de oclusión aprendida y skip residual RGB.
- Inferencia en GPU y CPU con latencias de decodificación de 9,44 ms y 58,0 ms respectivamente.
- No soporta generación de texto, tool calling, agentes, capacidades multilingües ni visión general fuera del dominio de talking-head.

## Casos de uso

- Videollamadas de muy bajo ancho de banda: el códec reduce la transmisión a 26,28 kbps en bruto, lo que lo hace apto para conexiones móviles degradadas donde H.264 ultrafast zerolatency necesita 56,22 kbps para un PSNR superior (28,45 dB frente a 22,64 dB).
- Integración en clientes WebRTC con etiqueta 4kchat: el soporte de `resoa-sframe` con PQ E2EE y procedencia Merkle permite cifrado extremo a extremo y verificación de integridad de cada fotograma en 32 bytes adicionales.
- Avatares y agentes conversacionales con renderizado remoto: al decodificar en 9,44 ms en GPU, el decoder puede reconstruir la cara del interlocutor en tiempo real junto con la lógica de diálogo.
- Telepresencia en entornos con cómputo limitado: la decodificación en CPU a 58,0 ms por fotograma permite desplegar el decoder en dispositivos sin GPU dedicada.
- Investigación en compresión semántica de dominio específico: el modelo sirve como baseline reproducible con benchmarks sobre 24 sujetos no vistos y comparación directa contra `libx264`.
- Prototipado de pipelines de compresión neuronal con keyframes periódicos y cuantización int8: la exportación a ONNX con paridad de 1,00e-04 facilita la integración en motores de inferencia estándar.
- Evaluación de técnicas de equivarianza de keypoints en códecs neuronales: los 10 keypoints con jacobianos locales permiten estudiar el efecto de restricciones geométricas en la reconstrucción facial.

## Benchmarks y rendimiento

Resultados sobre 24 sujetos estrictamente no vistos con secuencias de 30 fotogramas a 128×128 y 30 fps:

| Codec | Bitrate a 30 fps | PSNR inter-frame | SSIM | Latencia de decodificación |
|---|---:|---:|---:|---:|
| talkcodec-50k-v2 (tokens en bruto + keyframe cada 3 s) | 26,28 kbps | 22,64 dB (+0,03 dB frente a v1) | 0,6933 | 9,44 ms GPU / 58,0 ms CPU |
| talkcodec-50k-v2 + `resoa-sframe` PQ E2EE | 49,51 kbps | 22,64 dB | 0,6933 | 9,44 ms GPU |
| talkcodec-50k (v1 baseline) | 26,28 kbps | 22,61 dB | No disponible | 2,22 ms GPU |
| ffmpeg libx264 ultrafast zerolatency | 56,22 kbps | 28,45 dB | No disponible | No disponible |

La mejora de PSNR de v2 frente a v1 es de 0,03 dB, mientras que libx264 obtiene 5,81 dB más de PSNR a más del doble de bitrate. La latencia de decodificación empeora de 2,22 ms a 9,44 ms en GPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos ONNX ocupan 319,11 KB (encoder) y 1497,75 KB (decoder), por lo que el consumo de memoria es mínimo y el cuello de botella es la computación, no el almacenamiento.
- GPU recomendadas: la model card solo reporta latencias sobre GPU sin especificar modelo; no se indican GPU concretas.
- Compatibilidad con GPU de consumo: por el tamaño reducido de los modelos ONNX es razonable esperar que quepa en cualquier GPU de consumo, aunque no hay confirmación en la información disponible.
- Opciones de despliegue: inferencia mediante runtime ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un códec.
- Latencia y throughput: 9,44 ms por fotograma en GPU y 58,0 ms en CPU para el decoder; a 30 fps el presupuesto por fotograma es de 33,3 ms, por lo que la decodificación en CPU no alcanza tiempo real.

## Comparativa con modelos similares

| Modelo | Tipo | Bitrate | PSNR | Latencia | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| talkcodec-50k-v2 | Códec neuronal ONNX de talking-head | 26,28 kbps (49,51 kbps con `resoa-sframe`) | 22,64 dB | 9,44 ms GPU / 58,0 ms CPU | MIT | Hugging Face |
| talkcodec-50k (v1) | Códec neuronal ONNX de talking-head | 26,28 kbps | 22,61 dB | 2,22 ms GPU | MIT | Hugging Face |
| ffmpeg libx264 ultrafast zerolatency | Códec de vídeo clásico | 56,22 kbps | 28,45 dB | No disponible | GPL/LGPL según build | Ampliamente disponible |

No se han identificado en la información disponible otros códecs neuronales de talking-head comparables (por ejemplo, basados en VoxCeleb2) con datos públicos de comparación.

## Limitaciones y advertencias

- Dominio de prototipo: entrenado y evaluado con caras sintéticas derivadas de CelebA a 128×128, no con vídeo webcam real de varios minutos (como VoxCeleb2), lo que limita su generalización.
- La política del autor recomienda degradar a H.264 o AV1 en escenas que no sean talking-head: compartición de pantalla, múltiples caras, oclusiones por manos o cortes rápidos de escena.
- La mejora de calidad frente a v1 es mínima (0,03 dB de PSNR) a cambio de un aumento de la latencia de decodificación de 2,22 ms a 9,44 ms.
- El PSNR de 22,64 dB está 5,81 dB por debajo de libx264 ultrafast zerolatency (28,45 dB), aunque a menos de la mitad de bitrate.
- La decodificación en CPU (58,0 ms por fotograma) no cumple el presupuesto de 33,3 ms necesario para 30 fps en tiempo real.
- No hay información sobre sesgos demográficos, ya que el modelo no es generativo de contenido semántico, pero el entrenamiento sobre CelebA puede heredar sesgos de representación de ese dataset.
- No se documentan idiomas ni capacidades multilingües porque no aplica.
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas, pero la ausencia de validación en vídeo real desaconseja su uso en producción sin evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/resoajoe/talkcodec-50k-v2
- Versión anterior: https://huggingface.co/resoajoe/talkcodec-50k
