# subtitleking/artpark-whisper-large-v3-vaani-hindi-onnx

## Resumen

artpark-whisper-large-v3-vaani-hindi-onnx es una conversion a ONNX del checkpoint Whisper large-v3 ajustado por ARTPARK e IISc Bengaluru sobre el conjunto de datos Vaani para reconocimiento automatico del habla en hindi. El modelo original, ARTPARK-IISc/whisper-large-v3-vaani-hindi, se ha exportado con Optimum para poder ejecutarse directamente en el navegador mediante Transformers.js y WebGPU, sin necesidad de servidor ni de enviar el audio fuera del dispositivo. La conversión la firma el usuario subtitleking y alimenta Wolfcaps, un generador de subtítulos gratuito que corre en cliente.

La relevancia practica de esta variante no esta en el modelo en si (que es el mismo Whisper large-v3 ajustado a hindi del autor original), sino en el empaquetado: encoder en fp16 y decoder fusionado cuantizado a 4 bits con past key values, lo que reduce el peso del repositorio a 2,1 GB y hace viable la inferencia en GPU de consumidor y en navegadores con WebGPU. Para desarrolladores web que necesitan transcripcion en hindi con privacidad por diseno, es una pieza directamente desplegable.

El modelo resuelve la transcripcion de audio en hindi (subtitulado, actas, dictado) en entornos donde no se puede depender de una API en la nube. Su contexto de audio sigue el estandar de Whisper (ventanas de 30 segundos) y la licencia Apache-2.0 del checkpoint original se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3), exportado a ONNX |
| Parametros totales | No disponible en la informacion proporcionada (Whisper large-v3 tiene ~1.550 M en el checkpoint base, dato no explicitado por el autor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 segundos (estandar Whisper; no se detalla en la model card) |
| Tipos de cuantizacion | Encoder fp16 con I/O fp32; decoder fusionado con past key values cuantizado a 4 bits (MatMul, bloque 32, simetrico) |
| Idiomas soportados | Hindi (`hi`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/encoder_model_fp16.onnx`, `onnx/decoder_model_merged_q4.onnx`), tokenizer y configs del checkpoint fuente |

## Arquitectura y entrenamiento

Se trata de Whisper large-v3, un transformer encoder-decoder para reconocimiento automatico del habla, en la version ajustada por ARTPARK e IISc Bengaluru sobre el corpus Vaani para hindi. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; esa informacion corresponde al checkpoint fuente ARTPARK-IISc/whisper-large-v3-vaani-hindi y no se reproduce aqui.

La innovacion de este repositorio es exclusivamente de formato e inferencia: exportacion con Optimum ONNX en modo `automatic-speech-recognition-with-past`, encoder en fp16 con entradas y salidas en fp32, y decoder fusionado (merge de `decoder_model` y `decoder_with_past_model`) cuantizado a 4 bits en las operaciones MatMul con bloques de 32 y cuantizacion simetrica. El proceso es reproducible con `tools/convert-whisper/` del repositorio SubtitleKing. El resultado son dos ficheros ONNX pensados para Transformers.js y ejecucion en WebGPU.

## Capacidades

- Reconocimiento automatico del habla en hindi (`hi`) a partir de audio.
- Generacion de transcripciones y subtitulos, uso declarado del modelo en Wolfcaps para subtitulos en hindi.
- Inferencia en navegador mediante Transformers.js y WebGPU, sin servidor y sin salida de datos del dispositivo.
- Ejecucion en ONNX Runtime (via Transformers.js) con decoder cuantizado a 4 bits y past key values para decodificacion autoregresiva eficiente.
- No se documentan capacidades de traduccion, deteccion de idioma, tool calling, agentes, vision ni audio generation en la informacion disponible.

## Casos de uso

- Subtitulado en navegador: integracion directa en un editor web (como Wolfcaps) que transcribe videos en hindi en el cliente; el audio no abandona el dispositivo, lo que simplifica el cumplimiento de privacidad.
- Transcripcion de reuniones y clases en hindi: grabaciones de 30 segundos por ventana procesadas localmente en un portatil con GPU o en un equipo de escritorio con WebGPU.
- Actas y notas de voz en aplicaciones PWA: el modelo se carga como asset ONNX y permite dictado offline en hindi sin backend.
- Accesibilidad web: generacion de subtitulos para contenido en hindi dentro de un reproductor HTML5, con carga progresiva del modelo y ejecucion en el cliente.
- Prototipado rapido de ASR en hindi: Transformers.js permite probar el modelo en una pagina web sin montar infraestructura Python, util para validar calidad antes de pasar a produccion con vLLM o Whisper.cpp.
- Procesado por lotes en entornos con restricciones de red: al ser un paquete ONNX autocontenido de 2,1 GB, se puede distribuir a estaciones de trabajo aisladas y ejecutar con ONNX Runtime.
- Investigacion en ASR de bajo recurso: punto de partida reproducible para comparar el efecto de la cuantizacion 4-bit del decoder frente al checkpoint fp32 original en hindi.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 2,1 GB; el encoder fp16 ocupa la mayor parte y el decoder 4-bit es notablemente menor. No se proporcionan cifras de VRAM medidas por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada. El destino declarado es WebGPU, es decir, GPU integradas o dedicadas con soporte WebGPU en el navegador (Chrome/Edge en Windows, macOS reciente).
- GPU de consumidor: el tamano de 2,1 GB sugiere que puede caber en GPU de consumidor con 4 GB o mas de VRAM disponibles, aunque el autor no publica requisitos oficiales.
- Despliegue: Transformers.js sobre ONNX Runtime Web con WebGPU (via principal documentada). Al ser ONNX estandar, tambien puede ejecutarse con ONNX Runtime en Python u otros runtimes compatibles, aunque no esta documentado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| subtitleking/artpark-whisper-large-v3-vaani-hindi-onnx | No disponible (~1.550 M en Whisper large-v3) | Ventanas de 30 s | Hindi | Apache-2.0 | ONNX (fp16 + q4) | Hugging Face, 25 descargas |
| ARTPARK-IISc/whisper-large-v3-vaani-hindi | No disponible (~1.550 M) | Ventanas de 30 s | Hindi | Apache-2.0 | Safetensors (checkpoint fuente) | Hugging Face |
| openai/whisper-large-v3 | ~1.550 M | Ventanas de 30 s | Multilingue | MIT | Safetensors, ONNX, GGUF | Hugging Face, ampliamente desplegado |

La comparativa es cualitativa: no hay benchmarks publicados para esta variante. Frente al checkpoint fuente, la diferencia es el formato (ONNX cuantizado frente a safetensors) y el publico objetivo (navegador). Frente a Whisper large-v3 original, este modelo esta ajustado especificamente a hindi, mientras que el original cubre mas idiomas.

## Limitaciones y advertencias

- Solo soporta hindi (`hi`); no debe usarse para otros idiomas sin reentrenamiento o cambio de checkpoint.
- La cuantizacion 4-bit del decoder puede introducir degradacion de calidad frente al checkpoint fp32/fp16 original; no hay evaluaciones publicadas que la cuantifiquen.
- Riesgo de alucinacion tipico de Whisper en audio ruidoso, silencios o segmentos musicales; conviene aplicar deteccion de voz y filtros de repeticion en produccion.
- Sesgos: no se documentan analisis de sesgo en la model card; al estar ajustado sobre Vaani, el rendimiento dependera de la cobertura dialectal y de dominio de ese corpus.
- Licencia Apache-2.0: permite uso comercial con atribucion; el autor pide citar el trabajo de ARTPARK-IISc.
- No hay benchmarks ni requisitos de hardware publicados por el autor; cualquier estimacion de rendimiento en produccion debe validarse con una prueba propia.
- El repositorio solo cambia el formato; cualquier incidencia de calidad del modelo debe reportarse contra el checkpoint fuente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/subtitleking/artpark-whisper-large-v3-vaani-hindi-onnx
- Checkpoint fuente: https://huggingface.co/ARTPARK-IISc/whisper-large-v3-vaani-hindi
- Organizacion autora del modelo: https://huggingface.co/ARTPARK-IISc
- Transformers.js: https://github.com/huggingface/transformers.js
- Aplicacion que usa el modelo: https://wolfcaps.com
- Generador de subtitulos en hindi: https://wolfcaps.com/hindi-subtitle-generator
