# taehunkim/verbatim-npu-encoders

## Resumen
Verbatim NPU encoders es un repositorio de conversiones no oficiales de los encoders de varios modelos de reconocimiento automatico del habla (ASR) a formato QNN context binary, para ejecutarlos en la NPU Hexagon de los Snapdragon 8 Elite (SM8750, v79) y Snapdragon 8 Gen 3 (SM8650, v75). Lo publica el desarrollador taehunkim como parte del proyecto Verbatim, una aplicacion Android de dictado on-device.

Los modelos de origen son Cohere Transcribe 2, Cohere Transcribe 2 Nano, Qwen3-ASR 1.7B y Qwen3-ASR 0.6B. El repositorio contiene unicamente el encoder; el decoder se ejecuta en CPU con los GGUF del mismo modelo, por lo que estos ficheros no sirven por si solos para transcribir. El objetivo es reducir latencia y memoria en dispositivos moviles sin conexion.

Es relevante porque demuestra un flujo reproducible para llevar encoders ASR a la NPU Hexagon con QAIRT SDK 2.53.0, con graficos de entrada fija de hasta 30 segundos en fp16 y mediciones reales en Galaxy S25 y Lenovo TB321FU. El proyecto tiene una licencia Apache-2.0, pero el uso de la NPU depende del QNN runtime de Qualcomm y de su licencia asociada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de modelos ASR (Cohere Transcribe 2 y Qwen3-ASR) compilado como grafico QNN context binary para Hexagon HTP; el decoder se ejecuta en CPU con GGUF |
| Parametros totales | No disponible (el repositorio solo contiene encoders; los modelos base tienen 0.6B, 1.7B y variantes Nano/full de Cohere Transcribe 2) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio por grafico (entrada mel fija; en `sm8650-v75` hay grafos de 5, 10, 20 y 30 s) |
| Tipos de cuantizacion | Encoders compilados en fp16; GGUF del decoder en Q8_0 y Q4_K_M segun el modelo |
| Idiomas soportados | ko, en, zh, ja |
| Licencia | Apache-2.0 (con restricciones adicionales derivadas de la licencia del SDK de Qualcomm) |
| Formato de pesos | QNN context binary (`encoder_*.bin`) + GGUF para el decoder |

## Arquitectura y entrenamiento
No es un modelo entrenado, sino una conversión: se extrae el encoder de los GGUF publicados por handy-computer (Cohere Transcribe 2 en F16 y Qwen3-ASR en Q8_0), se reescribe como grafo de longitud de entrada fija y se compila en fp16 con QAIRT SDK 2.53.0. No hay reentrenamiento ni ajuste fino.

Los grafos se compilan por chip: `sm8750-v79/` con `soc_model` 69 y `dsp_arch` v79, y `sm8650-v75/` con `soc_model` 57 y `dsp_arch` v75. En `sm8650-v75`, el Nano incluye grafos con nombres `encoder_0_30s`, `_20s`, `_10s` y `_5s`. El audio se rellena con ceros hasta la longitud del grafo y la longitud valida se comunica mediante una mask. En Cohere Transcribe 2 el encoder se divide en tres grafos encadenados (`encoder_0`, `encoder_1`, `encoder_2`) con tensores intermedios `hidden_in`/`hidden_out`; Qwen3-ASR usa un unico `encoder_0` con salida `enc_out` de dimension 2048 (1.7B) o 1024 (0.6B).

## Capacidades
- Extraccion de caracteristicas de audio para ASR en la NPU Hexagon: entrada mel y salida de embeddings del encoder (`enc_dec`, `ctc_hidden`, `wbh_hidden`, `enc_out`).
- Reconocimiento automatico del habla en coreano, ingles, chino y japones, siempre que se combine con el decoder GGUF correspondiente en CPU.
- Ejecucion on-device en Android sin conexion, con seleccion automatica de NPU si los ficheros y el runtime estan disponibles.
- Fallback automatico a CPU si la transcripcion de prueba inicial delata resultados incorrectos.
- Procesamiento de audio de hasta 30 segundos por pasada, con mask de longitud valida para entradas mas cortas.
- Compatible con la aplicacion Verbatim (modos de dictado) y con uso mediante `adb push` y programas de linea de comandos.
- No incluye decoder, tokenizer ni pipeline completo; no realiza tool calling, razonamiento, vision ni generacion de texto.

