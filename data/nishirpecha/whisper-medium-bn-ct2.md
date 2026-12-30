# NishirPecha/whisper-medium-bn-ct2

## Resumen

whisper-medium-bn-ct2 es una conversion a CTranslate2 del modelo de reconocimiento automatico del habla whisper-medium de OpenAI, afinado para bengali (codigo de idioma `bn`) y publicado por el usuario NishirPecha. El modelo resuelve la transcripcion de audio en bengali con la arquitectura encoder-decoder tipo transformer de Whisper, en su variante medium de 769 millones de parametros, y se distribuye en el formato optimizado que consume faster-whisper, lo que permite inferencia en CPU con cuantizacion y en GPU con menor huella de memoria que los pesos originales.

Su relevancia practica es acotada pero concreta: el bengali es un idioma con cobertura limitada en los modelos ASR multilingues generalistas, y disponer de una version afinada y ya convertida a CTranslate2 reduce el trabajo de integracion en pipelines de transcripcion. El repositorio ocupa 1,6 GB, tiene licencia MIT y esta etiquetado como modelo derivado de `openai/whisper-medium`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium) |
| Parametros totales | 769 millones (arquitectura medium; dato no explicitado en la ficha del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 segundos propia de Whisper; no confirmado en el repo) |
| Tipos de cuantizacion | no disponible en la ficha; CTranslate2 admite int8, int8_float16 y float16 |
| Idiomas soportados | bengali (`bn`) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (safetensors, etiqueta `ctranslate2`) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-medium`, un encoder-decoder transformer disenado para transcripcion y traduccion de audio, y se ha afinado para bengali. La publicacion es una conversion a CTranslate2, el formato que emplea faster-whisper, lo que implica una reimplementacion optimizada de las capas de atencion y de los pesos para acelerar la inferencia. No se especifican en la informacion disponible los datos de entrenamiento, el numero de tokens de audio, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en bengali a partir de audio.
- Transcripcion con marcas de tiempo a nivel de segmento (capacidad propia de Whisper, no documentada explicitamente en el repo).
- Inferencia optimizada mediante faster-whisper y CTranslate2, con soporte de ejecucion en CPU y GPU.
- Compatibilidad con cuantizacion int8 para reducir requisitos de memoria.
- No hay evidencia en la informacion disponible de soporte multilingue adicional, tool calling, modo thinking ni capacidades de vision o audio aparte de la transcripcion.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente en bengali: el modelo convierte grabaciones de audio a texto para su indexacion y analisis posterior con la libreria faster-whisper.
- Subtitulado de videos y contenido multimedia en bengali: genera transcripciones con marcas de tiempo que se pueden incrustar como subtitulos en plataformas de video.
- Actas automaticas de reuniones y entrevistas en bengali: el pipeline de faster-whisper permite procesar lotes de audio en servidores sin GPU.
- Sistemas de voz a texto para aplicaciones de accesibilidad destinadas a usuarios bangladeshies, con despliegue en CPU cuantizada int8.
- Analisis de grabaciones en entornos con recursos limitados: el formato CTranslate2 reduce el coste de memoria frente a los pesos PyTorch originales.
- Integracion en pipelines de generacion de datos de entrenamiento para modelos de lenguaje en bengali, convirtiendo audio en texto de forma masiva.
- Transcripcion de contenido radiofonico o podcast en bengali para su posterior busqueda y archivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en el repo; para un Whisper medium de 769 millones de parametros, se suele necesitar en torno a 3-4 GB en float16, aunque el dato no esta confirmado aqui.
- GPU recomendadas: no especificadas; la arquitectura medium de Whisper se ha desplegado historicamente en GPUs como RTX 3090/4090, A100 o L4, sin datos de rendimiento en este repo.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo, aunque no se aporta medicion concreta.
- Opciones de despliegue: faster-whisper (formato CTranslate2 del repositorio); tambien se puede convertir a GGUF para llama.cpp u otros entornos, aunque no esta documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Formato | Licencia |
|---|---|---|---|---|
| whisper-medium-bn-ct2 | ~769 M | bengali | CTranslate2 | MIT |
| openai/whisper-medium | ~769 M | multilingue | PyTorch/safetensors | MIT |
| whisper-small-bn-ct2 (no verificado) | ~244 M | bengali | CTranslate2 | no disponible |
| ai4bharat IndicWhisper (no verificado) | no disponible | idiomas de India | no disponible | no disponible |

La comparativa se limita al modelo base de OpenAI, del que este es un afinado convertido; no hay datos de rendimiento publicados para contrastar con alternativas.

## Limitaciones y advertencias

- Solo se documenta el bengali como idioma; no se garantiza un buen comportamiento en otros idiomas.
- No se han publicado benchmarks ni evaluaciones de calidad (WER, CER) para esta version afinada.
- El riesgo de alucinacion en audio ruidoso o ambiguo es consustancial a Whisper y no hay datos especificos en el repositorio.
- El repositorio tiene 41 descargas y 0 likes, por lo que la validacion por la comunidad es muy limitada.
- La licencia MIT permite uso comercial, pero el usuario debe verificar las condiciones de los datos de entrenamiento original de Whisper.
- No se documenta el proceso de afinado ni las caracteristicas del conjunto de datos, lo que dificulta la trazabilidad y la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NishirPecha/whisper-medium-bn-ct2
- Modelo base: https://huggingface.co/openai/whisper-medium
- No se encontraron enlaces adicionales (papers, repos, demos) en la informacion proporcionada.
