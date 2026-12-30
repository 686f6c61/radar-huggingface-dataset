# Tinigon/mc3d-speaker-models

## Resumen

`Tinigon/mc3d-speaker-models` es un repositorio de modelos auxiliares de diarizacion de hablantes (identificar quien habla en cada momento) que utiliza la aplicacion MC3D Player para asignar a cada linea de subtitulo la voz de su hablante en peliculas. El paquete lo mantiene el autor de MC3D Player (Tinigon) y no entrena modelos propios: son conversiones a ONNX y TFLite del pipeline `pyannote/speaker-diarization-community-1` (segmentacion, embeddings y parametros PLDA), mas un clasificador de genero de voz derivado de `JaesungHuh/voice-gender-classifier`.

El repositorio incluye cuatro ficheros principales para diarizacion: un modelo de segmentacion (pyannote segmentation-3.0) que procesa ventanas de 10 s de audio a 16 kHz mono y produce log-probabilidades powerset de forma `[1, 589, 7]`; un extractor de embeddings WeSpeaker ResNet34 que trabaja sobre caracteristicas Kaldi fbank; una version equivalente en TFLite con pesos fp16 para Android (LiteRT, NPU/GPU); y los parametros de transformacion x-vector y PLDA en JSON para el clustering VBx. Ademas, `manwoman1/gender.onnx` clasifica voz masculina o femenina sobre lineas de subtitulo de 3 a 6 s.

