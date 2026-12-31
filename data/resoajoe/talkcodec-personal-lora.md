# resoajoe/talkcodec-personal-lora

## Resumen

`resoajoe/talkcodec-personal-lora` es un adaptador de códec de vídeo orientado a vídeo-llamada de hablantes concretos (talking-head), publicado por el usuario `resoajoe` bajo licencia MIT y distribuido en formato ONNX. Su propuesta es un códec personalizado por interlocutor: a partir de un clip de onboarding de 8 segundos se entrenan un codificador y un decodificador específicos para esa persona, lo que permite transmitir frames a 32 bytes por frame, es decir, 7,68 kbps a 30 fps, por debajo del umbral de 10 kbps.

La relevancia del modelo reside en el enfoque de "códec personal" y no genérico: el autor reporta que, adaptando un codificador mínimo y un decodificador con warp y residuo sobre un cuello de botella int8 de 28 bytes con STE, alcanza 30,99 dB de PSNR y 0,9131 de SSIM en sujetos no vistos, frente a 18,35 dB del códec genérico `talkcodec-50k-v2` a doble bitrate y 22,09 dB de `ffmpeg libx264` a 28,5 kbps.

El repositorio de Hugging Face es muy reciente (creado el 31 de diciembre de 2026), tiene 0 descargas y 0 likes, y el tamaño de repo reportado es 0,0 GB, aunque la model card cita un bundle ONNX de 1,47 MB (0,43 MB de codificador y 1,04 MB de decodificador, aproximadamente 0,73 MB en FP16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de códec neuronal de vídeo (codificador específico de hablante + decodificador con warp y residuo) en ONNX; la arquitectura base del modelo subyacente no está detallada |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No aplica (modelo de vídeo); ventana de onboarding de 240 frames a 128×128 y evaluación sobre 30 frames futuros |
| Tipos de cuantizacion | Cuantización int8 del cuello de botella (28 bytes, cuantización con STE); bundle distribuido en FP16/ONNX (~0,73 MB) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El sistema combina un codificador mínimo específico del hablante con un decodificador que aplica warp y residuo, ambos adaptados conjuntamente a partir de un clip de onboardings de 8 segundos (240 frames de 128×128). La información de la model card indica que la adaptación se realizó en 63,3 segundos sobre una GPU T4 y que el resultado se exporta a ONNX Runtime con una diferencia máxima absoluta respecto a PyTorch de 4,08e-06 en CPU. El cuello de botella de transmisión se fija en 28 bytes int8 con técnicas de straight-through estimator (STE), lo que suma 32 bytes por frame tras cabeceras y da los 7,68 kbps a 30 fps.

La principal innovación técnica declarada es la adaptación personal del códec: la versión v1 del enfoque reutilizaba keypoints congelados externos del modelo `talkcodec-50k-v2` y se quedaba en 16,22 dB, mientras que la v2 adapta conjuntamente codificador y decodificador y salta a 30,99 dB (+14,77 dB). El autor no detalla el volumen de tokens de entrenamiento (al tratarse de vídeo, no de texto), la composición exacta del conjunto de datos ni si hubo etapas de refuerzo; los datos de evaluación proceden de 5 sujetos CelebA no vistos (índices 1801–1805) con trayectorias sintéticas de pose de cabeza, boca y parpadeo.

## Capacidades

- Codificación y decodificación de vídeo talking-head a bitrate ultrabajo (7,68 kbps a 30 fps, 32 bytes por frame).
- Adaptación rápida por interlocutor a partir de un clip de onboarding de 8 segundos, con un bundle de 1,47 MB (~0,73 MB en FP16).
- Reconstrucción de frames de 128×128 con calidad de 30,99 dB de PSNR y 0,9131 de SSIM en sujetos no vistos.
- Inferencia en CPU a 16,9 ms por frame (equivalente a 59 fps sobre la configuración evaluada, por encima de los 30 fps objetivo).
- Inferencia en ONNX Runtime, con paridad numérica frente a PyTorch (diferencia máxima absoluta de 4,08e-06).
- Soporte de tool calling, function calling, razonamiento multi-paso, texto, visión estándar o audio: no disponible; el modelo es un códec de vídeo, no un modelo de lenguaje.
- Capacidad multilingüe: no disponible.

## Casos de uso

- Vídeollamada de baja banda ancha entre interlocutores habituales: en aplicaciones tipo 4kChat donde se llama repetidamente a las mismas 5–20 personas, el bundle de 1,47 MB se transmite una vez y después los frames en directo consumen 32 bytes cada uno, lo que permite mantener vídeo a 7,68 kbps sobre redes móviles degradadas.
- Ahorro de ancho de banda en flotas de dispositivos con cuota de datos: la combinación de bitrate inferior a 10 kbps y decodificación en CPU (16,9 ms por frame) permite vídeo en equipos sin GPU dedicada.
- Comunicación de campo con enlace satelital limitado: el bitrate constante de 28 bytes por frame reduce la huella respecto a H.264 zerolatency (28,5–44,8 kbps en la comparativa del autor).
- Telemedicina o seguimiento visual de pacientes recurrentes: al adaptar el códec a un hablante concreto, las consultas periódicas reutilizan el mismo bundle y mantienen la calidad sin renegociar codecs genéricos.
- Integración en pipelines basados en ONNX Runtime: la paridad de 4,08e-06 con PyTorch permite desplegar el mismo grafo en servidores y endpoints sin reentrenar.
- Sistemas de accesibilidad para personas con conectividad intermitente: el onboarding de 8 segundos fija el modelo personal y las sesiones posteriores solo intercambian 32 bytes por frame.
- Evaluación de investigación en superresolución/reconstrucción facial a bitrates extremos: el resultado de 30,99 dB frente a 18,35 dB del códec genérico a 15,36 kbps sirve como base de comparación experimental.

## Benchmarks y rendimiento

Comparativa publicada por el autor sobre 5 sujetos CelebA no vistos y 30 frames futuros:

| Codec | Bitrate en vivo (30 fps) | PSNR medio (dB) | SSIM medio | Notas |
|---|---:|---:|---:|---|
| `talkcodec-personal-lora` (este modelo) | 7,68 kbps (32 B/frame) | 30,99 | 0,9131 | Bundle ONNX de 1,47 MB, adaptación en 63,3 s, 16,9 ms en CPU (59 fps) |
| `resoajoe/talkcodec-50k-v2` (genérico) | 15,36 kbps (64 B/frame) | 18,35 | 0,5611 | Decodificador genérico zero-shot, 12,64 dB por detrás a doble bitrate |
| `ffmpeg libx264` (objetivo 15k, zerolatency) | 28,5 kbps | 22,09 | 0,5624 | H.264 real, 8,90 dB por detrás a 3,7× el bitrate |
| `ffmpeg libx264` (objetivo 30k, zerolatency) | 44,8 kbps | 25,64 | — | H.264 real a 5,8× el bitrate |

Resultados internos de arquitectura reportados en la model card:

| Versión | PSNR (dB) | Observación |
|---|---:|---|
| v1 | 16,22 | Rechazada por la puerta de calidad; keypoints externos congelados |
| v2 | 30,99 | Mejora de +14,77 dB con adaptación conjunta |

## Requisitos de hardware

- Huella del modelo: bundle ONNX de 1,47 MB (~0,73 MB en FP16); no requiere VRAM significativa para inferencia.
- Inferencia en CPU: 16,9 ms por frame (59 fps) según las mediciones del autor con ONNX Runtime, suficiente para el flujo objetivo de 30 fps sin GPU.
- GPU recomendadas: no hay una recomendación explícita; el entrenamiento de adaptación se validó en una NVIDIA T4 en 63,3 segundos.
- ¿Cabe en GPU de consumo? Sí: por tamaño (menos de 1 MB de pesos) es viable en cualquier GPU de consumo, aunque la model card enfatiza el despliegue en CPU. No se detallan modelos concretos como RTX 4090.
- Opciones de despliegue: ONNX Runtime (verificado, con paridad de 4,08e-06 frente a PyTorch). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un códec de vídeo.
- Latencia y throughput: 16,9 ms por frame en CPU; 63,3 s para el entrenamiento del adaptador en T4.

## Comparativa con modelos similares

| Modelo | Tipo | Bitrate (30 fps) | PSNR / SSIM | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| `resoajoe/talkcodec-personal-lora` | Códec personal talking-head | 7,68 kbps | 30,99 dB / 0,9131 | MIT | Hugging Face (`resoajoe/talkcodec-personal-lora`) |
| `resoajoe/talkcodec-50k-v2` | Códec genérico talking-head | 15,36 kbps | 18,35 dB / 0,5611 | No disponible | Referenciado en Hugging Face (`resoajoe/talkcodec-50k-v2`) |
| `ffmpeg libx264` (zerolatency) | Códec de vídeo H.264 | 28,5–44,8 kbps | 22,09–25,64 dB | LGPL/GPL según build | Ampliamente disponible |
| Alternativas de códecs neuronales personales | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Alcance de la evaluación: los resultados se obtienen sobre 5 sujetos CelebA no vistos, con trayectorias sintéticas de pose de cabeza, boca y parpadeo y resolución de 128×128; no hay resultados con webcam real.
- Degradación en condiciones reales: cambios de iluminación, manos frente a la cara, cambios de ropa y fondos muy distintos reducirán el PSNR y exigirán refrescar el adaptador o insertar keyframes de reinicio.
- Sobrecoste amortizado: el bundle de 1,47 MB solo compensa en llamadas frecuentes con el mismo contacto; en una llamada puntual de 10 segundos con un desconocido no supera a H.264.
- Licencia: MIT, permisiva y sin restricciones declaradas para uso comercial; el autor no incluye cláusulas adicionales en la model card.
- Riesgo de alucinación en el sentido de reconstrucción: al ser un decodificador generativo de vídeo, puede inventar detalle facial que no estaba en la señal transmitida; la model card no cuantifica este riesgo.
- La versión v1 del enfoque fue descartada por calidad (16,22 dB), lo que advierte de la sensibilidad del método al diseño del cuello de botella y de los keypoints.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño de repo reportado es 0,0 GB: conviene verificar la disponibilidad real de los pesos antes de integrarlo en producción.
- No hay información sobre sesgos demográficos del adaptador personal, soporte multilingüe ni comparación con códecs neuronales comerciales.

## Enlaces

- Hugging Face: https://huggingface.co/resoajoe/talkcodec-personal-lora
- Modelo genérico de referencia citado en la model card: https://huggingface.co/resoajoe/talkcodec-50k-v2
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
