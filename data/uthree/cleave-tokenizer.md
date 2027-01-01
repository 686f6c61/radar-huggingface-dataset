# uthree/cleave-tokenizer

## Resumen

Cleave Tokenizer v2.0.0 es un conjunto de tokenizadores BPE multilingües publicados por el usuario uthree en Hugging Face. No es un modelo de lenguaje con pesos: es únicamente el componente de tokenización, diseñado para cubrir 12 idiomas (japonés, inglés, alemán, chino, coreano, francés, español, ruso, turco, árabe, hindi y vietnamita) además de código fuente. Se distribuye en cuatro tamaños de vocabulario independientes: 16k, 32k, 64k y 128k, cada uno con su propio conjunto de IDs y fichero `tokenizer.json` compatible con la librería `transformers` y con Hugging Face Tokenizers.

La versión 2.0.0 introduce cambios sustanciales respecto a la 1.0.0: elimina por completo las frases de varias palabras del vocabulario, sustituye el pre-tokenizador por una expresión regular de 61 caracteres con 4 ramas, adopta un oráculo basado en Sudachi A (unidades cortas) para fijar fronteras morfológicas naturales en japonés y añade filtros para evitar la fragmentación excesiva de palabras desnudas en los diez idiomas separados por espacios y en código. También separa explícitamente signos como `;\n`, `,\n`, `.\n` y la secuencia `>>`, de modo que los cierres de genéricos y los finales de línea se tokenizan carácter a carácter.

El tokenizador se entrenó exclusivamente con materiales de uso comercial permitido: Wikipedia, seis repositorios de código open source, UniMorph y SudachiDict small. La licencia es Apache 2.0 y la model card indica que no se incluyen textos de entrenamiento ni diccionarios en el repositorio. Su relevancia actual es la de ofrecer una alternativa de tokenización multilingüe limpia, sin dependencias de código propio en inferencia y con tamaños de vocabulario configurables para ajustar el coste de embeddings en modelos de distintos presupuestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE con pre-tokenización por expresión regular de 61 caracteres y 4 ramas (no es un modelo neuronal) |
| Parametros totales | No aplica: no contiene pesos de modelo |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica: el tokenizador no tiene ventana de contexto |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | 12: japonés (ja), inglés (en), alemán (de), chino (zh), coreano (ko), francés (fr), español (es), ruso (ru), turco (tr), árabe (ar), hindi (hi), vietnamita (vi); además, código fuente |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica; se distribuye `tokenizer.json` (compatible con Hugging Face Tokenizers) y ficheros auxiliares de configuración |
| Tamaños de vocabulario | 16.384, 32.768, 65.536 y 131.072 IDs |
| IDs reservados | Últimos 128 IDs de cada vocabulario (por ejemplo, 65.408–65.535 en el de 64k) |
| IDs especiales | ID 0 = EOS; IDs 1–256 reservados para bytes |
| Librería | `transformers` (clase `AutoTokenizer`) |
| Revisión | `v2.0.0` |

## Arquitectura y entrenamiento

El componente es un tokenizador BPE puro sin componentes neuronales. La segmentación previa se realiza con una expresión regular de 61 caracteres que consta de 4 ramas alternativas, lo que sustituye al esquema anterior basado en frases multi-palabra y reduce el coste computacional de la pre-tokenización. Para el japonés se emplea un oráculo derivado de Sudachi A en unidades cortas, con el objetivo de alinear las fronteras de los tokens con límites morfológicos naturales y evitar que partículas y auxiliares queden fusionados de forma excesiva. En los diez idiomas separados por espacios y en código se aplican filtros de protección de palabras desnudas y de detección de malas divisiones para evitar que palabras comunes al inicio de frase se fragmenten en piezas demasiado pequeñas.

Los datos de entrenamiento proceden de Wikipedia (con licencia que permite uso comercial), seis repositorios de código open source, UniMorph y SudachiDict small. El repositorio no incluye los textos originales ni los diccionarios: la model card remite a `SOURCES.md` para las condiciones de uso de cada fuente. No se documenta en la información disponible si se aplicó algún tipo de ajuste posterior, y al tratarse de un tokenizador no existe RLHF ni DPO. Tampoco se publican cifras de tamaño del corpus en tokens.

