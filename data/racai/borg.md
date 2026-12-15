# racai/borg

## Resumen

BORG (Borg Cube) es un pipeline de procesamiento de lenguaje natural desarrollado por el grupo RCAI (Research Centre for Artificial Intelligence) de Rumania, publicado en Hugging Face bajo el identificador `racai/borg`. No es un modelo generativo, sino un sistema completo de analisis linguistico que cubre tokenizacion, expansion de tokens multi-palabra, etiquetado morfologico (POS tagging), analisis de dependencias (dependency parsing) y lematizacion. Se distribuye como un pipeline de `transformers` con codigo personalizado (`trust_remote_code=True`) y como paquete independiente de Python (`borg-nlp`).

El modelo se construye sobre una arquitectura DeBERTa-v3 con adaptadores (adapters), entrenado conjuntamente sobre mas de 300 treebanks de Universal Dependencies. Esto le permite operar de forma multilingue con deteccion automatica de idioma y cambio de codigo (code-switching), cubriendo mas de 200 codigos de idioma, desde lenguas mayoritarias como ingles, espanol o chino hasta lenguas historicas y minoritarias como acadio, latin o quechua.

Su relevancia actual radica en que unifica en un unico modelo lo que tradicionalmente requeria pipelines separados por idioma y por tarea, con una licencia permisiva Apache 2.0 y una integracion sencilla tanto via CLI como via API de Python o pipeline de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3 con adaptadores (adapters) por componente |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (truncado a `max_seq_length`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Multilingue, mas de 200 codigos de idioma (abq, af, akk, ar, bg, ca, cs, de, en, es, fr, hi, it, ja, ko, la, nl, pl, pt, ru, uk, zh, entre otros) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors / PyTorch (via `transformers`), adaptadores en repositorios separados |

## Arquitectura y entrenamiento

BORG se apoya en un modelo base DeBERTa-v3 al que se anaden adaptadores especificos para cada componente del pipeline: tokenizer, expansor de tokens multi-palabra (MWT), tagger morfologico, parser de dependencias y lematizador. Cada componente se entrena de forma independiente pero comparte el backbone, lo que reduce el coste computacional y permite reutilizar representaciones entre tareas. Los adaptadores se publican como repositorios separados en Hugging Face (por ejemplo, `racai/borg-tokenizer`, `racai/borg-parser`) y existen variantes con sufijo `-combined` que agrupan componentes.

El entrenamiento se realizo sobre mas de 300 treebanks de Universal Dependencies, lo que proporciona cobertura multilingue amplia y anotaciones morfosintacticas estandarizadas (UPOS, XPOS, features, heads y dependency relations en formato CoNLL-U). El pipeline incluye deteccion automatica de idioma y gestion de code-switching, lo que permite procesar texto con mezcla de idiomas sin configuracion manual. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un modelo discriminativo de estas caracteristicas).

## Capacidades

- Tokenizacion y segmentacion de oraciones con expansion de tokens multi-palabra.
- Etiquetado morfologico (POS tagging) con inventarios UPOS y XPOS.
- Analisis de dependencias sintacticas (dependency parsing) en formato CoNLL-U.
- Lematizacion multilingue.
- Deteccion automatica de idioma y gestion de code-switching.
- Procesamiento multilingue con mas de 200 codigos de idioma, incluidas lenguas historicas y minoritarias.
- Integracion como pipeline de `transformers` (`pipeline(model="racai/borg", trust_remote_code=True)`).
- Paquete Python independiente (`borg-nlp`) con API `borg.nlp` y CLI (`borg train`).
- Entrenamiento de componentes personalizados con ficheros CoNLL-U de entrenamiento y desarrollo.
- Procesamiento por lotes configurable (`eval_batch_size`, por defecto 32) y control de truncado (`max_seq_length`).
- No es un modelo generativo: no soporta tool calling, agentes ni generacion de texto libre.

## Casos de uso

