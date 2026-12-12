# no1s-aip-hf/speaker-diarization-onnx

## Resumen

Speaker diarization onnx es un repositorio espejo que agrupa dos modelos ONNX para diarizacion de hablantes (identificar quien habla y cuando) en modo offline sobre CPU. Lo publica el usuario no1s-aip-hf, pero no es un modelo propio: son copias sin modificar de pesos de terceros, convertidos a ONNX por el proyecto k2-fsa, pensadas para que una aplicacion pueda descargar ambos artefactos desde un unico punto.

El primer componente, `segmentation-3.0.onnx` (6,0 MB), deriva de pyannote/segmentation-3.0 y segmenta ventanas de 10 segundos en hasta 3 hablantes locales mediante una salida powerset de 7 clases. El segundo, `campplus_sv_zh_en_16k-common_advanced.onnx` (28,3 MB), es el modelo CAM++ de 3D-Speaker (iic) y convierte caracteristicas fbank Kaldi de 80 bins en embeddings de hablante de 192 dimensiones. Agrupando esos embeddings entre ventanas se obtienen los hablantes de toda la grabacion.

La relevancia es practica: permite montar un pipeline completo de diarizacion en CPU con ONNX Runtime, sin GPU ni dependencias de PyTorch, siguiendo el flujo de sherpa-onnx. El repositorio tiene 0 descargas y 0 likes, un tamano de 0,0 GB y no declara idiomas ni pipeline en Hugging Face. La licencia es mixta (MIT para el segmentador, Apache-2.0 para el extractor de embeddings).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos modelos ONNX: segmentador pyannote/segmentation-3.0 (salida powerset de 7 clases) y extractor de embeddings CAM++ (3D-Speaker) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de segmentacion de 10 segundos |
| Tipos de cuantizacion | no disponible (se distribuyen pesos ONNX sin cuantizar declarada) |
| Idiomas soportados | no disponibles (el extractor CAM++ se entreno con datos zh/en) |
| Licencia | MIT (segmentador) y Apache-2.0 (extractor de embeddings); metadato global `other` con `license_name: mit-and-apache-2.0` |
| Formato de pesos | ONNX (ejecutable con ONNX Runtime) |

## Arquitectura y entrenamiento

El repositorio no entrena nada: empaqueta dos redes ya entrenadas por terceros. El segmentador `segmentation-3.0.onnx` procede de pyannote/segmentation-3.0, convertido a ONNX por k2-fsa. Analiza ventanas de 10 segundos y produce una salida powerset de 7 clases que codifica hasta 3 hablantes locales simultaneos, resolviendo solapamientos dentro de la ventana. El extractor `campplus_sv_zh_en_16k-common_advanced.onnx` es el modelo CAM++ de 3D-Speaker, que transforma caracteristicas fbank Kaldi de 80 bins de un tramo de voz en un embedding de 192 dimensiones.

El pipeline sigue el esquema de diarizacion offline de sherpa-onnx: segmentar, extraer embeddings por segmento, agrupar (clustering) los embeddings entre ventanas y asignar hablantes globales. Ambos modelos esperan audio mono a 16 kHz. Los metadatos ONNX de cada fichero contienen sus parametros (tamano de ventana, campo receptivo y normalizacion de caracteristicas). No se detallan en la informacion disponible los datos de entrenamiento originales, el numero de tokens ni si hubo ajuste por RLHF o DPO.

## Capacidades

