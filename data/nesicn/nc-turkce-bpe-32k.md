# nesicn/nc-turkce-bpe-32k

## Resumen

nc-turkce-bpe-32k es un tokenizer de tipo byte-level BPE entrenado desde cero para el turco, publicado por el usuario nesicn en Hugging Face bajo licencia Apache-2.0. No es un modelo generativo, sino el componente de tokenizacion que se situaria en la base de un pipeline de lenguaje: convierte texto turco en IDs de token y viceversa. Su interes reside en que aborda de forma explicita la morfologia aglutinante del turco, donde una sola palabra puede encadenar varios sufijos, y lo hace mediante un entrenamiento en dos fases que fuerza a que las primeras 24.000 fusiones del vocabulario no crucen la frontera entre raiz y sufijo.

El vocabulario resultante tiene 32.000 entradas, de las cuales 64 son tokens especiales, 256 corresponden a bytes y 31.680 son fusiones BPE. El tokenizer se entreno sobre 768.761 documentos que suman 1.416 MB de texto turco, con una mezcla que prioriza lenguaje coloquial (foros), web, noticias, Wikipedia, texto academico, legal y literario. La model card destaca que el tokenizer es sin perdidas en NFC, que no genera tokens de tipo desconocido (`<unk>`) y que respeta el apostrofo turco como separador entre raiz y sufijo.

La relevancia actual es doble: por un lado, ofrece una alternativa especializada para quien entrene modelos de lenguaje turcos desde cero o quiera adaptar un tokenizer existente a la morfologia del idioma; por otro, su diseno de dos fases es una tecnica reproducible y documentada que puede interesar a investigadores en tokenizacion multilingue. El repositorio no incluye pesos de modelo ni resultados de benchmarks, por lo que debe evaluarse como componente de preprocesamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte-level BPE (libreria `tokenizers` 0.23.3), entrenamiento en dos fases |
| Parametros totales | no disponible (es un tokenizer, no un modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a un tokenizer) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | `tokenizer.json` (SHA-256 `626f59b8ed602b7b3ee7cf3a07c93f2e6dcc024e57bc24bc5ca68c00ecc9e66e`) |

Datos adicionales de la model card:

| Parametro | Valor |
|---|---|
| Tamano de vocabulario | 32.000 (64 especiales + 256 bytes + 31.680 fusiones) |
| Normalizador | solo NFC; sin minusculizacion; sin NFKC |
| Pre-tokenizacion | `Split` con regex + `ByteLevel(add_prefix_space=False, use_regex=False)` |
| Decoder | `ByteLevel` |
| Parametros de entrenamiento | `min_frequency=2` |
| Tokens especiales | `<\|endoftext\|>`, `<\|startoftext\|>`, `<\|pad\|>`, `<\|unk\|>`, `<\|mask\|>`, `<\|im_start\|>`, `<\|im_end\|>`, 57 tokens reservados |
| Volumen de entrenamiento | 768.761 documentos, 1.416 MB de texto crudo |

## Arquitectura y entrenamiento

El tokenizer sigue el algoritmo byte-level BPE de la libreria `tokenizers` (version 0.23.3), con `min_frequency=2`. La innovacion principal es el entrenamiento en dos fases. En la primera, se analizaron con Zemberek las 1.000.000 de palabras mas frecuentes del corpus y se partieron por las fronteras raiz-sufijo comunes a todos los analisis; sobre esos fragmentos se entreno BPE hasta 24.000 tokens, de modo que esas fusiones nunca cruzan una frontera morfologica. En la segunda, se uso el corpus completo sin pre-segmentar y se completo el vocabulario hasta 32.000. El resultado es una unica lista ordenada de fusiones en un `tokenizer.json` estandar, sin codigo personalizado.

El normalizador aplica solo NFC, sin minusculizacion (preserva la distincion entre `I`/`ı` e `İ`/`i`) y sin NFKC, que la model card califica de perdida. La pre-tokenizacion usa una regex que trata de forma especial el apostrofo turco (`Ankara'da` se divide en `Ankara` y `'da`), agrupa digitos en bloques de hasta tres (`2026` se divide en `202` y `6`), y maneja espacios y saltos de linea con reglas explicitas. El decoder es `ByteLevel`, lo que garantiza la reversibilidad: el texto reconstruido coincide con el original y no se emiten tokens `<unk>`.