## Casos de uso
- Dictado offline en moviles Android: integrar el encoder NPU con el GGUF del decoder en una app de teclado o notas para transcribir voz a texto sin red, en coreano, ingles, chino o japones, reduciendo el consumo de memoria frente a la ejecucion en CPU.
- Reduccion de memoria en dispositivos ajustados: segun mediciones en Galaxy S25, Cohere Transcribe 2 Q8_0 pasa de 2.322 MB de RSS en CPU a 279 MB con encoder en NPU, util para apps que deben convivir con otros servicios.
- Transcripcion de notas de voz largas troceadas en ventanas de hasta 30 segundos, encadenando grafos y usando la mask para pausas o fragmentos mas cortos.
- Asistentes conversacionales de baja latencia en telefono: usar Cohere Transcribe 2 Nano en NPU (0,25 s para 21,5 s de audio en S25) para dictado casi en tiempo real en un asistente embebido.
- Aplicaciones de accesibilidad y subtitulado en directo en dispositivos Snapdragon 8 Elite o 8 Gen 3: transcripcion local con latencia reducida y sin enviar audio a la nube.
- Investigacion y evaluacion de portabilidad NPU: servir como referencia reproducible para compilar otros encoders ASR con QAIRT 2.53.0 y comparar latencias CPU frente a NPU en hardware concreto.
- Programas de linea de comandos en Android: los scripts descritos en el README permiten `hf download` + `adb push` y medir rendimiento en dispositivos como Lenovo TB321FU.

## Benchmarks y rendimiento
Mediciones proporcionadas por el autor en Galaxy S25 (Verbatim 0.9.0, 2026-12-27). Tiempo de transcripcion de 21,5 s de audio de una sola pasada; memoria = RSS tras transcribir (el RSS no parece incluir la memoria del encoder en NPU):

| Modelo | Transcipcion CPU | Transcipcion NPU | Memoria CPU | Memoria NPU |
|---|---:|---:|---:|---:|
| Cohere Transcribe 2 Nano Q8_0 | 0,36 s | 0,25 s | 731 MB | 354 MB |
| Cohere Transcribe 2 Q8_0 | 1,29 s | 1,24 s | 2.322 MB | 279 MB |
| Qwen3-ASR 0.6B Q8_0 | 1,59 s | 1,51 s | 1.032 MB | 825 MB |
| Qwen3-ASR 1.7B Q8_0 | 3,77 s | 3,70 s | 2.305 MB | 1.950 MB |

Apertura de Cohere Transcribe 2 en NPU: 5,6 s frente a 0,7 s en CPU. La mejora en velocidad es clara sobre todo en Nano; en el resto baja la memoria con tiempos similares.

Mediciones en Lenovo TB321FU (Snapdragon 8 Gen 3, 2026-12-29, mediana de 5 ejecuciones; CPU con 6 hilos, NPU con decoder a 4 hilos):

| Modelo | 10 s CPU | 10 s NPU | 25,8 s CPU | 25,8 s NPU |
|---|---:|---:|---:|---:|
| Cohere Transcribe 2 Nano Q8_0 | 0,15 s | 0,13 s | 0,48 s | 0,21 s |

No se han publicado tasas de error (WER) en la informacion disponible; solo se comprobo coincidencia de texto con CPU en una muestra en coreano.

## Requisitos de hardware
- NPU: exclusivamente Qualcomm Hexagon. `sm8750-v79/` para Snapdragon 8 Elite (SM8750, HTP v79); `sm8650-v75/` para Snapdragon 8 Gen 3 (SM8650, HTP v75). Otros Snapdragon (por ejemplo, Hexagon v81) requieren recompilar con `tools/npu/`; Exynos, Tensor y Dimensity no son compatibles con QNN.
- Runtime: QNN runtime 2.53.0, probado solo con esa version; hace falta el QNN runtime y QAIRT SDK 2.53.0 para compilar.
- Tamano de ficheros de encoder: `cohere-transcribe-2.0-nano-npu` 755 MB (v79) / 786 MB (v75), `cohere-transcribe-2.0-npu` 4,11 GB, `qwen3-asr-1.7b-npu` 660 MB, `qwen3-asr-0.6b-npu` 390 MB.
- Memoria de app tras transcribir en S25: entre 279 MB y 1.950 MB segun modelo, mas el decoder GGUF en CPU.
- Despliegue: no se describe soporte para vLLM, llama.cpp, Ollama ni TGI para estos ficheros. La ejecucion se hace dentro de la app Verbatim o con sus herramientas de linea de comandos, junto con GGUF cargados por `llama.cpp` en CPU.
- Latencia: 0,25 s (Cohere Nano) a 3,70 s (Qwen3-ASR 1.7B) para 21,5 s de audio en S25; 0,13-0,21 s para 10-25,8 s en Nano sobre Snapdragon 8 Gen 3.
- No cabe en GPU consumer estandar ni en x86 con NPU Hexagon: es hardware movil Android.

