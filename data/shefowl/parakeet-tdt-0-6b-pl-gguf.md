# shefowl/parakeet-tdt-0.6b-pl-GGUF

## Resumen

Parakeet TDT 0.6B Polish GGUF es una cuantización en formato GGUF del modelo de reconocimiento automático del habla (ASR) `shefowl/parakeet-tdt-0.6b-pl`, publicado por el mismo autor bajo el identificador `shefowl/parakeet-tdt-0.6b-pl-GGUF`. El modelo base es un ajuste fino al polaco de la familia Parakeet de NVIDIA, basada en la arquitectura TDT (Token-and-Duration Transducer), y este repositorio proporciona los pesos convertidos y cuantizados para su uso con NeMo-Speech.cpp, lo que permite inferencia offline en CPU sin dependencia de Python ni del stack de NeMo.

La relevancia de esta ficha es doble. Por un lado, ofrece una alternativa práctica para desplegar ASR en polaco en entornos sin GPU, con ficheros que van desde 421 MB (Q4_K) hasta 1,3 GB (F16). Por otro, el autor publica una comparación de WER contra el modelo completo en Transformers sobre tres conjuntos de prueba, lo que permite evaluar con datos concretos el coste de la cuantización. El modelo tiene 637.329.158 parámetros reales (según safetensors) y está licenciado bajo CC-BY-4.0.

El repositorio está orientado a un caso de uso muy específico: transcripción de audio en polaco en local, con CPU, para aplicaciones de dictado, subtitulado o procesamiento por lotes. No es un modelo generativo de texto ni un LLM, sino un sistema ASR especializado y monolingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), familia Parakeet de NVIDIA |
| Parametros totales | 637.329.158 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_K |
| Idiomas soportados | polaco (pl) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (tambien existe el modelo base en formato NeMo `.nemo` y en Transformers) |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino al polaco de la familia Parakeet TDT de NVIDIA. La arquitectura TDT (Token-and-Duration Transducer) es una variante de los transductores RNN-T en la que el decodificador predice conjuntamente el token y su duración, lo que reduce el número de pasos de decodificación y mejora la eficiencia frente a los transductores clásicos. El modelo tiene 0,6 mil millones de parámetros y está especializado en transcripción de audio a texto en polaco.

No se dispone en la información proporcionada de detalles sobre el número de horas de audio de entrenamiento, la composición del dataset, ni si hubo etapas de ajuste fino supervisado o técnicas de aumento de datos. Tampoco se documentan innovaciones adicionales más allá de la propia arquitectura TDT. Los ficheros GGUF de este repositorio se generaron a partir del checkpoint `.nemo` con el script `convert_model.py` de NeMo-Speech.cpp, usando las opciones `--outtype f16`, `q8_0` y `q4_k`.

## Capacidades

- Reconocimiento automático del habla (ASR) en polaco: transcripción de audio a texto.
- Funcionamiento offline en CPU mediante NeMo-Speech.cpp, sin necesidad de Python.
- Tres niveles de cuantización para ajustar el equilibrio entre tamaño, velocidad y precisión.
- Procesamiento por lotes de directorios de audio mediante la CLI `nemo-speech transcribe`.
- Salida de transcripciones a un directorio de salida configurable.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.
- No es multilingüe: únicamente polaco.

## Casos de uso

- Dictado médico en polaco: el autor evalúa el modelo sobre el conjunto ADMEDVOICE (dictado médico) con un WER del 12,11 % en Q8_0, lo que lo hace adecuado para borradores de informes clínicos que luego revisa un profesional.
- Subtitulado y transcripción de conversaciones: sobre el conjunto SpokesBiz (conversaciones) el WER es del 14,43 % en Q8_0, útil para generar subtítulos o actas de reuniones que se revisan posteriormente.
- Procesamiento por lotes en servidores sin GPU: con Q8_0 a unas 30 veces tiempo real en un Ryzen 7 7700X, se pueden transcribir horas de audio en minutos en hardware de consumo.
- Aplicaciones de escritorio o integraciones locales: al no requerir Python ni el stack de NeMo, el binario de NeMo-Speech.cpp y el fichero GGUF se pueden empaquetar en herramientas de escritorio o contenedores ligeros.
- Transcripción de audio de baja latencia en CPU: el fichero Q4_K (421 MB) permite despliegues con requisitos de memoria muy ajustados, a costa de aproximadamente medio punto de WER adicional.
- Archivado y búsqueda de contenido audiovisual en polaco: transcripción masiva de archivos para indexación y búsqueda textual, donde la velocidad en CPU y el tamaño reducido del modelo simplifican la infraestructura.

