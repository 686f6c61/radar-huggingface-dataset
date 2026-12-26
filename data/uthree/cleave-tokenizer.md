# uthree/cleave-tokenizer

## Resumen

Cleave Tokenizer v1.0.0 es un tokenizador BPE multilingue desarrollado por uthree, distribuido en el repositorio de Hugging Face `uthree/cleave-tokenizer`. No es un modelo de lenguaje: el propio autor indica explicitamente que no incluye pesos de LLM, sino unicamente el tokenizador entrenado sobre 12 idiomas (japones, ingles, aleman, chino, coreano, frances, espanol, ruso, turco, arabe, hindi y vietnamita) junto con codigo, matematicas y materiales didacticos. Su diseno busca capturar fronteras de morfologia, palabras compuestas y frases en esos idiomas, con la particularidad de que la inferencia no requiere diccionario ni codigo propio.

El tokenizador se ofrece en cuatro tamanos de vocabulario independientes (16K, 32K, 64K y 128K IDs) dentro de subcarpetas del mismo repositorio, lo que permite adaptar el coste de embeddings y de salida de la capa lm_head al presupuesto de un LLM. La version de 64K se documenta como la evaluada junto con Corvus LLM. La licencia declarada es Apache 2.0, aunque el propio autor matiza que dicha licencia cubre unicamente los derechos de los contribuidores de Cleave y que existen cuestiones no resueltas sobre datos de terceros.

La relevancia actual radica en que la tokenizacion es una decision de diseno critica y poco revisada para modelos multilingues: un BPE que trate correctamente japones, aleman o turco reduce el numero de tokens por caracter, mejora la eficiencia de contexto y afecta directamente a la calidad de los idiomas no ingleses.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE (Byte Pair Encoding) sobre transformers |
| Parametros totales | No aplica (no es un modelo de lenguaje; no incluye pesos) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (depende del modelo que lo use) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | ja, en, de, zh, ko, fr, es, ru, tr, ar, hi, vi (12 idiomas) |
| Licencia | Apache 2.0 (solo cubre derechos de los contribuidores de Cleave; ver SOURCES.md) |
| Formato de pesos | No aplica; se distribuye `tokenizer.json` compatible con Hugging Face Tokenizers |

Variantes de vocabulario disponibles:

| Subcarpeta | Total de IDs | IDs reservados (ambos extremos) | Ambito evaluado |
|---|---:|---|---|
| multilingual/16k | 16,384 | 16,256 a 16,383 | Tokenizer |
| multilingual/32k | 32,768 | 32,640 a 32,767 | Tokenizer |
| multilingual/64k | 65,536 | 65,408 a 65,535 | Tokenizer y Corvus LLM |
| multilingual/128k | 131,072 | 130,944 a 131,071 | Tokenizer |

Detalles de IDs: el ID 0 es EOS, los IDs 1 a 256 estan reservados para los bytes base, y cada tamano de vocabulario utiliza su propio conjunto independiente de tokens e IDs.

## Arquitectura y entrenamiento

Se trata de un tokenizador BPE (Byte Pair Encoding) con vocabulario byte-level: los IDs 1 a 256 corresponden a bytes, lo que garantiza cobertura completa de cualquier texto UTF-8 sin tokens de reemplazo. Segun la model card, el entrenamiento del vocabulario tuvo en cuenta fronteras de formas verbales, palabras compuestas y frases en los 12 idiomas declarados, y se incorporaron datos de codigo, matematicas y materiales didacticos ademas de texto natural multilingue. La inferencia es autocontenida: no se necesita diccionario externo ni codigo adicional.

Un rasgo de diseno relevante es que no se aplica normalizacion al texto original, de modo que la codificacion y decodificacion son reversibles respecto a la entrada (`decode(encode(x)) == x` en el ejemplo de la model card). El EOS no se anade automaticamente y la cadena `<|endoftext|>` en el cuerpo del texto se convierte en un ID especial, por lo que debe escaparse si aparece de forma literal. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion exacta del corpus, el proceso de seleccion de pares ni si se emplearon algoritmos de BPE acelerados.

## Capacidades

