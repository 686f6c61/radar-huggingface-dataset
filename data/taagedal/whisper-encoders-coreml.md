# taagedal/whisper-encoders-coreml

## Resumen

`taagedal/whisper-encoders-coreml` es un repositorio de conversión, no un modelo entrenado desde cero: contiene los encoders de audio de los modelos Whisper ajustados para idiomas nórdicos (`NB-Whisper` de NbAiLab y `KB-Whisper` de KBLab) recompilados en formato Core ML `.mlmodelc` para ejecutarse en el Apple Neural Engine (ANE) mediante `whisper.cpp`. Lo publica el usuario `taagedal` con licencia Apache-2.0 y está pensado para emparejarse con los pesos GGML oficiales (`.bin` o `-q5_0.bin`) de los repositorios de origen.

El paquete cubre once variantes: seis de `nb-whisper` (tiny, base, small, medium, large y large-verbatim) y cinco de `kb-whisper` (tiny a large), todas en precisión float16 y con el contrato de tensores que espera `whisper.cpp` (`logmel_data: [1, n_mels, 3000]` → `output: [1, 1500, d_model]`, con `n_mels=128` en Large y `80` en el resto). La relevancia práctica es directa: permite transcripción local de noruego (bokmål y nynorsk), sueco e inglés en Mac y dispositivos Apple con aceleración por hardware, sin reentrenar ni alterar los pesos originales.

El repositorio ocupa 4,7 GB en total, con archivos individuales desde 14,9 MB (tiny) hasta 1,18 GB (large de `kb-whisper`). Cada archivo incluye su SHA-256 en la model card, lo que facilita la verificación de integridad en despliegues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder); este repo solo contiene el **encoder de audio** |
| Parametros totales | No disponible (varia por tamano: tiny, base, small, medium, large) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio estandar de Whisper: 30 s por chunk) |
| Tipos de cuantizacion | Encoders en float16; los pesos GGML asociados se distribuyen como `.bin` o `ggml-model-q5_0.bin` |
| Idiomas soportados | Noruego (bokmål, nynorsk), sueco, ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML ML Program compilado (`.mlmodelc.zip`); los pesos del modelo completo en GGML `.bin` |

Tamanos de encoder disponibles y peso comprimido:

| Archivo | Modelo origen | Precision | Bytes |
|---|---|---|---|
| `ggml-nb-whisper-tiny-encoder.mlmodelc.zip` | NbAiLab/nb-whisper-tiny | float16 | 15 088 245 |
| `ggml-nb-whisper-base-encoder.mlmodelc.zip` | NbAiLab/nb-whisper-base | float16 | 37 968 861 |
| `ggml-nb-whisper-small-encoder.mlmodelc.zip` | NbAiLab/nb-whisper-small | float16 | 163 251 939 |
| `ggml-nb-whisper-medium-encoder.mlmodelc.zip` | NbAiLab/nb-whisper-medium | float16 | 568 589 193 |
| `ggml-nb-whisper-large-encoder.mlmodelc.zip` | NbAiLab/nb-whisper-large | float16 | 960 234 996 |
| `ggml-nb-whisper-large-verbatim-encoder.mlmodelc.zip` | NbAiLab/nb-whisper-large-verbatim | float16 | 960 780 445 |
| `ggml-kb-whisper-tiny-encoder.mlmodelc.zip` | KBLab/kb-whisper-tiny | float16 | 14 933 269 |
| `ggml-kb-whisper-base-encoder.mlmodelc.zip` | KBLab/kb-whisper-base | float16 | 37 761 530 |
| `ggml-kb-whisper-small-encoder.mlmodelc.zip` | KBLab/kb-whisper-small | float16 | 163 093 093 |
| `ggml-kb-whisper-medium-encoder.mlmodelc.zip` | KBLab/kb-whisper-medium | float16 | 569 157 815 |
| `ggml-kb-whisper-large-encoder.mlmodelc.zip` | KBLab/kb-whisper-large | float16 | 1 176 657 444 |

