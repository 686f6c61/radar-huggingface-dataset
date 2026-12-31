# sahillatif0/whisper-small-sindhi-ggml

## Resumen

Whisper Small Sindhi GGML es una conversión al formato binario GGML de whisper.cpp del modelo de reconocimiento automático del habla (ASR) Whisper Small Sindhi, desarrollado por sahillatif0. El modelo original es un ajuste fino de Whisper Small de OpenAI sobre datos en sindhi, y esta versión empaqueta los pesos en un único fichero de 487,6 MB listo para su ejecución con whisper.cpp y su binding de Python `pywhispercpp`.

El modelo transcribe audio en sindhi a texto en escritura perso-árabe (سنڌي). Su relevancia práctica radica en que permite ejecutar ASR en sindhi en CPU sin necesidad de dependencias de PyTorch ni de GPUs, gracias a la conversión a GGML con pesos en FP16, vectores y embeddings posicionales en FP32, vocabulario y filtros mel incluidos en el mismo fichero.

El repositorio tiene un tamaño de 0,5 GB y se publica bajo licencia Apache 2.0. El autor indica que los 479 tensores fueron verificados frente a los pesos de origen y que se obtuvieron transcripciones en sindhi en las cuatro grabaciones de demostración de 25 segundos, aunque el WER del modelo original no se ha vuelto a medir para esta exportación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) en formato GGML para whisper.cpp |
| Parametros totales | 241 M (corresponden al modelo base Whisper Small) |
| Parametros activos | no disponible (denso, no MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | pesos en FP16; vectores y embeddings posicionales en FP32 (fichero de 487,6 MB) |
| Idiomas soportados | sindhi (código `sd`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGML binario (`ggml-small-sindhi.bin`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper Small de OpenAI (encoder-decoder transformer) y este repositorio es una conversión de formato, no un entrenamiento nuevo. El modelo base (`sahillatif0/whisper-small-sindhi`) es un ajuste fino sobre sindhi del Whisper Small original; los detalles concretos del dataset de ajuste fino, el número de tokens vistos, la composición de los datos y si hubo RLHF/DPO no están disponibles en la información proporcionada.

La innovación práctica de esta versión es la exportación a GGML: el fichero incluye los 479 tensores verificados uno a uno contra los pesos de origen, junto con el vocabulario y los filtros mel, de modo que el modelo se ejecuta con whisper.cpp en CPU. El autor ha comprobado la salida mediante el binding `pywhispercpp 1.5.3` sobre cuatro grabaciones de 25 segundos. No se documenta decodificación especulativa, atención lineal ni otras optimizaciones adicionales.

## Capacidades

- Reconocimiento automático del habla (ASR): transcribe audio en sindhi a texto en escritura perso-árabe (سنڌي).
- Ejecución en CPU mediante whisper.cpp y el binding de Python `pywhispercpp` (versión verificada 1.5.3).
- Procesamiento de audio en WAV PCM16 mono a 16 kHz, con fragmentos de hasta 30 segundos por ventana (comportamiento estándar de Whisper).
- Selección explícita del idioma mediante el código `-l sd`.
- Distribución en un único fichero auto-contenido con pesos, vocabulario y filtros mel.
- No se documentan capacidades de traducción, tool calling, agentes, visión, audio multilingüe ni modo de razonamiento adicional.

## Casos de uso

- Transcripción de entrevistas y testimonios en sindhi: el modelo convierte grabaciones de hasta 30 segundos por ventana (encadenables) en texto perso-árabe, ejecutándose en CPU con whisper.cpp sin infraestructura de GPU.
- Archivado y digitalización de audio histórico en sindhi: permite convertir archivos de audio en documentos de texto con un único binario, útil en bibliotecas y proyectos de preservación lingüística.
- Integración en aplicaciones web de transcripción de audio en sindhi: el binding `pywhispercpp` expone la inferencia en Python, de modo que un backend puede recibir un WAV de 16 kHz mono PCM16 y devolver el texto transcrito.
- Subtitulado y generación de transcripciones para vídeo en sindhi: al admitir el código de idioma `sd`, se puede procesar el audio de un vídeo por segmentos y obtener el texto correspondiente.
- Prototipado en entornos con recursos limitados: el fichero GGML de 487,6 MB y la ejecución en CPU hacen viable la inferencia en portátiles o servidores sin GPU para pruebas y desarrollo.
- Pipelines de análisis de audio en lengua sindhi en entornos locales/air-gapped: al no requerir PyTorch ni descargas adicionales, el modelo puede desplegarse en redes aisladas para transcribir grabaciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el autor ejecuta la inferencia en CPU, por lo que no se requiere VRAM.
- GPU recomendadas: no se documentan; el despliegue previsto es en CPU mediante whisper.cpp.
- ¿Cabe en GPU de consumo?: no aplica como requisito; el fichero de pesos es de 487,6 MB y puede cargarse en memoria para ejecución en CPU.
- Opciones de despliegue: whisper.cpp (binario `whisper-cli`) y el binding de Python `pywhispercpp` (verificado con la versión 1.5.3).
- Latencia y throughput estimados: no disponibles; el autor solo reporta comprobaciones funcionales exitosas en CPU sobre cuatro grabaciones de 25 segundos.
- Descarga: `hf download sahillatif0/whisper-small-sindhi-ggml ggml-small-sindhi.bin --local-dir .`

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper Small Sindhi GGML (este) | 241 M | 30 s por ventana (estándar Whisper) | No medido en esta exportación | Apache 2.0 | Hugging Face (GGML, whisper.cpp) |
| `sahillatif0/whisper-small-sindhi` (base) | 241 M | 30 s por ventana (estándar Whisper) | WER no disponible en la información proporcionada | No disponible | Hugging Face |
| Whisper Small original (OpenAI) | 241 M | 30 s por ventana (estándar Whisper) | Soporte de sindhi no es el foco | MIT/OpenAI | Hugging Face e implementaciones (whisper.cpp, Whisper) |

No se dispone de otros modelos específicos de ASR en sindhi en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- El WER del modelo original no se ha vuelto a medir tras la conversión; las pruebas del autor son funcionales sobre cuatro grabaciones de demostración, no una evaluación exhaustiva.
- El modelo está especializado en sindhi (`sd`); no se documenta soporte de otros idiomas ni capacidad de traducción.
- Ventana de procesamiento de 30 segundos propia de Whisper: los audios largos deben segmentarse.
- Formato de entrada restringido en los ejemplos del autor: WAV PCM16 mono a 16 kHz.
- Riesgo de alucinación y errores de transcripción en audio con ruido, dialectos o solapamientos: no se documentan evaluaciones al respecto.
- Sesgos del modelo base de ajuste fino: no están caracterizados en la información disponible.
- Licencia Apache 2.0, permisiva para uso comercial, pero el modelo se deriva de un ajuste fino cuyo procedencia y datos de entrenamiento no se detallan.
- El fichero GGML no cuantiza a FP32 los pesos principales (están en FP16), por lo que no se ofrecen variantes q4/q5/q8.
- Verificación del fichero: SHA-256 `e116093f9b96b74b02b709cc5b8f2a689789d8e965f39f4ec6ca14ed929bd2eb`.

## Enlaces

- Hugging Face: https://huggingface.co/sahillatif0/whisper-small-sindhi-ggml
- Modelo base: https://huggingface.co/sahillatif0/whisper-small-sindhi/tree/0e618e8bc5a3c838606c35500b8aab818c5d6b60
- Repositorio whisper.cpp: https://github.com/ggml-org/whisper.cpp
- Grabaciones de demostración: https://github.com/Sahillatif0/sindhi-asr/tree/main/web/public/samples
