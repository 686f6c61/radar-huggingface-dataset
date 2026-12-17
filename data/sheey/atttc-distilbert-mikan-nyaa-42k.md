# sheey/atttc-distilbert-mikan-nyaa-42k

## Resumen

`atttc-distilbert-mikan-nyaa-42k` es un modelo de clasificación de tokens (NER) basado en `distilbert-base-multilingual-cased`, desarrollado por el usuario sheey y publicado en Hugging Face. Su propósito concreto es el análisis de titulos de torrents de anime en los portales Mikan y Nyaa: identifica y etiqueta entidades como titulo de la obra, numero de temporada, episodio, subtitulos, fuente, tipo de publicacion y otros metadatos presentes en el nombre del archivo o de la entrada.

Con 134,7 millones de parametros y una ventana de contexto de 512 tokens (heredada de DistilBERT), el modelo se entreno sobre 41.716 muestras (23.516 titulos reales curados mas 18.200 titulos generados por aumento de plantillas sobre esqueletos reales). Su relevancia actual radica en que resuelve un problema de dominio muy especifico con una F1 de 0,9888 en validacion, y ofrece variantes ONNX en FP32 e INT8 que permiten inferencia en CPU con un coste muy bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT multilingual (transformer encoder, 6 capas) |
| Parametros totales | 134.762.533 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de DistilBERT) |
| Tipos de cuantizacion | FP32 e INT8 (QUInt8 dinamico en ONNX) |
| Idiomas soportados | zh, en, ja |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (FP32 e INT8) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-multilingual-cased` y se afina como tarea de token classification (NER) con etiquetado BIO. DistilBERT es un transformer encoder de 6 capas destilado de BERT, con vocabulario WordPiece multilingue. El tokenizador WordPiece y la alineacion de fronteras de subtokens se ajustaron especificamente en `bio.py` para no perder digitos ni letras iniciales en entidades como `E15`, `S03E09-E12` o `VOSTFR`.

El entrenamiento utilizo 41.716 muestras: 23.516 titulos reales curados y limpiados, mas 18.200 titulos generados mediante aumento de plantillas sobre esqueletos reales. No se indica en la informacion disponible el numero total de tokens de entrenamiento ni si se aplico RLHF o DPO (no procede en un modelo de clasificacion de tokens). Entre las mejoras tecnicas documentadas frente a la version anterior (`atttc-distilbert-mikan-nyaa-39k`) destacan: conservacion de numeros de temporada CJK multi-caracter (`十`–`三十`, `第十二季`) y katakana japones (`第十二シーズン`) como spans unicos `SEASON_NUMBER`; manejo consistente de `多国`/`多语` como `SUB_LANG`; correccion de fronteras de subtokens WordPiece; y limpieza de 550 anotaciones adicionales.

## Capacidades

- Clasificacion de tokens (NER) sobre titulos de torrents de anime en chino, ingles y japones.
- Extraccion de entidades de dominio: titulo de obra, temporada, episodio, subtitulos, fuente, tipo de publicacion, idioma y etiquetas auxiliares.
- Manejo de numeros de temporada CJK multi-caracter y katakana japones como spans unicos.
- Reconocimiento de patrones de episodio compuestos (`S03E09-E12`, `S01 E01-E13`, `E15`).
- Etiquetado BIO con alineacion correcta de subtokens WordPiece.
- Inferencia en CPU mediante variante ONNX INT8 (~135 MB) y en FP32 (~539 MB).
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni modo de pensamiento: es un modelo exclusivamente discriminativo de etiquetado.

## Casos de uso

- Indexacion y catalogacion automatica de bibliotecas de anime: el modelo extrae titulo, temporada y episodio de cada nombre de archivo para poblar una base de datos estructurada sin intervencion manual.
- Organizacion de descargas en clientes de torrent: al recibir un titulo de Mikan o Nyaa, el modelo etiqueta los campos y permite renombrar o clasificar el archivo automaticamente segun la serie y el episodio.
- Construccion de pipelines de scraping de portales de anime: tras descargar listados de Mikan o Nyaa, el modelo normaliza los campos en un esquema comun para alimentar buscadores o APIs.
- Deteccion de subtitulos y fuentes para filtrado de calidad: el etiquetado de `SUB_LANG` y fuente permite descartar o priorizar releases segun las preferencias del usuario (por ejemplo, `多国字幕` o `VOSTFR`).
- Deduplicacion de releases: al identificar de forma consistente serie, temporada y episodio, se pueden agrupar publicaciones duplicadas o de distintos grupos de fansub.
- Analisis de tendencias de publicacion: agregando las etiquetas extraidas de miles de titulos se pueden estudiar patrones de lanzamiento por serie, temporada o idioma de subtitulos.
- Servicio de inferencia ligero en CPU: la variante INT8 (~135 MB) permite desplegar el modelo en contenedores sin GPU para procesar lotes de titulos con latencia baja.

## Benchmarks y rendimiento

| Split | Precision | Recall | F1 | Accuracy |
|---|---|---|---|---|
| Validacion FP32 (8.344 muestras) | 0,9878 | 0,9899 | 0,9888 | 0,9944 |
| Validacion INT8 ONNX (8.344 muestras) | 0,9873 | 0,9896 | 0,9884 | 0,9944 |

Los resultados corresponden a la epoca 6 segun la model card. La cuantizacion INT8 apenas degrada la F1 (0,0004 puntos), lo que justifica su uso en CPU.

## Requisitos de hardware

- VRAM estimada para inferencia FP32: aproximadamente 0,5 GB de pesos mas activaciones; cabe en cualquier GPU consumer.
- VRAM estimada para inferencia INT8 ONNX: aproximadamente 135 MB de pesos; ejecutable en CPU sin GPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier tarjeta con al menos 1 GB de VRAM es suficiente (RTX 3060, RTX 4090, A100, H100, etc. son sobredimensionadas).
- Cabe en GPU consumer: si, en practicamente cualquier modelo.
- Opciones de despliegue: Transformers (PyTorch/safetensors), ONNX Runtime (FP32 e INT8), y cualquier runtime compatible con ONNX. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para un modelo encoder de clasificacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| atttc-distilbert-mikan-nyaa-42k | 134,7 M | 512 | NER de titulos de anime | MIT | Hugging Face (ONNX + safetensors) |
| atttc-distilbert-mikan-nyaa-39k | no disponible | 512 (heredado) | NER de titulos de anime | no disponible | Hugging Face |
| distilbert-base-multilingual-cased | 134,7 M | 512 | Modelo base multilingue | Apache 2.0 | Hugging Face |

La comparativa se limita a la version anterior del mismo autor y al modelo base, ya que no se dispone de informacion sobre otros modelos publicos especializados en analisis de titulos de torrents de anime.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo solo es fiable sobre titulos de torrents de anime de Mikan y Nyaa; fuera de ese dominio su precision no esta garantizada.
- Idiomas limitados a zh, en y ja; no se ha validado en otros idiomas.
- Ventana de contexto de 512 tokens: titulos mas largos se truncaran, lo que puede provocar la perdida de entidades al final del texto.
- Riesgo de alucinacion de etiquetas: como todo NER, puede asignar entidades incorrectas en titulos con formatos atipicos o ruido.
- Sesgos derivados del dataset: el entrenamiento se basa en titulos reales y aumentados de Mikan y Nyaa, por lo que refleja los sesgos de esos portales y de los grupos de fansub presentes.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero no se ofrecen garantias.
- No es un modelo generativo: no debe usarse para tareas de generacion, razonamiento ni conversacion.
- La cuantizacion INT8 introduce una degradacion minima (F1 0,9884 frente a 0,9888 en FP32); en aplicaciones sensibles a la precision conviene usar FP32.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/sheey/atttc-distilbert-mikan-nyaa-42k
- Modelo base: https://huggingface.co/distilbert/distilbert-base-multilingual-cased
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
