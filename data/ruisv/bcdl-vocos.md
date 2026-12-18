# ruisv/bcdl-vocos

## Resumen

`ruisv/bcdl-vocos` es un vocoder Vocos a 16 kHz compilado en formato `.hbm` para los aceleradores BPU de las placas D-Robotics RDK S100 y S100P. No se distribuye como pesos entrenables, sino como artefacto de inferencia listo para cargar: no requiere exportación a ONNX, calibración ni invocación de `hb_compile` por parte del usuario. Se integra a través de BCDL, una biblioteca de inferencia y medios en C++17 con bindings de Python para la serie RDK S.

El modelo convierte espectrogramas log-mel de 80 bandas (16 kHz, hop 256) en audio PCM de 16 kHz, devolviendo magnitud logarítmica y fase. Es la segunda mitad del par text-to-speech de `ruisv/bcdl-matcha-tts` y es compatible con cualquier modelo acústico que emita log-mel de 80 bandas a 16 kHz con hop 256. Su relevancia reside en que ofrece síntesis de voz en tiempo real en hardware embebido con un factor de tiempo real medido de 0,0026 en una S100P.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vocos (vocoder neuronal basado en dominio de frecuencia, upstream `vocos-16khz-univ`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; procesa 256 frames = 4,1 s por llamada, con chunking solapado de 32 frames) |
| Tipos de cuantizacion | int16 (todo el grafo en int16; se descartaron int8 y mezcla int16-tail por degradación de fase) |
| Idiomas soportados | no disponible (depende del modelo acústico que lo alimente; el par Matcha-TTS zh-en soporta chino e inglés) |
| Licencia | Apache-2.0 (pesos y artefacto compilado); código Vocos MIT; BCDL Apache-2.0 |
| Formato de pesos | `.hbm` (compilado BPU, 17,4 MB), fichero `vocos_16k_t256_int16_nashm.hbm` |

## Arquitectura y entrenamiento

El modelo es un vocoder Vocos en su variante de 16 kHz (`vocos-16khz-univ`), publicada junto a Matcha-TTS zh-en por `dengcunqin`. El grafo compilado toma 80-band log-mel y produce magnitud logarítmica y fase. El grafo se corta antes de las operaciones `exp`, `cos` y `sin`: el compilador genera versiones cuantizadas de cos y sin que degradan la fase, por lo que BCDL calcula esas funciones y la STFT inversa en CPU.

La cuantización elegida es int16 en todo el grafo, medida en lugar de asumida: se construyeron variantes int8 y de mezcla int16-tail, y en int8 la mitad de las celdas audibles del espectrograma quedaban a más de 3 dB del modelo en coma flotante, aunque un reconocedor transcribiese de forma similar. La receta de conversión (exportación a ONNX, calibración, configuración de `hb_compile` y números de aceptación) es pública en `bcdl-model-zoo`. Los datos de entrenamiento del vocoder y del modelo acústico emparejado no se han divulgado.

## Capacidades

- Síntesis de voz (vocoder) a partir de log-mel de 80 bandas, 16 kHz, hop 256.
- Salida de PCM float32 a 16 kHz.
- Procesamiento por chunks con solapamiento de 32 frames y costuras exactas, lo que permite sintetizar audios más largos que los 4,1 s de una llamada.
- Integración con cualquier modelo acústico que emita log-mel de 80 bandas a 16 kHz con hop 256 (no solo Matcha-TTS).
- Inferencia en BPU de RDK S100 y S100P con BCDL (bindings de Python y C++17).
- No soporta generación de texto, tool calling, agentes, visión ni razonamiento multi-paso: es exclusivamente un vocoder.

## Casos de uso

- Síntesis de voz en robótica embebida: en una RDK S100P, el vocoder completa 3 s de audio en 7,9 ms (factor de tiempo real 0,0026), lo que permite generar respuestas habladas en tiempo real en un robot sin GPU.
- Asistente de voz local en dispositivos edge: combinado con un modelo acústico Matcha-TTS, forma un pipeline TTS completo en la placa, sin depender de la nube.
- Sistemas de megafonía o avisos industriales: generación de anuncios hablados a partir de texto en un dispositivo con presupuesto de cómputo y memoria reducido (el artefacto ocupa 17,4 MB).
- Integración en pipelines de accesibilidad: lectura en voz alta de texto en dispositivos de bajo consumo con latencia de milisegundos.
- Prototipado de TTS multilingüe (chino-inglés) con el par `ruisv/bcdl-matcha-tts`, usando el vocoder como etapa final.
- Evaluación y reproducción de resultados: la receta de conversión pública en `bcdl-model-zoo` permite reconstruir el artefacto o recompilarlo para otras configuraciones.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Una llamada de 256 frames, BPU | 1,26 ms |
| 3 s de audio extremo a extremo (BPU 1,3 ms, exp/cos/sin 2,5 ms, STFT inversa 4,1 ms) | 7,9 ms, factor de tiempo real 0,0026 |
| Distancia log-espectral frente al modelo float (60 frases retenidas) | 0,54 dB sobre celdas audibles (dentro de 40 dB del pico); 0,3–0,4 % de celdas a más de 3 dB |