El corpus de entrenamiento combina 12 fuentes con una mezcla objetivo de 40 % lenguaje cotidiano, 25 % web, 10 % noticias, 10 % Wikipedia, 10 % academico y legal, y 5 % literario y blogs. Los pesos reales incluyen foros (29,5 %), fineweb-2 tur_Latn (15,6 %), noticias (10,5 %), Wikipedia (10,5 %), Cosmos Turkish Corpus (10,4 %), academico (8,3 %), Eksi Sozluk (5,3 %), corpus literario y blogs (5,3 %), legal (2,1 %), resenas de cine (1,9 %), resenas de clientes (0,4 %) y tweets (0,1 %). La model card senala que las fuentes pequenas de lenguaje cotidiano no alcanzaron su cuota y el deficit se compenso con foros.

## Capacidades

- Tokenizacion y detokenizacion sin perdidas de texto turco en NFC: el texto reconstruido es identico al original.
- Segmentacion morfologica implicita: las primeras 24.000 fusiones respetan la frontera raiz-sufijo, lo que produce divisiones como `hücre · sel`, `üniversite · sinde` o `ev · lerimizden`.
- Manejo del apostrofo turco: `Ankara'da` se divide en `Ankara` y `'da`; `1923'te` en `192`, `3` y `'te`.
- Preservacion de mayusculas y de la distincion entre `I`/`ı` e `İ`/`i`.
- Ausencia de tokens `<unk>` en el flujo BPE; el token `<\|unk\|>` existe solo para herramientas.
- Soporte de tokens especiales para ChatML (`<\|im_start\|>`, `<\|im_end\|>`), BOS/EOS, padding y enmascaramiento para modelos de lenguaje enmascarados.
- Compatibilidad de IDs entre `transformers` (4.x y 5.x) y Transformers.js.
- No incluye capacidades de generacion, razonamiento, codigo, vision, audio, tool calling ni agentes: es exclusivamente un tokenizer.

## Casos de uso

- Entrenamiento de modelos de lenguaje turcos desde cero: el tokenizer sirve como capa de entrada para un transformer entrenado sobre corpus turco, con la ventaja de que la segmentacion morfologica reduce la longitud media de las secuencias y alinea mejor los sufijos frecuentes.
- Adaptacion de modelos multilingues al turco: se puede sustituir el tokenizer de un modelo existente por este y reentrenar los embeddings de entrada, aprovechando que el vocabulario esta optimizado para la morfologia aglutinante.
- Preprocesamiento en pipelines de NLP turco: analisis de sentimiento, clasificacion de noticias o extraccion de entidades se benefician de una tokenizacion que preserva raices y sufijos de forma consistente.
- Sistemas de busqueda y recuperacion de informacion en turco: la division estable raiz-sufijo facilita la construccion de indices invertidos y el emparejamiento entre consultas y documentos con variaciones morfologicas.
- Modelos de lenguaje enmascarados para turco: el token `<\|mask\|>` y la preservacion de mayusculas permiten entrenar modelos tipo BERT con objetivos de enmascaramiento sobre texto turco.
- Despliegue en el navegador con Transformers.js: al producir los mismos IDs que en `transformers`, permite tokenizar en cliente y servidor de forma coherente en aplicaciones web turcas.
- Investigacion en tokenizacion morfologica: el diseno de dos fases y la seleccion del umbral de 24.000 sobre un conjunto de desarrollo documentado sirven como referencia reproducible para otros idiomas aglutinantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de compresion (tokens por palabra), comparaciones con otros tokenizers turcos ni evaluaciones de calidad en tareas posteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; un tokenizer no requiere GPU y se ejecuta en CPU con un consumo de memoria del orden de decenas de MB.
- GPU recomendadas: no aplica.
- Cabe en GPU de consumo: si, aunque no es necesario; el `tokenizer.json` es un fichero de texto de tamano reducido.
- Opciones de despliegue: `transformers` (Python, versiones 4.x y 5.x), Transformers.js (JavaScript), y cualquier libreria compatible con el formato `tokenizer.json` de la familia `tokenizers`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de otros tokenizers turcos en la informacion proporcionada para establecer una comparacion cuantitativa. La model card no incluye comparaciones con alternativas como los tokenizers de modelos multilingues (por ejemplo, los de familias tipo XLM-R o mT5) ni con tokenizers turcos especializados. Por tanto, la comparativa se limita a los datos propios del modelo:

