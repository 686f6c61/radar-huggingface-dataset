# nesicn/nc-turkce-bpe-32k

## Resumen

`nc-turkce-bpe-32k` es un tokenizer BPE de nivel de byte entrenado desde cero para el turco por el usuario nesicn, publicado en Hugging Face bajo licencia Apache 2.0. No es un modelo de lenguaje: es un componente de tokenizacion de 32.000 entradas pensado para entrenar o adaptar modelos turcos con una segmentacion morfologicamente coherente.

Su rasgo distintivo es el entrenamiento en dos fases: los primeros 24.000 tokens se aprendieron sobre palabras previamente divididas en fronteras raiz-sufijo mediante Zemberek, de modo que esas fusiones nunca cruzan un limite morfologico; el resto del vocabulario se completa con BPE estandar sobre todo el corpus. Ademas es sin perdidas (normalizacion NFC, sin `<unk>`), maneja el apostrofo turco (`Ankara'da` → `Ankara` · `'da`) y produce los mismos IDs en `transformers` y Transformers.js.

Es relevante porque el turco es una lengua aglutinante con alta carga morfologica, donde los tokenizers multilingues genericos fragmentan en exceso las palabras y desperdician contexto; un vocabulario especializado de 32k reduce esa fragmentacion. El proyecto es reciente (creado el 11 de noviembre de 2026) y tiene escasa traccion: 0 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer BPE de nivel de byte (`tokenizers` 0.23.3), entrenamiento en dos fases |
| Parametros totales | No aplica (tokenizer); vocabulario de 32.000 entradas |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | No aplica (tokenizer) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.json` (SHA-256 `626f59b8ed602b7b3ee7cf3a07c93f2e6dcc024e57bc24bc5ca68c00ecc9e66e`), compatible con `transformers` 4.x/5.x y Transformers.js |

Detalles adicionales del vocabulario: 32.000 entradas = 64 tokens especiales + 256 bytes + 31.680 fusiones. `min_frequency=2`. Normalizador solo NFC (sin minusculizacion: `I`/`ı` e `İ`/`i` se preservan; sin NFKC). Decoder `ByteLevel`. Pre-tokenizacion con `Split` (patron regex documentado) + `ByteLevel(add_prefix_space=False, use_regex=False)`. Los numeros se agrupan en bloques de hasta 3 digitos (`2026` → `202` · `6`).

Tokens especiales: `0` `<|endoftext|>` (EOS/documento), `1` `<|startoftext|>` (BOS), `2` `<|pad|>`, `3` `<|unk|>` (no se genera en BPE), `4` `<|mask|>`, `5-6` `<|im_start|>`/`<|im_end|>` (formato chat ChatML), `7-63` `<|reserved_0|>` a `<|reserved_56|>`.

## Arquitectura y entrenamiento

Algoritmo de byte-level BPE con vocabulario de 32.000 entradas, entrenado sobre 768.761 documentos (1.416 MB de texto crudo turco). La innovacion principal es la fase 1 del entrenamiento: las 1.000.000 palabras mas frecuentes del corpus se analizaron con Zemberek y se partieron en todas las fronteras raiz-sufijo comunes a todos los analisis; el BPE se entreno sobre esas piezas hasta 24.000 tokens, de forma que esas fusiones no atraviesan fronteras morfologicas. En la fase 2 se reanudo el BPE estandar sobre el corpus completo hasta 32.000 entradas, produciendo una unica lista ordenada de fusiones en un `tokenizer.json` estandar que no requiere codigo especial. El umbral de 24.000 se eligio entre 8.000, 16.000 y 24.000 con una regla predefinida y solo sobre el conjunto de desarrollo.

La composicion del corpus por dominio es: foro 29,5 %, web (fineweb-2 tur_Latn) 15,6 %, noticias (Havadis) 10,5 %, Wikipedia 10,5 %, web (Cosmos-Turkish-Corpus) 10,4 %, academico 8,3 %, Eksi Sozluk 5,3 %, literario y blog 5,3 %, juridico 2,1 %, resenas de cine 1,9 %, resenas de clientes 0,4 % y tweets 0,1 %. El objetivo de mezcla era 40 % lenguaje cotidiano, 25 % web, 10 % noticias, 10 % Wikipedia, 10 % academico y juridico, 5 % literario y blog; las fuentes pequenas de lenguaje cotidiano no alcanzaron su cuota, que se reasigno al foro. El entrenamiento de un tokenizer no implica RLHF, DPO ni otros procesos de alineacion.

Ejemplos de segmentacion documentados: `Albümün` → `Albüm` · `ün`; `hücresel` → `hücre` · `sel`; `üniversitesinde` → `üniversite` · `sinde`; `Türkiyeye` → `Türkiye` · `ye`; `evlerimizden` → `ev` · `lerimizden`; `Ankara'da` → `Ankara` · `'da`; `1923'te` → `192` · `3` · `'te`; `Cumhurbaşkanlığı` → `Cumhurbaşkanlığı` (token unico).

## Capacidades

- Tokenizacion BPE de nivel de byte para turco, con reconstruccion sin perdidas (NFC) y sin produccion de `<unk>`.
- Pre-tokenizacion consciente del apostrofo turco, que separa sufijos ligados por apostrofo (`Ankara'da`, `1923'te`).
- Aprendizaje raiz-ek prioritario en los primeros 24.000 tokens: las fusiones no cruzan fronteras morfologicas.
- Preserva la distincion de mayusculas turcas (`I`/`ı`, `İ`/`i`) al no aplicar minusculizacion.
- Agrupacion de digitos en bloques de hasta 3 cifras.
- Tokens especiales listos para uso: BOS/EOS, PAD, MASK, y delimitadores de chat estilo ChatML (`<|im_start|>`, `<|im_end|>`).
- Compatible con `transformers` 4.x/5.x y Transformers.js con los mismos IDs de token.
- No inserta BOS/EOS automaticamente; debe hacerlo el modelo.
- No es un modelo generativo: no tiene capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes.

## Casos de uso

- Entrenamiento de modelos fundacionales turcos desde cero: usar este tokenizer como capa de vocabulario de un transformer turco o multilingue, aprovechando la segmentacion morfologica para reducir la longitud de secuencia y mejorar la eficiencia por token.
- Adaptacion de modelos existentes al turco: reemplazar el tokenizer generico por uno especializado al continuar el preentrenamiento (continual pretraining) o en modelos de dominio turco.
- Modelos de analisis morfologico y etiquetado de raiz-sufijo: la alineacion entre tokens y fronteras morfologicas en los primeros 24.000 IDs facilita tareas de morfologia computacional y lematizacion.
- Clasificacion de texto turco (noticias, resenas, foros, tweets): tokenizer compacto que cubre dominios cotidianos y formales, adecuado para modelos pequenos de clasificacion con requisitos de latencia bajos.
- Sistemas de busqueda y recuperacion de informacion en turco: el vocabulario de 32k y la preservacion de apostrofos y mayusculas turcas favorecen una indizacion mas fiel a la flexion.
- Modelos de chat con formato ChatML: los tokens `<|im_start|>`/`<|im_end|>` permiten convertir rapidamente conversations al formato de chat del modelo.
- Investigacion sobre tokenizacion: comparar decisiones de diseno (pre-split morfologico, NFC frente a NFKC, apostrofo) en experimentos reproducibles con version y hash documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor documenta criterios de seleccion del umbral de 24.000 (evaluacion en desarrollo entre 8.000, 16.000 y 24.000), pero no se reportan metricas numericas (compresion por token, fertilidad, downstream) en la ficha.

## Requisitos de hardware

- Un tokenizer no requiere GPU: la inferencia es CPU-only y su huella en memoria es minima (el `tokenizer.json` de 32.000 entradas ocupa del orden de unos pocos megabytes; no se publica el tamano exacto en la ficha).
- Cualquier maquina con Python y `transformers` o un entorno JavaScript con Transformers.js puede ejecutarlo.
- No se publican estimaciones de latencia ni de throughput.
- La ausencia de cuantizacion y de pesos aislados hace irrelevante el despliegue con vLLM, llama.cpp, Ollama o TGI: esos motores se aplicarian al modelo de lenguaje que use este tokenizer.
- Requiere `tokenizers` 0.23.3 o compatible (desde `transformers` 4.x/5.x) para reproducir exactamente el comportamiento descrito.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de comparativas con otros tokenizers turcos (por ejemplo, tokenizers de modelos multilingues como los de la familia Llama, Qwen o Mistral, o tokenizers turcos especificos): no disponible. Los datos que el autor destaca frente a alternativas genericas son el aprendizaje raiz-ek en los primeros 24.000 tokens, la ausencia de `<unk>` y el tratamiento del apostrofo turco, sin cifras comparativas publicadas.

| Aspecto | nc-turkce-bpe-32k | Alternativas de la misma categoria |
|---|---|---|
| Vocabulario | 32.000 | No disponible |
| Entrenamiento | BPE de byte en dos fases con pre-split Zemberek | No disponible |
| Idiomas | Turco | No disponible |
| Licencia | Apache 2.0 | No disponible |
| Convergencia de IDs entre frameworks | Si (`transformers` y Transformers.js) | No disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no puede generar texto, razonar ni ejecutar inferencia generativa.
- Normalizacion solo NFC; no aplica NFKC (el autor la descarta por ser con perdidas). No minusculiza: el usuario debe normalizar mayusculas si lo necesita.
- No inserta BOS/EOS automaticamente; el modelo que lo use debe anadirlos si los requiere.
- El token `<|unk|>` existe por compatibilidad con herramientas, pero no se genera en BPE; la reconstruccion es sin perdidas en NFC, por lo que cambios de normalizacion del texto de entrada pueden alterar los IDs.
- Los numeros se agrupan en grupos de hasta 3 digitos, lo que puede afectar a tareas que esperen tokens unicos para cifras largas.
- Vocabulario limitado a turco: el comportamiento en otros idiomas o en mezclas de codigo no esta documentado.
- Traccion muy baja (0 descargas, 1 like) y ficha reciente: no hay evidencia publicada de validacion externa ni de uso en produccion.
- Riesgo de sesgo derivado del corpus: el foro domina la mezcla (29,5 %), aunque el autor declara un objetivo de mezcla mas equilibrado que no se cumplio para las fuentes de lenguaje cotidiano.
- Licencia Apache 2.0 del tokenizer, pero los datos de entrenamiento tienen licencias heterogeneas (CC-BY-SA-4.0, CC-BY-4.0, ODC-By, CC-BY-2.0, Apache-2.0 y una fuente de Kaggle con licencia CC0 no confirmada por el autor); conviene revisar la procedencia si se usan los datos derivados en productos comerciales.
- Seccion incompleta en la informacion disponible: el texto de la model card se corta en "Metne yapilan isle..." (las transformaciones aplicadas al texto), por lo que no se detalla el preprocesado completo del corpus.

## Enlaces

- Hugging Face: https://huggingface.co/nesicn/nc-turkce-bpe-32k
- Datasets citados (enlaces de Hugging Face):
  - https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
  - https://huggingface.co/datasets/ytu-ce-cosmos/Cosmos-Turkish-Corpus-v1.0
  - https://huggingface.co/datasets/turkish-nlp-suite/ForumSohbetleri
  - https://huggingface.co/datasets/turkish-nlp-suite/Havadis
  - https://huggingface.co/datasets/turkish-nlp-suite/temiz-Wiki
  - https://huggingface.co/datasets/turkish-nlp-suite/AkademikDerlem
  - https://huggingface.co/datasets/turkish-nlp-suite/OzenliDerlem
  - https://huggingface.co/datasets/turkish-nlp-suite/MusteriYorumlari
  - https://huggingface.co/datasets/ozertuu/eksiSozlukScrapy
  - https://huggingface.co/datasets/stefan-it/offenseval2020_tr
  - https://huggingface.co/datasets/Turkish-NLI/legal_nli_TR_V1
  - https://www.kaggle.com/datasets/mustfkeskin/turkish-movie-sentiment-analysis-dataset
- No se han encontrado otros enlaces (papers, repos, blogs o demos) en la informacion proporcionada.