## Benchmarks y rendimiento

El autor publica WER (%) sobre las primeras 100 locuciones de tres conjuntos de prueba (FLEURS, dictado médico ADMEDVOICE y conversaciones SpokesBiz), comparando cada cuantización con el modelo completo en Transformers (BF16):

| Fichero | Tamano | FLEURS | Medico | Conversaciones | Mismo texto que el modelo completo |
|---|---|---|---|---|---|
| Modelo completo (Transformers, BF16) | 2,5 GB | 6,18 | 12,26 | 14,21 | — |
| `parakeet-tdt-0.6b-pl.f16.gguf` | 1,3 GB | 6,23 | 11,74 | 14,54 | 91–97 % |
| `parakeet-tdt-0.6b-pl.q8_0.gguf` | 714 MB | 6,28 | 12,11 | 14,43 | 90–96 % |
| `parakeet-tdt-0.6b-pl.q4_k.gguf` | 421 MB | 6,87 | 12,63 | 14,77 | 59–73 % |

Según el autor, F16 y Q8_0 están dentro del ruido respecto al modelo completo, mientras que Q4_K cuesta aproximadamente medio punto de WER. No se han publicado otros benchmarks (por ejemplo, comparativas con otros modelos ASR en polaco) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso principal, ya que el objetivo es ejecución en CPU.
- GPU recomendadas: no disponible; el autor no documenta requisitos de GPU para esta conversión.
- Cabe en GPU de consumo: no disponible como dato verificado; el tamaño de los ficheros (421 MB a 1,3 GB) sugiere que cabría en GPUs de consumo, pero no se confirma en la información.
- Opciones de despliegue: NeMo-Speech.cpp (CLI `nemo-speech transcribe`), con soporte de `--device cpu` y `--output-dir`.
- Latencia y throughput: Q8_0 corre a unas 30 veces tiempo real en un Ryzen 7 7700X según el autor. No se proporcionan datos de latencia para otras configuraciones.

## Comparativa con modelos similares

No se dispone en la información proporcionada de comparativas con otros modelos ASR en polaco (por ejemplo, Whisper o variantes de wav2vec2). La única comparación documentada es interna, entre las distintas cuantizaciones de este mismo modelo y el modelo completo en Transformers, recogida en la tabla de benchmarks.

| Modelo | Parametros | Contexto | WER (FLEURS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parakeet TDT 0.6B PL (Q8_0) | 637 M | no disponible | 6,28 | CC-BY-4.0 | GGUF en HF |
| Parakeet TDT 0.6B PL (modelo completo) | 637 M | no disponible | 6,18 | CC-BY-4.0 | NeMo/Transformers |
| Otros modelos ASR en polaco | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo monolingüe: solo transcribe polaco; no soporta otros idiomas.
- Es un modelo ASR, no un LLM: no genera texto libre, no razona ni admite instrucciones conversacionales.
- Riesgo de errores de transcripción en audio con ruido, acentos marcados o vocabulario especializado; el WER en conversaciones (14,43 % en Q8_0) es notablemente superior al de FLEURS (6,28 %).
- La cuantización Q4_K degrada la fidelidad: solo el 59–73 % de las transcripciones coinciden con el texto del modelo completo, frente al 90–96 % de Q8_0.
- Los benchmarks publicados se basan en las primeras 100 locuciones de cada conjunto, una muestra limitada que no garantiza el rendimiento en dominios no evaluados.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario citar al autor y respetar los términos de la licencia.
- No se documentan sesgos específicos ni el impacto de la cuantización en dominios distintos de los tres evaluados.
- Dependencia de NeMo-Speech.cpp: el despliegue requiere compilar esta herramienta, lo que añade complejidad frente a soluciones con Python.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/shefowl/parakeet-tdt-0.6b-pl-GGUF
- Modelo base en Hugging Face: https://huggingface.co/shefowl/parakeet-tdt-0.6b-pl
- NeMo-Speech.cpp (GitHub): https://github.com/NVIDIA/NeMo-Speech.cpp
