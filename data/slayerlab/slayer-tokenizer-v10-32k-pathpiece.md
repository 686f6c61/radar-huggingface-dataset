# SlayerLab/slayer-tokenizer-v10-32k-pathpiece

## Resumen

Slayer Tokenizer v10 — 32K PathPiece es un tokenizador byte-level de tipo shortest-path desarrollado por SlayerLab (Fabryka AI). No es un modelo de lenguaje: es el componente de tokenizacion que se situa delante de un transformer, con un vocabulario de 32.768 entradas que incluyen 256 tokens especiales reservados en los IDs 32512–32767. Su interes esta en que combina un vocabulario BPE entrenado con una receta concreta (v10 A-all) con una exportacion a modelo Unigram para segmentacion por camino minimo (PathPiece), preservando el mapeo token-a-ID.

La relevancia practica del artefacto es doble. Por un lado, ofrece una alternativa de vocabulario mas pequeno (32K) frente a las variantes de 64K y 128K del mismo proyecto, pensada para modelos con cabecera de salida de menor coste. Por otro, publica mediciones de compresion (bytes por token) y verificaciones de round-trip byte a byte que permiten evaluar el tokenizador de forma aislada, sin depender de la calidad de un modelo entrenado. La receta cubre polaco, ingles, aleman, frances, espanol, codigo, matematicas, texto de tool-calls, JSON y YAML, aunque los idiomas declarados oficialmente en la model card son polaco e ingles.

Es un artefacto de nicho, orientado a quien entrena o evalua modelos con enfasis en polaco y codigo, y no un tokenizador generalista de proposito multiple. La licencia Apache-2.0 facilita su uso comercial, pero la propia model card advierte de que no hay exportacion GGUF ni reclamacion de paridad entre motores para esta variante de 32K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE convertido a modelo Unigram para segmentacion PathPiece (camino minimo) |
| Parametros totales | no disponible (no es un modelo neural con pesos entrenados; es un tokenizador) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (el tokenizador no define ventana de contexto) |
| Tipos de cuantizacion | no aplica (no hay pesos que cuantizar) |
| Idiomas soportados | pl, en (receta de entrenamiento con presencia de de, fr, es, codigo, matematicas, JSON, YAML y texto de tool-calls) |
| Licencia | apache-2.0 |
| Formato de pesos | tokenizer.json (formato Hugging Face); sin exportacion GGUF |
| Tamano de vocabulario | 32.768 entradas, con 256 tokens especiales en IDs 32512–32767 |
| Normalizacion Unicode | ninguna (sin NFC) |
| SHA-256 de tokenizer.json | 8de19ba5868c9047b57401cecf8e9ac1f72fad1d8552e8652f1a74309f73bc1d |
| Libreria | transformers |

## Arquitectura y entrenamiento

El tokenizador se construye en dos etapas. Primero se entrena un vocabulario BPE de la receta A-all con un presupuesto de muestreo de 2,3 GB, semilla `tok64k`, pre-tokenizador `clean-lines-xd3-tna`, sin normalizacion NFC y con 8.192 slots de superpalabra (superword). Despues se convierte a un modelo Unigram de Hugging Face para permitir segmentacion PathPiece por camino minimo, conservando intacto el mapeo token-a-ID. Es decir, el vocabulario procede de BPE pero la segmentacion en inferencia se resuelve como un problema de camino de coste minimo sobre el modelo Unigram.

La model card insiste en que esta variante de 32K no es un recorte del tokenizador de 128K, sino un entrenamiento independiente con la misma receta a menor tamano de vocabulario. No se aplica normalizacion Unicode, lo que implica que el tokenizador distingue formas NFC y NFD de los mismos caracteres; esto es relevante para pipelines que reciben texto de fuentes heterogeneas. La receta declara cobertura de polaco, ingles, aleman, frances, espanol, codigo, matematicas, texto de tool-calls, JSON y YAML, aunque los idiomas oficialmente etiquetados sean solo pl y en.

