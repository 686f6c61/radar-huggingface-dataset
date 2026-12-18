# strangelab/wav2vec2-large-xlsr-53-dutch-whisperx-fp16-storage

## Resumen

`strangelab/wav2vec2-large-xlsr-53-dutch-whisperx-fp16-storage` es un checkpoint derivado de `jonatasgrosman/wav2vec2-large-xlsr-53-dutch` (Wav2Vec2 Large XLSR-53, unos 315 millones de parametros) especializado en alineamiento forzado de palabras en neerlandes para WhisperX. Su proposito no es transcribir audio, sino asignar marcas temporales de inicio y fin a cada palabra de una transcripcion ya existente, algo necesario para generar subtitulos sincronizados o para anotar corpus de voz.

El autor, Strange Lab (`strangelab`), mantiene la arquitectura, el vocabulario y los 24 bloques del encoder del modelo base, pero almacena los pesos en FP16, lo que reduce el tamano de los ficheros de 1,26 GB a 631,01 MB. Segun las mediciones publicadas por el autor, el checkpoint compacto devuelve exactamente las mismas marcas temporales que el modelo original en las 792 palabras evaluadas, con un error mediano de 35 ms y un percentil 90 de 96 ms frente a etiquetas humanas.

Es relevante ahora porque permite montar un pipeline de subtitulado en neerlandes con WhisperX cargando aproximadamente la mitad de pesos que el alineador por defecto, sin perdida medible de precision temporal en el conjunto de prueba del autor. La licencia Apache 2.0 y el formato `safetensors` compatible con `transformers` facilitan su integracion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (encoder transformer con CTC), 24 bloques de encoder |
| Parametros totales | 315.478.695 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada de Wav2Vec2, no documentada en la informacion proporcionada) |
| Tipos de cuantizacion | Pesos almacenados en FP16; WhisperX 3.8.6 los carga como FP32 en CPU |
| Idiomas soportados | Neerlandes (`nl`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo es un checkpoint cuantizado en almacenamiento (`base_model_relation: quantized`) del alineador neerlandes de WhisperX, `jonatasgrosman/wav2vec2-large-xlsr-53-dutch`. Emplea la arquitectura Wav2Vec2 Large XLSR-53 con cabeza CTC: un encoder transformer de 24 bloques que procesa la forma de onda y emite, mediante clasificacion conexionista temporal (CTC), la secuencia de unidades (caracteres o subpalabras) que WhisperX alinea con los tokens de la transcripcion para derivar los tiempos por palabra. El modelo base fue entrenado por Jonatas Grosman sobre habla neerlandesa partiendo del preentrenamiento multilingue XLSR-53 de Facebook AI.

La modificacion introducida por Strange Lab es exclusivamente de almacenamiento: los pesos se guardan en FP16 en lugar de FP32, lo que reduce el repo a 0,6 GB (631,01 MB de ficheros de modelo, segun la model card). No se documenta en la informacion disponible ningun reentrenamiento, ajuste fino adicional, RLHF ni cambio en el vocabulario. El autor indica que WhisperX 3.8.6 cargo los pesos como FP32 en la CPU usada en las pruebas, por lo que la inferencia se ejecuta en precision completa tras la carga.

## Capacidades

- Alineamiento forzado de palabras en neerlandes: asigna tiempos de inicio y fin a cada palabra de una transcripcion dada.
- Generacion de marcas temporales a nivel de palabra (`word_segments`) integrables en WhisperX 3.8.6 mediante `whisperx.align` o `whisperx.load_align_model`.
- Compatibilidad directa con el pipeline de WhisperX usando el Hub ID como `--align_model`.
- Salida CTC sobre audio; no es un modelo de transcripcion autonoma en el flujo descrito (el texto lo aporta el transcriptor, por ejemplo Fluid Speech Pro en audio.cpp 0.9.8).
- No soporta tool calling, function calling, agentes, vision, audio generativo ni modo de razonamiento: es un alineador especializado.
- Capacidad multilingue limitada al neerlandes (`nl`); el autor no ha publicado resultados de temporizacion en otros idiomas.

## Casos de uso

- Subtitulado en neerlandes: transcribir con un ASR (por ejemplo Fluid Speech Pro Q5_K) y pasar el texto y el audio por este alineador en WhisperX para obtener tiempos por palabra con los que construir subtitulos SRT/VTT sincronizados.
- Anotacion de corpus de voz: generar marcas temporales por palabra sobre grabaciones con transcripcion humana, utiles para entrenar o evaluar modelos de ASR y para estudios foneticos.
- Pipelines de accesibilidad: integrar el alineador en un servicio que convierte audio neerlandes en subtitulos con resaltado de palabra activa, reduciendo el peso descargado a 631 MB frente a 1,26 GB.
- Evaluacion de calidad de ASR: comparar los tiempos generados con etiquetas humanas (el autor reporta 35 ms de error mediano y 96 ms de percentil 90) para detectar desalineaciones en transcripciones.
- Procesado en CPU y entornos con almacenamiento limitado: el checkpoint cabe en 0,6 GB y el autor midio unos 0,27 s medianos por clip de alineamiento en dos hilos de CPU de un Apple M4, lo que permite desplegarlo en servidores sin GPU.
- Flujos de transcripcion en dos etapas: mantener el transcriptor en una cuantizacion ligera (Q5_K, 557 MB) y anadir este alineador (631 MB) para mejorar la precision temporal; el autor reporta 766 de 1.311 palabras con ambos limites dentro de 80 ms frente a 372 sin alineador.
- Investigacion reproducible en neerlandes: el autor documenta el metodo exacto (audio.cpp 0.9.8 con deteccion automatica de idioma, WhisperX 3.8.6 con codigo `nl`) para repetir las mediciones sobre el corpus IFA.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados de forma independiente):