## Capacidades

- Segmentación BPE multilingüe para 12 idiomas y código fuente.
- Tokenización sin normalización del texto original: la cadena devuelta por `decode` coincide con la entrada, según el ejemplo de la model card.
- Cuatro vocabularios independientes (16k, 32k, 64k y 128k) que permiten ajustar el número de embeddings de un modelo de lenguaje.
- EOS fijado en el ID 0; los IDs 1–256 quedan reservados para bytes.
- Compatibilidad directa con `AutoTokenizer.from_pretrained` mediante el parámetro `subfolder` (por defecto carga el de 64k) y con la librería Hugging Face Tokenizers a través de `tokenizer.json`.
- Separación explícita de secuencias como `;\n`, `,\n`, `.\n` y `>>`, orientada a código.
- Oráculo morfológico japonés basado en Sudachi A.
- No incluye capacidades de generación, razonamiento, visión, tool calling ni agentes: es exclusivamente un tokenizador.
- No se documentan capacidades específicas de thinking mode ni etiquetas think.

## Casos de uso

- Definir el vocabulario de un modelo de lenguaje multilingüe propio: el desarrollador puede elegir entre 16k y 128k según el presupuesto de parámetros de embeddings y el idioma objetivo, y reentrenar solo la capa de embeddings si cambia de subcarpeta.
- Cálculo previo del coste de tokens en pipelines de facturación de APIs: al disponer de vocabularios deterministas y de un `tokenizer.json` ligero, se puede ejecutar la tokenización en un servicio independiente sin cargar el modelo completo.
- Procesamiento de código fuente en herramientas de análisis estático: la separación de `>>` y de los finales de línea evita que los cierres de genéricos y las marcas de fin de instrucción se fusionen con identificadores.
- Búsqueda y recuperación documental multilingüe: usar el tokenizador para contar tokens y alimentar modelos de embeddings o de re-ranking que requieran una ventana de contexto medida de forma precisa en los 12 idiomas cubiertos.
- Segmentación de texto japonés para tareas de etiquetado morfológico cuando no se dispone de Sudachi en producción: el vocabulario incorpora el oráculo Sudachi A, por lo que las fronteras de token reflejan unidades cortas.
- Evaluación de inflación de tokens por idioma: medir la ratio de tokens por carácter en hindi, árabe, vietnamita y japonés frente a inglés para decidir qué modelo base usar en aplicaciones multilingües.
- Auditoría de corpus: contar y filtrar tokens en conjuntos de datos de entrenamiento con un vocabulario de 32k o 64k antes de preparar el pre-entrenamiento.
- Construcción de pipelines de tokenización reproducibles: los IDs reservados permiten excluir las 128 posiciones finales de la muestra durante la generación, y `index.json` proporciona hashes SHA-256 y secuencias de IDs de verificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una mejora de la velocidad de codificación respecto a la v1.0.0 derivada de la eliminación de frases multi-palabra y de la expresión regular de 4 ramas, pero no aporta cifras concretas de latencia, throughput ni ratios de compresión por idioma.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el tokenizador no usa GPU de forma obligatoria. El fichero `tokenizer.json` de 128k ocupa del orden de varios megabytes, aunque no se publica el tamaño exacto.
- GPU recomendadas: no aplica. La tokenización se ejecuta en CPU con Hugging Face Tokenizers o con la implementación en Rust de la librería.
- Cabe en cualquier máquina, incluidos entornos sin GPU y contenedores de bajo consumo.
- Opciones de despliegue: carga mediante `AutoTokenizer.from_pretrained("uthree/cleave-tokenizer", subfolder="multilingual/32k", revision="v2.0.0")`, o carga directa de `tokenizer.json` con Hugging Face Tokenizers en cualquier lenguaje con binding disponible.
- Latencia y throughput: no disponible. La model card afirma una mejora significativa de la velocidad de codificación frente a v1.0.0, sin valores numéricos.
- Advertencia de almacenamiento: los IDs de la variante 128k requieren enteros de 32 bits para guardarse; el uso de `int16` corrompería el rango.

## Comparativa con modelos similares

