# Synapsr/komz-pro-v1

## Resumen

Komz Pro v1 es un modelo de reconocimiento automático del habla (ASR) especializado en bretón (tanto klt como gwenedeg/vannetais) y francés, desarrollado por Synapsr para la aplicación de código abierto Komz. Se trata de un ajuste fino del modelo NVIDIA Parakeet-TDT 0.6B v3 (627 millones de parámetros) con un tokenizador BPE-2048 dedicado al bretón, empaquetado en formato sherpa-onnx para ejecución 100 % offline en iOS, Android, macOS, Linux y Windows.

El modelo resuelve un problema concreto: la transcripción de voz en bretón en dispositivos móviles sin conexión, con un paquete de 922,7 MB y una velocidad de 65–85× tiempo real sobre 4 hilos de CPU. Su relevancia radica en cubrir un idioma de bajos recursos con un rendimiento competitivo en variantes dialectales (vannetais) y en audio rural, donde los modelos multilingües genéricos suelen degradarse.

La versión v1 incorpora entrenamiento con un "super-teacher" de tres arquitecturas, datos gold humanos, LLRD (layer-wise learning rate decay) y una cuantización híbrida INT8 solo para el encoder (MatMul) manteniendo el decoder y joiner TDT en FP32, lo que reduce el tamaño sin pérdida apreciable de precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet-TDT 0.6B (transducer RNNT/TDT) con BPE-2048 dedicado a bretón |
| Parametros totales | 627 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (encoder MatMul-only) + FP32 (decoder/joiner); bundle sherpa-onnx de 922,7 MB |
| Idiomas soportados | bretón (br, incluye gwenedeg/vannetais) y francés (fr) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx, joiner.int8.onnx, tokens.txt) y checkpoint NeMo (.nemo) |

## Arquitectura y entrenamiento

Komz Pro v1 se basa en el modelo NVIDIA Parakeet-TDT 0.6B v3, una arquitectura transducer TDT (Token-and-Duration Transducer) de 627 millones de parámetros. Sobre esa base, Synapsr realizó un ajuste fino con un tokenizador BPE-2048 específico para bretón, lo que reduce la longitud de las secuencias de salida y mejora la eficiencia en un idioma con morfología compleja.

El entrenamiento combina datos de un "Komz Super-Teacher" de tres arquitecturas junto con datos gold humanos, aplicando LLRD (decay de learning rate por capas) y una fase de pulido con BatchNorm congelado sobre datos gold de bretón y francés. La cuantización es híbrida: el encoder se cuantiza a INT8 únicamente en las operaciones MatMul, mientras que el decoder y el joiner TDT permanecen en FP32, lo que permite un bundle móvil de 922,7 MB sin degradación significativa del WER. El modelo no dispone de token nativo `<|nospeech|>`, por lo que requiere emparejarse con un VAD (por ejemplo, Silero VAD) en flujos de audio continuo o con música.

## Capacidades

- Transcripción de voz a texto (ASR) offline en bretón (klt y gwenedeg/vannetais) y francés.
- Ejecución en dispositivo (on-device) en iOS, Android, macOS, Linux y Windows mediante sherpa-onnx.
- Inferencia rápida en CPU: 65–85× tiempo real con 4 hilos.
- Decodificación greedy con transducer TDT (token-and-duration).
- Compatible con checkpoint NeMo para inferencia en GPU.
- No soporta tool calling, agentes, visión, audio de salida ni modo de razonamiento (es exclusivamente ASR).

## Casos de uso

