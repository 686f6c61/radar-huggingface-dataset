# Tinigon/mc3d-speaker-models

## Resumen

MC3D Player speaker models es un paquete de modelos de diarizacion de hablantes publicado por Tinigon, pensado para que la aplicacion MC3D Player identifique que personaje pronuncia cada linea de subtitulo de una pelicula y pueda leerla con una voz distinta. No es un modelo de lenguaje, sino un conjunto de artefactos de inferencia (segmentacion, embeddings de hablante y parametros de clustering) derivados del pipeline pyannote/speaker-diarization-community-1.

El repositorio contiene conversiones a ONNX y TFLite de los modelos originales en PyTorch: un modelo de segmentacion pyannote segmentation-3.0 con salida de log-probabilidades powerset, un extractor de embeddings WeSpeaker ResNet34 que opera sobre caracteristicas fbank de Kaldi, y los arrays de transformacion x-vector y PLDA de community-1 en formato JSON para el clustering VBx. Las conversiones se validaron frente a los originales con diferencias maximas de 3.4e-5 en segmentacion, 6.1e-7 en el ONNX de embeddings y coseno mayor o igual a 0.99998 en la version TFLite.

Su relevancia es de nicho pero practica: permite ejecutar diarizacion en Windows, Linux y Android sin depender de PyTorch, con un camino especifico hacia LiteRT (fp16) para aceleracion en NPU/GPU en dispositivos moviles. El repositorio figura con 0 descargas y 0 likes en el momento de la consulta y un tamano de 0.0 GB, lo que sugiere un paquete ligero o un repo recien creado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de diarizacion: segmentacion neuronal (pyannote segmentation-3.0) + embeddings de hablante (WeSpeaker ResNet34) + clustering VBx con PLDA |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de segmentacion de 10 s a 16 kHz mono (entrada `[1,1,160000]`) |
| Tipos de cuantizacion | fp32 (ONNX) y fp16 (TFLite para Android) |
| Idiomas soportados | no disponible (la diarizacion es independiente del idioma, pero no se declara) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`segmentation.onnx`, `embedding.onnx`), TFLite (`embedding_fp16.tflite`), JSON (`plda.json`) |

## Arquitectura y entrenamiento

El paquete replica el pipeline de pyannote/speaker-diarization-community-1 en tres piezas. La segmentacion usa pyannote segmentation-3.0, entrenada con perdida powerset multi-clase cross entropy (Plaquet y Bredin, INTERSPEECH 2023), que recibe 10 segundos de audio mono a 16 kHz y devuelve log-probabilidades powerset de forma `[1,589,7]`. Los embeddings de hablante provienen de WeSpeaker ResNet34 (Wang et al., ICASSP 2023), entrenado sobre VoxCeleb, que consume caracteristicas fbank de Kaldi `[1,T,80]` junto con pesos de frame `[1,589]` y produce un vector de 256 dimensiones. El clustering se realiza con VBx (Landini et al., 2022), usando la transformacion x-vector y los parametros PLDA de community-1 re-codificados como arrays JSON.

Las modificaciones respecto a los originales son de despliegue, no de arquitectura: exportacion a ONNX y TFLite, precomputo de caracteristicas fbank fuera del modelo de embeddings, cuantizacion fp16 para el fichero TFLite (con T = 998) y serializacion de PLDA en JSON. No se documenta en la informacion disponible ningun reentrenamiento ni ajuste fino adicional.

## Capacidades

- Segmentacion de audio en regiones con actividad de habla y asignacion de hablantes por turno (salida powerset de 7 clases).
- Extraccion de embeddings de hablante de 256 dimensiones para comparar y agrupar voces.
- Clustering de hablantes mediante VBx con PLDA, adecuado para reunir segmentos del mismo interlocutor a lo largo de una pieza.
- Ejecucion multiplataforma: ONNX en Windows, Linux y Android; TFLite fp16 en Android con soporte para NPU/GPU via LiteRT.
- Integracion con subtitulos: el caso de uso declarado es asignar cada linea de subtitulo a un hablante para la lectura con voces diferenciadas.
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling ni modo thinking.

## Casos de uso