## Arquitectura y entrenamiento

No se ha entrenado ningun modelo nuevo: el repositorio es una conversion de formato del encoder de audio de los Whisper nórdicos de NbAiLab y KBLab. Los encoders se reconstruyen en el layout 4D optimizado para ANE que usa `whisper.cpp` (`AudioEncoderANE`), con proyecciones `1x1 Conv2d`, `LayerNormANE` en formato channel-first y atencion con einsum de cabezas separadas. Cada encoder se verifico numéricamente contra su referencia `WhisperEncoder` de Hugging Face antes de la exportacion.

La compilacion se realiza como Core ML ML Program con `compute_precision=FLOAT16` y requisito de macOS 13 o superior, respetando el contrato de tensores de `whisper.cpp`. La paridad en tiempo de ejecucion con el runtime `CPU_AND_NE` se comprobo con similitud coseno mayor o igual a 0,995 en todos los tamanos. Los artefactos finales se compilan con `xcrun coremlcompiler compile` y se empaquetan como `<nombre>-encoder.mlmodelc.zip`. Al ser solo el encoder, el decoder y el tokenizador provienen del `.bin` GGML oficial emparejado.

## Capacidades

- Reconocimiento automatico del habla (ASR) en noruego bokmål, noruego nynorsk, sueco e ingles mediante los modelos de origen.
- Aceleracion en Apple Neural Engine a traves de `whisper.cpp`, con resolucion automatica del encoder colocado junto al `.bin` (`-encoder.mlmodelc`).
- Transcripcion con marcas de tiempo por segmento, heredada de la arquitectura Whisper en `whisper.cpp`.
- Variante `verbatim` en `nb-whisper-large` para transcripciones literales (no disponibles en otros tamanos).
- Ejecucion totalmente local, sin llamadas a red, una vez descargados los pesos GGML.
- No soporta tool calling, function calling, agentes ni modos de razonamiento: es exclusivamente un encoder de audio para ASR.
- No incluye vision, audio generativo ni capacidades multimodales distintas de la transcripcion.

## Casos de uso

- Subtitulado local de videos en noruego y sueco en macOS: transcribir audio de forma offline con marcas de tiempo, usando `whisper.cpp` con el encoder Core ML para descargar el encoder del ANE y dejar el decoder en CPU.
- Actas de reuniones y entrevistas en organizaciones nórdicas: procesar grabaciones de varias horas troceadas en ventanas de 30 s, con `kb-whisper-medium` o `nb-whisper-medium` como equilibrio entre precision y consumo.
- Investigacion en linguistica con corpus orales suecos o noruegos: transcripcion masiva por lotes con `large` y verificacion de integridad mediante los SHA-256 publicados.
- Aplicaciones de escritorio y moviles para Apple Silicon: integrar el encoder en una app macOS o iOS que use el ANE, reduciendo consumo de CPU y bateria frente a la ejecucion integramente en CPU.
- Transcripcion literal para analisis de discurso o jurisprudencia: usar `nb-whisper-large-verbatim`, disenado para no normalizar las emisiones orales.
- Pipelines de accesibilidad en tiempo casi real: con `tiny` o `base` (15-38 MB de encoder) es viable transcribir flujos de audio cortos en portatiles Apple con baja huella de memoria.
- Evaluacion comparativa de calidad entre tamanos: al mantener el mismo contrato de entrada y salida en todas las variantes, se pueden cambiar tamanos sin tocar el codigo de integracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la paridad numerica del encoder convertido frente a la referencia de Hugging Face: similitud coseno mayor o igual a 0,995 con el runtime `CPU_AND_NE` en todos los tamanos.

## Requisitos de hardware