## Capacidades

- Tokenizacion byte-level con round-trip exacto byte a byte: la model card reporta que el round-trip paso los 15 benchmarks de texto.
- Segmentacion por camino minimo (PathPiece) sobre un modelo Unigram exportado desde el vocabulario BPE original.
- Manejo de texto multilingue con enfasis en polaco e ingles, y cobertura de receta para de, fr, es, codigo, matematicas, JSON y YAML.
- Soporte de texto de tool-calls y de estructuras JSON/YAML dentro de la receta de entrenamiento.
- Gestion de finales de linea LF, CR y CRLF, caracteres de control y caracteres fuera del BMP, segun las verificaciones tecnicas declaradas (534/534 sondas superadas tanto en el BPE fuente como en la exportacion PathPiece).
- Tokens especiales definidos: `<|eot|>` = 32512, `<|bos|>` = 32513, `<|pad|>` = 32514, `<|im_start|>` = 32515, `<|im_end|>` = 32516.
- No anade BOS/EOS automaticamente; el comportamiento de insercion de tokens especiales queda bajo control del integrador.
- No incluye capacidades de generacion, vision, audio ni razonamiento: es exclusivamente un tokenizador.

## Casos de uso

- Entrenamiento de modelos con enfasis en polaco: el tokenizador ofrece una receta con cobertura explicita de polaco e ingles y un vocabulario de 32K que reduce el coste de la cabecera de salida frente a variantes de 64K y 128K, adecuado para modelos pequenos o medianos orientados a ese idioma.
- Modelos de codigo y matematicas: la receta incluye codigo, matematicas, JSON y YAML, de modo que la segmentacion de identificadores, literales y estructuras de datos es mas eficiente que con un tokenizador puramente natural.
- Pipelines de agentes con tool-calls: la presencia de texto de tool-calls en la receta y los tokens `<|im_start|>`/`<|im_end|>` permiten delimitar turnos de conversacion y llamadas a herramientas dentro de un formato de chat controlado por el integrador.
- Preprocesado de corpus mixtos con finales de linea heterogeneos: las verificaciones sobre LF, CR y CRLF y sobre caracteres de control lo hacen util en ingestion de datos de multiples fuentes sin normalizacion previa.
- Evaluacion comparativa de tokenizadores: las metricas publicadas de bytes por token y el SHA-256 fijado de tokenizer.json permiten reproducir mediciones y comparar recetas de forma controlada.
- Sistemas que requieren determinismo y trazabilidad: el hash publicado y las mediciones con tolerancia de 1e-9 entre dos implementaciones independientes facilitan la auditoria del artefacto en entornos regulados.
- Procesamiento de texto con caracteres fuera del BMP: las sondas tecnicas cubren estos casos, relevante para corpus con emojis o simbolos matematicos poco comunes.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---:|
| Bytes/token medio, 11 benchmarks de texto por defecto | 4,0226 |
| Bytes/token medio, los 15 benchmarks de texto | 3,9198 |
| Coste modelado, throughput constante de modelo 32K | 687,69 USD |
| Coste modelado, cuerpo de 1B con cabecera de vocabulario directa | 687,69 USD |
| Coste modelado, cuerpo de 1B con cabecera factorizada de rango 1024 | 667,55 USD |