| Criterio | nc-turkce-bpe-32k |
|---|---|
| Tipo | Byte-level BPE |
| Vocabulario | 32.000 |
| Entrenamiento morfologico | Si, dos fases con Zemberek |
| Perdidas | No (NFC, sin `<unk>`) |
| Licencia | Apache-2.0 |
| Formatos | `tokenizer.json` |

## Limitaciones y advertencias

- Es un tokenizer, no un modelo de lenguaje: no genera texto, no razona y no responde preguntas. Cualquier uso generativo requiere un modelo entrenado sobre este vocabulario.
- No se han publicado evaluaciones de calidad aguas abajo (perplejidad, exactitud en tareas, compresion media), por lo que su rendimiento real frente a otros tokenizers turcos es desconocido.
- La licencia Apache-2.0 permite uso comercial, pero las licencias de los datasets de entrenamiento son mixtas (CC-BY-SA-4.0, ODC-By, CC-BY-4.0, CC-BY-2.0, Apache-2.0, CC0); conviene revisar las obligaciones de atribucion y comparticion si se redistribuye el tokenizer o se usa en productos derivados.
- La licencia del dataset de resenas de cine de Kaggle figura como CC0 pero la model card indica que no se confirmo en la pagina de origen.
- La normalizacion se limita a NFC y no aplica NFKC ni minusculizacion; textos con formas Unicode no normalizadas pueden tokenizarse de forma distinta.
- El modelo no anade BOS/EOS automaticamente; el pipeline que lo use debe gestionar esos tokens explicitamente.
- El vocabulario esta disenado exclusivamente para turco; su uso con otros idiomas producira una segmentacion ineficiente.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y las fechas de creacion y actualizacion son posteriores a la fecha actual, lo que sugiere que la ficha puede corresponder a un artefacto reciente o a metadatos inconsistentes.
- No hay informacion sobre sesgos del corpus mas alla de la composicion por fuentes; la sobrerrepresentacion de foros (29,5 %) puede influir en el registro linguistico del vocabulario.

## Enlaces

- Hugging Face: https://huggingface.co/nesicn/nc-turkce-bpe-32k
- Dataset HuggingFaceFW/fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset ytu-ce-cosmos/Cosmos-Turkish-Corpus-v1.0: https://huggingface.co/datasets/ytu-ce-cosmos/Cosmos-Turkish-Corpus-v1.0
- Dataset turkish-nlp-suite/ForumSohbetleri: https://huggingface.co/datasets/turkish-nlp-suite/ForumSohbetleri
- Dataset turkish-nlp-suite/Havadis: https://huggingface.co/datasets/turkish-nlp-suite/Havadis
- Dataset turkish-nlp-suite/temiz-Wiki: https://huggingface.co/datasets/turkish-nlp-suite/temiz-Wiki
- Dataset turkish-nlp-suite/AkademikDerlem: https://huggingface.co/datasets/turkish-nlp-suite/AkademikDerlem
- Dataset turkish-nlp-suite/OzenliDerlem: https://huggingface.co/datasets/turkish-nlp-suite/OzenliDerlem
- Dataset turkish-nlp-suite/MusteriYorumlari: https://huggingface.co/datasets/turkish-nlp-suite/MusteriYorumlari
- Dataset ozertuu/eksiSozlukScrapy: https://huggingface.co/datasets/ozertuu/eksiSozlukScrapy
- Dataset stefan-it/offenseval2020_tr: https://huggingface.co/datasets/stefan-it/offenseval2020_tr
- Dataset Turkish-NLI/legal_nli_TR_V1: https://huggingface.co/datasets/Turkish-NLI/legal_nli_TR_V1
- Dataset Kaggle mustfkeskin/turkish-movie-sentiment-analysis-dataset: https://www.kaggle.com/datasets/mustfkeskin/turkish-movie-sentiment-analysis-dataset
