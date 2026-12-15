# veripazari/nc-turkce-bpe-128k

## Resumen

`veripazari/nc-turkce-bpe-128k` es un tokenizador BPE de nivel de byte para turco, con un vocabulario de 128.000 tokens, entrenado desde cero sobre 1,4 GB de texto turco (768.761 documentos). No es un modelo de lenguaje: es el componente de tokenización que se acopla a un transformer para procesar turco con mayor eficiencia morfológica. La ficha corresponde a un archivo de la comunidad: el tokenizador original fue desarrollado por el usuario `nesicn` y VeriPazarı lo ha reempaquetado y documentado en turco.

Su relevancia radica en el diseño morfológico: los primeros 80.000 tokens del vocabulario se aprendieron sobre palabras pre-segmentadas en fronteras de raíz y sufijo mediante Zemberek, de modo que esas fusiones BPE nunca cruzan una frontera morfológica. El resto del vocabulario se completa con BPE estándar sobre el corpus completo. El resultado es un tokenizador sin pérdida (normalización NFC), que no emite el token de desconocido y que respeta el apóstrofo turco (`Ankara'da` se divide en `Ankara` · `'da`).

El modelo se publica bajo licencia Apache 2.0, con el archivo `tokenizer.json` verificado por SHA-256, y está pensado para entrenar o adaptar modelos de lenguaje en turco con un vocabulario más compacto y morfológicamente coherente que los tokenizadores multilingües genéricos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE de nivel de byte (byte-level BPE), biblioteca `tokenizers` 0.23.3, `min_frequency=2`, entrenamiento en dos fases |
| Parametros totales | No aplica (tokenizador); vocabulario de 128.000 tokens = 64 tokens especiales + 256 bytes + 127.680 fusiones |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Turco (`tr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.json` (SHA-256 `9eda551623ff58899a28aed5c8535336c9fda985450dce60c2393dc51efecd23`), versión v1.0 |

Datos adicionales de diseño: normalizador NFC únicamente (sin minúsculas, sin NFKC); pre-tokenización con `Split` y `ByteLevel(add_prefix_space=False, use_regex=False)`; agrupación de dígitos en bloques de hasta 3 (`2026` → `202` · `6`); decoder `ByteLevel`.

## Arquitectura y entrenamiento

El tokenizador emplea BPE de nivel de byte con un entrenamiento en dos fases. En la primera, las 1.000.000 palabras más frecuentes del corpus se analizaron con Zemberek y se dividieron en todas las fronteras raíz-sufijo comunes a sus análisis; sobre esos fragmentos se entrenó BPE hasta 80.000 tokens, de forma que ninguna de esas fusiones atraviesa una frontera morfológica. En la segunda fase se usó el corpus completo sin pre-segmentar y se completó el vocabulario hasta 128.000 tokens. El resultado es una única lista ordenada de fusiones en un `tokenizer.json` estándar, sin código personalizado.

El umbral de 80.000 se eligió entre 36.000, 64.000, 80.000 y 96.000 aplicando una regla predefinida y evaluando solo en el conjunto de desarrollo, la misma regla usada en NC-32k y NC-64k. El corpus de entrenamiento consta de 768.761 documentos y 1.416 MB de texto crudo, con esta composición: foro (ForumSohbetleri) 29,5 %, web (fineweb-2 tur_Latn) 15,6 %, noticias (Havadis) 10,5 %, Wikipedia limpia (temiz-Wiki) 10,5 %, web (Cosmos-Turkish-Corpus v1.0) 10,4 %, y el resto repartido entre corpus académico, corpus ordenado, reseñas de clientes, Ekşi Sözlük, OffensEval 2020 TR y NLI legal turco.

## Capacidades

- Tokenización sin pérdida: el texto reconstruido tras codificar y decodificar es idéntico al original (normalización NFC), sin emisión de tokens de desconocido.
- Conciencia del apóstrofo turco: los sufijos tras apóstrofo se separan del lexema (`Ankara'da` → `Ankara` · `'da`).
- Segmentación respetuosa con la morfología en los primeros 80.000 tokens, lo que reduce la fragmentación de palabras aglutinantes.
- Vocabulario de 128.000 tokens con 64 tokens especiales: BOS, EOS, PAD, UNK (presente en herramientas pero no generado por BPE), MASK, tokens de chat ChatML (`im_start`/`im_end`) y 57 tokens reservados.
- Agrupación controlada de cifras en bloques de hasta 3 dígitos.
- Compatible con `transformers` (Python) y con `@huggingface/transformers` (JavaScript).
- No añade BOS/EOS automáticamente: debe gestionarlo el modelo que lo consuma.

## Casos de uso

- Entrenamiento de modelos de lenguaje en turco desde cero: el tokenizador ofrece un vocabulario de 128.000 tokens con segmentación morfológica, lo que reduce la longitud media de secuencia frente a tokenizadores multilingües y abarata el coste de entrenamiento e inferencia en turco.
- Adaptación de modelos existentes al turco: puede sustituirse el tokenizador de un transformer para mejorar la eficiencia en textos turcos aglutinantes, siempre que se reentrene el embedding y la cabeza de salida.
- Procesamiento de texto jurídico y administrativo: la preservación de fronteras raíz-sufijo y del apóstrofo facilita tareas de análisis morfológico, extracción de entidades y clasificación en corpus legales turcos.
- Sistemas de búsqueda y recuperación: la tokenización consistente de formas flexionadas (`evlerimizden` → `ev` · `lerimizden`) mejora la coincidencia entre consultas y documentos en índices invertidos.
- Análisis de redes sociales y foros: el corpus incluye Ekşi Sözlük, foros y OffensEval 2020 TR, por lo que el vocabulario cubre jerga y variantes informales del turco.
- Tokenización de conversaciones con formato ChatML: los tokens `im_start` e `im_end` permiten estructurar diálogos multi-turno directamente en el flujo de tokens.
- Preprocesamiento para modelos de clasificación de texto: la ausencia de tokens de desconocido y la normalización NFC simplifican los pipelines de limpieza y evitan pérdida de información.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla cualitativa de segmentación comparando NC-128k, NC-64k y NC-32k sobre diez palabras turcas, pero no métricas cuantitativas (como compresión de tokens o perplejidad).

| Palabra | NC-128k | NC-64k | NC-32k |
|---|---|---|---|
| Albümün | `Albümün` | `Albümün` | `Albüm` · `ün` |
| hücresel | `hücresel` | `hücresel` | `hücre` · `sel` |
| üniversitesinde | `üniversitesinde` | `üniversite` · `sinde` | `üniversite` · `sinde` |
| Türkiyeye | `Türkiyeye` | `Türkiyeye` | `Türkiye` · `ye` |
| evlerimizden | `ev` · `lerimizden` | `ev` · `lerimizden` | `ev` · `lerimizden` |
| Ankara'da | `Ankara` · `'da` | `Ankara` · `'da` | `Ankara` · `'da` |
| 1923'te | `192` · `3` · `'te` | `192` · `3` · `'te` | `192` · `3` · `'te` |
| Cumhurbaşkanlığı | `Cumhurbaşkanlığı` | `Cumhurbaşkanlığı` | `Cumhurbaşkanlığı` |
| gerçekleştirilmiştir | `gerçekleştirilmiştir` | `gerçekleştirilmiştir` | `gerçekleştirilmiştir` |
| öğretmenlerimize | `öğretmen` · `lerimize` | `öğretmen` · `lerimize` | `öğretmen` · `lerimize` |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; un tokenizador es una estructura de datos en CPU y no requiere GPU.
- GPU recomendadas: ninguna; el coste de memoria es de unos pocos MB para el vocabulario y la tabla de fusiones.
- Cabe en cualquier máquina, incluidos portátiles y entornos sin GPU.
- Opciones de despliegue: `transformers` (Python), `@huggingface/transformers` (JavaScript) y cualquier runtime compatible con `tokenizer.json` de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el rendimiento depende del runtime y del volumen de texto.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| veripazari/nc-turkce-bpe-128k | 128.000 | BPE de byte, pre-segmentación morfológica (Zemberek) en los primeros 80.000 tokens | Apache 2.0 | Hugging Face |
| nesicn/nc-turkce-bpe-64k | 64.000 | Misma receta y corpus, sin pre-segmentación en la fase final | No disponible | Hugging Face |
| nesicn/nc-turkce-bpe-32k | 32.000 | Misma receta y corpus, mayor fragmentación | No disponible | Hugging Face |
| Tokenizadores multilingües de modelos generales | Variable | BPE/SentencePiece multilingüe sin diseño morfológico específico para turco | Variable | Hugging Face |

La comparativa se limita a la familia NC del mismo autor, ya que no se han proporcionado datos de otros tokenizadores turcos específicos.

## Limitaciones y advertencias

- Es un tokenizador, no un modelo de lenguaje: no genera texto ni resuelve tareas por sí solo.
- No añade BOS/EOS automáticamente; el pipeline que lo use debe gestionar los tokens especiales.
- La normalización es solo NFC: no convierte a minúsculas ni aplica NFKC, por lo que las variantes de mayúsculas y las formas Unicode equivalentes se codifican de forma distinta.
- La pre-segmentación morfológica solo cubre las 1.000.000 palabras más frecuentes del corpus; las palabras poco frecuentes se tokenizan con BPE estándar y pueden fragmentarse más.
- El vocabulario está entrenado exclusivamente en turco (`tr`); no se ha validado su comportamiento en otros idiomas.
- La model card no documenta sesgos, tasas de error ni evaluaciones de compresión de tokens.
- Aunque la licencia es Apache 2.0, el corpus de entrenamiento incluye datasets con licencias CC-BY-SA-4.0, ODC-By y CC-BY-4.0, lo que puede condicionar el uso comercial de modelos entrenados con este tokenizador.
- La ficha corresponde a un reempaquetado de VeriPazarı del trabajo original de `nesicn`; conviene verificar que el `tokenizer.json` coincide con el SHA-256 indicado antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/veripazari/nc-turkce-bpe-128k
- Tokenizador original (NC-128k): https://huggingface.co/nesicn/nc-turkce-bpe-128k
- NC-32k: https://huggingface.co/nesicn/nc-turkce-bpe-32k
- NC-64k: https://huggingface.co/nesicn/nc-turkce-bpe-64k
- Plataforma VeriPazarı: https://veripazari.com.tr
- Dataset fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Cosmos-Turkish-Corpus-v1.0: https://huggingface.co/datasets/ytu-ce-cosmos/Cosmos-Turkish-Corpus-v1.0
- Dataset ForumSohbetleri: https://huggingface.co/datasets/turkish-nlp-suite/ForumSohbetleri
- Dataset Havadis: https://huggingface.co/datasets/turkish-nlp-suite/Havadis
- Dataset temiz-Wiki: https://huggingface.co/datasets/turkish-nlp-suite/temiz-Wiki
