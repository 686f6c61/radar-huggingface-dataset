# WorkOffline/wespeaker-voxceleb-campplus-onnx

## Resumen

`WorkOffline/wespeaker-voxceleb-campplus-onnx` es un espejo (mirror) del modelo de reconocimiento de hablante WeSpeaker CAM++ entrenado sobre VoxCeleb con margen grande (*large margin*), publicado por el autor WorkOffline para que la aplicacion WorkOffline pueda descargarlo desde un unico punto fijado a una revision concreta y verificado mediante SHA-256. No es un modelo nuevo ni un ajuste fino: los bytes son identicos a los del repositorio original `Wespeaker/wespeaker-voxceleb-campplus-LM`, y todo el credito corresponde a WeSpeaker (WeNet).

El modelo original es un extractor de *embeddings* de hablante basado en la arquitectura CAM++ (un *Context-Aware Masking* sobre redes TDNN con atencion estadistica), disenado para tareas de verificacion e identificacion de hablante (*speaker verification*, *diarization*). Se distribuye en formato ONNX (un unico fichero de unos 29,3 MB, 29 292 449 bytes) y el repositorio incluye tambien ficheros ggml para whisper.cpp. Su relevancia actual es practica: permite ejecutar verificacion de hablante en local y sin conexion dentro de pipelines de audio, con una huella de disco pequena y bajo una licencia permisiva Apache 2.0.

Conviene subrayar que no es un modelo generativo de texto ni un LLM: no produce lenguaje, no tiene ventana de contexto en el sentido habitual y no soporta tool calling. Es un componente de *speaker embedding* que se integra en sistemas de audio mas amplios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CAM++ (red TDNN con *context-aware masking* y *statistics pooling* para embeddings de hablante) |
| Parametros totales | no disponible (el fichero ONNX ocupa 29 292 449 bytes; el numero exacto de parametros no se indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de embeddings de audio, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX y en ggml para whisper.cpp; no se detallan variantes cuantizadas) |
| Idiomas soportados | no disponible (independiente del idioma: opera sobre caracteristicas acusticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`voxceleb_CAM++_LM.onnx`) y ggml (whisper.cpp) |
| Tamano del repositorio | 0,0 GB (segun la ficha de HF; el fichero ONNX pesa ~29,3 MB) |
| Modelo base | `Wespeaker/wespeaker-voxceleb-campplus-LM` |
| Revision upstream | `c5e01c6fcffcce160861e7e79782828320192b5c` |
| SHA-256 del ONNX | `1068e4ac3a76bb9c769e6816ef30bf89363f6e966f1d938210cb8ed4038f8e93` |

## Arquitectura y entrenamiento

El modelo subyacente es CAM++ de WeSpeaker, una arquitectura de red neuronal profunda para *speaker recognition* que combina capas TDNN con mecanismos de *context-aware masking* y *statistics pooling* (agregacion de medias y desviaciones estandar sobre el eje temporal) para producir un vector de *embedding* de hablante de dimension fija. El sufijo "LM" del modelo base indica entrenamiento con *large margin*, es decir, una funcion de perdida con margen (habitualmente variantes de *additive margin softmax* o *AAM-softmax*) que mejora la separabilidad entre hablantes.

El entrenamiento se realiza sobre el corpus VoxCeleb, un conjunto de audio de habla en multiples idiomas extraido de videos, segun indica el nombre del modelo (`voxceleb-campplus-LM`). No se dispone en la informacion proporcionada del numero de tokens, horas de audio, composicion exacta del dataset ni detalles de etapas de ajuste (RLHF/DPO no aplican a este tipo de modelo). Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal, que no tienen sentido en un extractor de embeddings.

El repositorio de WorkOffline no realiza ningun cambio tecnico: es una copia byte a byte del fichero ONNX original, con el nombre potencialmente distinto, verificada por SHA-256 y fijada a una revision concreta del repositorio upstream para garantizar reproducibilidad en la aplicacion WorkOffline.

## Capacidades

- Extraccion de *embeddings* de hablante (*speaker embeddings*) a partir de audio, para verificacion (mismo hablante / distinto hablante) e identificacion.
- Base para *speaker diarization* (segmentacion y agrupacion de hablantes en una grabacion) cuando se combina con un sistema de segmentacion.
- Comparacion de hablantes mediante similitud coseno entre embeddings.
- Independiente del idioma en la practica, al operar sobre caracteristicas acusticas y no sobre texto.
- Inferencia en local y sin conexion gracias al formato ONNX y a las conversiones ggml para whisper.cpp.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo *thinking*: no es un modelo de lenguaje.