- Segmentacion de hablantes en ventanas de 10 segundos con hasta 3 hablantes locales y salida powerset de 7 clases.
- Extraccion de embeddings de hablante de 192 dimensiones a partir de caracteristicas fbank Kaldi de 80 bins.
- Diarizacion offline completa al combinar segmentacion y clustering de embeddings.
- Ejecucion en CPU mediante ONNX Runtime, sin GPU ni PyTorch.
- Entrada de audio mono a 16 kHz.
- No realiza reconocimiento de voz ni transcripcion: solo identifica quien habla y cuando.
- No dispone de tool calling, capacidades de agente, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripcion de reuniones con etiquetado de hablantes: se ejecuta la diarizacion sobre el audio y se alinean los tramos resultantes con la salida de un sistema ASR para atribuir cada frase a su interlocutor.
- Analisis de llamadas de atencion al cliente: separar agente y cliente en grabaciones mono para medir tiempos de habla, turnos y silencios por participante.
- Generacion de subtitulos con identificacion de interlocutor en podcasts y entrevistas, usando el clustering de embeddings para mantener etiquetas coherentes a lo largo del fichero.
- Investigacion en linguistica de corpus: procesar grandes volumenes de grabaciones en CPU sin infraestructura GPU, aprovechando que ambos modelos son ligeros (6,0 MB y 28,3 MB).
- Sistemas de actas automaticas en entornos con recursos limitados (servidores sin GPU, dispositivos edge), donde ONNX Runtime reduce las dependencias de despliegue.
- Preprocesado para modelos de reconocimiento de voz: la diarizacion previa permite separar pistas por hablante antes de transcribir, mejorando la calidad en conversaciones solapadas.
- Moderacion y auditoria de contenido audiovisual: detectar cuantos hablantes intervienen y en que intervalos sin enviar el audio a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; ambos modelos estan pensados para ejecucion en CPU con ONNX Runtime.
- Memoria RAM estimada: muy baja, coherente con pesos de 6,0 MB y 28,3 MB.
- GPU recomendadas: no disponibles; el autor indica explicitamente ejecucion en CPU.
- Cabe en cualquier equipo consumer: los pesos suman unos 34 MB, por lo que no requiere GPU dedicada.
- Opciones de despliegue: ONNX Runtime directamente, o el pipeline de diarizacion offline de sherpa-onnx, que es el flujo de referencia descrito en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Componentes | Ventana / contexto | Ejecucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Speaker diarization onnx (este repo) | pyannote/segmentation-3.0 + CAM++ 3D-Speaker, en ONNX | Ventanas de 10 s, hasta 3 hablantes locales | CPU con ONNX Runtime | MIT + Apache-2.0 | Espejo en Hugging Face, 0 descargas |
| pyannote/segmentation-3.0 (original) | Segmentador pyannote | Ventanas de 10 s, powerset de 7 clases | PyTorch, GPU o CPU | MIT | Hugging Face, ampliamente usado |
| iic/speech_campplus_sv_zh_en_16k-common_advanced (original) | Extractor CAM++ de 3D-Speaker | Embeddings de 192 dimensiones | PyTorch / ModelScope | Apache-2.0 | ModelScope |
| Pipeline sherpa-onnx de diarizacion | Mismos modelos convertidos por k2-fsa | Ventanas de 10 s | CPU con ONNX Runtime | Segun componentes | GitHub (k2-fsa) |

## Limitaciones y advertencias

- No es un modelo propio: son copias de pesos de terceros, sin aval de los autores originales, tal como indica la propia model card.
- Solo diariza; no transcribe ni comprende el contenido del audio.
- La segmentacion trabaja con hasta 3 hablantes locales por ventana de 10 segundos; escenas con mas solapamiento pueden degradar la asignacion.
- Requiere audio mono a 16 kHz; otras frecuencias o canales exigen remuestreo y mezcla previos.
- El extractor CAM++ se entreno con datos en chino e ingles; el comportamiento en otros idiomas no esta documentado en la informacion disponible.
- Licencia mixta: MIT para el segmentador y Apache-2.0 para el extractor; conviene conservar los ficheros `LICENSE.pyannote` y `LICENSE.3d-speaker` al redistribuir.
- Riesgo de confusion entre hablantes con voces similares o en grabaciones ruidosas, inherente al clustering de embeddings.
- Repositorio sin descargas ni validacion de la comunidad: no hay evidencia publica de calidad en produccion.
- El campo de idiomas no esta declarado en Hugging Face y el pipeline no esta definido en la plataforma.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/no1s-aip-hf/speaker-diarization-onnx
- Modelo original del segmentador: https://huggingface.co/pyannote/segmentation-3.0
- Conversion ONNX del segmentador (k2-fsa): https://github.com/k2-fsa/sherpa-onnx/releases/tag/speaker-segmentation-models
- Modelo original CAM++ de 3D-Speaker: https://www.modelscope.cn/models/iic/speech_campplus_sv_zh_en_16k-common_advanced
- Conversion ONNX del extractor (k2-fsa): https://github.com/k2-fsa/sherpa-onnx/releases/tag/speaker-recongition-models
- Proyecto sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
