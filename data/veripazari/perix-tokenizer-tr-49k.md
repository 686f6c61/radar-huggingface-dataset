# veripazari/perix-tokenizer-tr-49k

## Resumen

Perix tr-49k es un tokenizador de tipo BPE (Byte-Pair Encoding) a nivel de byte, disenado especificamente para turco y entrenado por PerixAI para su modelo Perix-1. No es un modelo de lenguaje generativo, sino el componente de tokenizacion que convierte texto en secuencias de IDs; su relevancia radica en la eficiencia de compresion sobre texto turco, un aspecto que impacta directamente en el coste de entrenamiento y de inferencia. Cuenta con un vocabulario de 49.152 tokens y esta empaquetado como ficheros de la libreria `tokenizers`.

El tokenizador logra una media de 1.693 tokens por palabra turca (4,95 bytes por token), por debajo de alternativas como ufakzeka-1, Kumru-2B o Qwen3-0.6B sobre el mismo corpus de evaluacion. Esta version esta archivada y documentada en turco por VeriPazarı a partir del repositorio original de perixai, con licencia Apache-2.0 y ficheros fijados a la revision `tr-49k@1`.

Su utilidad practica es servir como pieza de preprocesado para pipelines de PLN en turco: al reducir el numero de tokens por palabra, disminuye la longitud de las secuencias y, por tanto, el coste computacional de los modelos que lo utilicen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BPE a nivel de byte (Byte-Pair Encoding) con normalizacion NFC |
| Parametros totales | no disponible (no es un modelo neuronal; es un tokenizador) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (no es un modelo generativo) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | turco (tr); vocabulario con presencia de ingles y codigo |
| Licencia | Apache-2.0 |
| Formato de pesos | `tokenizer.json` (libreria `tokenizers`); SHA-256 `4d08fa1aea99a4a97de3ade3726270ef7e467bf3e50a3a71782f77800aa9b6be` |

## Arquitectura y entrenamiento

Se trata de un BPE a nivel de byte con normalizacion NFC y 48.832 fusiones (merges). El vocabulario se organiza en tres rangos: IDs 0 a 63 reservados para tokens especiales, IDs 64 a 319 para bytes crudos y el resto para fusiones. Los tokens especiales incluyen `<|endoftext|>` (ID 0) y `<|pad|>` (ID 3). El pre-tokenizador emplea la expresion regular `[^\r\n\p{L}\p{N}]?\p{L}+|\p{N}| ?[^\s\p{L}\p{N}]+[\r\n]*|\s*[\r\n]+|\s+(?!\S)|\s+`, orientada a separar letras, numeros y signos de forma consistente.

El entrenamiento se realizo sobre 10,0 GB de texto muestreado de siete conjuntos de datos fijados a revisiones concretas: fineweb-2 (50,0%), FineWeb2-HQ (22,0%), finepdfs (11,0%), wikipedia turca (5,0%), fineweb-edu (7,0%), finemath (3,0%) y github-code-clean (2,0%). El 88,0% del muestreo es turco por diseno, mientras que las cuotas de ingles y codigo garantizan que el tokenizador siga siendo util cuando el texto turco incorpora terminos en ingles o fragmentos de codigo. El estudio de entrenamiento se identifica como `p1-tok-20260922-a` y el commit del repositorio es `725daaa54c08`.

## Capacidades

- Tokenizacion y detokenizacion de texto turco con round-trip exacto verificado sobre 100.000 documentos (los IDs decodificados reproducen el texto original byte a byte).
- Compresion eficiente: 1,6934 tokens por palabra turca y 4,95 bytes por token, por debajo del umbral de 1,7 tokens por palabra fijado como criterio de calidad.
- Manejo correcto de casos morfologicos del turco: apostrofes, conversiones de mayusculas y minusculas (incluida la i con y sin punto) y digitos, cubiertos por tests unitarios.
- Soporte de plantilla de chat en formato ChatML mediante `apply_chat_template`.
- Compatible con la libreria `transformers` (`AutoTokenizer`) y con la libreria `tokenizers` (`Tokenizer.from_file`).
- Presencia en vocabulario de tokens para ingles y codigo, lo que permite procesar texto mixto sin degradar la tokenizacion del turco.

## Casos de uso

- Preprocesado de corpus turcos para entrenamiento de modelos de lenguaje: el tokenizador reduce la longitud media de las secuencias, lo que se traduce en menos pasos de entrenamiento y menor coste por epoch sobre el mismo volumen de texto.
- Construccion de pipelines de PLN en turco (clasificacion, NER, analisis de sentimiento): al ser un tokenizador independiente, puede integrarse en `transformers` como capa de entrada de cualquier arquitectura que se entrene desde cero.
- Sistemas de busqueda y recuperacion de documentos en turco: la tokenizacion consistente y el round-trip exacto permiten indexar y reconstruir texto sin perdida, util para motores de busqueda internos o RAG.
- Procesamiento de texto mixto turco-ingles y turco-codigo: la cuota de ingles y codigo en el entrenamiento permite tokenizar documentacion tecnica o repositorios con comentarios en turco sin fragmentaciones excesivas.
- Investigacion en tokenizacion multilingue: sirve como referencia comparativa frente a tokenizadores multilingues genericos (Qwen3, Kumru-2B) para medir el coste de compresion especifico por idioma.
- Archivado y reproducibilidad de experimentos: al estar fijado a una revision y con SHA-256 publicado, garantiza que los resultados de un entrenamiento sean reproducibles en el tiempo, algo critico en entornos de investigacion.

