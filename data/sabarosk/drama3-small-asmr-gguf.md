# SABAROsk/Drama3-Small-ASMR-GGUF

## Resumen

Drama3-Small-ASMR-GGUF es un modelo de síntesis de voz (text-to-speech) en japonés derivado de Fish Audio Drama 3, un modelo base de la familia Drama de Fish Audio. Lo publica el usuario SABAROsk en Hugging Face como un ajuste fino (finetune) sobre `StudioYebisu-ship-it/Drama-3-Japanese-speech-cpp-gguf`, y su objetivo es generar voz femenina susurrada, cercana y con carácter ASMR a partir de texto japonés. El repositorio contiene únicamente los pesos en formato GGUF F16 (11.095.434.592 bytes), sin incluir el runtime ni las herramientas de generación o postprocesado del autor.

El modelo no es un LLM ni un transformer de texto: es un modelo acústico de TTS que se ejecuta mediante `audio.cpp` (v0.9.6 en los ejemplos del autor) y expone una API HTTP compatible con `/v1/tasks/run` para enviar texto y recibir audio codificado en base64. La relevancia actual radica en que permite reproducir un estilo vocal muy concreto (susurro ASMR en japonés) sobre una base de TTS ya entrenada, con pesos listos para inferencia local en CUDA y un tamaño que cabe en GPUs de consumo medio-alto en F16.

