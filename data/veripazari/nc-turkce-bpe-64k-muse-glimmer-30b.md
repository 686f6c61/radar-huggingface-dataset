# veripazari/nc-turkce-bpe-64k-muse-glimmer-30b

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un **tokenizer** derivado que combina el vocabulario del modelo Muse-Glimmer-30B con el diccionario turco NC-64k. Lo publica el usuario `veripazari` como archivo de una creación original de `nesicn`, con documentación traducida al turco. Su propósito es mejorar la eficiencia de codificación del turco (reduciendo el número de tokens necesarios) manteniendo un comportamiento casi idéntico al original en inglés y código.

El resultado es un vocabulario de 202.048 entradas, idéntico en tamaño al de Muse-Glimmer-30B, donde se han sustituido los 47.863 tokens de mayor ID por otros tantos del vocabulario NC. Según las mediciones del autor, la tokenización del turco se reduce un 27,5 % (275,4 a 198,4 tokens por cada 1.000 caracteres) y la F1 de frontera morfológica sube de 36,20 a 57,20, con un coste de +3,1 % en inglés y +1,0 % en código.

Es relevante porque ilustra una técnica de extensión de vocabulario sin ampliar el tamaño del embedding, y porque advierte explícitamente de que **no puede usarse directamente con los pesos originales** del modelo: los nuevos tokens ocupan IDs cuyas embeddings pertenecen a tokens descartados, por lo que requieren inicialización y reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer BPE byte-level (no es un modelo de lenguaje) |
| Parametros totales | no disponible (el repositorio es un tokenizer, 0.0 GB) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (depende del modelo base Muse-Glimmer-30B) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.json`, ficheros de tokenizer de `transformers`; incluye `merged-to-original-token-ids.json` |

| Parametro adicional | Valor |
|---|---|
| Tamano del vocabulario | 202.048 tokens |
| Tokens NC incorporados | 47.863 |
| Tokens Muse-Glimmer descartados | 47.863 (los de mayor ID) |
| Compatibilidad | `transformers` 5.22.2, cargado como `TokenizersBackend` |
| Creador original | nesicn |
| Repositorio de origen | nesicn/nc-turkce-bpe-64k-muse-glimmer-30b |

## Arquitectura y entrenamiento

Se trata de un tokenizer BPE de nivel de byte construido mediante la herramienta `bpe-tokenizer-editor` 0.2.0, con la llamada `BPETokenizerEditor(hedef).merge_from(nc, max_vocab_size=202048)`. El proceso convierte primero el `tokenizer.json` de NC a formato de texto (byte-level a texto, espacios a `▁`, bytes sueltos a `<0xXX>`) y descarta 73 tokens NC que representan fragmentos UTF-8 incompletos. Las reglas de fusión de NC se anteponen a las del tokenizer destino y se preservan los tokens de un solo carácter, los especiales, los delimitados por `<…>` o `[…]`, los ya presentes en el destino y los fragmentos de byte que actúan como puente.

Los 47.863 tokens NC restantes se insertan en orden de ID ocupando los IDs más altos liberados por Muse-Glimmer-30B, de modo que el resto de IDs permanece inalterado. El normalizador, la pre-tokenización, el decoder, la plantilla y la plantilla de chat son idénticos a los del tokenizer de destino. No hay entrenamiento de pesos ni ajuste por RLHF: la "mejora" es puramente de segmentación.

## Capacidades

- Tokenización y detokenización de texto turco e inglés con round-trip del 100 % (`decode(encode(x)) == x`) y cero tokens `<unk>` en todos los textos de prueba.
- Segmentación morfológica mejorada del turco: F1 de frontera morfológica de 57,20 frente a 36,20 del original, medida sobre `turkish-nlp-suite/turkish-morph-analysis` (163.112 palabras).
- Reducción del coste de codificación del turco: 198,4 tokens por 1.000 caracteres frente a 275,4 del original; fertilidad de 1,535 frente a 2,131.
- Conservación del comportamiento en inglés (94,8 % de los fragmentos de pre-tokenización ingleses se segmentan igual que en el original) y en código.
- Compatibilidad con la plantilla de chat y los tokens especiales del modelo base.
- Fichero `merged-to-original-token-ids.json` que mapea cada ID nuevo a sus fragmentos originales, útil para inicializar embeddings.
- No incluye generación de texto, razonamiento, visión, tool calling ni capacidades de agente: esas dependen del modelo base, no del tokenizer.

## Casos de uso

- **Adaptación de Muse-Glimmer-30B al turco:** sustituir el tokenizer original por este en un pipeline de fine-tuning del modelo base, reinicializando las embeddings de los 47.863 IDs nuevos a partir de los fragmentos indicados en `merged-to-original-token-ids.json`, para reducir coste por documento en corpus turcos.
- **Preprocesado de corpus turcos a gran escala:** la reducción del 27,5 % en tokens por carácter implica menos secuencias y menos memoria de activaciones al entrenar o inferir sobre textos en turco, con el mismo tamaño de vocabulario y sin tocar la arquitectura.
- **Análisis morfológico y lingüística computacional:** la mejora de F1 de frontera morfológica (36,20 a 57,20) permite alinear más fácilmente tokens con morfemas en tareas de etiquetado, lematización o análisis de sufijos turcos.
- **Sistemas bilingües turco-inglés:** al conservar el 94,8 % de la segmentación inglesa original, un mismo modelo puede servir contenido mixto turco/inglés con una penalización de solo +3,1 % en tokens ingleses.
- **Evaluación comparativa de tokenizers:** sirve como referencia reproducible para medir el impacto de un vocabulario específico de dominio sobre un vocabulario generalista, con métricas de tokens por 1.000 caracteres, fertilidad y F1 morfológica.
- **Investigación en extensión de vocabulario sin ampliar embeddings:** el esquema de sustituir los IDs de mayor frecuencia por tokens de dominio es un caso práctico para estudiar el equilibrio entre cobertura lingüística y preservación del conocimiento del modelo.
- **Integración en pipelines de `transformers`:** se carga con `AutoTokenizer.from_pretrained` y produce los mismos IDs que `tokenizer.json` al combinarse con el `config.json` del modelo, lo que facilita su uso en entornos existentes.

## Benchmarks y rendimiento

Datos de tokenización publicados por el autor (no son benchmarks de calidad de modelo):

| Tokenizer | Vocabulario | TR tok/1.000 ↓ | TR fertility ↓ | Morfología F1 ↑ | EN tok/1.000 ↓ | Código tok/1.000 ↓ | EN segmentado como original ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Muse-Glimmer-30B (original) | 202.048 | 275,4 | 2,131 | 36,20 | 224,3 | 293,3 | 100 % |
| Este tokenizer | 202.048 | 198,4 | 1,535 | 57,20 | 231,2 | 296,1 | 94,8 % |
| NC-64k | 64.000 | 196,9 | 1,522 | 57,10 | 308,6 | 377,3 | no disponible |
| Arcus (Magibu) | 245.353 | 204,7 | 1,583 | 46,08 | 225,1 | 293,8 | 97,6 % |

Metodología: turco sobre 2.128 documentos y 2,37 M caracteres de cuatro dominios equiponderados (Resmî Gazete, Vikipedi, prensa, Ekşi Sözlük), todos de 2026; inglés sobre `Salesforce/wikitext` (`wikitext-103-raw-v1`, test, commit `b08601e0`); código sobre `openai/openai_humaneval` (test, prompt + `canonical_solution`, commit `7dce6050`); morfología sobre `turkish-nlp-suite/turkish-morph-analysis` (`cekimli`, 163.112 palabras, commit `ebfe5f56`). El autor advierte que Arcus usa otro vocabulario turco (Magibu, 65.536) y un tamaño total distinto, por lo que la comparación no es homogénea.

Ejemplos de segmentación publicados:

| Palabra | Este tokenizer | Muse-Glimmer-30B | NC-64k |
|---|---|---|---|
| Ankara'da | `Ankara · 'd · a` | `Ankara · 'd · a` | `Ankara · 'da` |
| Türkiye'deki | `Türkiye · 'd · eki` | `Türkiye · 'd · eki` | `Türkiye · 'deki` |
| evlerimizden | `ev · lerimizden` | `ev · ler · imiz · den` | `ev · lerimizden` |
| öğretmenlerimize | `öğretmen · lerimize` | `öğretmen · ler · imize` | `öğretmen · lerimize` |
| Cumhurbaşkanlığı | `Cumhurbaşkanlığı` | `Cumhur · baş · kan · lığı` | `Cumhurbaşkanlığı` |
| gerçekleştirilmiştir | `gerçekleştirilmiştir` | `gerçekleştir · il · miştir` | `gerçekleştirilmiştir` |
| struct | `struct` | `struct` | `st · ru · ct` |
| probably | `probably` | `probably` | `pro · bab · ly` |

## Requisitos de hardware

- No aplica VRAM de inferencia de modelo: el repositorio ocupa 0.0 GB y solo contiene ficheros de tokenizer.
- El coste real depende del modelo base Muse-Glimmer-30B, cuyos requisitos no se detallan en la información disponible.
- Para el fine-tuning sobre Muse-Glimmer-30B con este tokenizer hay que prever memoria adicional para reinicializar y entrenar 47.863 embeddings nuevas.
- Despliegue del tokenizer: cualquier entorno con `transformers` 5.22.2 o compatible; también puede cargarse desde `tokenizer.json` en servidores de inferencia que acepten tokenizers de Hugging Face.
- No se publican latencias ni throughput.

## Comparativa con modelos similares

| Criterio | Este tokenizer | Muse-Glimmer-30B (original) | NC-64k | Arcus (Magibu) |
|---|---|---|---|---|
| Tipo | Tokenizer BPE extendido | Tokenizer BPE | Tokenizer BPE turco | Tokenizer BPE turco |
| Vocabulario | 202.048 | 202.048 | 64.000 | 245.353 |
| TR tok/1.000 | 198,4 | 275,4 | 196,9 | 204,7 |
| Morfología F1 | 57,20 | 36,20 | 57,10 | 46,08 |
| EN tok/1.000 | 231,2 | 224,3 | 308,6 | 225,1 |
| Licencia | Apache 2.0 | no disponible | no disponible | no disponible |
| Uso directo con pesos | No (requiere reentrenar embeddings) | Sí | No | No |

## Limitaciones y advertencias

- **No usar directamente con los pesos de Muse-Glimmer-30B.** Los nuevos tokens ocupan IDs cuyas embeddings corresponden a tokens descartados; sin inicializar y entrenar esas embeddings el modelo no funcionará correctamente con este tokenizer.
- El repositorio no contiene pesos: es únicamente un tokenizer, pese al nombre que incluye "30b".
- El creador original es `nesicn`; esta copia la archiva y traduce `veripazari`, lo que introduce un intermediario que conviene verificar frente al repositorio original.
- Penalización en inglés (+3,1 % de tokens) y en código (+1,0 %), con una pérdida del 5,2 % en la coincidencia de segmentación inglesa respecto al original.
- 73 tokens NC con fragmentos UTF-8 incompletos quedaron fuera del proceso de fusión.
- Las métricas proceden del propio autor y no se han replicado de forma independiente; el corpus turco es de 2026 y de cuatro dominios concretos, por lo que puede no representar otros registros.
- La comparación con Arcus no es homogénea por diferencias de tamaño de vocabulario.
- Licencia Apache 2.0 permite uso comercial, pero no cubre los pesos del modelo base, sujetos a su propia licencia no disponible en esta información.
- No hay datos de sesgos, alucinación ni rendimiento en tareas downstream, porque el tokenizer por sí solo no genera texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/veripazari/nc-turkce-bpe-64k-muse-glimmer-30b
- Repositorio original: https://huggingface.co/nesicn/nc-turkce-bpe-64k-muse-glimmer-30b
- Tokenizer NC-64k: https://huggingface.co/nesicn/nc-turkce-bpe-64k
- Modelo base Muse-Glimmer-30B: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Tokenizer Arcus (Magibu): https://huggingface.co/magibu/Arcus
- Herramienta `bpe-tokenizer-editor`: https://github.com/malibayram/bpe-tokenizer-editor
- Plataforma VeriPazarı: https://veripazari.com.tr
- Corpus de morfología turca: `turkish-nlp-suite/turkish-morph-analysis` (Hugging Face)
- Corpus de inglés: `Salesforce/wikitext` (Hugging Face)
- Corpus de código: `openai/openai_humaneval` (Hugging Face)
