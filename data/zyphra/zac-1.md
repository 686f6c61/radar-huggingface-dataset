# Zyphra/ZAC-1

## Resumen

ZAC-1 (Zyphra Audio Codec 1) es un códec neuronal de voz a 44,1 kHz desarrollado por Zyphra. No es un modelo de lenguaje generativo, sino un autoencoder de audio que comprime y reconstruye senales de voz en una representacion discreta de 15 Hz con 10 codebooks de 4096 entradas cada uno, lo que equivale a 120 bits por frame (unos 1800 bps). Es el códec utilizado dentro de ZONOS3-Mini, el modelo de text-to-speech de la misma compania.

Su relevancia radica en la calidad de la representacion para entrenar modelos TTS: segun la model card, un modelo TTS entrenado con ZAC-1 logra una reduccion de 10x en la tasa de error de palabras (WER) frente a uno entrenado con DAC bajo restricciones de datos similares, con mejor similitud acustica. Frente a S1-DAC y MOSS v2 obtiene resultados comparables con mejor compresion.

La arquitectura combina un codebook 0 semantico (destilado de un teacher Wav2Vec2-BERT 2.0 congelado), nueve codebooks acusticos residuales RVQ y un decodificador iSTFT multi-resolucion causal. Los pesos estan disponibles en safetensors y GGUF, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder neuronal de audio: encoder acustico + rama semantica + cuantizador RVQ (10 codebooks) + decodificador iSTFT multi-resolucion causal |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; frames de 15 Hz, 10 codebooks de 4096 entradas, 2940 muestras por frame a 44,1 kHz |
| Tipos de cuantizacion | f16 y f32 en GGUF; fp32 y bf16 en safetensors |
| Idiomas soportados | No disponible (es un codec de audio, no un modelo de lenguaje) |
| Licencia | Apache-2.0 (el teacher Wav2Vec2-BERT 2.0 subyacente es MIT) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

ZAC-1 es un codec de audio de tipo RVQ (residual vector quantization). El codebook 0 es semantico y se destila de un teacher Wav2Vec2-BERT 2.0 congelado (primeras 16 capas, licencia MIT). Los codebooks 1 a 9 forman un RVQ acustico residual. La sintesis de la onda se realiza con un decodificador iSTFT multi-resolucion causal, lo que permite inferencia en streaming. Cada frame representa 2940 muestras a 44,1 kHz (unos 66,7 ms) y se emite a 15 Hz.

Los pesos corresponden al codec de ZONOS3-Mini (carpeta `autoencoder/`): paso de entrenamiento 600.000 para el codec y 50.000 para las cabezas del decodificador. Los tensores de los GGUF son identicos byte a byte a los de ZONOS3-Mini. No se detalla en la informacion disponible el numero de tokens de audio ni la composicion del dataset de entrenamiento.

El repositorio incluye dos variantes del decodificador: `keep2_plain` (poda de etapas: decoder.0 conserva 2 de 32 capas y las etapas 2/4/6/8 conservan 2 de 12, aproximadamente 3x mas rapida) y `full_mr` (tamano completo). El encoder solo esta disponible en CUDA en la version PyTorch.

## Capacidades