- Transcripción offline en móvil para hablantes de bretón: la app Komz integra el bundle sherpa-onnx de 922,7 MB y transcribe en tiempo real sin conexión a 65–85× RT en CPU, lo que permite dictado y notas de voz en dispositivos sin red.
- Subtitulado de radio y podcasts en bretón: con un WER de 16,11 % en el conjunto Selaou Expert Verified (363 clips de radio), el modelo es adecuado para generar subtítulos automáticos de emisiones en bretón que luego se revisan manualmente.
- Documentación de patrimonio oral y dialectal: el WER de 12,73 % en el conjunto Vannetais RBG (559 clips) lo hace útil para transcribir grabaciones de gwenedeg/vannetais, una variante con pocos recursos.
- Atención al ciudadano en bretón: integrado en quioscos o aplicaciones administrativas, permite dictar formularios o consultas en bretón y francés sin depender de servicios en la nube.
- Investigación lingüística y corpus: la salida de transcripción con BPE-2048 dedicado facilita la creación de corpus anotados de bretón rural (WER de 40,11–40,41 % en el Public Gold Rural Test, 1.902 clips), útil como punto de partida para revisión humana.
- Accesibilidad para personas con discapacidad auditiva: transcripción en directo de conversaciones o clases en bretón y francés en dispositivos de bajo coste, gracias a la ejecución en CPU sin GPU.
- Pipelines de voz para francés en entornos con restricciones de privacidad: con un WER de 9,63–10,01 % en French Radio Clean (300 clips), puede usarse para dictado y transcripción local en francés sin enviar audio a servidores externos.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Benchmark (WER strict %, menor es mejor) | Komz Pro v0.5 | Komz Pro v1 (NeMo GPU) | Komz Pro v1 (Sherpa CPU INT8) | Delta vs v0.5 |
|---|---:|---:|---:|---:|
| Vannetais / Gwenedeg (559 clips) | 17,14 % | 12,78 % | 12,73 % | -4,41 pts |
| Public Gold Rural Test (1.902 clips) | 42,39 % | 40,11 % | 40,41 % | -1,98 pts |
| Selaou Expert Verified (363 clips) | 16,36 % | 16,13 % | 16,11 % | -0,25 pts |
| Common Voice 22 Breton (2.865 clips) | 15,76 % | 15,82 % | 16,14 % | +0,38 pts |
| French Radio Clean (300 clips) | 8,45 % | 10,01 % | 9,63 % | +1,18 pts |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint NeMo de 627 M de parámetros en FP32 ocupa aproximadamente 2,5 GB, y en INT8 el bundle sherpa-onnx ocupa 922,7 MB.
- GPU recomendadas: no disponible; el autor no publica requisitos de GPU concretos. El checkpoint NeMo puede ejecutarse en GPU (los benchmarks "NeMo GPU" se realizaron en GPU, modelo no especificado).
- Cabe en GPU de consumo: sí, por tamaño (627 M de parámetros), aunque el autor no documenta pruebas en RTX 4090 u otras tarjetas concretas.
- Opciones de despliegue: sherpa-onnx (CPU y móvil, con decodificación greedy y `num_threads=4`), NeMo (GPU), y formatos ONNX (encoder.int8.onnx, decoder.int8.onnx, joiner.int8.onnx).
- Latencia y throughput: 65–85× tiempo real sobre 4 hilos de CPU con sherpa-onnx. No se publican cifras de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Komz Pro v1 | 627 M | no disponible | WER 12,73–40,41 % en bretón según conjunto; 9,63–10,01 % en francés | cc-by-4.0 | Hugging Face (Synapsr/komz-pro-v1) |
| NVIDIA Parakeet-TDT 0.6B v3 | 600 M aprox. | no disponible | Modelo base; no se reportan WER específicos de bretón en la información disponible | no disponible en la información proporcionada | Hugging Face (nvidia/parakeet-tdt-0.6b-v3) |
| Komz Pro v0.5 | no disponible | no disponible | WER 17,14 % (Vannetais), 42,39 % (Rural), 16,36 % (Selaou), 15,76 % (CV22), 8,45 % (French Radio) | no disponible | Versión anterior del mismo autor |

No se dispone de datos de otros modelos ASR comparables en bretón dentro de la información proporcionada.

## Limitaciones y advertencias

- Ausencia de token `<|nospeech|>`: el modelo no detecta silencio ni música de forma nativa; es obligatorio emparejarlo con un VAD (por ejemplo, Silero VAD) en audio continuo.
- WER elevado en audio rural: 40,11–40,41 % en el Public Gold Rural Test (1.902 clips), lo que limita su uso directo en producción sin revisión humana en ese dominio.
- Regresión en francés respecto a v0.5: el WER en French Radio Clean empeora de 8,45 % a 9,63–10,01 % (+1,18 pts), por lo que no es la mejor opción para francés puro si se compara con la versión anterior.
- Ligera regresión en Common Voice 22 Breton: de 15,76 % a 16,14 % en Sherpa CPU INT8 (+0,38 pts).
- Cobertura lingüística limitada a bretón y francés; no soporta otros idiomas.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) en el model-index.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario citar al autor y la licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo reciente y sin validación comunitaria amplia.
- La cuantización INT8 solo del encoder mantiene el decoder y joiner en FP32, por lo que el bundle final (922,7 MB) es mayor que el de una cuantización completa.

## Enlaces

- Hugging Face: https://huggingface.co/Synapsr/komz-pro-v1
- Aplicación Komz: https://komz.bzh
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Librería sherpa-onnx: no disponible en la información proporcionada
- Paper o blog del modelo: no disponible en la información proporcionada
