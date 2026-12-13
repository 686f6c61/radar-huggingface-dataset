# veripazari/nc-turkce-bpe-32k

## Resumen

nc-turkce-bpe-32k es un tokenizer de tipo byte-level BPE entrenado desde cero para turco, con un vocabulario de 32.000 tokens. Lo desarrolla originalmente el autor nesicn y la ficha de Hugging Face que nos ocupa es una re-publicacion y traduccion al turco del repositorio original, archivada por la plataforma VeriPazari. No es un modelo de lenguaje generativo, sino el componente de tokenizacion que se situaria en la base de un LLM; su relevancia esta en que ataca un problema estructural del turco: la morfologia aglutinante, que genera palabras muy largas mediante sufijacion encadenada y complica la segmentacion estandar.

La innovacion principal es un entrenamiento en dos fases. La primera fase se realiza sobre palabras pre-segmentadas en fronteras morfologicas mediante el analizador Zemberek, de forma que las primeras 24.000 entradas del vocabulario nunca cruzan una frontera raiz-sufijo. La segunda fase completa el vocabulario hasta 32.000 con BPE convencional sobre el corpus completo. El resultado es un tokenizer sin perdida (normalizacion NFC), que no emite el token desconocido, con un pre-tokenizador consciente del apostrofo turco y con identificadores de token identicos entre `transformers` y Transformers.js.

El tokenizer se entreno sobre 768.761 documentos y 1.416 MB de texto turco, con una mezcla que prioriza foros (29,5 %), web (26 % sumando fineweb-2 y Cosmos), noticias, Wikipedia, corpus academicos, Ekşi Sozluk, texto literario y legal. Esta pensado para quien quiera construir o adaptar un LLM en turco con un vocabulario mas eficiente para la morfologia del idioma que los tokenizers multilingues genericos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer byte-level BPE (libreria `tokenizers` 0.23.3) |
| Parametros totales | no disponible (no es un modelo neuronal; el vocabulario tiene 32.000 entradas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un tokenizer) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | `tokenizer.json` (SHA-256 `626f59b8ed602b7b3ee7cf3a07c93f2e6dcc024e57bc24bc5ca68c00ecc9e66e`) |

## Arquitectura y entrenamiento

El algoritmo es byte-level BPE con `min_frequency=2`, entrenado en dos etapas. En la primera, las 1.000.000 de palabras mas frecuentes del corpus se analizaron con Zemberek y se dividieron en todas las fronteras raiz-sufijo comunes a sus analisis; el BPE aprendio sobre esos fragmentos hasta llegar a 24.000 tokens, de modo que esas 24.000 primeras fusiones no atraviesan una frontera morfologica. En la segunda etapa se usa el corpus completo sin pre-segmentar y se completa el vocabulario hasta 32.000. El umbral de 24.000 se eligio entre 8.000, 16.000 y 24.000 con una regla prefijada y solo sobre el conjunto de desarrollo.

El vocabulario total de 32.000 se descompone en 64 tokens especiales, 256 bytes y 31.680 fusiones. El normalizador aplica unicamente NFC, sin minusculizacion (se preservan `I`/`ı` e `İ`/`i`) y sin NFKC, que seria perdida. El pre-tokenizador combina una regla `Split` con `ByteLevel(add_prefix_space=False, use_regex=False)`; la expresion regular trata el apostrofo turco como separador de sufijo (`Ankara'da` → `Ankara` · `'da`), agrupa digitos en bloques de hasta tres (`2026` → `202` · `6`) y adhiere los espacios previos a numeros y los saltos de linea posteriores a la puntuacion. El decoder es `ByteLevel`, lo que garantiza la reconstruccion exacta del texto original.

Los tokens especiales ocupan los IDs 0 a 63: `<|endoftext|>` (EOS), `<|startoftext|>` (BOS), `<|pad|>`, `<|unk|>` (reservado para herramientas, no lo produce el BPE), `<|mask|>`, `<|im_start|>` e `<|im_end|>` para ChatML, y `<|reserved_0|>` a `<|reserved_56|>`. El tokenizer no inserta BOS ni EOS automaticamente.

## Capacidades

- Segmentacion morfologica del turco: las primeras 24.000 fusiones respetan la frontera raiz-sufijo, lo que produce tokens mas alineados con la estructura de la palabra turca.
- Codificacion sin perdida: la reconstruccion del texto es exacta y no se emite `<unk>` en la codificacion BPE.
- Pre-tokenizacion consciente del apostrofo turco, util para sufijos de caso y tiempo sobre nombres propios y cifras.
- Normalizacion NFC sin minusculizacion, preservando las cuatro variantes de la i turca.
- Tratamiento especifico de cifras en grupos de hasta tres digitos.
- Compatibilidad de IDs entre `transformers` (4.x y 5.x) y Transformers.js.
- Tokens especiales para ChatML, enmascarado y propositos generales, mas 57 tokens reservados.
- No incluye capacidades de generacion, razonamiento, codigo, vision, audio, tool calling ni agentes: es exclusivamente un tokenizer.

## Casos de uso