## Comparativa con modelos similares
| Modelo / artefacto | Parametros | Contexto | Rendimiento medido | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2 Nano (encoder NPU) | no disponible | 30 s de audio | 0,25 s por 21,5 s en S25; 0,13-0,21 s en 8 Gen 3 | Apache-2.0 | QNN + GGUF |
| Cohere Transcribe 2 (encoder NPU) | no disponible | 30 s de audio | 1,24 s por 21,5 s en S25 | Apache-2.0 | QNN + GGUF |
| Qwen3-ASR 0.6B (encoder NPU) | 0,6B (modelo base) | 30 s de audio | 1,51 s por 21,5 s en S25 | Apache-2.0 | QNN + GGUF |
| Qwen3-ASR 1.7B (encoder NPU) | 1,7B (modelo base) | 30 s de audio | 3,70 s por 21,5 s en S25 | Apache-2.0 | QNN + GGUF |
| Mismos modelos en CPU (GGUF) | idem | 30 s de audio | 0,36-3,77 s por 21,5 s en S25 | Apache-2.0 | GGUF |

No se dispone de datos de calidad (WER) para comparar frente a alternativas, por lo que la comparativa se limita a tiempos, memoria y compatibilidad.

## Limitaciones y advertencias
- Solo contiene el encoder: no transcribe por si mismo, requiere el GGUF del decoder correspondiente en CPU.
- Compatibilidad estricta con chips: un fichero compilado para un HTP no funciona en otro; 8 Elite y 8 Gen 3 tienen carpetas separadas y otros Snapdragon exigen recompilacion.
- Verificado solo en un Galaxy S25 (SM-S931N) y un Lenovo TB321FU con Android 17; no hay garantia en otros dispositivos.
- Dependencia obligatoria del QNN runtime 2.53.0: otras versiones no estan verificadas.
- Sin datos de WER; solo se comprobo una muestra en coreano con igualdad de texto frente a CPU. En otras entradas la salida puede diferir.
- La apertura en NPU de Cohere Transcribe 2 tarda 5,6 s, mas lenta que en CPU (0,7 s).
- Proyecto no oficial: no esta creado, revisado ni respaldado por Cohere, Qwen ni Qualcomm.
- Restricciones de la licencia del SDK de Qualcomm: prohibido en usos como engaño o manipulacion de personas, scoring social, prediccion delictiva, reconocimiento emocional en trabajo y escuela, y sujeto a regulacion de exportacion (ver `LICENSE.pdf`, secciones 2(d) y 10(f)).
- Riesgo de sesgo y alucinacion del modelo base no evaluado en este repositorio.
- Solo idiomas ko, en, zh y ja; ventanas de audio limitadas a 30 segundos.
- El RSS medido en NPU no parece incluir la memoria del encoder, por lo que los requisitos reales de memoria total pueden ser mayores.
- Repositorio recien creado (diciembre de 2026) con 0 descargas y 0 likes: ecosistema y mantenimiento no contrastados.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/taehunkim/verbatim-npu-encoders
- Proyecto Verbatim: https://github.com/PubCyBerry/Verbatim
- Herramientas de conversion NPU: https://github.com/PubCyBerry/Verbatim/tree/main/tools/npu
- Registro de benchmarks en Galaxy S25: https://github.com/PubCyBerry/Verbatim/blob/main/docs/benchmarks/2026-12-27-s25-speed-and-memory.md
- GGUF de origen: https://huggingface.co/handy-computer
- Modelos base:
  - https://huggingface.co/CohereLabs/cohere-transcribe-2.0
  - https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
  - https://huggingface.co/Qwen/Qwen3-ASR-1.7B
  - https://huggingface.co/Qwen/Qwen3-ASR-0.6B