Su relevancia radica en que ofrece un pipeline completo de diarizacion listo para ejecutarse en escritorio y movil sin PyTorch, con fidelidad verificada frente a los modelos originales (diferencias maximas de 3,4e-5 en segmentacion, 6,1e-7 en embeddings ONNX y coseno >= 0,99998 en TFLite). El repositorio ocupa unos 0,1 GB y es de uso muy nichado: no es un modelo generativo, sino un conjunto de componentes de inferencia para audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un LLM. Segmentacion pyannote segmentation-3.0 (red neuronal de segmentacion de audio), extractor de embeddings WeSpeaker ResNet34, clasificador ECAPA-TDNN (genero) y clustering VBx sobre PLDA |
| Parametros totales | No disponible (no se indican cifras de parametros; repo de 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica. Ventana de audio: segmentacion 10 s (160000 muestras a 16 kHz); embedding TFLite con T = 998; genero, clips de 3 a 6 s |
| Tipos de cuantizacion | Embebido TFLite en fp16; clasificador de genero con pesos cuantizados a 8 bits; ONNX en precision estandar |
| Idiomas soportados | No disponible (los modelos de voz son independientes del idioma, pero la ficha no lo declara) |
| Licencia | CC-BY-4.0 (ficheros principales); `manwoman1` bajo MIT |
| Formato de pesos | ONNX, TFLite (LiteRT) y JSON (PLDA/x-vector) |

## Arquitectura y entrenamiento

El componente de segmentacion corresponde a pyannote segmentation-3.0, que emplea una funcion de perdida de entropia cruzada multiclase powerset para modelar simultaneamente varios hablantes activos; entrada `[1, 1, 160000]` (10 s, 16 kHz, mono) y salida de log-probabilidades `[1, 589, 7]`. El extractor de embeddings es WeSpeaker ResNet34, entrenado originalmente sobre VoxCeleb (licencia CC-BY-4.0), que aqui acepta caracteristicas Kaldi fbank precalculadas `[1, T, 80]` y pesos por frame `[1, 589]`, devolviendo un vector de 256 dimensiones. El clustering se realiza mediante VBx usando la transformacion x-vector y los parametros PLDA del pipeline community-1, reencodificados como arrays JSON.

No hay entrenamiento nuevo por parte de Tinigon: el trabajo consiste en exportar los modelos PyTorch originales a ONNX y TFLite, sustituir el front-end mel por fbank precomputado, convertir a fp16 el fichero TFLite y verificar la equivalencia numerica con los originales. El clasificador de genero (`manwoman1/gender.onnx`) es una ECAPA-TDNN de JaesungHuh entrenada en VoxCeleb, exportada a ONNX sin su front-end mel, con pesos cuantizados a 8 bits y los pesos demasiado pequenos fijados a 0 (requiere `session.set_denormal_as_zero` = 1 en ONNX Runtime).

## Capacidades

- Segmentacion de audio para diarizacion: detecta regiones con actividad de hablante en ventanas de 10 s.
- Extraccion de embeddings de hablante (256 dimensiones) para agrupar segmentos de la misma voz.
- Clustering de hablantes mediante VBx/PLDA a partir de los embeddings y los parametros JSON.
- Clasificacion de genero de voz (hombre/mujer) por linea de subtitulo en clips de 3 a 6 s.
- Ejecucion en multiples plataformas: Windows, Linux, macOS, iOS y Android (ONNX); Android mediante LiteRT/TFLite con fp16 para NPU/GPU.
- No soporta generacion de texto, tool calling, agentes ni razonamiento; no es un modelo multimodal ni un LLM.

## Casos de uso

- Diarizacion de bandas sonoras de pelicula para doblaje o audio descripcion: el pipeline asigna cada linea de subtitulo a un hablante y permite sintetizar cada voz por separado, que es el proposito original de MC3D Player.
- Subtitulado automatico con identificacion de interlocutor: integrando segmentacion, embeddings y VBx se etiquetan turnos de habla en transcripciones de video o podcast.
- Aplicaciones de accesibilidad en movil: los ficheros TFLite fp16 permiten ejecutar la extraccion de embeddings en Android sobre NPU/GPU sin connection a servidor.
- Clasificacion rapida de genero en clips cortos de locucion (3-6 s) para filtrar o dirigir voces en doblaje y locucion comercial.
- Analisis de reuniones y grabaciones: usar los embeddings de 256 dimensiones para agrupar intervenciones de participantes en grabaciones de 16 kHz mono.
- Prototipado offline en escritorio: con ONNX Runtime se puede montar un servicio local de diarizacion en Windows, Linux o macOS sin dependencias de PyTorch.
- Pipeline hibrido movil-escritorio: MC3D Player descarga los ficheros segun plataforma usando `models.json` (tamano y sha256), lo que sirve de referencia para distribuir modelos verificados por hash en otras apps.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta verificaciones de fidelidad de la conversion frente a los modelos PyTorch originales:

| Comparacion | Resultado reportado |
|---|---|
| Segmentacion ONNX vs. PyTorch | Diferencia maxima 3,4e-5 |
| Embedding ONNX vs. PyTorch | Diferencia maxima 6,1e-7 |
| Embedding TFLite vs. original | Coseno >= 0,99998 |
| PLDA JSON vs. original | Exacto |

No se aportan metricas de DER (diarization error rate) ni latencia o throughput.

## Requisitos de hardware

- VRAM: no disponible. El repo pesa 0,1 GB en total, por lo que la huella de memoria es reducida, pero no se cifra.
- GPU recomendadas: no disponibles. El diseno apunta a ejecucion en escritorio con ONNX Runtime y en Android con LiteRT (NPU/GPU) para el fichero TFLite fp16.
- Cabe en hardware de consumo: si, por el bajo tamano del paquete (0,1 GB) y el uso de formatos ONNX/TFLite; no se especifican modelos de GPU concretos.
- Opciones de despliegue: ONNX Runtime (todas las plataformas), LiteRT/TFLite en Android, con `session.set_denormal_as_zero` = 1 para el clasificador de genero; los parametros PLDA se cargan desde JSON en la aplicacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Formato | Notas |
|---|---|---|---|---|
| `Tinigon/mc3d-speaker-models` | Pipeline diarizacion (segmentacion + embedding + PLDA + genero) | CC-BY-4.0 / MIT (genero) | ONNX, TFLite, JSON | Conversion verificada, multiplataforma, repo 0,1 GB |
| `pyannote/speaker-diarization-community-1` | Pipeline diarizacion original | CC-BY-4.0 | PyTorch / pipeline pyannote | Modelo de referencia del que deriva; requiere PyTorch |
| `JaesungHuh/voice-gender-classifier` | Clasificador de genero de voz | MIT | PyTorch (aqui ONNX) | Modelo original del componente `manwoman1` |
| `pyannote/segmentation-3.0` | Segmentacion de hablante | CC-BY-4.0 | PyTorch | Componente de segmentacion original |

## Limitaciones y advertencias

- Es un conjunto de modelos de audio, no un LLM: no genera texto, codigo ni razonamiento, y no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- Calidad dependiente de los modelos originales de pyannote y WeSpeaker; el repo no publica metricas DER ni evaluaciones en datos propios.
- El clasificador de genero solo distingue hombre/mujer y funciona en clips de 3 a 6 s; requiere `session.set_denormal_as_zero` = 1 o puede dar resultados incorrectos.
- La salida de segmentacion (`[1, 589, 7]`) y del embedding (`[1, 256]`) tienen formatos especificos que la aplicacion consumidora debe interpretar correctamente; no hay API de pipeline de alto nivel incluida.
- Licencia CC-BY-4.0 para los ficheros principales y MIT para `manwoman1`: el uso comercial esta permitido con atribucion en ambos casos.
- Los modelos originales tienen creditos academicos (Plaquet y Bredin 2023, Wang et al. 2023, Landini et al. 2022) que deben citarse.
- Repositorio con muy poca traccion (14 descargas, 0 likes) y sin documentacion de idiomas ni requisitos de hardware; conviene verificar su mantenimiento y compatibilidad antes de usarlo en produccion.
- Es necesario confirmar que las caracteristicas fbank de entrada se calculan con la configuracion Kaldi esperada; un front-end distinto degrada los embeddings.

## Enlaces

- Hugging Face: https://huggingface.co/Tinigon/mc3d-speaker-models
- Repositorio MC3D Player: https://github.com/tinigon89/MC3D-Player
- Pipeline original: https://huggingface.co/pyannote/speaker-diarization-community-1
- Clasificador de genero original: https://huggingface.co/JaesungHuh/voice-gender-classifier
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