La licencia aplicable es la Fish Audio Community License 1.0, que condiciona el uso comercial y la redistribución. El modelo está pensado para un nicho muy específico (contenido ASMR y locución susurrada en japonés) y no para TTS multilingüe general.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acústico de TTS de la familia Fish Audio Drama 3 (detalles internos de capas y atención no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el autor limita las peticiones a fragmentos de texto de hasta 40 caracteres y 350 frames por petición en sus ejemplos) |
| Tipos de cuantizacion | F16 (único peso publicado: `model/drama3-small-asmr-f16.gguf`) |
| Idiomas soportados | japonés (ja) |
| Licencia | Fish Audio Community License 1.0 (`fish-audio-community-license-1.0`) |
| Formato de pesos | GGUF (F16) |
| Tamano del repo | 11,1 GB |
| Tamano del peso | 11.095.434.592 bytes |
| SHA-256 del peso | `7840d511299749300d2e17d852a41e99882bddef2010ea3be94cfea121208556` |
| Runtime recomendado | `audio.cpp` v0.9.6 (binario `audio-v0.9.6-bin-ubuntu-x64-cuda12.8-colab.tar.gz`) |
| Familia en runtime | `fish_drama3` |
| Tarea | `tts` (modo `offline`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (finetune) sobre `StudioYebisu-ship-it/Drama-3-Japanese-speech-cpp-gguf`, que a su vez deriva de Fish Audio Drama 3 en su variante japonesa pequeña. El autor describe el resultado como "los pesos base más un delta entrenado", fusionado en F16 y exportado a GGUF. No se detallan en la información disponible la arquitectura interna (número de capas, dimensión de atención, codec de audio, etc.), el número de tokens de entrenamiento ni la composición del dataset.

El entrenamiento se orienta a un estilo vocal concreto: lectura susurrada, cercana al oído, con voz femenina, a partir de texto japonés. La model card incluye pares de muestras antes/después del ajuste generadas con seed fija, límite de 300 frames y `audio.cpp` v0.9.6 sobre una NVIDIA T4, así como lecturas completas de un guion de 10 líneas con y sin "ancla de voz" (una muestra de referencia generada por el propio modelo y pasada a todas las líneas para mantener la coherencia tímbrica). No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal; el valor del ajuste está en el estilo vocal, no en cambios arquitectónicos.

## Capacidades

- Síntesis de voz (TTS) en japonés a partir de texto plano, con salida de audio codificada en base64 vía API HTTP.
- Estilo vocal especializado: susurro femenino cercano, orientado a contenido ASMR y locución íntima.
- Control de generación mediante parámetros de muestreo: `temperature` (0.8 en los ejemplos), `top_p` (0.85), `top_k` (30) y `seed`.
- Control de longitud mediante `max_tokens`, que actúa como límite de frames de audio generados (350 en los ejemplos del autor).
- Segmentación de texto configurable: `text_chunk_mode` (`word_budget`) y `text_chunk_size` (512 en los ejemplos; el autor usa `max(512, len(text))` en su herramienta).
- Soporte de "ancla de voz" o referencia: se puede pasar una muestra de audio generada por el propio modelo para mantener la coherencia de timbre a lo largo de un guion.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio de entrada (el pipeline es estrictamente text-to-speech).
- Capacidad multilingüe: limitada al japonés según los metadatos del repositorio.

## Casos de uso

- Producción de contenido ASMR en japonés: el modelo genera susurros femeninos cercanos a partir de guiones de texto, lo que permite iterar sobre el texto sin regrabar locución. Es adecuado por su ajuste específico a ese estilo vocal.
- Audiolibros y relatos íntimos en japonés: lectura de fragmentos cortos (el autor recomienda trocear el texto y limitar cada petición a unos 40 caracteres y 350 frames) con una voz consistente gracias al ancla de voz.
- Prototipado de experiencias de relajación o meditación guiada: se puede generar audio por fragmentos, encadenarlos y aplicar postprocesado (el autor recorta silencios largos y normaliza volumen en sus muestras).
- Doblaje o locución de bajo coste para vídeos en japonés: la API HTTP local permite integrar la generación en un pipeline que envíe texto y reciba WAV, aunque con la limitación de estilo susurrado.
- Investigación sobre control de estilo en TTS: los pares antes/después y las lecturas con y sin ancla de voz sirven para estudiar cómo un finetune pequeño desplaza el timbre y la prosodia de un modelo base.
- Pruebas de integración de TTS en infraestructura propia: el despliegue con `audio.cpp` y `server.json` documenta un flujo completo de servicio local con CUDA, útil para evaluar latencia y calidad antes de adoptar la familia Drama 3.
- Generación de material de accesibilidad en japonés: narración susurrada de textos cortos para audífonos o entornos de bajo ruido, siempre que el contenido encaje con el registro vocal del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta medidas de latencia de inferencia en una NVIDIA T4 con `audio.cpp` v0.9.6:

| Escenario | Tiempo | Salida |
|---|---|---|
| Petición sin referencia (`seed` 1, `max_tokens` 350) | 6,15 s | 83 frames de audio, HTTP 200 |
| Creación del ancla de voz | 7,218 s | no disponible |
| Petición usando el ancla (codificada) | 10,246 s | no disponible |
| Petición usando el ancla (WAV) | 8,163 s | no disponible |
| Arranque del servidor hasta `/health` OK | 48,865 s | backend CUDA, versión 0.9.6 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el peso F16 ocupa 11,1 GB, por lo que se necesita al menos esa cantidad de memoria para cargarlo en GPU, más overhead del runtime.
- GPU recomendadas: el autor valida el flujo en NVIDIA T4 (16 GB) con CUDA 12.8; por tamaño, encaja en GPUs con 16 GB o más de VRAM.
- Cabe en GPU de consumo: sí, en modelos con 16 GB o más (por ejemplo, RTX 4080/4090 de 16-24 GB), aunque no se documenta una prueba específica en estas tarjetas.
- Opciones de despliegue: `audio.cpp` v0.9.6 con backend CUDA (binario Linux x64 compilado para CUDA 12.8). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Dependencias de runtime: en el ejemplo del autor se instalan `nvidia-cublas-cu12`, `nvidia-cuda-runtime-cu12` y `nvidia-cufft-cu12`; si faltan `libcurand` o `libnvrtc`, se añaden `nvidia-curand-cu12` y `nvidia-cuda-nvrtc-cu12`.
- Latencia y throughput: en T4, 6,15 s para 83 frames en una petición sin referencia; el arranque del servidor tarda unos 48,9 s. No se aportan cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Drama3-Small-ASMR-GGUF | no disponible | no disponible | ja | Fish Audio Community License 1.0 | GGUF F16 | Finetune de estilo ASMR sobre Drama 3 japonés pequeño |
| StudioYebisu-ship-it/Drama-3-Japanese-speech-cpp-gguf (base) | no disponible | no disponible | ja | no disponible en la información | GGUF | Modelo base del que deriva este finetune |
| Fish Audio Drama 3 (modelo original) | no disponible | no disponible | no disponible | Fish Audio Community License 1.0 | no disponible | Familia original sobre la que se construye la variante japonesa |

No se dispone de datos de benchmarks ni de parámetros de los modelos comparables en la información proporcionada, por lo que la comparación se limita a linaje, licencia y formato.

## Limitaciones y advertencias

- El modelo solo genera voz en japonés; no se documenta soporte de otros idiomas.
- El estilo vocal está fuertemente sesgado hacia susurro femenino cercano (ASMR); no es adecuado como TTS general ni para voces masculinas o registros neutros.
- El autor limita las peticiones de ejemplo a textos de hasta 40 caracteres y 350 frames; para textos largos hay que trocear y encadenar, con riesgo de inconsistencias si no se usa un ancla de voz.
- El repositorio contiene únicamente pesos: no incluye runtime, herramientas de generación ni utilidades de postprocesado; hay que montar `audio.cpp` y sus dependencias CUDA por separado.
- La licencia Fish Audio Community License 1.0 impone condiciones específicas para uso comercial y redistribución; es necesario revisar el archivo `LICENSE` incluido antes de desplegar en producción.
- Riesgo de alucinación acústica y artefactos: no se documentan métricas objetivas de calidad (MOS, WER) ni evaluaciones de robustez ante texto fuera de dominio.
- El modelo tiene 0 descargas y 2 likes en el momento de la ficha; no hay evidencia de uso en producción ni validación independiente.
- El ejemplo de descarga de la model card hace referencia a un repositorio privado (`OWNER/REPO`) y el propio autor indica que no ha ejecutado la descarga desde este repositorio; conviene verificar el SHA-256 del peso antes de usarlo.
- No se documentan sesgos demográficos ni de contenido más allá del sesgo de estilo vocal; tampoco se detalla la composición del dataset de ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SABAROsk/Drama3-Small-ASMR-GGUF
- Modelo base: https://huggingface.co/StudioYebisu-ship-it/Drama-3-Japanese-speech-cpp-gguf
- Runtime `audio.cpp` v0.9.6: https://github.com/0xShug0/audio.cpp/releases/tag/v0.9.6
- Binario de ejemplo (Linux x64, CUDA 12.8): https://github.com/0xShug0/audio.cpp/releases/download/v0.9.6/audio-v0.9.6-bin-ubuntu-x64-cuda12.8-colab.tar.gz
- Fish Audio (proveedor del modelo original): no disponible en la información proporcionada
- Paper técnico: no disponible en la información proporcionada
