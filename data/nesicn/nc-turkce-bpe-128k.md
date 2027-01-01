# nesicn/nc-turkce-bpe-128k

## Resumen

nc-turkce-bpe-128k es un tokenizer BPE de nivel de byte entrenado desde cero para turco, publicado por el usuario nesicn en Hugging Face. No es un modelo de lenguaje generativo, sino el componente de tokenizacion que convierte texto turco en identificadores y viceversa, con un vocabulario de 128.000 entradas: 64 tokens especiales, 256 bytes y 127.680 fusiones BPE.

Su rasgo tecnico mas destacable es el entrenamiento en dos fases con segmentacion morfologica previa: las primeras 80.000 entradas se aprendieron sobre palabras divididas en fronteras raiz-sufijo mediante Zemberek, de modo que esas fusiones no cruzan dichas fronteras. Es el tercer miembro de una familia (NC-32k y NC-64k) con la misma receta y los mismos datos, lo que permite comparar el efecto del tamano de vocabulario en turco.

Es relevante ahora porque el turco es una lengua aglutinante con morfologia rica y los tokenizers genericos multilingues suelen fragmentar en exceso las palabras turcas; un vocabulario grande y morfologicamente informado reduce el numero de tokens por palabra. El proyecto se publica bajo licencia Apache-2.0 y el tokenizer.json tiene SHA-256 9eda551623ff58899a28aed5c8535336c9fda985450dce60c2393dc51efecd23.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer byte-level BPE (tokenizers 0.23.3) |
| Parametros totales | No aplica (no es un modelo neuronal; vocabulario de 128.000 entradas) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo que use el tokenizer) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | tokenizer.json (compatible con transformers y @huggingface/transformers) |

## Arquitectura y entrenamiento

Se trata de un byte-level BPE, no de una red neuronal. El vocabulario se compone de 128.000 entradas: 64 tokens especiales (IDs 0-63), los 256 bytes base y 127.680 fusiones. El normalizador aplica unicamente NFC, sin conversion a minusculas (distingue I/ı e İ/i) y sin NFKC por ser una normalizacion con perdida. La pre-segmentacion combina una expresion regular Split con ByteLevel(add_prefix_space=False, use_regex=False). Los numeros se agrupan en bloques de como mucho tres digitos (2026 se tokeniza como 202 y 6), y hay reglas explicitas para el espaciado alrededor de puntuacion y saltos de linea. El decodificador es ByteLevel y el tokenizer no anade BOS ni EOS automaticamente. Es sin perdidas: el texto reconstruido a partir de los tokens es identico al original y no se genera el token de desconocido; ademas tiene en cuenta el apostrofo turco (Ankara'da se divide en Ankara y 'da). La tabla de tokens especiales incluye `<|endoftext|>` (EOS), `<|startoftext|>` (BOS), `<|pad|>`, `<|unk|>` (solo para herramientas, no lo produce el BPE), `<|mask|>`, `<|im_start|>`/`<|im_end|>` para formato ChatML y 57 tokens reservados.

El entrenamiento fue de dos fases sobre 768.761 documentos y 1.416 MB de texto turco brutos. En la primera, las 1.000.000 palabras mas frecuentes del corpus se analizaron con Zemberek y se dividieron por las fronteras raiz-sufijo comunes a todos los analisis; el BPE se entreno sobre esos fragmentos hasta 80.000 tokens, sin que las fusiones cruzaran esas fronteras. En la segunda fase se uso el corpus completo sin dividir hasta alcanzar 128.000 tokens. El umbral de 80.000 se eligio entre 36.000, 64.000, 80.000 y 96.000 aplicando una regla definida de antemano y evaluada solo en el conjunto de desarrollo. El resultado es una lista de fusiones estandar en un tokenizer.json, sin codigo especial. Entre las fuentes del corpus figuran ForumSohbetleri (29,5%), fineweb-2 tur_Latn (15,6%), Havadis (10,5%), temiz-Wiki (10,5%), Cosmos-Turkish-Corpus-v1.0 (10,4%), AkademikDerlem (8,3%), eksiSozlukScrapy (5,3%), OzenliDerlem (5,3%) y legal_nli_TR_V1 (2,1%), con licencias CC-BY-SA-4.0, ODC-By, CC-BY-4.0 y Apache-2.0.

