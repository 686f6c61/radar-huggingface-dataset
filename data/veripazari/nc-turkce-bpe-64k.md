# veripazari/nc-turkce-bpe-64k

## Resumen

NC-64k es un tokenizer BPE de nivel de byte entrenado desde cero para turco, desarrollado originalmente por el usuario nesicn y archivado por VeriPazarı. No es un modelo generativo, sino el componente de tokenización que se sitúa antes de cualquier LLM en turco: convierte texto en secuencias de IDs de 64.000 entradas y las reconstruye sin pérdida. Su interés radica en que aborda un problema concreto del turco, una lengua aglutinante en la que la morfología flexiva genera palabras muy largas y una tokenización estándar fragmenta raíces y sufijos de forma ineficiente.

La innovación principal es un entrenamiento en dos fases: los primeros 36.000 tokens se aprenden sobre palabras previamente segmentadas en fronteras morfológicas con Zemberek, de modo que esas fusiones nunca cruzan el límite raíz-sufijo. El resto del vocabulario se completa con BPE estándar sobre el corpus completo. El resultado es un vocabulario de 64.000 entradas (64 especiales + 256 bytes + 63.680 fusiones) entrenado sobre 1,4 GB de texto turco procedente de foros, web, noticias, Wikipedia, corpus académicos, Ekşi Sözlük y datos legales.

Es relevante ahora porque la calidad del tokenizer condiciona directamente el coste de entrenamiento e inferencia de cualquier LLM en turco: una tokenización más compacta y morfológicamente coherente reduce el número de tokens por palabra y mejora la generalización en tareas morfológicas. Se distribuye como `tokenizer.json` estándar compatible con `transformers` y con `@huggingface/transformers`, sin código personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer BPE de nivel de byte (byte-level BPE), librería `tokenizers` 0.23.3 |
| Parametros totales | No aplica (no es un modelo neural); vocabulario de 64.000 entradas |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (no es un modelo generativo) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | `tokenizer.json` (SHA-256 `f1b6004d7a279fc11e1eb97b59ada580add684f1f62e629ae7b9938808b5c450`), compatible con `transformers` |
| Algoritmo | Byte-level BPE, `min_frequency=2`, entrenamiento en dos fases |
| Composicion del vocabulario | 64 especiales + 256 bytes + 63.680 fusiones |
| Normalizador | Solo NFC; sin lowercasing (preserva `I`/`ı`, `İ`/`i`); sin NFKC |
| Pre-tokenizacion | `Split` con regex + `ByteLevel(add_prefix_space=False, use_regex=False)` |
| Decoder | `ByteLevel` |
| Tokens especiales | `<\|endoftext\|>` (0), `<\|startoftext\|>` (1), `<\|pad\|>` (2), `<\|unk\|>` (3), `<\|mask\|>` (4), `<\|im_start\|>`/`<\|im_end\|>` (5-6), `<\|reserved_0\|>`…`<\|reserved_56\|>` (7-63) |
| Tamano del corpus de entrenamiento | 768.761 documentos, 1.416 MB de texto bruto |

## Arquitectura y entrenamiento

El tokenizer emplea BPE de nivel de byte, lo que garantiza cobertura total del rango Unicode y elimina la generación de `<unk>` en la segmentación BPE (el token `<unk>` existe en el vocabulario solo para herramientas, no se produce al tokenizar). La pre-tokenización usa una regex que separa letras y marcas (`\p{L}\p{M}`), dígitos en grupos de hasta tres, puntuación y espacios, con un tratamiento específico del apóstrofo turco: `Ankara'da` se divide en `Ankara` · `'da`, preservando el sufijo como unidad.

El entrenamiento es en dos fases sobre el mismo corpus que NC-32k. En la primera, se analizan con Zemberek las palabras más frecuentes del corpus (hasta 1.000.000) y se fragmentan en las fronteras raíz-sufijo comunes a todos los análisis; el BPE aprende hasta 36.000 tokens sobre esos fragmentos, de modo que ninguna fusión cruza el límite morfológico. En la segunda, se usa el corpus completo sin segmentar para completar el vocabulario hasta 64.000. El umbral de 36.000 se eligió entre 24.000, 36.000 y 48.000 mediante una regla predefinida y solo sobre el conjunto de desarrollo. El resultado es una única lista ordenada de fusiones en un `tokenizer.json` estándar, sin necesidad de código personalizado.

## Capacidades

- Tokenización y detokenización sin pérdida (NFC) de texto turco, sin producir `<unk>`.
- Segmentación sensible al apóstrofo turco: separa sufijos como `'da`, `'te`, `'ye`.
- Prioridad raíz-sufijo en los primeros 36.000 tokens, lo que produce segmentaciones más morfológicamente coherentes en palabras derivadas.
- Agrupación de dígitos en bloques de hasta tres: `2026` → `202` · `6`.
- Manejo de espacios y saltos de línea con reglas específicas (espacio antes de número se une al número; saltos tras puntuación se unen a la puntuación).
- Tokens especiales para ChatML (`<\|im_start\|>`, `<\|im_end\|>`), enmascarado (`<\|mask\|>`) y reservados para extensiones.
- No añade BOS/EOS automáticamente; el modelo consumidor debe gestionarlos.
- Compatible con `transformers` (Python) y `@huggingface/transformers` (JavaScript).

## Casos de uso