## Benchmarks y rendimiento

Los datos disponibles son comparativas de eficiencia de tokenizacion, no benchmarks de modelos generativos. Se midieron sobre el mismo corpus separado: 80.000 documentos web y de Wikipedia en turco (24.907.244 palabras) y 10.000 documentos en ingles.

| Tokenizador | Vocabulario | Tokens/palabra TR | Bytes/token TR | Tokens/palabra EN | Cuota TR en vocabulario |
|---|---:|---:|---:|---:|---:|
| tr-49k | 49.152 | 1,693 | 4,95 | 1,547 | 71,9% |
| ufakzeka-1 | 40.960 | 1,744 | 4,81 | 1,898 | 75,8% |
| Kumru-2B | 50.176 | 1,821 | 4,61 | 2,069 | 61,9% |
| Qwen3-0.6B | 151.669 | 2,643 | 3,17 | 1,339 | 20,0% |

No se han publicado resultados de benchmarks de modelos generativos en la informacion disponible, ya que el artefacto es un tokenizador.

## Requisitos de hardware

- VRAM estimada: no aplica; el tokenizador es un componente de CPU sin pesos neuronales.
- GPU recomendadas: no aplica; la tokenizacion se ejecuta en CPU con latencia despreciable frente a la inferencia del modelo.
- Cabe en cualquier maquina consumer: el fichero `tokenizer.json` ocupa unos pocos megabytes y no requiere aceleracion por hardware.
- Opciones de despliegue: libreria `tokenizers` (Rust/Python), `transformers` (`AutoTokenizer`), y cualquier framework que consuma el formato `tokenizer.json` (por ejemplo, servidores de inferencia que carguen tokenizadores compatibles con Hugging Face).
- Latencia y throughput: no disponible; depende del hardware y del volumen de texto, pero al ser una operacion de CPU pura no suele ser el cuello de botella del pipeline.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Tokens/palabra TR | Tokens/palabra EN | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| perix-tokenizer-tr-49k | 49.152 | 1,693 | 1,547 | Apache-2.0 | Hugging Face (repo original y archivo VeriPazarı) |
| ufakzeka-1 | 40.960 | 1,744 | 1,898 | no disponible | Hugging Face |
| Kumru-2B | 50.176 | 1,821 | 2,069 | no disponible | Hugging Face |
| Qwen3-0.6B (tokenizador) | 151.669 | 2,643 | 1,339 | no disponible | Hugging Face |

La comparativa se limita a metricas de tokenizacion; no se dispone de datos de rendimiento de modelos generativos asociados a cada tokenizador en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no responde a instrucciones; solo tokeniza.
- El vocabulario esta optimizado para turco (71,9% de cuota); para otros idiomas distintos del ingles y el codigo su eficiencia sera menor que la de tokenizadores multilingues especializados.
- La licencia Apache-2.0 cubre los ficheros del tokenizador, pero los datos de entrenamiento originales estan sujetos a ODC-By 1.0 (FineWeb, con condiciones de uso de Common Crawl), CC BY-SA (Wikipedia) y las licencias de cada fuente; un tokenizador registra estadisticas del texto, no el texto en si, pero conviene revisar las condiciones si se redistribuye.
- El repositorio de VeriPazarı es un archivo de documentacion en turco del original de perixai; para produccion conviene fijar la revision y verificar el SHA-256 publicado.
- No se dispone de informacion sobre sesgos, alucinacion o comportamiento en produccion, ya que no es un modelo generativo.
- La fecha de creacion del repositorio (2026-11-30) y la ausencia de descargas o likes indican que es un artefacto reciente y con poca validacion externa; conviene evaluar su comportamiento sobre el dominio concreto antes de adoptarlo.

## Enlaces

- Repositorio en Hugging Face (archivo VeriPazarı): https://huggingface.co/veripazari/perix-tokenizer-tr-49k
- Repositorio original de perixai: https://huggingface.co/perixai/perix-tokenizer-tr-49k
- Plataforma VeriPazarı: https://veripazari.com.tr
- Dataset fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset FineWeb2-HQ: https://huggingface.co/datasets/epfml/FineWeb2-HQ
- Dataset finepdfs: https://huggingface.co/datasets/HuggingFaceFW/finepdfs
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset github-code-clean: https://huggingface.co/datasets/codeparrot/github-code-clean
- Condiciones de uso de Common Crawl: https://commoncrawl.org/terms-of-use