- Tokenizacion y detokenizacion reversible de texto en 12 idiomas: japones, ingles, aleman, chino, coreano, frances, espanol, ruso, turco, arabe, hindi y vietnamita.
- Vocabulario byte-level completo: cualquier secuencia UTF-8 es codificable sin tokens de reemplazo.
- Cuatro tamanos de vocabulario seleccionables (16K, 32K, 64K, 128K) con vocabularios e IDs independientes.
- Compatibilidad directa con `transformers.AutoTokenizer` y con Hugging Face Tokenizers via `tokenizer.json`.
- Disenado para segmentar en fronteras morfologicas y de palabras compuestas, relevante en idiomas aglutinantes y de composicion como japones, coreano, aleman y turco.
- Cobertura de codigo, matematicas y material didactico en el vocabulario entrenado.
- Indice `index.json` con SHA-256 de cada fichero y una secuencia de IDs para verificacion de integridad.
- No incluye capacidades de generacion, razonamiento, vision, audio, tool calling ni agentes: es exclusivamente un tokenizador.

## Casos de uso

- Integracion en un LLM propio multilingue: elegir la variante de 32K o 64K reduce el tamano de la matriz de embeddings y de la capa de salida en comparacion con vocabularios de 128K o 256K, con el compromiso de un mayor numero de tokens por texto en escrituras no latinas.
- Ajuste fino de modelos multilingues existentes: si un modelo base usa un vocabulario con baja eficiencia en japones o arabe, se puede evaluar politicas de extension del tokenizador y medir tokens por caracter en un corpus propio antes de decidir reentrenar embeddings.
- Analisis de eficiencia de contexto: calculando tokens por palabra en espanol, aleman y japones frente a tokenizadores de referencia, se puede estimar cuantos documentos completos caben en una ventana concreta y el coste de cada peticion.
- Pipelines de preprocesado y deduplicacion de corpus: usar el tokenizador para normalizar, contar tokens o construir indices de recuperacion con conteos fiables, sin dependencias de diccionario externo en produccion.
- Traduccion automatica y procesamiento de documentos tecnicos: la inclusion de codigo y matematicas en el entrenamiento favorece la segmentacion de fragmentos como bloques de codigo, formulas y tablas dentro de un documento multilingue.
- Investigacion sobre tokenizacion y sesgos: la disponibilidad de cuatro tamanos independientes permite estudiar de forma controlada el impacto del tamano de vocabulario en la calidad percibida por idioma, sin cambiar el resto del pipeline.
- Verificacion de integridad en distribucion de modelos: el `index.json` con SHA-256 y la secuencia de IDs de referencia permite comprobar en CI que el artefacto descargado no ha sido alterado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluia cifras de compresion (tokens por palabra o por caracter) por idioma, ni comparativas frente a otros tokenizadores.

## Requisitos de hardware

- VRAM para el tokenizador: despreciable en inferencia en CPU. El coste real de memoria del modelo que lo utilice proviene de la matriz de embeddings y de la capa de salida: para un modelo de 1B de parametros con vocabulario de 128K y dimension oculta de 2048, solo el embedding y el lm_head suponen alrededor de 2 x 131,072 x 2,048 parametros (unos 0.54B parametros), sensiblemente mayor que con un vocabulario de 32K. No hay cifras oficiales publicadas.
- GPU recomendadas: no aplica al tokenizador en si. Para el LLM que lo integre, la eleccion depende del modelo; en contexto de desarrollo de un LLM multilingue de escala pequena, una RTX 4090 (24 GB) resulta suficiente para modelos de 1B a 8B en cuantizacion de 4 bits.
- Encaje en GPU de consumo: si, el tokenizador se ejecuta en CPU y en GPU indistintamente sin requisitos propios.
- Opciones de despliegue: `transformers.AutoTokenizer`, Hugging Face Tokenizers (cargando `tokenizer.json`), vLLM y TGI cuando se use como tokenizador de un modelo servido, y llama.cpp/Ollama si el fichero se convierte a su formato compatible.
- Latencia y throughput: no publicados. La inferencia es autocontenida y no usa diccionario ni codigo adicional, lo que en principio favorece una latencia baja, pero no hay mediciones disponibles.
- Nota de memoria: los IDs del vocabulario de 128K requieren almacenamiento en enteros de 32 bits, segun la propia model card.