- Codificacion de voz a 44,1 kHz en codigos discretos: `encode()` devuelve tensores int32 de forma `[ceil(N / 2940), 10]`.
- Decodificacion de codigos a forma de onda mediante iSTFT causal, apta para streaming.
- Extraccion de caracteristicas de audio (pipeline `feature-extraction` en Hugging Face).
- Representacion semantica en el codebook 0, util para tareas que requieren contenido linguistico ademas de acustica.
- Soporte de inferencia en PyTorch via Transformers (desde fuente) y via `torch.hub`.
- Soporte de inferencia en C++/ggml mediante los CLI `zac-cli` (decodificador) y `zac-encoder-cli` (encoder y teacher semantico).
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Entrenamiento de modelos TTS: ZAC-1 actua como tokenizador de audio para modelos de sintesis de voz; la model card reporta una reduccion de 10x en WER frente a DAC bajo las mismas restricciones de datos, por lo que es adecuado como representacion objetivo en pipelines de TTS.
- Streaming de voz de baja latencia: al operar a 15 Hz con decodificador causal, permite sintetizar audio de forma incremental en aplicaciones de voz en tiempo real.
- Compresion de audio para transmision: 10 codebooks de 4096 entradas a 15 Hz equivalen a unos 1800 bps, adecuado para envio de voz por canales de bajo ancho de banda.
- Reconstruccion y mejora de voz: el autoencoder puede emplearse para codificar y reconstruir grabaciones, con la variante `full_mr` cuando prima la calidad y `keep2_plain` cuando prima la velocidad.
- Investigacion en representaciones discretas de audio: el codebook semantico destilado de Wav2Vec2-BERT 2.0 permite estudiar la separacion entre contenido linguistico y acustica.
- Despliegue en entornos sin GPU: los GGUF f16/f32 con los CLI en C++/ggml permiten ejecutar el decodificador y el encoder en CPU, util para integracion en aplicaciones de escritorio.
- Extraccion de caracteristicas para modelos de audio descendentes: el pipeline `feature-extraction` permite usar los codigos como entrada de clasificadores o modelos de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card solo reporta comparaciones cualitativas: reduccion de 10x en WER frente a DAC bajo restricciones de datos similares, mejor similitud acustica, y resultados comparables a S1-DAC y MOSS v2 con mejor compresion. No se proporcionan cifras concretas de WER, MOS ni tasas de compresion medidas.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de fichero): decodificador `keep2_plain` en f16, unos 0,45 GB de pesos; decodificador `full_mr` en f16, unos 2,20 GB; encoder en f32, unos 4,03 GB; teacher semantico en f32, unos 1,55 GB. La VRAM real sera algo superior por activaciones y buffers.
- El encoder en PyTorch es solo CUDA segun la model card; el decodificador puede ejecutarse tambien en CPU.
- GPU recomendadas: no hay datos especificos del autor. Por tamano de pesos, cualquier GPU consumer con 8 GB o mas deberia poder cargar el decodificador `full_mr` en f16; el encoder completo en f32 requiere aproximadamente 6 GB o mas.
- Cabe en GPU consumer: si, el decodificador con holgura; el encoder requiere al menos una GPU de gama media-alta.
- Opciones de despliegue: Transformers (desde fuente), `torch.hub`, y CLI en C++/ggml (`zac-cli`, `zac-encoder-cli`) con los GGUF incluidos.
- Latencia y throughput: no disponibles. La variante `keep2_plain` se describe como aproximadamente 3x mas rapida que `full_mr`.

## Comparativa con modelos similares

| Modelo | Tipo | Frecuencia / tasa | Compresion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZAC-1 | Codec neuronal RVQ + iSTFT causal | 44,1 kHz, 15 Hz, 10 codebooks de 4096 | ~1800 bps | Apache-2.0 | Hugging Face (safetensors, GGUF) |
| DAC | Codec neuronal RVQ | No disponible en la informacion | No disponible | No disponible | No disponible |
| S1-DAC | Codec neuronal | No disponible en la informacion | Peor que ZAC-1 segun la model card | No disponible | No disponible |
| MOSS v2 | Codec neuronal | No disponible en la informacion | Peor que ZAC-1 segun la model card | No disponible | No disponible |

La model card afirma que ZAC-1 obtiene resultados comparables a S1-DAC y MOSS v2 con mejor compresion, y una reduccion de 10x en WER frente a DAC en entrenamiento de TTS. No se dispone de cifras detalladas de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- Es un codec de audio, no un modelo de lenguaje: no genera texto ni responde instrucciones.
- El encoder en PyTorch esta limitado a CUDA; no hay version CPU del encoder en PyTorch (si en ggml).
- La variante `keep2_plain` del decodificador esta podada y puede degradar la calidad frente a `full_mr`; no se publican metricas de la degradacion.
- No se detallan sesgos ni comportamiento fuera del dominio de voz; el entrenamiento se describe como orientado a speech.
- Riesgo de artefactos en la reconstruccion de audio fuera de la distribucion de entrenamiento: no se documentan evaluaciones de robustez.
- Los pesos del teacher semantico derivan de `facebook/w2v-bert-2.0` (MIT); conviene revisar las condiciones de ambas licencias en uso comercial.
- El repositorio ocupa 23,0 GB en total; el despliegue completo requiere espacio en disco considerable.
- No hay datos publicados de latencia, throughput ni benchmarks numericos, lo que dificulta la comparacion objetiva en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Zyphra/ZAC-1
- Repositorio GitHub (codigo, uso, streaming y CLI C++/ggml): https://github.com/Zyphra/ZAC-1
- ZONOS3-Mini en Hugging Face: https://huggingface.co/Zyphra/ZONOS3-Mini
- Post tecnico ZONOS3-Mini: https://www.zyphra.com/our-work/zonos3-mini
- Detalles de entrenamiento y arquitectura: https://www.zyphra.com/our-work/zonos3-mini#training-and-architecture-details
- Documentacion de Transformers para ZAC: https://huggingface.co/docs/transformers/main/en/model_doc/zac
- Teacher semantico Wav2Vec2-BERT 2.0: https://huggingface.co/facebook/w2v-bert-2.0
