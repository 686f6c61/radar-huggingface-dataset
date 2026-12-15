# strangelab/wav2vec2-large-xlsr-53-dutch-whisperx-fp16-storage

## Resumen

`strangelab/wav2vec2-large-xlsr-53-dutch-whisperx-fp16-storage` es un checkpoint de alineamiento forzado de palabras en neerlandes, derivado del modelo `jonatasgrosman/wav2vec2-large-xlsr-53-dutch`, pensado para usarse como modelo de alineamiento dentro de WhisperX. Su proposito no es transcribir audio, sino asignar marcas temporales de inicio y fin a cada palabra a partir de una transcripcion ya conocida, algo necesario para subtitulado, diarizacion y sincronizacion fina.

El cambio respecto al modelo original es exclusivamente de almacenamiento: los pesos se convierten a FP16 en formato safetensors, reduciendo el tamano de los ficheros de 1,26 GB a 631,01 MB sin modificar el vocabulario ni los 24 bloques del encoder. Segun las mediciones del autor sobre 64 grabaciones en neerlandes del corpus IFA, los tiempos devueltos son identicos a los del modelo de referencia en las 792 palabras evaluadas, con un error mediano de 35 ms y un percentil 90 de 96 ms frente a etiquetas humanas.

Es relevante ahora porque WhisperX depende de modelos de alineamiento especificos por idioma y su descarga puede ser un cuello de botella en despliegues con recursos limitados; este checkpoint ofrece el mismo comportamiento de alineamiento con aproximadamente la mitad del peso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (encoder transformer con cabeza CTC), 24 bloques de encoder |
| Parametros totales | 315.478.695 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos almacenados en FP16; el autor reporta carga en FP32 en WhisperX 3.8.6 sobre CPU y uso con `--compute_type int8` |
| Idiomas soportados | Neerlandes (nl) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento

El modelo es un Wav2Vec2 large de XLSR-53, es decir, un encoder transformer de 24 bloques entrenado originalmente con aprendizaje auto-supervisado multilingue sobre 53 idiomas y afinado despues para reconocimiento de voz en neerlandes por Jonatas Grosman. La cabeza de salida es CTC, lo que permite obtener alineamientos por fotograma y, a partir de ellos, marcas temporales de palabras cuando se dispone de la transcripcion.

Este checkpoint concreto no ha sido reentrenado: Strange Lab tomo los pesos del checkpoint original y los convirtio a FP16 en safetensors para reducir el espacio de almacenamiento. Se conservan el vocabulario y los 24 bloques del encoder del modelo de alineamiento por defecto de WhisperX para neerlandes. No se documentan datos de entrenamiento adicionales, tecnicas de RLHF ni innovaciones de decodificacion; la unica modificacion es la precision de almacenamiento.

## Capacidades

- Alineamiento forzado de palabras en neerlandes: asigna tiempos de inicio y fin a cada palabra a partir de una transcripcion y de limites de frase proporcionados.
- Generacion de marcas temporales a nivel de palabra para WhisperX (`whisperx.load_align_model`).
- Integracion directa como modelo de alineamiento mediante el ID del repositorio en el Hub.
- Funcionamiento en CPU con cuantizacion int8 y en FP32 tras la carga, segun las pruebas del autor.
- Salida CTC compatible con el pipeline de WhisperX 3.8.6.
- No incluye transcripcion autonoma de audio, traduccion, vision, audio generativo ni tool calling.

## Casos de uso

- Subtitulado en neerlandes: WhisperX transcribe el audio y este modelo alinea cada palabra con su instante exacto, lo que permite generar subtitulos con tiempos por palabra o por frase.
- Sincronizacion de transcripciones con audio en archivos de video: util para editoras que necesitan cortar o resaltar fragmentos a partir de texto ya transcrito.
- Diarizacion de hablantes: las marcas temporales por palabra sirven de entrada a herramientas de separacion de hablantes que asignan segmentos a cada voz.
- Evaluacion de calidad de ASR: comparar los tiempos generados con etiquetas humanas para medir deriva temporal en un sistema de reconocimiento.
- Indexacion y busqueda sobre audio: almacenar transcripciones con tiempos por palabra permite saltar al instante exacto de una consulta en un archivo largo.
- Despliegue en entornos con almacenamiento o ancho de banda limitados: al ocupar 631,01 MB frente a 1,26 GB, reduce el coste de descarga en contenedores, nodos edge o pipelines de CI.
- Procesamiento por lotes en CPU: el autor reporta un tiempo mediano de alineamiento en caliente de unos 282 ms en un Apple M4, adecuado para tareas offline.

