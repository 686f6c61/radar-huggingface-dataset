# StargateAfrica/Ukuzola-0.24B

## Resumen

Ukuzola-0.24B es un modelo de reconocimiento automatico del habla (ASR) desarrollado por StargateAfrica, centrado en las lenguas nguni de Sudafrica y Zimbabwe: zulu (isiZulu), xhosa (isiXhosa), ndebele (isiNdebele) y siswati (Siswati). Se trata de un ajuste fino de OpenAI Whisper Small orientado a acentos, patrones de habla y usos linguisticos sudafricanos.

El modelo se presenta como la variante nguni del modelo de entrada de la familia Ukuzola de StargateAfrica, con una orientacion explicita a investigacion, estudio academico, experimentacion y evaluacion. Su relevancia radica en cubrir lenguas bantu con escasos recursos publicos de ASR: el zulu cuenta con unos 15 millones de hablantes nativos, el xhosa con unos 10 millones, el siswati con unos 2 millones y el ndebele con alrededor de 1 millon.

La model card declara una reduccion notable del WER frente a `openai/whisper-small` en los dos conjuntos de evaluacion publicados (Mzansi Voice 100 y Mzansi Lekker Voice 100), lo que lo convierte en una referencia accesible (pesos GGML compatibles con whisper.cpp) para transcripcion en estas cuatro lenguas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Whisper (base: OpenAI Whisper Small); no se detallan mas detalles en la model card |
| Parametros totales | 0,24B (indicado en el identificador del modelo; no se detalla desglose) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; Whisper Small trabaja con ventanas de audio de hasta 30 s |
| Tipos de cuantizacion | Pesos publicados en formato GGML (`ggml-Ukuzola-0.24B.bin`); no se enumeran variantes adicionales |
| Idiomas soportados | Zulu (zu), xhosa (xh), ndebele (nr) y siswati (ss) |
| Licencia | Apache 2.0, con indicacion en la model card de que el uso comercial requiere autorizacion separada (contact@stargateafrica.org) |
| Formato de pesos | GGML (`.bin`), compatible con whisper.cpp / pywhispercpp |
| Tarea | Automatic speech recognition (ASR) transcripcion de voz a texto |
| Convencion de escritura | Alfabeto latino |
| Regiones principales | Sudafrica (hablantes nguni tambien en Zimbabwe y Eswatini) |

## Arquitectura y entrenamiento

La model card indica que Ukuzola-0.24B esta basado en OpenAI Whisper Small, un transformer encoder-decoder de 0,24B de parametros disenado para transcripcion y deteccion de idioma, con ventanas de audio de 30 segundos. No se detalla en la informacion disponible si el ajuste fue mediante fine-tuning completo, LoRA/adaptadores u otras tecnicas, ni datos sobre la composicion del corpus de entrenamiento, el numero de tokens o pares audio-transcripcion, ni si se aplico RLHF, DPO u otras etapas de alineacion.

Lo que si se documenta es la evaluacion comparativa frente al modelo base `openai/whisper-small` sobre dos conjuntos de prueba propios, con 100 enunciados por idioma. Los resultados muestran mejoras consistentes en las cuatro lenguas: en Mzansi Voice 100 el WER pasa de 5,091 a 0,059 en ndebele, de 5,297 a 0,075 en siswati, de 6,295 a 0,035 en xhosa y de 2,766 a 0,237 en zulu. Conviene leer estos numeros con cautela, porque la magnitud de la mejora (por ejemplo, WER de 0,035 %) sugiere un acento fuerte en habla limpia o en condiciones controladas, y no se aportan detalles del protocolo de grabacion.

## Capacidades

- Transcipcion de voz a texto en zulu, xhosa, ndebele y siswati.
- Deteccion y seleccion de idioma mediante el argumento `language` de la API Whisper (`zu`, `xh`, `nr`, `ss`).
- Reconocimiento de acentos y patrones de habla sudafricanos, segun la descripcion del autor.
- Generacion de segmentos con marcas temporales opcionales (la API de whisper.cpp permite `no_timestamps` y `single_segment`).
- Inferencia mediante pywhispercpp / whisper.cpp con pesos GGML, lo que permite ejecucion en CPU.
- No tiene capacidades de generacion de texto libre, vision, tool calling ni agentes; la tarea es exclusivamente ASR.
- No se documentan capacidades de traduccion entre idiomas ni de reconocimiento de hablantes.

## Casos de uso

- Investigacion academica en ASR para lenguas bantu: linea base reproducible para evaluar tecnicas de ajuste fino, aumento de datos o modelos de voz para lenguas nguni subrepresentadas.
- Transcripcion de entrevistas y trabajo de campo: grabaciones en zulu, xhosa, ndebele o siswati pueden transcribirse sin conexion con whisper.cpp y CPU, lo cual resulta util en contextos con conectividad limitada.
- Evaluacion comparativa de modelos ASR: sus dos benchmarks (Mzansi Voice 100 y Mzansi Lekker Voice 100) permiten comparar de forma directa frente a Whisper Small u otros modelos nguni.
- Estudio de variacion dialectal y acentos regionales: el autor destaca la adaptacion a acentos sudafricanos, lo que permite analizar el impacto del acento en la calidad de transcripcion.
- Prototipado de tecnologias de accesibilidad para comunidades nguni: subtitulado de contenido audiovisual, indexacion de archivos de audio o asistencia a personas con discapacidad auditiva en proyectos piloto de investigacion.
- Creacion de datasets etiquetados en un flujo de trabajo de anotacion asistida: transcripcion automatica como propuesta inicial que despues se revisa manualmente, reduciendo el coste de anotacion.