## Capacidades

- Segmentacion BPE de texto turco de forma reversible y sin tokens desconocidos.
- Respeto de la ortografia turca: no altera mayusculas ni aplica NFKC.
- Tratamiento especifico del apostrofo turco: separa la palabra del sufijo con apostrofo.
- Aprendizaje morfologicamente informado: las primeras 80.000 fusiones no cruzan fronteras raiz-sufijo.
- Agrupacion de digitos en bloques de hasta tres, adecuada para cifras y fechas.
- Compatibilidad directa con la libreria transformers (Python) y @huggingface/transformers (JavaScript).
- Tokens especiales de chat con formato ChatML y tokens <|mask|> para modelado de lenguaje enmascarado.
- No incluye BOS ni EOS por defecto; la responsabilidad recae en el modelo que lo use.
- No incorpora capacidades de generacion, vision, audio, razonamiento ni tool calling, al no ser un modelo de lenguaje.

## Casos de uso

- Entrenamiento de modelos de lenguaje turcos desde cero: el tokenizer define el vocabulario y la longitud efectiva del contexto; su vocabulario de 128.000 y su pre-segmentacion regular permiten fijar un pipeline reproducible para modelos de cualquier tamano.
- Reduccion del numero de tokens en textos turcos: gracias a las fusiones morfologicamente informadas, palabras como Albümün, hücresel o üniversitesinde se codifican en un solo token, lo que reduce el coste computacional y el consumo de ventana de contexto.
- Ajuste fino (fine-tuning) de modelos existentes con vocabulario turco: sustituir el tokenizer de un modelo por este exige reentrenar la capa de embeddings y realizar ajuste con los datos turcos; la codificacion reversible y sin desconocidos simplifica la migracion.
- Anonimizacion y analisis linguistiico: al separar raiz y sufijos en las primeras 80.000 fusiones, se facilita la inspeccion de morfemas y la aplicacion de filtros por lema antes de tokenizar.
- Procesamiento de documentos legales y academicos: el corpus incluye legal_nli_TR_V1 y AkademikDerlem, por lo que el tokenizer esta adaptado al vocabulario de esos dominios y reduce la fragmentacion de terminos largos.
- Integracion en aplicaciones web o Node.js: la disponibilidad de API en @huggingface/transformers permite tokenizar en cliente sin servidor Python, util para validar longitud antes de enviar peticiones a inferencia.
- Chat formato ChatML: los tokens <|im_start|> y <|im_end|> permiten estructurar conversaciones multi-turno de forma uniforme.
- Modelado de lenguaje enmascarado: el token <|mask|> facilita tareas de relleno y evaluacion tipo BERT en turco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de compresion (tokens por palabra) ni comparaciones cuantitativas con tokenizers alternativos en el momento de redactar esta ficha.

## Requisitos de hardware

- El tokenizer es un componente ligero que se ejecuta en CPU; el coste es de milisegundos por documento.
- No requiere VRAM ni GPU. El unico consumo relevante es la memoria del propio tokenizer.json (del orden de unos pocos megabytes por las 128.000 entradas) y la latencia de carga al iniciar la aplicacion.
- No aplica la comparacion con A100, H100 o RTX 4090; no se necesita aceleracion grafica para tokenizar.
- Despliegue compatible con transformers (Python) y @huggingface/transformers (JavaScript) segun la model card.
- No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este tokenizer, aunque pueden usarlo los modelos que lo incorporen si esos motores aceptan el formato tokenizers.
- La latencia y el throughput no estan cuantificados en la informacion disponible; en la practica dependen del corpus y del hardware, con procesado en CPU de miles de tokens por segundo como orden de magnitud habitual para tokenizers en Rust de esta libreria.