- Analisis sintactico de corpus multilingues: el modelo puede procesar grandes colecciones de texto en cientos de idiomas con un unico pipeline, generando anotaciones CoNLL-U listas para investigacion linguistica o entrenamiento de modelos posteriores.
- Construccion de treebanks y anotacion asistida: investigadores pueden usar BORG para preanotar corpus nuevos y luego revisar manualmente, reduciendo el coste de anotacion gracias a la cobertura de Universal Dependencies.
- Procesamiento de texto con code-switching: en entornos donde los usuarios mezclan idiomas (por ejemplo, espanol e ingles en redes sociales), la deteccion automatica de idioma permite segmentar y analizar cada fragmento correctamente.
- Extraccion de informacion estructurada: las dependencias sintacticas y las etiquetas morfologicas permiten construir relaciones sujeto-verbo-objeto, identificar entidades y alimentar sistemas de extraccion de conocimiento.
- Normalizacion y lematizacion para motores de busqueda: el lematizador multilingue permite indexar documentos por lema, mejorando la recuperacion en idiomas con alta flexibilidad morfologica.
- Analisis de documentos historicos y lenguas minoritarias: la inclusion de codigos como `akk` (acadio), `la` (latin), `grc` (griego antiguo) o `quc` (quiche) permite aplicar tecnicas de PLN modernas a corpus historicos.
- Preprocesamiento para pipelines de IA: BORG puede actuar como capa de tokenizacion y analisis morfosintactico antes de pasar el texto a modelos generativos o sistemas de clasificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un fichero `RESULTS.md` con resultados detallados por treebank, pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Al tratarse de un modelo DeBERTa-v3 con adaptadores, el consumo dependera del tamano del backbone y del lote configurado (`eval_batch_size`, por defecto 32).
- GPU recomendadas: no disponible. El pipeline selecciona el dispositivo local por defecto y permite forzar CPU con `device=-1`.
- Cabe en GPU consumer: probablemente si, dado que DeBERTa-v3 en sus variantes base/large es manejable en GPUs de 8-16 GB, pero no se confirma en la informacion disponible.
- Opciones de despliegue: pipeline de `transformers` con `trust_remote_code=True`, paquete `borg-nlp` (API Python y CLI), carga desde directorio local de modelos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Cobertura idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| racai/borg | Pipeline DeBERTa-v3 + adaptadores (tokenizacion, POS, parsing, lematizacion) | Mas de 200 codigos | Apache 2.0 | Hugging Face + PyPI |
| Stanza (Stanford) | Pipeline NLP multilingue | Mas de 70 idiomas | Apache 2.0 | GitHub + PyPI |
| spaCy (modelos multilingues) | Pipeline NLP | Decenas de idiomas | MIT (libreria) | PyPI |
| UDPipe | Pipeline NLP basado en Universal Dependencies | Mas de 200 treebanks | MPL 2.0 | GitHub + PyPI |

La comparativa detallada con parametros y rendimiento no esta disponible en la informacion proporcionada. BORG se distingue por integrar adaptadores sobre un unico backbone DeBERTa-v3 y por cubrir mas de 300 treebanks de Universal Dependencies en un solo modelo.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- El pipeline requiere `trust_remote_code=True`, lo que ejecuta codigo del repositorio de Hugging Face; es necesario revisar dicho codigo antes de habilitarlo en produccion.
- Las entradas se truncan a `max_seq_length`, por lo que textos muy largos pueden perder informacion.
- El rendimiento puede variar significativamente entre idiomas y treebanks; los idiomas con menos datos de entrenamiento probablemente obtengan peores resultados.
- El consumo de memoria depende de `eval_batch_size`; lotes grandes pueden exceder la memoria disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las dependencias (`adapters`, `torch`, `protobuf`, `sentencepiece`) y sus propias licencias.
- No se dispone de informacion sobre sesgos conocidos ni sobre tasas de error por idioma en la documentacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/racai/borg
- Repositorio oficial: https://github.com/racai-ai/borg-nlp
- Paquete PyPI: `borg-nlp`
- Universal Dependencies: https://universaldependencies.org/
- Paper (arXiv): 2612.10975