- Entrenamiento de un LLM en turco desde cero: el tokenizer sirve como capa de entrada y salida del modelo, y su vocabulario ajustado a la morfologia reduce el numero de tokens por palabra frente a tokenizers multilingues, lo que abarata el entrenamiento y alarga el contexto efectivo para un mismo presupuesto de tokens.
- Adaptacion de un modelo existente al turco (continual pretraining): se puede sustituir el tokenizer original por este y reentrenar los embeddings de entrada y la cabeza de salida, aprovechando la segmentacion morfologica para mejorar la cobertura del vocabulario turco.
- Analisis morfologico y etiquetado: al respetar las fronteras raiz-sufijo en las primeras 24.000 fusiones, los IDs resultantes son utiles como caracteristica para tareas de analisis morfologico, lematizacion o POS tagging sobre texto turco.
- Procesamiento de texto juridico y administrativo: el corpus incluye un 2,1 % de datos legales (legal_nli_TR_V1) y un 8,3 % de texto academico, lo que da cobertura a terminologia formal y compuesta frecuente en estos dominios.
- Normalizacion y preprocesado de pipelines de NLP en turco: la combinacion de NFC, el tratamiento de cifras y la preservacion de mayusculas lo hace adecuado como primer paso de un pipeline de clasificacion, NER o analisis de sentimiento sobre foros, noticias y resenas.
- Prototipado en el navegador: la paridad de IDs con Transformers.js permite ejecutar la tokenizacion en cliente sin backend, util para demos, validacion de entradas o aplicaciones web ligeras en turco.
- Construccion de datasets y control de calidad: la codificacion sin perdida y la ausencia de `<unk>` permiten verificar la integridad de corpus turcos tras el proceso de tokenizacion y detokenizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de compresion (tokens por palabra), comparaciones con tokenizers alternativos ni evaluaciones aguas abajo.

## Requisitos de hardware

- VRAM: no aplica; un tokenizer no requiere GPU y se ejecuta en CPU con un consumo de memoria del orden de decenas de MB para el vocabulario de 32.000 entradas.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica; funciona en cualquier maquina capaz de ejecutar Python o Node.js.
- Despliegue: `transformers` (`AutoTokenizer`), Transformers.js (`@huggingface/transformers`), y cualquier runtime que cargue `tokenizer.json` (por ejemplo, la libreria Rust `tokenizers` o bindings equivalentes).
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un BPE de 32.000 entradas, la tokenizacion es de coste bajo y lineal con la longitud del texto.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Como referencia cualitativa, este tokenizer se posiciona frente a alternativas genericas como el tokenizer de XLM-R o el de Llama 3 en que su vocabulario esta especializado en turco y en que las primeras 24.000 fusiones respetan fronteras morfologicas, algo que los vocabularios multilingues no garantizan. No obstante, no se aportan cifras de compresion ni de rendimiento aguas abajo que permitan cuantificar la diferencia.

| Modelo | Tipo | Vocabulario | Idioma principal | Licencia |
|---|---|---|---|---|
| nc-turkce-bpe-32k | Tokenizer BPE byte-level | 32.000 | Turco | Apache-2.0 |
| Tokenizer de XLM-R | Tokenizer SentencePiece | 250.000 | Multilingue | MIT |
| Tokenizer de Llama 3 | Tokenizer BPE | 128.256 | Multilingue | Licencia Llama 3 |

## Limitaciones y advertencias

- Es un tokenizer, no un modelo de lenguaje: no genera texto ni resuelve tareas por si mismo; debe combinarse con un modelo entrenado sobre su vocabulario.
- La ficha de Hugging Face es una re-publicacion y traduccion de un repositorio original de otro autor (nesicn); conviene verificar que el `tokenizer.json` publicado coincide con el SHA-256 indicado antes de usarlo en produccion.
- Los sesgos del corpus de entrenamiento (foros 29,5 %, web 26 %, noticias, Wikipedia) se trasladan al vocabulario: dominios poco representados, como ciertos registros tecnicos o dialectos, pueden tokenizarse de forma menos eficiente.
- El pre-tokenizador esta disenado especificamente para turco; su uso con otros idiomas producira segmentaciones suboptimas aunque el byte-level BPE siga siendo funcional y sin perdida.
- La normalizacion se limita a NFC: no se aplica minusculizacion ni NFKC, de modo que el texto con variantes Unicode no canonicas puede producir IDs distintos.
- La licencia Apache-2.0 permite uso comercial, pero el corpus de entrenamiento incluye datasets con CC-BY-SA-4.0 y otras licencias; la licencia del tokenizer no exime de revisar las condiciones de los datos subyacentes si se redistribuye.
- No se han publicado evaluaciones de calidad ni comparaciones con tokenizers alternativos, por lo que la mejora frente a opciones genericas no esta cuantificada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/veripazari/nc-turkce-bpe-32k
- Repositorio original: https://huggingface.co/nesicn/nc-turkce-bpe-32k
- Plataforma que archiva la ficha: https://veripazari.com.tr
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
- Dataset de sentimiento de resenas de cine (Kaggle): https://www.kaggle.com/datasets/mustfkeskin/turkish-movie-sentiment-analysis-dataset