## Comparativa con modelos similares

| Tokenizer | Vocabulario | Naturaleza | Licencia | Disponibilidad |
|---|---:|---|---|---|
| nc-turkce-bpe-128k | 128.000 | BPE byte-level con entrenamiento morfologico | Apache-2.0 | Hugging Face (nesicn) |
| nc-turkce-bpe-64k | 64.000 | BPE byte-level, misma receta que NC-128k | No disponible en la informacion | Hugging Face (nesicn) |
| nc-turkce-bpe-32k | 32.000 | BPE byte-level, misma receta que NC-128k | No disponible en la informacion | Hugging Face (nesicn) |
| Otros tokenizers para turco | No disponible | No disponible | No disponible | No disponible |

El principal punto de comparacion son sus propios hermanos de familia: la model card muestra segmentaciones distintas, por ejemplo Albümün se codifica como un solo token en NC-128k y NC-64k pero como Albüm y ün en NC-32k, y üniversitesinde lo es como un solo token en NC-128k pero como üniversite y sinde en NC-64k y NC-32k. Ankara'da se segmenta igual (Ankara y 'da) en las tres variantes.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no tiene capacidad de razonamiento o tool calling.
- Solo esta entrenado y evaluado en turco; su comportamiento en otros idiomas no esta documentado.
- El normalizador solo aplica NFC; no unifica mayusculas ni aplica NFKC, por lo que textos con formas de Unicode alternativas pueden producir identificadores distintos.
- No anade BOS/EOS automaticamente; los pipelines que el tokenizer utilice deben gestionarlo.
- El token de desconocido existe (ID 3) pero no lo produce el BPE; puede confundir a quien espere un comportamiento clasico de <unk>.
- La licencia Apache-2.0 cubre el tokenizer, pero los datos de entrenamiento tienen licencias diversas (CC-BY-SA-4.0, ODC-By, CC-BY-4.0, Apache-2.0); conviene revisar las obligaciones de atribucion y comparticion si se redistribuyen derivados.
- La evaluacion del umbral de 80.000 se hizo solo en conjunto de desarrollo; no hay datos publicados de validacion externa.
- Al ser un lanzamiento reciente y con 0 descargas y 1 like en el momento de la consulta, la comunidad de usuarios es muy reducida y la probabilidad de encontrar soporte o incidencias resueltas es baja.
- El tokenizer.json se publica con un SHA-256 fijado; verificar la integridad en produccion es recomendable para evitar versiones modificadas.

## Enlaces

- Hugging Face (tokenizer): https://huggingface.co/nesicn/nc-turkce-bpe-128k
- NC-32k: https://huggingface.co/nesicn/nc-turkce-bpe-32k
- NC-64k: https://huggingface.co/nesicn/nc-turkce-bpe-64k
- Dataset fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Cosmos-Turkish-Corpus-v1.0: https://huggingface.co/datasets/ytu-ce-cosmos/Cosmos-Turkish-Corpus-v1.0
- Dataset ForumSohbetleri: https://huggingface.co/datasets/turkish-nlp-suite/ForumSohbetleri
- Dataset Havadis: https://huggingface.co/datasets/turkish-nlp-suite/Havadis
- Dataset temiz-Wiki: https://huggingface.co/datasets/turkish-nlp-suite/temiz-Wiki
- Dataset AkademikDerlem: https://huggingface.co/datasets/turkish-nlp-suite/AkademikDerlem
- Dataset OzenliDerlem: https://huggingface.co/datasets/turkish-nlp-suite/OzenliDerlem
- Dataset MusteriYorumlari: https://huggingface.co/datasets/turkish-nlp-suite/MusteriYorumlari
- Dataset eksiSozlukScrapy: https://huggingface.co/datasets/ozertuu/eksiSozlukScrapy
- Dataset offenseval2020_tr: https://huggingface.co/datasets/stefan-it/offenseval2020_tr
- Dataset legal_nli_TR_V1: https://huggingface.co/datasets/Turkish-NLI/legal_nli_TR_V1