- Entrenamiento de LLMs en turco desde cero: el tokenizer sirve como capa de entrada de un modelo Transformer, con un vocabulario de 64.000 que reduce el número de tokens por palabra frente a tokenizers multilingües genéricos y mejora la eficiencia en morfología aglutinante.
- Fine-tuning de modelos existentes para turco: se puede adaptar un modelo base sustituyendo su tokenizer por NC-64k y reentrenando los embeddings, aprovechando la coherencia raíz-sufijo para tareas de morfología y análisis gramatical.
- Procesamiento de lenguaje natural clásico (POS tagging, análisis morfológico, NER): la segmentación que respeta fronteras morfológicas facilita pipelines que necesitan alinear tokens con raíces y sufijos.
- Sistemas de búsqueda y recuperación de información en turco: una tokenización más compacta y consistente reduce el tamaño de los índices invertidos y mejora la coincidencia entre variantes flexivas de una misma raíz.
- Modelos de lenguaje con ventana de contexto limitada: al reducir el número de tokens por palabra, el tokenizer permite encajar más texto real en un contexto fijo, lo que beneficia a aplicaciones de resumen y QA sobre documentos largos.
- Preprocesamiento de corpus turcos para investigación lingüística: la preservación de `I`/`ı` e `İ`/`i` y la segmentación explícita de sufijos facilitan estudios de morfología computacional y construcción de datasets anotados.
- Despliegue en pipelines de clasificación de texto (moderación, análisis de sentimiento, detección de ofensas): el tokenizer se ha entrenado con datos de foros, Ekşi Sözlük y OffensEval2020-TR, lo que lo hace adecuado para dominios informales y de opinión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas comparativas (tasa de compresión, tokens por palabra, fertilidad) frente a otros tokenizers turcos o multilingües, más allá de la tabla cualitativa de ejemplos de segmentación.

## Requisitos de hardware

- VRAM: no requiere GPU; el tokenizer es una estructura de datos en CPU y se ejecuta en milisegundos por documento.
- GPU recomendadas: no aplica para el tokenizer; la GPU la determina el modelo consumidor.
- Cabe en cualquier entorno: el `tokenizer.json` ocupa del orden de unos pocos MB y se carga en memoria RAM convencional.
- Opciones de despliegue: `transformers` (Python), `@huggingface/transformers` (JavaScript), y cualquier runtime compatible con el formato `tokenizer.json` de Hugging Face (por ejemplo, `tokenizers` en Rust o bindings). Al ser un tokenizer, no se sirve con vLLM, llama.cpp, Ollama ni TGI de forma independiente, sino que se integra en el pipeline del modelo que lo use.
- Latencia y throughput: no disponibles de forma publicada; por la naturaleza del componente, la tokenización es de coste despreciable frente a la inferencia del modelo.

## Comparativa con modelos similares

| Tokenizer | Vocabulario | Idiomas | Enfoque morfológico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NC-64k (este) | 64.000 | Turco | Sí, dos fases con Zemberek (36k primeros tokens) | Apache-2.0 | Hugging Face |
| NC-32k | 32.000 | Turco | Sí, mismo recetario y datos | Apache-2.0 | Hugging Face (nesicn/nc-turkce-bpe-32k) |
| Tokenizers multilingües de LLMs base (p. ej. los de familias tipo Llama o Qwen) | Variable (decenas o cientos de miles) | Multilingüe | No específico para turco | Según el modelo | Hugging Face |

La comparación cuantitativa de fertilidad (tokens por palabra) frente a tokenizers multilingües no está publicada en la información disponible. La diferencia cualitativa documentada frente a NC-32k es que NC-64k asigna token único a palabras como `Albümün`, `hücresel` o `Türkiyeye`, que NC-32k fragmenta en dos.

## Limitaciones y advertencias

- Es un tokenizer, no un modelo: no genera texto, no razona y no tiene capacidades de comprensión por sí mismo.
- Entrenado exclusivamente en turco; su uso con otros idiomas producirá segmentaciones subóptimas, aunque el nivel de byte evita errores de codificación.
- El corpus incluye foros y Ekşi Sözlük (29,5 % de foros), lo que puede introducir sesgos de registro informal y de vocabulario coloquial en las fusiones aprendidas.
- No aplica lowercasing: si el pipeline espera normalización de mayúsculas, debe hacerse externamente; esto puede producir divergencias entre `Ankara` y `ankara`.
- No añade BOS/EOS automáticamente; un uso descuidado puede provocar secuencias sin delimitadores de documento.
- El token `<\|unk\|>` existe en el vocabulario pero no se genera en BPE; las herramientas que lo esperen deben manejarlo explícitamente.
- Licencia Apache-2.0 permite uso comercial, pero los datasets de origen tienen licencias diversas (CC-BY-SA-4.0, ODC-By, CC-BY-4.0, Apache-2.0); conviene revisar la procedencia si se redistribuye el vocabulario derivado.
- La ficha de Hugging Face indica 0 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validación comunitaria; no hay benchmarks publicados que respalden las ventajas cualitativas descritas.
- El repositorio es un archivo de VeriPazarı del original de nesicn; la fuente canónica es `nesicn/nc-turkce-bpe-64k`.

## Enlaces

- Hugging Face (archivo VeriPazarı): https://huggingface.co/veripazari/nc-turkce-bpe-64k
- Fuente original: https://huggingface.co/nesicn/nc-turkce-bpe-64k
- Tokenizer hermano NC-32k: https://huggingface.co/nesicn/nc-turkce-bpe-32k
- Plataforma VeriPazarı: https://veripazari.com.tr
- Dataset fineweb-2 (tur_Latn): https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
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