| Aspecto | Cleave Tokenizer v2.0.0 | Tokenizador tipo SentencePiece multilingüe | Tokenizador de un LLM multilingüe cerrado |
|---|---|---|---|
| Tipo | BPE con pre-tokenización por regex | BPE o unigram con SentencePiece | BPE interno, no aislado |
| Tamaños de vocabulario | 16k, 32k, 64k, 128k | Variable, normalmente uno o dos fijos | Fijado por el modelo |
| Idiomas | 12 explícitos más código | Depende del entrenamiento | Depende del modelo |
| Licencia | Apache 2.0 | Apache 2.0 habitualmente | Propietaria o restrictiva |
| Uso independiente | Sí, `tokenizer.json` aislado | Sí, `model.model` | No suele distribuirse aislado |
| Oráculo morfológico japonés | Sudachi A | No documentado | No documentado |
| Datos de entrenamiento publicados | Wikipedia, 6 repos de código, UniMorph, SudachiDict small | Raramente publicados | No publicados |
| Rendimiento medido | No disponible | No disponible | No disponible |

No se ha localizado en la información proporcionada ningún tokenizador comparable publicado con cifras verificables; la comparativa anterior es de categorías, no de resultados numéricos.

## Limitaciones y advertencias

- Al ser un tokenizador, no genera texto ni razona; cualquier expectativa de capacidades de modelo de lenguaje es incorrecta.
- Los cuatro vocabularios son independientes: no se deben mezclar IDs entre 16k, 32k, 64k y 128k. Al cambiar de tamaño hay que re-codificar todo el corpus.
- El ID 0 es EOS y los IDs 1–256 están reservados para bytes. La model card advierte de que no se añade EOS automáticamente y de que la cadena literal `<|endoftext|>` en el texto produce un ID especial, por lo que puede ser necesario escaparla.
- Durante la generación deben excluirse de los logits los 128 últimos IDs reservados de cada vocabulario.
- No se realiza normalización de la entrada: el texto se conserva tal cual, lo que puede generar vocabularios sensibles a diferencias de normalización Unicode si el pipeline no la aplica antes.
- Sensibilidad a mayúsculas, espacios y signos de puntuación no documentada; el comportamiento exacto en idiomas sin separación por espacios (ja, zh) fuera del caso japonés no se detalla.
- Los textos y diccionarios de terceros no se redistribuyen en el repositorio; el cumplimiento de sus condiciones requiere revisar `SOURCES.md`. La licencia Apache 2.0 se aplica solo a la parte de la que el autor declara ser titular.
- No hay evidencias de sesgo evaluadas ni de riesgos de alucinación, dado que no es un modelo generativo.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, creado el 26 de diciembre de 2026 y actualizado el 1 de enero de 2027; no hay historial público de uso en producción.
- No se dispone de resultados de benchmarks ni de pruebas de compresión por idioma, lo que impide verificar la calidad frente a alternativas consolidadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/uthree/cleave-tokenizer
- Carpeta del vocabulario 16k (v2.0.0): https://huggingface.co/uthree/cleave-tokenizer/tree/v2.0.0/multilingual/16k
- Carpeta del vocabulario 32k (v2.0.0): https://huggingface.co/uthree/cleave-tokenizer/tree/v2.0.0/multilingual/32k
- Carpeta del vocabulario 64k (v2.0.0): https://huggingface.co/uthree/cleave-tokenizer/tree/v2.0.0/multilingual/64k
- Carpeta del vocabulario 128k (v2.0.0): https://huggingface.co/uthree/cleave-tokenizer/tree/v2.0.0/multilingual/128k
- Documentación de fuentes y condiciones de terceros (SOURCES.md): relativa al repositorio, no se dispone de URL directa
- Índice con SHA-256 y secuencias de IDs de verificación (index.json): relativo al repositorio, no se dispone de URL directa
- Resultado de búsqueda web consultado: https://upload.wikimedia.org/wikipedia/commons/8/8f/Palmer_Journal-_May-Jun_1853_%28IA_mayjun1853images%29.pdf (no guarda relación con el tokenizador; el resultado de búsqueda no devolvió documentación técnica relevante)