| Prueba | Metrica | Valor |
|---|---|---|
| Strange Lab test — Dutch WhisperX (64 grabaciones IFA con etiquetas humanas de tiempos) | Ficheros de modelo | 631,01 MB |
| Strange Lab test — Dutch WhisperX | Error mediano de frontera | 35 ms |
| Strange Lab test — Dutch WhisperX | Error de percentil 90 | 96 ms |
| Strange Lab test — Dutch WhisperX | Palabras con ambos tiempos identicos al modelo original | 792 / 792 |
| Strange Lab test — Dutch WhisperX | Ficheros del modelo de referencia | 1,26 GB |
| Strange Lab test — IFA Dutch (96 clips cortos, 8 hablantes) | Palabras de referencia (incluidas omisiones) | 1.311 |
| Strange Lab test — IFA Dutch | Fluid Q5_K solo, ambas fronteras dentro de 80 ms | 372 / 1.311 |
| Strange Lab test — IFA Dutch | Fluid Q5_K + alineador neerlandes compacto, dentro de 80 ms | 766 / 1.311 |
| Strange Lab test — IFA Dutch | Fluid Q8_0 + alineador original, dentro de 80 ms | 770 / 1.311 |
| Strange Lab test — IFA Dutch | Palabras desplazadas fuera de 80 ms por el alineamiento | 40 |
| Strange Lab test — IFA Dutch | Ficheros combinados Q5_K + alineador compacto | 1.187,88 MB |
| Strange Lab test — IFA Dutch | Ficheros combinados Q8_0 + alineador original | 2.180,14 MB |