## Comparativa con modelos similares

| Tokenizador | Vocabularios | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Cleave Tokenizer v1.0.0 (uthree) | 16K, 32K, 64K, 128K | 12 | tokenizer.json | Apache 2.0 (derechos de contribuidores) | Byte-level, sin normalizacion, sin EOS automatico |
| Tokenizadores de Llama 3 / 3.1 | 128K | Multilingue amplio | tokenizer.json | Licencia Llama Community | Estandar de facto en modelos abiertos de 8B a 70B |
| Tokenizador de Mistral 7B / Mixtral | 32K | Principalmente europeos | tokenizer.json | Apache 2.0 | Byte-level SentencePiece/BPE |
| Tokenizador de Qwen2.5 | 128K+ | Multilingue, fuerte en chino | tokenizer.json | Apache 2.0 en la mayoria de tamanos | Amplia cobertura asiatica |

No se han publicado cifras comparativas de eficiencia de tokenizacion en la informacion disponible, por lo que la comparativa se limita a caracteristicas estructurales y de licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no contiene pesos y no puede usarse como sustituto de un LLM. Las busquedas de usuario que esperen un modelo generativo encontraran solo un tokenizador.
- La licencia Apache 2.0 cubre unicamente los derechos de los contribuidores de Cleave. El autor reconoce explicitamente que el estado del acuerdo de descarga masiva desde Software Heritage y el alcance de la seccion 4.6 de ODbL sobre datos intermedios derivados de diccionarios no estan confirmados. Antes de un uso comercial conviene revisar `SOURCES.md` y obtener asesoramiento legal.
- Es posible que el vocabulario tenga influencia de diccionarios de terceros, lo que podria afectar a la distribucion y a la consideracion de obra derivada; el autor no lo ha resuelto.
- No se aplica normalizacion del texto original, lo que puede producir diferencias inesperadas frente a tokenizadores que si normalizan (por ejemplo, en la equivalencia de caracteres compuestos o anchuras de formas).
- El EOS no se anade automaticamente y la secuencia literal `<|endoftext|>` en el cuerpo se convierte en ID especial: hay que escaparla en el preprocesado para evitar colisiones en el texto de entrada.
- Los IDs reservados al final de cada vocabulario (128 IDs en todos los tamanos) deben excluirse del muestreo durante la generacion; ignorar esta regla puede producir tokens invalidos en la salida.
- Los cuatro tamanos tienen vocabularios e IDs independientes: cambiar de tamano exige re-codificar el corpus y reentrenar los embeddings, no es una simple sustitucion de fichero.
- No hay informacion sobre sesgos, cobertura de idiomas minoritarios dentro de los 12 declarados ni sobre el comportamiento con texto mixto o codigo muy especializado.
- Advertencia de adopcion: el repositorio registra 0 descargas y 0 likes en el momento de la consulta y no se ha publicado ningun benchmark; en un entorno de produccion conviene validar la calidad de tokenizacion con corpus propios antes de adoptarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/uthree/cleave-tokenizer
- Subcarpeta 16K: https://huggingface.co/uthree/cleave-tokenizer/tree/v1.0.0/multilingual/16k
- Subcarpeta 32K: https://huggingface.co/uthree/cleave-tokenizer/tree/v1.0.0/multilingual/32k
- Subcarpeta 64K: https://huggingface.co/uthree/cleave-tokenizer/tree/v1.0.0/multilingual/64k
- Subcarpeta 128K: https://huggingface.co/uthree/cleave-tokenizer/tree/v1.0.0/multilingual/128k
- Indice de ficheros con SHA-256: https://huggingface.co/uthree/cleave-tokenizer/blob/v1.0.0/index.json
- Avisos de terceros: https://huggingface.co/uthree/cleave-tokenizer/blob/v1.0.0/SOURCES.md
- Licencia: https://huggingface.co/uthree/cleave-tokenizer/blob/v1.0.0/LICENSE
