# strangelab/sam2.1-hiera-tiny-cvat-image-only

## Resumen

`strangelab/sam2.1-hiera-tiny-cvat-image-only` es una variante derivada de SAM 2.1 Hiera Tiny de Meta, publicada por el usuario strangelab, orientada exclusivamente a segmentacion interactiva de imagenes fijas en CVAT. El modelo conserva los pesos FP32 del interactor de imagen de SAM 2.1 Tiny que utiliza CVAT, pero elimina los modulos de memoria de video del checkpoint original, reduciendo la descarga de pesos de 155,9 MB a 125,8 MB (un 19,3 % menos).

No se ha realizado ningun ajuste fino: se trata de un recorte estructural del checkpoint base `facebook/sam2.1-hiera-tiny`. El autor reporta que, en una prueba sobre 48 imagenes de validacion de COCO con 197 pasos de clic guardados, las mascaras binarias generadas son identicas pixel a pixel a las del checkpoint original en todos los pasos.

Su relevancia es practica: permite desplegar el interactor de imagen de SAM 2.1 en CVAT sobre CPU con menos almacenamiento y sin cambios de comportamiento observable en el flujo de anotacion con puntos positivos y negativos. No esta pensado para seguimiento de video.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2.1 con backbone Hiera Tiny (segmentacion promptable, variante solo imagen) |
| Parametros totales | 31.441.233 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (el checkpoint publicado usa pesos FP32) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SAM 2.1 de Meta: un codificador de imagen basado en Hiera Tiny, un codificador de prompts que procesa puntos y un decodificador de mascaras que produce mascaras binarias a partir de las indicaciones del usuario. En esta variante se han eliminado los modulos de memoria de video del checkpoint original, de modo que el modelo solo conserva la ruta de imagen fija.

No hubo entrenamiento ni ajuste fino: los pesos son los originales de `facebook/sam2.1-hiera-tiny` (commit `de431c4043854a71d8101e17995dfe596bf101a5`). La unica modificacion es el recorte de los modulos de video, lo que explica la reduccion de tamano del checkpoint. El modelo se carga mediante las clases `Sam2Model` y `Sam2Processor` de Transformers.

## Capacidades

- Segmentacion interactiva de imagenes fijas mediante puntos positivos y negativos.
- Generacion de mascaras binarias a partir de indicaciones de clic, refinables de forma iterativa.
- Integracion directa con el interactor SAM 2.1 de CVAT en modo CPU.
- Compatibilidad con la libreria `transformers` (pipeline `mask-generation`).
- No soporta seguimiento de video: para el tracker de video de SAM 2 se debe usar el checkpoint original de Meta.
- No es un modelo de texto: no tiene capacidades de generacion de lenguaje, tool calling ni agentes.

## Casos de uso

- Anotacion asistida en CVAT: el modelo se registra como interactor SAM 2.1 con `model_id=str:strangelab/sam2.1-hiera-tiny-cvat-image-only` y `device=str:cpu`, y el anotador refina mascaras con clics positivos y negativos en imagenes fijas.
- Despliegue en entornos con almacenamiento limitado: al reducir la descarga de pesos de 155,9 MB a 125,8 MB, encaja mejor en contenedores o nodos de anotacion con cuotas de disco ajustadas.
- Segmentacion sobre CPU sin GPU: el autor valida el flujo de imagen fija en CPU en CVAT, lo que permite usar el modelo en estaciones de trabajo sin acelerador.
- Creacion de conjuntos de datos de segmentacion: genera mascaras binarias iniciales que luego se revisan y corrigen manualmente en la interfaz de CVAT.
- Pipelines de etiquetado con comportamiento equivalente al original: al producir mascaras identicas pixel a pixel en los 197 pasos probados, sirve como sustituto del checkpoint original en flujos solo imagen sin recalibrar resultados.
- Prototipado de segmentacion promptable en investigacion: permite experimentar con SAM 2.1 Tiny en imagenes fijas usando Transformers sin cargar los modulos de video.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`), prueba sobre 48 fotos de validacion de COCO con la ruta CPU de imagen fija de CVAT:

| Metrica | Valor |
|---|---|
| Descarga de pesos del modelo (MB) | 125,8 |
| Descarga de pesos de referencia, checkpoint original (MB) | 155,9 |
| Pasos de clic con mascara identica al original pixel a pixel | 197 / 197 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, mIoU o metricas estandar de segmentacion) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 31,4 M de parametros en FP32 el checkpoint ocupa unos 125,8 MB, por lo que la inferencia cabe holgadamente en GPU consumer.
- GPU recomendadas: no se especifican; el autor valida el uso en CPU.
- Cabe en GPU consumer: si, por el tamano reducido del modelo.
- Opciones de despliegue: CVAT (interactor SAM 2.1 con `device=str:cpu`) y Transformers (`Sam2Model`, `Sam2Processor`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strangelab/sam2.1-hiera-tiny-cvat-image-only | 31,4 M | no aplica | Mascaras identicas al original en 197/197 pasos de clic (prueba del autor) | Apache-2.0 | Hugging Face |
| facebook/sam2.1-hiera-tiny | no disponible en la informacion | no aplica | Referencia; checkpoint de 155,9 MB | Apache-2.0 | Hugging Face |
| SAM 2.1 Hiera Small / Base+ / Large | no disponible en la informacion | no aplica | no disponible | Apache-2.0 | Hugging Face (familia SAM 2.1 de Meta) |

La comparativa se limita a la familia SAM 2.1; no se dispone de datos de otros modelos de segmentacion en la informacion proporcionada.

## Limitaciones y advertencias

- Solo imagenes fijas: los modulos de memoria de video se han eliminado; para video hay que usar el checkpoint original `facebook/sam2.1-hiera-tiny`.
- La equivalencia con el original se ha medido en 197 pasos de clic sobre 48 imagenes de COCO; no hay garantia de comportamiento identico en otros dominios o secuencias de clic.
- Los resultados de la model card estan marcados como no verificados (`verified: false`).
- No se han publicado metricas de calidad de segmentacion (mIoU, IoU por objeto) ni evaluaciones de sesgo.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de atribucion y aviso correspondientes.
- El modelo no procesa texto ni idiomas; cualquier expectativa de capacidades linguisticas o de agente no aplica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/sam2.1-hiera-tiny-cvat-image-only
- Model card (fuente de las mediciones): https://huggingface.co/strangelab/sam2.1-hiera-tiny-cvat-image-only/blob/6c92f8eed25a01ac654c81e318e590f3675cb583/README.md
- Checkpoint base: https://huggingface.co/facebook/sam2.1-hiera-tiny
- Pesos originales (commit): https://huggingface.co/facebook/sam2.1-hiera-tiny/tree/de431c4043854a71d8101e17995dfe596bf101a5
- Documentacion de CVAT para el interactor SAM2: https://docs.cvat.ai/docs/annotation/auto-annotation/ai-models/