## Benchmarks y rendimiento

Control: `openai/whisper-small`. Test: `ggml-Ukuzola-0.24B.bin`. 100 enunciados por idioma en cada benchmark. ASR acustico puro; WER mas bajo es mejor. No se especifican unidades (por ejemplo, porcentaje) en la model card.

**Mzansi Voice 100** (dataset `StargateAfrica/mzansi_voice_100`)

| Idioma | Enunciados | WER control | WER test | Delta |
|---|---:|---:|---:|---:|
| nr | 100 | 5,091 | 0,059 | -5,032 |
| ss | 100 | 5,297 | 0,075 | -5,222 |
| xh | 100 | 6,295 | 0,035 | -6,259 |
| zu | 100 | 2,766 | 0,237 | -2,529 |

**Mzansi Lekker Voice 100** (dataset `StargateAfrica/mzansi_lekker_voice_100`)

| Idioma | Enunciados | WER control | WER test | Delta |
|---|---:|---:|---:|---:|
| nr | 100 | 5,091 | 0,059 | -5,032 |
| ss | 100 | 5,297 | 0,075 | -5,222 |
| xh | 100 | 3,680 | 0,528 | -3,152 |
| zu | 100 | 3,251 | 0,316 | -2,936 |

No se han publicado resultados de benchmarks independientes (Common Voice, Fleurs, MLS u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al ser un modelo de 0,24B en formato GGML, la inferencia puede ejecutarse en CPU; no se dispone de cifras oficiales de VRAM para GPU. Los pesos del repositorio ocupan 7,3 GB en total, aunque la model card no detalla a que corresponden (posibles variantes o assets adicionales).
- GPU recomendadas: no disponibles. Cualquier GPU GPU con soporte CUDA para whisper.cpp es suficiente por tamano, aunque no hay mediciones publicadas.
- Consumer GPU: cabe previsiblemente en GPUs de consumo, incluidas integradas, dado el tamano de 0,24B, pero no se aportan datos verificados.
- Opciones de despliegue: whisper.cpp / pywhispercpp (formato GGML); no se distribuyen pesos en safetensors ni variantes para vLLM o TGI, y no hay soporte documentado de Ollama.
- Latencia y throughput: no disponibles. El ejemplo de inferencia recomienda `n_threads=8` en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas objetivo | Contexto / audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ukuzola-0.24B (StargateAfrica) | 0,24B | Zulu, xhosa, ndebele, siswati | Ventanas de audio tipo Whisper (hasta 30 s) | Apache 2.0, con autorizacion expresa para uso comercial segun la model card | Pesos GGML en Hugging Face |
| OpenAI Whisper Small | 0,24B | ~99 idiomas | Ventanas de audio de hasta 30 s | MIT (Whisper original) | Pesos originales y variantes GGUF/GGML |
| MMS (Meta) | Familia diversa | Mas de 1000 idiomas | Specifico del modelo | CC-BY-NC 4.0 | Modelos en Hugging Face |
| Wav2Vec2-XLSR (Meta) | ~0,3B | 128 idiomas | Specifico del modelo | Apache 2.0 en la mayoria de versiones | Modelos en Hugging Face |

No hay en la informacion disponible benchmarks de Ukuzola-0.24B frente a MMS ni Wav2Vec2-XLSR, por lo que la comparativa de rendimiento solo puede hacerse frente a Whisper Small.

## Limitaciones y advertencias

- La model card indica que su uso previsto es investigacion, estudio academico, experimentacion y evaluacion.
- Restriccion de licencia: aunque el campo de licencia es Apache 2.0, la model card indica que el uso comercial requiere autorizacion separada y remite a contact@stargateafrica.org. Esta contradiccion debe resolverse antes de cualquier despliegue productivo.
- Rendimiento dependiente de acento, dialecto, velocidad de habla, ruido de fondo, calidad de grabacion y cambios de idioma dentro de una frase (code-switching); la model card lo advierte expresamente.
- Los benchmarks publicados tienen solo 100 enunciados por idioma y proceden de conjuntos propios; no hay validacion externa.
- El modelo es especificamente nguni: para otros idiomas africanos o el espanol no hay datos de rendimiento.
- No se distribuyen pesos en safetensors, lo que limita su uso en ecosistemas de transformers, vLLM u otros frameworks que no usan GGML.
- No hay informacion sobre sesgos, tasas de alucinacion (en ASR, inserciones de texto no presentes en el audio) ni comportamiento en audio largo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StargateAfrica/Ukuzola-0.24B
- Dataset Mzansi Voice 100: https://huggingface.co/datasets/StargateAfrica/mzansi_voice_100
- Dataset Mzansi Lekker Voice 100: https://huggingface.co/datasets/StargateAfrica/mzansi_lekker_voice_100
- pywhispercpp (repositorio citado en la model card): https://github.com/absadiki/pywhispercpp
- Contacto para uso comercial: contact@stargateafrica.org