Las cifras de coste son estimaciones analiticas derivadas de la compresion, con reparto equitativo de bytes entre los 15 benchmarks de texto y el mismo volumen de entrada que 100.000 millones de tokens de referencia. No son facturas de entrenamiento ni mediciones de calidad del modelo. La columna de cabecera factorizada representa una arquitectura distinta, no una mejora de velocidad medida. No se han publicado resultados de benchmarks de calidad de modelo (MMLU, HumanEval, GSM8K) en la informacion disponible, porque el artefacto es un tokenizador y no un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el tokenizador no requiere GPU y se ejecuta en CPU con coste despreciable frente al modelo.
- GPU recomendadas: no aplica para el tokenizador; la GPU la determina el modelo que lo utilice.
- Cabe en cualquier consumer GPU: si, en el sentido de que no consume VRAM medible; el cuello de botella es el modelo asociado.
- Opciones de despliegue: libreria `transformers` mediante `AutoTokenizer`; la model card solo garantiza el formato de tokenizador de Hugging Face.
- Compatibilidad con llama.cpp, vLLM, TGI u Ollama: no reclamada. La model card indica explicitamente que no hay exportacion GGUF ni afirmacion de paridad entre motores para esta variante de 32K.
- Latencia y throughput: no disponibles como cifras publicadas; el coste de tokenizacion es marginal frente a la inferencia del modelo.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas declarados | Normalizacion | Licencia | Notas |
|---|---:|---|---|---|---|
| Slayer Tokenizer v10 32K PathPiece | 32.768 | pl, en | ninguna | Apache-2.0 | Variante de 32K con receta A-all; sin GGUF |
| Slayer Tokenizer v10 64K | 64.000 (segun nomenclatura del proyecto) | no disponible en la informacion | no disponible | no disponible | Los IDs especiales difieren de la variante 32K |
| Slayer Tokenizer v10 128K | 128.000 (segun nomenclatura del proyecto) | no disponible en la informacion | no disponible | no disponible | Referencia publicada del proyecto; los IDs especiales difieren de la variante 32K |

La model card solo aporta datos completos de la variante de 32K; para las variantes de 64K y 128K unicamente se indica que existen, que sus IDs especiales son distintos y que la de 128K sigue siendo la referencia publicada. No se dispone de comparacion con tokenizadores de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no tiene capacidades de vision ni audio. Cualquier evaluacion de calidad debe hacerse con el modelo que lo integre.
- La model card advierte de que un menor numero de tokens no implica por si solo mejor calidad de modelo ni menor tiempo hasta alcanzar calidad.
- Solapamiento de fuentes de entrenamiento con `wiki_pl`, `wiki_en`, `qa_pl_poquad` y `agent_glaive`; estas cuatro columnas requieren marcadores de solapamiento en el leaderboard. Es una evaluacion exploratoria, no una afirmacion de generalizacion sobre datos retenidos.
- No se completo una replicacion completa del entrenamiento de 128K para esta publicacion; la variante de 128K sigue siendo la referencia.
- Sin exportacion GGUF y sin reclamacion de compatibilidad con llama.cpp ni de paridad entre motores para esta variante de 32K.
- Ausencia de normalizacion Unicode: formas NFC y NFD del mismo texto producen secuencias distintas; el integrador debe normalizar antes si su pipeline lo requiere.
- Los IDs de tokens especiales difieren de las variantes de 64K y 128K; reutilizar IDs fijados de otro vocabulario produce errores silenciosos. Debe leerse el mapeo de este tokenizador.
- No anade BOS/EOS automaticamente; hay que gestionarlo explicitamente en el pipeline.
- Para texto literal de usuario o de herramienta debe mantenerse desactivado el parseo de tokens especiales (`split_special_tokens=True` en `transformers`, `encode_special_tokens = True` en la API `tokenizers`).
- Los idiomas oficialmente etiquetados son solo pl y en; la cobertura de de, fr, es, codigo y matematicas procede de la receta, no de una validacion por idioma publicada.
- Las cifras de coste de la model card son estimaciones analiticas, no mediciones.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar el fichero `LICENSE` del repositorio para los terminos exactos.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/slayer-tokenizer-v10-32k-pathpiece
- Leaderboard Slayer of Tokenizers: https://huggingface.co/spaces/SlayerLab/slayer-of-tokenizers-leaderboard
- Repositorio de Fabryka AI / SlayerLab: no disponible en la informacion
- Paper o blog tecnico: no disponible en la informacion
- Demo: no disponible en la informacion
