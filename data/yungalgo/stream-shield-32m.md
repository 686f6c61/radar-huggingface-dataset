# yungalgo/stream-shield-32m

## Resumen

`stream-shield-32m` es un clasificador de tokens de 32 millones de parámetros desarrollado por el usuario `yungalgo`, diseñado para la redacción en tiempo real de secretos y datos personales (PII) en retransmisiones de pantalla. Parte del encoder `jhu-clsp/ettin-encoder-32m` y le añade embeddings aprendidos de cajas delimitadoras 2D `(x0, y0, x1, y1, w, h)` normalizadas a 0..1000, lo que le permite razonar sobre la disposición espacial de la pantalla y no solo sobre el texto OCR.

El modelo se obtuvo destilando un profesor de 68M parámetros afinado sobre interfaces sintéticas de desarrollo, el conjunto NVIDIA Nemotron-PII y diseños de escritorio alineados con OCR. El resultado es un estudiante de 32M que se distribuye como ONNX en FP16 mixto (65,9 MB), con un umbral recomendado de 0,10 y una latencia de clasificador de 1,02 ms en TensorRT FP16 sobre una RTX 3090 con `b=1, L=256`.

Su relevancia radica en que todo el procesado ocurre en local: el vídeo no sale de la máquina. La ficha incluye el runtime de OBS (`stream-shield-obs.dll`), el banco de pruebas VibeStreamBench, el generador de conjuntos de datos y el entrenador de destilación, todo bajo licencia Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder con embeddings de cajas delimitadoras 2D (base: `jhu-clsp/ettin-encoder-32m`) |
| Parámetros totales | 32M (estudiante); el profesor usado en destilación tiene 68M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 1024 tokens (longitud de secuencia dinámica) |
| Tipos de cuantización | FP16 mixto (GeGLU-safe) en ONNX; exportación a TensorRT FP16 |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`ettin_2d.onnx`, 65,9 MB) y TensorRT; `tokenizer.json`, `meta.json`, `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de tipo Ettin, al que se le añaden embeddings aprendidos de cajas delimitadoras 2D con seis componentes por token (`x0`, `y0`, `x1`, `y1`, `w`, `h`). La entrada combina `input_ids` (`int64 [B, L]`), `attention_mask` (`int64 [B, L]`) y `bboxes` (`int64 [B, L, 6]`), y la salida es un logit binario por token (`float32 [B, L]`); se redacta cuando `sigmoid(logits) >= 0.10`. El modelo admite lote y longitud de secuencia dinámicos hasta 1024.

El entrenamiento consistió en afinar un profesor de 68M parámetros sobre interfaces de desarrollo sintéticas, el conjunto NVIDIA Nemotron-PII y diseños de escritorio alineados con OCR, y posteriormente destilar el conocimiento en el estudiante de 32M. Los secretos presentes en las capturas reales de interfaz usadas para el entrenamiento eran valores ficticios sintéticos. La exportación a ONNX emplea FP16 mixto con protección de GeGLU para evitar desbordamientos numéricos.

## Capacidades

- Clasificación de tokens binaria por token para detección de PII y secretos.
- Detección de secretos y credenciales: claves de API, JWT, contraseñas, secretos en `.env`/JSON, URIs de bases de datos, claves privadas, PINs y tarjetas.
- Detección de datos personales de contacto y ubicación: correos electrónicos, números de teléfono, direcciones postales e IPs no loopback.
- Conservación explícita de código fuente, nombres genéricos de persona, rutas de archivo (opcionalmente redactables con `redact_home_paths`), diffs de git, pods de K8s, SHAs de commit, métricas, marcas de tiempo, prompts de terminal, URLs públicas y prosa normal.
- Razonamiento sobre disposición espacial de la pantalla mediante las cajas delimitadoras 2D, lo que permite distinguir contexto de interfaz.
- Integración con OBS mediante `stream-shield-obs.dll` para redacción en directo.
- Procesado 100 % en local: el vídeo no abandona la máquina.
- No dispone de tool calling, modo de razonamiento extendido ni capacidades multimodales más allá de la entrada de texto con coordenadas.

## Casos de uso

- Retransmisión de programación en directo (vibecoding): el modelo redacta en tiempo real claves de API, tokens y contraseñas que aparezcan en el editor, la terminal o el navegador durante una emisión a 2560x1440 y 60 FPS, con una latencia de extremo a extremo p50 de 12,87 ms en la versión completa sobre RTX 3090.
- Integración con OBS Studio: el runtime `stream-shield-obs.dll` permite añadir la redacción como filtro de captura sin salida a la nube, manteniendo el flujo de vídeo completamente local.
- Compartición de pantalla en reuniones y soporte remoto: redacción automática de correos, teléfonos, direcciones e IPs internas antes de que se muestren a terceros.
- Captura y documentación de sesiones de desarrollo: generar grabaciones o capturas de pantalla para tutoriales y documentación técnica sin exponer credenciales, conservando código, diffs y rutas de archivo visibles.
- Auditoría de fugas en flujos de trabajo de desarrollo: usar el clasificador como capa previa a la publicación de capturas o vídeos para detectar secretos que un revisor humano podría pasar por alto.
- Despliegue en estaciones de trabajo con GPU de consumo: al ocupar 65,9 MB en ONNX y ejecutarse en TensorRT FP16 con latencias de 1,02–2,32 ms según lote y longitud, cabe en GPUs de gama media y alta sin sacrificar el objetivo de 60 FPS.
- Detección de secretos en texto OCR de escritorios: combinado con un motor OCR como PP-OCRv5, el modelo clasifica cada span extraído y decide si debe redactarse, con una tasa de fuga del 4,27 % en el modelo aislado y del 0,00 % en la versión completa con piso de reglas y libro de registro.

## Benchmarks y rendimiento

Resultados de VibeStreamBench a 2560x1440 sobre RTX 3090, con PP-OCRv5 compartido y caché de paneles:

| Sistema | Recall de secretos | Tasa de fuga | Pérdida de palabras limpias | Parpadeos de secretos | E2E p50 | E2E p95 | Pasa <= 49 ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| `stream-shield` (completo) | 100,00 % (726/726) | 0,00 % | 0,355 % | 0 | 12,87 ms | 35,71 ms | 99,1 % |
| `stream-shield-32m` solo | 95,73 % (695/726) | 4,27 % | 0,355 % | 0 | 11,60 ms | 30,56 ms | 100,0 % |
| NVIDIA `nvidia/gliner-PII` | 88,98 % (646/726) | 11,02 % | 0,818 % | 0 | 64,98 ms | 124,69 ms | 47,7 % |
| GLiNER2 (`fastino/gliner2-base-v1`) | 75,07 % (545/726) | 24,93 % | 5,136 % | 1 | 38,62 ms | 72,56 ms | 69,5 % |
| `urchade/gliner_multi_pii-v1` | 61,29 % (445/726) | 38,71 % | 0,455 % | 8 | 40,68 ms | 84,35 ms | 69,1 % |
| Solo piso de regex | 57,30 % (416/726) | 42,70 % | 0,000 % | 0 | 8,54 ms | 27,82 ms | 100,0 % |
| Microsoft Presidio (spaCy `en_core_web_sm`) | 35,95 % (261/726) | 64,05 % | 1,682 % | 0 | 31,71 ms | 64,99 ms | 85,9 % |

Latencia del clasificador (etapa 3, TensorRT FP16, RTX 3090): 1,02 ms (`b=1, L=256`), 1,17 ms (`b=1, L=512`), 1,21 ms (`b=2, L=512`) y 2,32 ms (`b=4, L=640`).

División de validación de OCR sobre escritorios reales (305 spans):

| Modelo | Tamaño ONNX | Fallos del clasificador | Error parcial de span | FP en línea limpia | FP en pantalla limpia | L4 CUDA `b=1, L=512` |
|---|---:|---:|---:|---:|---:|---:|
| Profesor 68M FP32 (`thr=0,15`) | 279,8 MB | 0/305 (0,00 %) | 1,97 % | 0,40 % | 1,85 % | 6,80 ms |
| `stream-shield-32m` (`thr=0,10`) | 65,9 MB | 0/305 (0,00 %) | 0,98 % | 0,22 % | 0,00 % | 2,61 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el artefacto ONNX ocupa 65,9 MB en FP16 mixto, por lo que la huella en memoria es muy reducida.
- GPU recomendadas: RTX 3090 (mediciones publicadas); L4 (medición de 2,61 ms en CUDA `b=1, L=512`).
- Cabe en GPU de consumo: sí, dado el tamaño del modelo; no se especifican modelos concretos adicionales.
- Opciones de despliegue: ONNX Runtime, TensorRT (FP16) y el runtime de OBS incluido (`stream-shield-obs.dll`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: clasificador 1,02–2,32 ms según lote y longitud en RTX 3090 con TensorRT FP16; extremo a extremo p50 de 12,87 ms y p95 de 35,71 ms en el sistema completo.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Contexto | Recall de secretos (VibeStreamBench) | Latencia E2E p50 | Licencia |
|---|---|---|---:|---:|---|
| `stream-shield-32m` | 32M / 65,9 MB ONNX | hasta 1024 tokens | 95,73 % (aislado); 100,00 % (completo) | 11,60 ms (aislado); 12,87 ms (completo) | Apache-2.0 |
| NVIDIA `nvidia/gliner-PII` | no disponible | no disponible | 88,98 % | 64,98 ms | no disponible en la información |
| GLiNER2 (`fastino/gliner2-base-v1`) | no disponible | no disponible | 75,07 % | 38,62 ms | no disponible en la información |
| `urchade/gliner_multi_pii-v1` | no disponible | no disponible | 61,29 % | 40,68 ms | no disponible en la información |
| Microsoft Presidio (spaCy `en_core_web_sm`) | no disponible | no disponible | 35,95 % | 31,71 ms | no disponible en la información |

## Limitaciones y advertencias

- Ajustado para interfaces de escritorio en inglés a 2560x1440; otros idiomas o temas visuales requieren posentrenamiento con el generador de conjuntos de datos incluido.
- Las frases semilla de cartera BIP-39 en inglés no se detectan por defecto; deben añadirse cadenas críticas a `blocklist.txt`.
- Con N=305, el resultado 0/305 respalda un límite superior de fallo del ~1 % con un 95 % de confianza.
- El modelo aislado presenta una tasa de fuga del 4,27 %; para reducirla a 0,00 % es necesario el sistema completo con piso de reglas y libro de registro.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: al ser un clasificador binario por token, el riesgo se manifiesta como falsos positivos o falsos negativos de redacción, no como generación de texto.
- Restricciones de licencia: Apache-2.0 permite uso comercial; no se indican restricciones adicionales.
- Todos los secretos de las capturas reales de entrenamiento eran valores ficticios sintéticos, por lo que la generalización a secretos reales de formatos poco comunes no está garantizada.
- El modelo está orientado a la tarea concreta de redacción en pantalla; no es un modelo generativo ni admite tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yungalgo/stream-shield-32m
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Repositorio GitHub (runtime de OBS, VibeStreamBench, generador de datos y entrenador de destilación): https://github.com/yungalgo/stream-shield