## Benchmarks y rendimiento

Datos declarados por el autor sobre el conjunto "Strange Lab test — Dutch WhisperX. 64 IFA recordings with human timing labels" (transcripciones y limites de frase proporcionados):

| Metrica | Valor |
|---|---|
| Ficheros del modelo (MB) | 631,01 |
| Ficheros del modelo de referencia (GB) | 1,26 |
| Error mediano de frontera (ms) | 35 |
| Error en el percentil 90 (ms) | 96 |
| Palabras con inicio y fin identicos al modelo de referencia | 792 de 792 |

Estos resultados no estan verificados de forma independiente (`verified: false` en el model-index). El autor indica que el tiempo mediano de alineamiento en caliente fue de aproximadamente 282 ms en una CPU Apple M4.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 315 millones de parametros, el modelo en FP16 ocupa alrededor de 0,6 GB de pesos y en FP32 alrededor de 1,2 GB, a lo que hay que sumar activaciones y el resto del pipeline de WhisperX.
- GPU recomendadas: no disponibles; el autor valida el uso en CPU.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos unos pocos GB de memoria libre, aunque no se documentan pruebas concretas.
- Opciones de despliegue: WhisperX 3.8.6 (CLI y API de Python), biblioteca `transformers` y el Hub de Hugging Face; el autor usa `--device cpu --compute_type int8`.
- Latencia y throughput: mediana de unos 282 ms por alineamiento en caliente sobre CPU Apple M4; no se publican datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en alineamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `strangelab/wav2vec2-large-xlsr-53-dutch-whisperx-fp16-storage` | 315.478.695 | no disponible | Error mediano 35 ms, p90 96 ms (64 grabaciones IFA) | Apache 2.0 | Hugging Face, 631,01 MB |
| `jonatasgrosman/wav2vec2-large-xlsr-53-dutch` | no disponible en la informacion | no disponible | Identico en las 792 palabras evaluadas | Apache 2.0 | Hugging Face, 1,26 GB |
| Otros modelos de alineamiento para WhisperX en neerlandes | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo alinea; no transcribe. Requiere una transcripcion previa y, en las pruebas del autor, tambien limites de frase.
- Solo soporta neerlandes; no hay cobertura multilingue en este checkpoint.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente.
- La evaluacion se limita a 64 grabaciones del corpus IFA; el comportamiento en otros dominios, acentos o condiciones de ruido no esta documentado.
- Al almacenarse en FP16, la carga en WhisperX 3.8.6 se realiza en FP32 segun el autor; no se documenta el impacto de precision en otros entornos.
- Licencia Apache 2.0: permite uso comercial con atribucion y conservacion del aviso de licencia; no se documentan restricciones adicionales.
- No se documentan sesgos especificos ni tasas de alucinacion, aunque al tratarse de un modelo de alineamiento el riesgo principal es la deriva temporal en audio atipico.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/wav2vec2-large-xlsr-53-dutch-whisperx-fp16-storage
- Modelo base: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-dutch/tree/46f221381d200f7bef268309b3f02023ccf11fcc
- Mediciones y limitaciones del autor: https://huggingface.co/strangelab/wav2vec2-large-xlsr-53-dutch-whisperx-fp16-storage/blob/378b62983e2ccf6f726b179e83cb894965b13710/README.md
- Corpus IFA Spoken Language: https://www.fon.hum.uva.nl/IFA-SpokenLanguageCorpora/IFAcorpus/
- Licencia: https://huggingface.co/strangelab/wav2vec2-large-xlsr-53-dutch-whisperx-fp16-storage/blob/main/LICENSE