Las mediciones se realizaron con `hrt_model_exec perf`, un hilo, 300 frames, mínimo de tres rondas alternando ficheros. El tiempo de BPU no incluye el pre/post-procesado en CPU, que se detalla por tarea en los resultados de benchmark de BCDL.

## Requisitos de hardware

- Hardware objetivo: acelerador BPU de D-Robotics RDK S100 o RDK S100P (formato `.hbm`).
- VRAM/HBM estimada: el artefacto ocupa 17,4 MB; no se especifica el consumo de memoria HBM en ejecución.
- GPU recomendadas: no aplica; el modelo está compilado para BPU, no para GPU.
- Cabe en GPU consumer: no, es un artefacto específico de BPU y no se distribuye en formato GGUF ni safetensors.
- Despliegue: BCDL (instalación vía `conda install -c https://mirrors.ruis.ai/conda -c conda-forge bcdl`), con API de Python `bcdl.VocosVocoder` y bindings C++17.
- Latencia y throughput: 1,26 ms por llamada de 256 frames en BPU; 7,9 ms para 3 s de audio extremo a extremo en S100P (factor de tiempo real 0,0026).

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ruisv/bcdl-vocos` | Vocoder Vocos 16 kHz | `.hbm` (BPU) | RDK S100/S100P | Apache-2.0 (datos de entrenamiento no divulgados) | Hugging Face, 0 descargas |
| Vocos `vocos-16khz-univ` (upstream) | Vocoder Vocos 16 kHz | pesos PyTorch | GPU/CPU | Apache-2.0 | GitHub gemelo-ai/vocos; ModelScope |
| Matcha-TTS zh-en (`dengcunqin/matcha_tts_zh_en_20251010`) | Modelo acústico (no vocoder) | pesos | GPU/CPU | Apache-2.0 | ModelScope |

No se dispone de datos de benchmarks comparativos con otros vocoders en la información proporcionada.

## Limitaciones y advertencias

- Los datos de entrenamiento del vocoder y del modelo acústico emparejado no se han divulgado; es un hueco a revisar antes de un producto comercial, aunque la licencia declarada es Apache-2.0.
- El grafo excluye `exp`, `cos` y `sin`: esas operaciones y la STFT inversa se ejecutan en CPU, por lo que la latencia total depende del procesador de la placa.
- La cuantización int8 se descartó por degradación de fase (la mitad de celdas audibles a más de 3 dB); no se recomienda recompilar a int8 para este uso.
- El artefacto está compilado exclusivamente para BPU de RDK S100/S100P; no es portable a GPU ni a otras plataformas sin recompilación.
- El modelo solo genera audio a partir de log-mel; no incluye capacidades de texto, razonamiento ni agentes.
- Los idiomas soportados dependen del modelo acústico que lo alimente; el vocoder en sí no está etiquetado con idiomas.
- No se han publicado resultados de benchmarks comparativos frente a otros vocoders en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ruisv/bcdl-vocos
- Par TTS: https://huggingface.co/ruisv/bcdl-matcha-tts
- BCDL (repositorio): https://github.com/ruisv/bcdl
- BCDL API Python: https://github.com/ruisv/bcdl/blob/main/docs/API.md
- BCDL API Python (chino): https://github.com/ruisv/bcdl/blob/main/docs/API.zh.md
- Resultados de benchmark BCDL: https://github.com/ruisv/bcdl/blob/main/benchmarks/RESULTS.md
- Receta de conversión: https://github.com/ruisv/bcdl-model-zoo
- Vocos upstream: https://github.com/gemelo-ai/vocos
- Matcha-TTS zh-en: https://modelscope.cn/models/dengcunqin/matcha_tts_zh_en_20251010
