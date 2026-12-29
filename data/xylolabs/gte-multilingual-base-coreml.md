# Xylolabs/gte-multilingual-base-CoreML

## Resumen

Xylolabs/gte-multilingual-base-CoreML es un paquete de Core ML en precision int8 del modelo de embeddings de frases gte-multilingual-base, desarrollado originalmente por Alibaba-NLP y convertido por Xylolabs. El modelo resuelve el problema de la extraccion de representaciones densas de texto (sentence embeddings) y la similitud semantica entre frases, con un enfoque claro en el despliegue local sobre Apple silicon.

La relevancia de esta version radica en la eficiencia energetica: segun la model card, sobre el Neural Engine consume aproximadamente una cuarta parte de la energia de la mejor build para CPU manteniendo la precision del modelo original. El paquete ocupa 308 MB y acepta textos de hasta 512 tokens. Es un modelo encoder de tamaño base (Ruta base: Alibaba-NLP/gte-multilingual-base) orientado exclusivamente a embeddings densos (no generativos), pensado para busqueda semantica, recuperacion de informacion y similitud de frases en entornos Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modelo base GTE; no se detalla en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 512 tokens |
| Tipos de cuantizacion | int8 (paquete Core ML); se menciona una build FP16 separada |
| Idiomas soportados | no disponible (el modelo base se denomina "multilingual-base", pero no se listan idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (libreria `coreml`, paquete int8, ~308 MB / 0.3 GB de repo) |

## Arquitectura y entrenamiento

El paquete es una conversion a Core ML con cuantizacion int8 del modelo Alibaba-NLP/gte-multilingual-base, con relacion de modelo base marcada como cuantizada. La model card identifica la libreria `coreml`, el pipeline `feature-extraction` y las etiquetas `neural-engine`, `sentence-embeddings` y `sentence-similarity`, lo que indica un uso exclusivo para extraccion de embeddings densos.

No se proporcionan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO para el modelo base. La modificacion tecnica destacable de esta version es la propia conversion a Core ML: la model card indica que la build int8 alcanza la precision del original FP32 y obtiene los mejores niveles de energia sobre el Neural Engine en un Mac mini con Apple M4.

## Capacidades

- Extraccion de embeddings densos de frases y parrafos (pipeline `feature-extraction`).
- Calculo de similitud semantica entre frases (`sentence-similarity`).
- Recuperacion de informacion y ranking por relevancia en tareas de retrieval.
- Procesamiento de textos de hasta 512 tokens.
- Ejecucion acelerada sobre Neural Engine de Apple silicon mediante `computeUnits = .cpuAndNeuralEngine`.
- No se documenta generacion de texto, razonamiento, generacion de codigo, tool calling, capacidades multimodales ni agentes; es un modelo encoder de embeddings.

## Casos de uso

- Busqueda semantica local en aplicaciones de escritorio macOS: se codifican queries y pasajes como vectores y se recupera por nDCG@10; es adecuado porque la build int8 mantiene la precision del original con bajo consumo energetico (13 mJ por query y 85 mJ por pasaje en Neural Engine).
- Motor de RAG en dispositivos Apple: indexar documentos (una el texto por linea en `passages.txt`, guardar vectores con `--save vectors.npy`) y consultar offline, evitando enviar datos a la nube.
- Deduplicacion y agrupacion de textos: comparar embeddings por similitud para detectar contenido duplicado o casi duplicado, con precision de similitud de frases (STS benchmark 86,45 frente al 86,46 FP32 del original).
- Sistemas de recomendacion de contenido: emparejar articulos, notas o publicaciones por similitud semantica en una app nativa.
- Clasificacion zero-shot por centroides: representar etiquetas como embeddings y asignar textos al vecino mas cercano, adecuado por el rendimiento de par de frases (KLUE-STS 82,19) y el coste por texto.
- Filtros de moderacion o deteccion de similitud frente a plantillas conocidas: recuperar coincidencias semantica con un corpus previamente vectorizado.
- Indexacion de hasta 512 tokens por texto en motores de busqueda sobre datos internos: encaja por la ventana de contexto y porque el modelo esta optimizado para extraccion de features y no para generacion.

## Benchmarks y rendimiento

Segun la model card, retrieval se mide con nDCG@10 y pares de frases con correlacion de Spearman x 100 (mayor es mejor); la energia es por texto en un Mac mini con Apple M4.

| Build | Ejecucion | Ko-StrategyQA | SciFact | KorSTS | KLUE-STS | STS benchmark | Query (energia) | Passage (energia) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Original FP32 | GPU server | 75,08 | 72,96 | 78,93 | 82,11 | 86,46 | no disponible | no disponible |
| Este paquete int8 | Neural Engine | 75,01 | 73,08 | 78,88 | 82,19 | 86,45 | 13 mJ | 85 mJ |
| Este paquete int8 | GPU | 75,15 | 73,05 | 78,88 | 82,19 | 86,44 | 86 mJ | 774 mJ |
| Build FP16 separada | GPU | 75,00 | 72,98 | 78,93 | 82,10 | 86,45 | 87 mJ | 496 mJ |
| Este paquete int8 | CPU | 75,03 | 72,96 | 78,85 | 82,18 | 86,45 | 46 mJ | 371 mJ |
| Build FP16 separada | CPU | 74,96 | 73,09 | 78,93 | 82,16 | 86,48 | 47 mJ | 351 mJ |

Tiempo y energia sobre Neural Engine en funcion de la longitud:

| Tokens | hasta 32 | 33-64 | 65-128 | 129-256 | 257-512 |
|---|---:|---:|---:|---:|---:|
| Tiempo | 2 ms | 2 ms | 3 ms | 7 ms | 20 ms |
| Energia | 13 mJ | 16 mJ | 26 mJ | 52 mJ | 120 mJ |

No se han publicado resultados de benchmarks generativos (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

## Requisitos de hardware

- Tamano del paquete: 308 MB (repo de 0,3 GB), cuantizacion int8; cabe en memoria de un Mac con Apple silicon sin problema.
- Recomendado: Apple silicon con macOS 15 o posterior, ejecutando sobre Neural Engine (`computeUnits = .cpuAndNeuralEngine`), donde se obtiene el mejor consumo (13 mJ por query, 85 mJ por pasaje).
- Tambien funciona sobre GPU y CPU segun la tabla de benchmarks, con mayor consumo energetico.
- Despliegue: Core ML (libreria `coreml`), con el script `embed.py` proporcionado; no se documentan opciones para vLLM, llama.cpp, Ollama o TGI, al ser un modelo Core ML de extraccion de features.
- Tiempo de arranque: aproximadamente un minuto la primera vez por la compilacion del paquete; unos 2 segundos en arranques posteriores.
- Latencia sobre Neural Engine: 2 ms (hasta 32 tokens) a 20 ms (257-512 tokens) por texto.
- Advertencia de integracion: en Python conviene mantener los ultimos arrays de entrada de cada ventana mientras el modelo esta cargado (como hace `embed.py`); de lo contrario, una pausa entre llamadas puede crashear el proceso.

## Comparativa con modelos similares

| Modelo | Formato | Contexto | Licencia | Rendimiento STS benchmark | Disponibilidad |
|---|---|---|---|---|---|
| Alibaba-NLP/gte-multilingual-base (FP32 original) | Pesos originales (servidor GPU) | no disponible en esta ficha | Apache-2.0 | 86,46 | Hugging Face |
| Xylolabs/gte-multilingual-base-CoreML (int8, Neural Engine) | Core ML int8 | 512 tokens | Apache-2.0 | 86,45 | Hugging Face |
| Separate FP16 Core ML build (referencia en la model card) | Core ML FP16 | no disponible | no disponible | 86,45 (GPU) / 86,48 (CPU) | Referenciada en la card |

No se dispone de datos de otros modelos de embeddings multilingues comparables (parametros, contexto) en la informacion proporcionada, por lo que la comparativa se limita a variantes del mismo modelo.

## Limitaciones y advertencias

- Modelo exclusivamente de extraccion de embeddings: no genera texto ni responde instrucciones.
- Ventana limitada a 512 tokens; textos mas largos deben trocearse.
- No se listan los idiomas exactos soportados, solo la denominacion "multilingual-base" del modelo base.
- Requiere macOS 15 o posterior y Apple silicon para el mejor rendimiento; el despliegue esta atado al ecosistema Core ML.
- La primera ejecucion compila el paquete (~1 minuto) y puede impactar en experiencias interactivas.
- Caveat tecnico en Python: si no se conservan los arrays de entrada entre llamadas, el proceso puede caerse tras una pausa.
- Licencia Apache-2.0 permitida para uso comercial, con obligacion de respetar el `NOTICE` incluido.
- Descargas muy bajas (15 en el momento de la ficha) y sin likes; ecosistema y soporte limitados.
- No se documentan sesgos conocidos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gte-multilingual-base-CoreML
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-multilingual-base
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/gte-multilingual-base-coreml/
- BENCHMARKS.md (referencia en la model card): https://huggingface.co/Xylolabs/gte-multilingual-base-CoreML/blob/main/BENCHMARKS.md
- NOTICE: https://huggingface.co/Xylolabs/gte-multilingual-base-CoreML/blob/main/NOTICE