- Diarizacion de peliculas y series para accesibilidad: el pipeline asigna cada linea de subtitulo a un hablante y la aplicacion MC3D Player la lee con una voz distinta, mejorando la comprension de escenas con multiples interlocutores.
- Transcripcion de reuniones con separacion de participantes: combinado con un ASR, los embeddings de 256 dimensiones y el clustering VBx permiten etiquetar quien habla en cada tramo de una grabacion de 10 s en 10 s.
- Analisis de entrevistas y podcasts: la segmentacion powerset y el clustering agrupan intervenciones del mismo invitado a lo largo de grabaciones largas sin necesidad de PyTorch.
- Despliegue en Android: la version `embedding_fp16.tflite` con T = 998 y pesos fp16 esta pensada para ejecutarse en NPU/GPU via LiteRT, habilitando diarizacion en dispositivos moviles sin servidor.
- Pipelines de subtitulado automatico en escritorio: los ficheros ONNX para Windows y Linux permiten integrar la diarizacion en herramientas de postproduccion que ya usan ONNX Runtime.
- Investigacion en diarizacion reproducible: al incluir `plda.json` con la transformacion x-vector y PLDA exactas, sirve para reproducir el comportamiento de community-1 en entornos sin dependencias de PyTorch.
- Prototipado de sistemas de identificacion de hablante: los embeddings de 256 dimensiones pueden reutilizarse para tareas de verificacion o agrupacion de voces en aplicaciones propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad de la conversion frente a los modelos PyTorch originales:

| Comparacion | Metrica | Resultado |
|---|---|---|
| Segmentacion ONNX vs. PyTorch | Diferencia maxima | 3.4e-5 |
| Embedding ONNX vs. PyTorch | Diferencia maxima | 6.1e-7 |
| Embedding TFLite vs. PyTorch | Coseno minimo | >= 0.99998 |
| PLDA JSON vs. original | Exactitud | Exacta |

No se proporcionan cifras de DER (diarization error rate), latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repo figura como 0.0 GB y no se detallan parametros, por lo que no puede estimarse con rigor.
- GPU recomendadas: no disponible. El paquete esta orientado a CPU via ONNX Runtime en Windows y Linux, y a NPU/GPU via LiteRT en Android.
- Cabe en GPU de consumo: no hay datos para confirmarlo; por el tipo de modelos (segmentador y ResNet34 de embeddings) es previsible que quepa en cualquier GPU moderna, pero no se documenta.
- Opciones de despliegue: ONNX Runtime (Windows, Linux, Android), LiteRT/TFLite (Android, fp16), e integracion directa en la aplicacion MC3D Player, que descarga los ficheros segun plataforma usando `models.json` con tamanos y sha256.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tinigon/mc3d-speaker-models | Conversiones ONNX/TFLite de pyannote community-1 | Segmentos de 10 s a 16 kHz | CC-BY-4.0 | Hugging Face, 0 descargas |
| pyannote/speaker-diarization-community-1 | Pipeline original en PyTorch | Segmentos de 10 s a 16 kHz | CC-BY-4.0 | Hugging Face |
| pyannote/speaker-diarization-3.1 | Pipeline PyTorch de referencia | Segmentos de 10 s a 16 kHz | no disponible en la informacion | Hugging Face |

La ventaja diferencial de este paquete frente a los pipelines originales es la ausencia de dependencia de PyTorch y la disponibilidad de un camino TFLite fp16 para Android. No se dispone de datos de rendimiento (DER) para comparar calidad frente a los originales mas alla de las metricas de fidelidad de conversion.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al derivar de VoxCeleb y de los datos de pyannote, hereda los sesgos de esos corpus, aunque la model card no los detalla.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; si aplica el riesgo de asignacion erronea de hablantes en audio con solapamiento, ruido o voces similares, no cuantificado en la informacion disponible.
- Limitaciones de contexto o idioma: la segmentacion opera en ventanas de 10 s a 16 kHz mono; no se declaran idiomas soportados ni comportamiento en audio no telefonico o con multiples microfonos.
- Restricciones de licencia: CC-BY-4.0 exige atribucion; la model card pide citar a los autores originales (Plaquet y Bredin 2023, Wang et al. 2023, Landini et al. 2022). Es compatible con uso comercial con atribucion.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes y un tamano declarado de 0.0 GB, lo que sugiere que los ficheros pueden no estar subidos o que el repo es un marcador; conviene verificar la presencia real de `segmentation.onnx`, `embedding.onnx`, `embedding_fp16.tflite`, `plda.json` y `models.json` antes de integrarlo. La fecha de creacion indicada (2026-12-22) es posterior a la fecha habitual de consulta, lo que refuerza la necesidad de comprobar la integridad del repositorio.
- El modelo de embeddings espera caracteristicas fbank precomputadas, por lo que el integrador debe implementar la extraccion Kaldi fbank de forma coherente con el original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tinigon/mc3d-speaker-models
- Aplicacion MC3D Player: https://github.com/tinigon89/MC3D-Player
- Pipeline original pyannote: https://huggingface.co/pyannote/speaker-diarization-community-1
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Paper de segmentacion powerset (Plaquet y Bredin, INTERSPEECH 2023): no disponible como URL en la informacion proporcionada
- Paper de WeSpeaker (Wang et al., ICASSP 2023): no disponible como URL en la informacion proporcionada
- Paper de VBx (Landini et al., 2022): no disponible como URL en la informacion proporcionada