- Pensado para Apple Silicon y dispositivos con Apple Neural Engine; compilado como ML Program con `compute_precision=FLOAT16` y requisito de macOS 13 o superior.
- No cabe ejecutarlo en GPU NVIDIA: el formato `.mlmodelc` es especifico de Core ML y el flujo de ejecucion es `whisper.cpp` en Apple.
- Huella del encoder segun tamano: entre 15 MB (tiny) y 1,18 GB (large) en el archivo comprimido.
- Peso aproximado del paquete completo (encoder ANE mas decoder GGML): el repo completo ocupa 4,7 GB, pero en ejecucion solo se carga el par elegido.
- Opciones de despliegue: `whisper.cpp` en macOS; no hay integraciones publicadas para vLLM, llama.cpp, Ollama ni TGI con este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Encoder ANE | Tamano | Idiomas | Formato | Licencia |
|---|---|---|---|---|---|
| `taagedal/whisper-encoders-coreml` | Si | tiny a large (11 variantes) | no, nb, nn, sv, en | Core ML `.mlmodelc` | Apache-2.0 |
| `NbAiLab/nb-whisper-*` | No | tiny a large | no, nb, nn, en | safetensors / GGML | Apache-2.0 |
| `KBLab/kb-whisper-*` | No | tiny a large | sv | safetensors / GGML | Apache-2.0 |
| Whisper original (OpenAI) | No | tiny a large | 99 idiomas | safetensors / GGML | MIT |

La ventaja diferencial frente a los modelos de origen es exclusivamente el formato: los encoders en Core ML permiten ejecutar la fase de codificacion de audio en el ANE en lugar de CPU. Las metricas de calidad de transcripcion las hereda de `NbAiLab/nb-whisper` y `KBLab/kb-whisper`, no se modifican al convertir.

## Limitaciones y advertencias

- El repositorio contiene solo el encoder: no es ejecutable por si solo, requiere el `.bin` GGML oficial correspondiente.
- El emparejamiento debe ser exacto (misma familia, mismo tamano y misma revision): mezclar encoder y pesos de distinta variante produce resultados incoherentes.
- Cobertura idiomatica limitada a noruego bokmål, noruego nynorsk, sueco e ingles; no hay soporte verificado para castellano.
- Requisito de macOS 13 o superior y hardware Apple con Neural Engine; no hay via de ejecucion en Linux, Windows o GPU NVIDIA documentada.
- Riesgo de alucinacion tipico de Whisper en audio ruidoso o sin voz; conviene aplicar deteccion de actividad vocal antes de la transcripcion.
- No hay benchmarks publicados de calidad de transcripcion, latencia ni consumo energetico para esta conversion.
- Sin descargas ni likes registrados y creado el 19 de diciembre de 2026: es un artefacto muy reciente y poco validado por la comunidad.
- La licencia Apache-2.0 cubre la conversion, pero conviene revisar las condiciones de cada modelo de origen antes de uso comercial.
- Las verificaciones de paridad reportadas estan limitadas a similitud coseno del encoder, no a comparaciones extremo a extremo con transcripciones de referencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/taagedal/whisper-encoders-coreml
- Modelos de origen (noruego): https://huggingface.co/NbAiLab/nb-whisper-large
- Modelos de origen (noruego, verbatim): https://huggingface.co/NbAiLab/nb-whisper-large-verbatim
- Modelos de origen (noruego, medium): https://huggingface.co/NbAiLab/nb-whisper-medium
- Modelos de origen (noruego, small): https://huggingface.co/NbAiLab/nb-whisper-small
- Modelos de origen (noruego, base): https://huggingface.co/NbAiLab/nb-whisper-base
- Modelos de origen (noruego, tiny): https://huggingface.co/NbAiLab/nb-whisper-tiny
- Modelos de origen (sueco, large): https://huggingface.co/KBLab/kb-whisper-large
- Modelos de origen (sueco, medium): https://huggingface.co/KBLab/kb-whisper-medium
- Modelos de origen (sueco, small): https://huggingface.co/KBLab/kb-whisper-small
- Modelos de origen (sueco, base): https://huggingface.co/KBLab/kb-whisper-base
- Modelos de origen (sueco, tiny): https://huggingface.co/KBLab/kb-whisper-tiny