## Casos de uso

- Verificacion de hablante en aplicaciones de acceso por voz: se extrae el embedding del audio de entrada y se compara por similitud coseno con el embedding de referencia del usuario; el modelo es adecuado por su tamano reducido (~29 MB) y su licencia permisiva.
- Diarizacion de reuniones y transcripciones: integrado en un pipeline que segmenta el audio y agrupa segmentos por hablante, permite etiquetar quien habla en cada tramo antes o despues de la transcripcion con Whisper.
- Autenticacion en dispositivos sin conexion: al distribuirse en ONNX y ggml, puede ejecutarse en movil o *edge* dentro de una app como WorkOffline sin enviar audio a la nube.
- Deteccion de voces no autorizadas en contenido multimedia: comparar embeddings de locutores de un video con una lista de referencia para identificar reutilizacion de voz.
- Indexado y busqueda de archivos de audio por hablante: generar embeddings de todos los audios de un archivo y agruparlos para localizar intervenciones de una persona concreta.
- Control de calidad en grabaciones de *call center*: verificar que el agente que atiende coincide con el perfil registrado y detectar posibles suplantaciones.
- Preprocesado para modelos de reconocimiento de habla: usar el embedding de hablante como caracteristica auxiliar en sistemas de adaptacion de hablante o *speaker-conditioned ASR*.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio es un espejo y no incluye metricas propias (EER, minDCF ni tasas de acierto sobre VoxCeleb); para obtenerlas habria que consultar la documentacion del modelo original `Wespeaker/wespeaker-voxceleb-campplus-LM`.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el fichero ONNX pesa ~29,3 MB, por lo que cabe en cualquier GPU consumer y tambien en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU (incluso integradas) es suficiente para acelerar la inferencia.
- Cabe en GPU consumer: si, en todas las gamas actuales, con un consumo de memoria del orden de decenas de MB.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), conversion a ggml para whisper.cpp, y en general cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al tratarse de un modelo de decenas de MB, la latencia esperada es de milisegundos por segmento en CPU moderna, aunque no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `WorkOffline/wespeaker-voxceleb-campplus-onnx` (este) | CAM++ speaker embedding (ONNX/ggml) | ~29,3 MB | Apache 2.0 | Hugging Face (espejo) | Copia verificada del modelo de WeSpeaker |
| `Wespeaker/wespeaker-voxceleb-campplus-LM` | CAM++ speaker embedding | no disponible | Apache 2.0 | Hugging Face (upstream) | Modelo original; fuente de este espejo |
| Otros modelos de speaker embedding de WeSpeaker (p. ej. variantes ECAPA-TDNN o ResNet) | Speaker embedding | no disponible | Apache 2.0 (segun familia) | Hugging Face / WeNet | Alternativas de la misma familia; datos concretos no disponibles en la informacion proporcionada |
| Modelos de diarizacion como pyannote | Pipeline de diarizacion | no disponible | no disponible | Hugging Face | Resuelven la tarea completa, no solo el embedding; no comparable en tamano ni licencia con los datos disponibles |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa numerica de rendimiento (EER, minDCF) frente a alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; cualquier uso que requiera esas capacidades es inadecuado.
- Riesgo de sesgo acustico: el entrenamiento sobre VoxCeleb puede infrarrepresentar ciertos idiomas, acentos, edades o condiciones de grabacion; el rendimiento puede degradarse fuera de dominios similares a YouTube.
- Riesgo de confusion entre hablantes con voces similares o en audio ruidoso; se recomienda fijar umbrales de similitud validados en el dominio de uso.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe conservar el aviso de licencia y la atribucion a WeSpeaker.
- El repositorio es un espejo de terceros (WorkOffline) con 0 descargas y 0 likes en el momento de la consulta; para produccion conviene verificar el SHA-256 indicado y, si es posible, contrastar con el repositorio upstream.
- No se documentan idiomas soportados ni condiciones de entrenamiento detalladas en la informacion disponible; no debe asumirse un comportamiento multilingue garantizado sin evaluacion previa.
- El campo "pipeline" no esta disponible en la ficha de Hugging Face, por lo que no se anuncia una tarea estandar de la libreria `transformers`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WorkOffline/wespeaker-voxceleb-campplus-onnx
- Modelo base (upstream): https://huggingface.co/Wespeaker/wespeaker-voxceleb-campplus-LM
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Proyecto WeSpeaker / WeNet: no disponible en la informacion proporcionada (no se incluyen enlaces al repositorio de codigo ni a papers).
