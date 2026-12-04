# tencent/WeMM-Video-35BA3B-AWQ

## Resumen

WeMM-Video-35BA3B-AWQ es la variante cuantizada en AWQ W4A16 del modelo multimodal WeMM-Video-35B-A3B, desarrollado por Tencent. Se trata de un modelo de la familia WeMM-Video, bilingüe chino-inglés, diseñado para comprensión y razonamiento conjunto de audio y vídeo. Acepta texto, imágenes, audio y vídeo como entradas y genera respuestas en texto, combinando fotogramas de vídeo con la pista de sonido original para describir eventos, transcribir habla y razonar sobre lo que se ve y se oye.

El modelo emplea una arquitectura de mezcla de expertos (MoE) con 36.177.564.536 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (de ahí la denominación A3B). Los codificadores de visión y audio convierten los medios en tokens que el modelo de lenguaje procesa junto al texto, y los fotogramas de vídeo llevan marcas de tiempo. La familia fue preentrenada con aproximadamente 1,2 billones de tokens multimodales y posteriormente ajustada mediante OPD multi-profesor, MrDPO anti-repetición y aprendizaje por refuerzo especializado.

Esta variante AWQ es relevante porque reduce el peso de los ficheros a 22,69 GiB, lo que permite desplegar un modelo multimodal de 36.000 millones de parámetros en configuraciones de dos GPU de gama profesional (validado en 2 NVIDIA L20), manteniendo las capacidades completas de comprensión audiovisual del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con codificadores separados de vision y audio; familia wemm_qwen3_5_moe |
| Parametros totales | 36.177.564.536 |
| Parametros activos | Aproximadamente 3.000 millones (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AWQ W4A16 (INT4 grupo 128 en pesos feed-forward de expertos enrutados y compartidos; activaciones y pesos de atencion en BF16) |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors con formato compressed-tensors |

## Arquitectura y entrenamiento

WeMM-Video combina un modelo de lenguaje de arquitectura MoE con codificadores dedicados de vision y audio. Los codificadores transforman imagenes, audio y fotogramas de video en tokens que el modelo de lenguaje procesa junto con el texto; los fotogramas de video incorporan marcas de tiempo para permitir el razonamiento temporal. La familia se preentreno con aproximadamente 1,2 billones de tokens multimodales y se postentreno con tres tecnicas: OPD multi-profesor (destilacion multi-profesor), MrDPO anti-repeticion y aprendizaje por refuerzo especializado.

La cuantizacion AWQ W4A16 aplica INT4 con grupo de 128 a los pesos feed-forward de los expertos enrutados y compartidos, mientras que las activaciones y los pesos de atencion permanecen en BF16. El checkpoint usa el formato compressed-tensors y requiere `compressed-tensors==0.13.0` para su carga. En la carga con Transformers, el loader descomprime los tensores empaquetados a BF16, por lo que es necesario presupuestar memoria para los pesos descomprimidos. El modelo base se distribuye como `tencent/WeMM-Video-35BA3B`.

## Capacidades

- Comprension audiovisual conjunta: combina fotogramas de video con la pista de sonido original para describir eventos y razonar sobre lo que se ve y se oye.
- Transcripcion de habla integrada en el analisis de video.
- Procesamiento de video silencioso, audio independiente, imagenes y texto como entradas individuales.
- Generacion de respuestas en chino e ingles.
- Razonamiento multimodal multi-paso sobre contenido audiovisual.
- Modo de pensamiento controlable mediante el parametro `enable_thinking` en la plantilla de chat.
- No se dispone de informacion sobre soporte de tool calling o function calling en la documentacion proporcionada.

## Casos de uso

- Analisis de reuniones y videoconferencias: el modelo puede procesar la pista de audio junto con los fotogramas para transcribir el habla y describir lo que ocurre en pantalla, generando actas o resumenes con referencia temporal.
- Moderacion de contenido audiovisual: permite detectar y describir eventos en video combinando senales visuales y de audio, adecuado para pipelines de revision automatizada.
- Accesibilidad: generacion de descripciones de video con sonido para personas con discapacidad visual, aprovechando la capacidad de combinar lo visto y lo oido en una sola respuesta.
- Indexacion y busqueda de archivos multimedia: el modelo puede generar descripciones textuales de videos y audios que alimenten un indice de busqueda semantica.
- Analisis de contenido educativo: transcripcion y descripcion de clases o tutoriales en video, con capacidad de razonar sobre lo explicado verbalmente y lo mostrado visualmente.
- Investigacion en comprension multimodal: evaluacion y experimentacion con modelos MoE audiovisuales en entornos de dos GPU profesionales, gracias a la reduccion de pesos de la variante AWQ.
- Procesamiento de audio independiente: transcripcion y analisis de grabaciones de voz o reuniones sin componente visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos cuantizados ocupan 22,69 GiB, pero al cargar con Transformers se descomprimen a BF16, por lo que hay que presupuestar memoria para los pesos descomprimidos. En las pruebas de generacion corta del autor, las asignaciones maximas de PyTorch fueron de 41,13 y 42,19 GiB.
- GPU validadas: 2 NVIDIA L20 con Transformers 5.2.0 y PyTorch 2.10.0+cu129, con un mapa de dispositivos que asigna las capas 0-18, embeddings de tokens, embeddings rotatorios y codificadores de medios a la GPU 0, y las capas 19-39, normalizacion final y cabeza de salida a la GPU 1.
- Cabe en GPU de consumo: no disponible; el modelo requiere al menos dos GPU profesionales en la configuracion validada.
- Opciones de despliegue: vLLM 0.18.0 parcheado con la configuracion compressed-tensors del checkpoint; Transformers con `compressed-tensors==0.13.0`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WeMM-Video-35BA3B-AWQ | 36.177.564.536 (MoE, ~3B activos) | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo soporta ingles y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinacion inherente a los modelos generativos multimodales; las descripciones de video y las transcripciones deben verificarse en entornos de produccion.
- La carga con Transformers descomprime los pesos a BF16, lo que eleva el consumo de memoria muy por encima de los 22,69 GiB de los ficheros cuantizados; hay que dimensionar el hardware para los pesos descomprimidos.
- Requiere `compressed-tensors==0.13.0` y, para vLLM, una version parcheada (0.18.0); no funciona con instalaciones estandar sin ajustes.
- El mapa de dispositivos debe ser explicito para mantener alineados los hooks de entrada de Accelerate con los pesos asignados.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datos de entrenamiento.
- No se dispone de informacion sobre la longitud de contexto maxima ni sobre limites de duracion de video o audio.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/WeMM-Video-35BA3B-AWQ
- Modelo base: https://huggingface.co/tencent/WeMM-Video-35BA3B
- Coleccion en Hugging Face: https://huggingface.co/collections/tencent/wemm-video
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.26409
- GitHub: https://github.com/Tencent/WeMM-Video
- ModelScope: https://modelscope.cn/collections/WeChat-Vision/WeMM-Video
- Hugging Face Paper: https://huggingface.co/papers/2611.26409