Notas del autor: en la prueba de 64 grabaciones se suministraron las transcripciones y los limites de frase; ambos checkpoints devolvieron los mismos tiempos de inicio y fin en las 792 palabras. El tiempo mediano de alineamiento en caliente fue de unos 282 ms en CPU Apple M4, y el alineamiento anadio una mediana de 0,27 s por clip en dos hilos de CPU tras la carga y decodificacion. A un umbral de 200 ms, el recuento de palabras correctas con Q5_K paso de 812 a 905. El autor indica que no dispone de resultados de temporizacion en grabaciones largas ni en otros idiomas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 315 millones de parametros, los pesos en FP16 ocupan unos 0,63 GB y en FP32 unos 1,26 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no disponibles en la informacion proporcionada; el autor probo en CPU (Apple M4) y con `--device cpu --compute_type int8` en WhisperX.
- Cabe en GPU consumer: si, por tamano (menos de 2 GB de pesos en FP32); no se documentan pruebas en GPU concretas.
- Opciones de despliegue: WhisperX 3.8.6 (CLI con `--align_model` o API Python `whisperx.load_align_model`), libreria `transformers` (pipeline `automatic-speech-recognition`), y el Hub marca `endpoints_compatible`.
- Latencia y throughput: mediana de 282 ms de alineamiento en caliente en CPU Apple M4; mediana de 0,27 s por clip anadida en dos hilos de CPU tras carga y decodificacion. No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `strangelab/wav2vec2-large-xlsr-53-dutch-whisperx-fp16-storage` (este modelo) | 315,48 M | no disponible | 35 ms mediana, 96 ms p90; 792/792 palabras identicas al original | Apache 2.0 | Hugging Face, 631,01 MB |
| `jonatasgrosman/wav2vec2-large-xlsr-53-dutch` (modelo base / alineador por defecto de WhisperX) | no disponible en la informacion proporcionada | no disponible | 35 ms mediana, 96 ms p90 segun las pruebas del autor | no disponible en la informacion proporcionada | Hugging Face, 1,26 GB |
| Fluid Speech Pro Q5_K (transcriptor usado en las pruebas) | no disponible | no disponible | 372/1.311 palabras dentro de 80 ms sin alineador | no disponible | Hugging Face, 557 MB |
| Fluid Speech Pro Q8_0 (transcriptor usado en las pruebas) | no disponible | no disponible | 770/1.311 palabras dentro de 80 ms con alineador original | no disponible | no disponible (2.180,14 MB combinados con alineador) |

La comparativa se limita a los modelos mencionados en la informacion proporcionada; no se dispone de datos de otros alineadores neerlandeses.

## Limitaciones y advertencias

- El modelo no transcribe: requiere una transcripcion previa y conserva los errores de reconocimiento del transcriptor; solo modifica los tiempos.
- Los resultados publicados son del autor y no estan verificados de forma independiente (`verified: false` en el `model-index`).
- Las mediciones se hicieron sobre 64 grabaciones IFA con transcripciones y limites de frase suministrados, y sobre 96 clips cortos de 8 hablantes; el autor declara no tener resultados en grabaciones largas.
- No hay resultados de temporizacion en idiomas distintos del neerlandes.
- La cuantizacion es solo de almacenamiento (FP16): WhisperX 3.8.6 cargo los pesos como FP32 en CPU, por lo que no debe asumirse una aceleracion de inferencia por usar FP16.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si hay riesgo de marcas temporales erroneas en audio con ruido, solapamiento de hablantes o transcripciones desalineadas respecto al audio.
- Sesgos: no se documentan sesgos especificos; al estar entrenado sobre habla neerlandesa, el rendimiento puede degradarse con acentos no representados en el corpus de entrenamiento.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de cambios; no se documentan restricciones adicionales.
- En produccion, el alineamiento anade latencia (mediana de 0,27 s por clip en CPU M4) y un peso extra de 631 MB; el autor recomienda usarlo solo cuando se necesiten tiempos por palabra precisos.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/wav2vec2-large-xlsr-53-dutch-whisperx-fp16-storage
- Modelo base: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-dutch
- Transcriptor Fluid Speech Pro Q5_K: https://huggingface.co/strangelab/Fluid-Speech-Pro-audio.cpp-GGUF-Q5_K
- Mediciones y limitaciones del autor: https://huggingface.co/strangelab/wav2vec2-large-xlsr-53-dutch-whisperx-fp16-storage/blob/378b62983e2ccf6f726b179e83cb894965b13710/README.md
- Corpus IFA Dutch: https://www.fon.hum.uva.nl/IFA-SpokenLanguageCorpora/IFAcorpus/
