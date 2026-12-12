# simpet/granite-embedding-107m-fr-en

## Resumen

granite-embedding-107m-fr-en es una variante del modelo de embeddings multilingue de IBM granite-embedding-107m-multilingual, publicada por el usuario simpet y desarrollada en el contexto de Cephal, una aplicacion de notas local-first que ejecuta la inferencia en el dispositivo. El modelo parte del checkpoint original de IBM (licencia Apache 2.0) y aplica una poda de vocabulario orientada a frances e ingles, reduciendo la tabla de piezas de 250 002 a 53 643 entradas. El resultado es un modelo de similitud semantica mucho mas ligero, pensado para busqueda semantica en local.

La arquitectura subyacente es un transformer de tipo XLM-RoBERTa utilizado como encoder de frases (sentence-transformers), con salida de embeddings normalizados a partir del token inicial. El repositorio ocupa 0,1 GB y el fichero `model.safetensors` pesa 63 MB frente a los 214 MB del original, lo que facilita su distribucion y ejecucion en dispositivos con recursos limitados.

Su relevancia actual reside en la combinacion de tres factores: mantiene practicamente intacta la calidad de recuperacion del modelo original en los conjuntos evaluados, reduce el peso del artefacto en mas de dos tercios y conserva la licencia permisiva Apache 2.0. Es una opcion atractiva para sistemas de recuperacion aumentada (RAG) y busqueda semantica en frances e ingles desplegados en entornos de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder XLM-RoBERTa (sentence-transformers) |
| Parametros totales | 31 444 608 (segun safetensors del repositorio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con textos truncados a 128 tokens) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en el repositorio) |
| Idiomas soportados | frances (fr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder XLM-RoBERTa adaptado a la generacion de embeddings de frases. La modificacion principal respecto al modelo base de IBM es la poda del vocabulario: se conservan 53 643 de las 250 002 piezas originales, seleccionando aquellas que aparecen al menos 3 veces en 60 000 articulos de Wikipedia en frances y 60 000 en ingles (dataset `wikimedia/wikipedia`, version 20231101), ademas de todas las piezas de un solo caracter por debajo de U+2E80, los emoji y los tokens especiales. La tabla de piezas mantiene las mismas filas, de modo que cada pieza conservada conserva su vector original.

Adicionalmente se elimina el pooler: el vector de frase se obtiene del primer token, normalizado, igual que en el modelo original. El resto de pesos permanece sin cambios, en bfloat16. El tokenizador elige la segmentacion mas probable entre las piezas disponibles; si el mejor split de un texto solo usa piezas conservadas, el vector resultante es identico al del modelo original. Para textos con otros alfabetos o palabras poco frecuentes, la segmentacion puede diferir y llegar hasta caracteres sueltos. No se dispone de informacion sobre el proceso de entrenamiento original (numero de tokens, composicion del dataset, RLHF o DPO) en la informacion proporcionada.

## Capacidades

- Generacion de embeddings de frases para similitud semantica y recuperacion de informacion.
- Busqueda semantica bilingue frances-ingles, incluida la recuperacion cruzada entre ambos idiomas.
- Extraccion de caracteristicas (`feature-extraction`) y tareas de `sentence-similarity`.
- Ejecucion en dispositivo (local-first) gracias al reducido tamano del artefacto (63 MB en safetensors).
- Compatibilidad con la libreria sentence-transformers y con text-embeddings-inference.
- No soporta generacion de texto, razonamiento, codigo, vision, audio, tool calling ni agentes; es exclusivamente un modelo de embeddings.
- Cobertura limitada a frances e ingles; otros idiomas o alfabetos pueden degradarse por la poda de vocabulario.

## Casos de uso

- Busqueda semantica en aplicaciones de notas local-first: el modelo genera embeddings en el dispositivo para indexar y recuperar notas por significado, sin enviar datos a la nube, gracias a su tamano reducido y a la licencia permisiva.
- Recuperacion aumentada (RAG) bilingue: se usa como encoder de consultas y documentos en corpus franceses e ingleses; su capacidad de recuperacion cruzada fr→en y en→fr permite consultar en un idioma y recuperar pasajes en el otro.
- Motor de busqueda documental interna: indexacion de manuales, articulos o bases de conocimiento en frances e ingles con un modelo de 63 MB que puede desplegarse en servidores modestos o contenedores ligeros.
- Deduplicacion y agrupacion de textos: calculo de similitudes entre articulos, tickets o registros para detectar duplicados o agrupar contenido tematicamente.
- Filtrado y clasificacion semantica en pipelines de datos: comparacion de textos contra prototipos o etiquetas para enrutar contenido en flujos de procesamiento por lotes.
- Despliegue en entornos de borde o moviles: al ocupar 0,1 GB de repositorio y 63 MB de pesos, cabe en dispositivos con memoria limitada y permite busqueda semantica offline en aplicaciones de escritorio o moviles.
- Moderacion o recomendacion de contenido: comparacion de textos de usuario contra catalogos de referencia para sugerir articulos relacionados o detectar contenido similar.

## Benchmarks y rendimiento

Resultados publicados por el autor en conjuntos de recuperacion publicos (versiones MTEB), con textos truncados a 128 tokens, expresados como hit@1 / nDCG@10:

| Conjunto | Original | Este modelo |
|---|---|---|
| Alloprof (fr) | 0,18 / 0,32 | 0,18 / 0,32 |
| Syntec (fr) | 0,63 / 0,79 | 0,63 / 0,79 |
| XPQA fr | 0,50 / 0,54 | 0,50 / 0,54 |
| XPQA fr→en | 0,26 / 0,31 | 0,26 / 0,30 |
| XPQA en→fr | 0,44 / 0,51 | 0,44 / 0,51 |
| SciFact (en) | 0,47 / 0,57 | 0,47 / 0,57 |

La unica diferencia observada es una caida de 0,01 en nDCG@10 en XPQA fr→en. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de generacion, ya que el modelo no genera texto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 (63 MB de pesos mas overhead de activaciones y tokenizador).
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en GPUs integradas.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference, ONNX Runtime y otros runtimes compatibles con transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada; el reducido tamano sugiere latencias bajas en CPU y GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Peso de pesos |
|---|---|---|---|---|---|
| simpet/granite-embedding-107m-fr-en | 31,4 M (safetensors) | no disponible | fr, en | Apache 2.0 | 63 MB |
| ibm-granite/granite-embedding-107m-multilingual (original) | 107 M (nominal) | no disponible | multilingue | Apache 2.0 | 214 MB |
| Otros modelos de embeddings fr/en de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el unico punto de referencia documentado es el modelo base de IBM, del que esta variante reduce el vocabulario y el tamano manteniendo la calidad en los conjuntos evaluados.

## Limitaciones y advertencias

- La poda de vocabulario puede degradar la calidad en textos con alfabetos distintos del latino, palabras poco frecuentes o dominios muy especializados, ya que la segmentacion puede diferir de la del modelo original.
- El modelo solo cubre frances e ingles; no debe usarse como modelo multilingue general pese a provenir de uno.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero la similitud semantica puede producir recuperaciones erroneas en consultas ambiguas o fuera de dominio.
- No se dispone de informacion sobre sesgos; al derivar de Wikipedia, puede heredar sesgos de composicion del corpus.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda conservar el aviso de copyright original de IBM.
- El modelo no genera texto ni soporta tool calling; su uso esta limitado a embeddings y similitud.
- El autor indica que los pesos estan en bfloat16; la cuantizacion a otros formatos no esta documentada y podria afectar a la calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/simpet/granite-embedding-107m-fr-en
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-107m-multilingual
- Repositorio del proyecto Cephal: https://github.com/cephal-dev/cephal
- Script de creacion del modelo: https://github.com/cephal-dev/cephal/blob/main/ia/embeddings/granite_fr_en.py
- Benchmarks detallados: https://github.com/cephal-dev/cephal/blob/main/docs/benchmarks/multilingual-models.md
