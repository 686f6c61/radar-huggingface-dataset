# qmmughal/urdu-bpe-tokenizer

## Resumen

`qmmughal/urdu-bpe-tokenizer` es un tokenizador Byte-Level BPE de vocabulario 48.000 entrenado desde cero especificamente para urdu (اردو) por el autor qmmughal. No es un modelo de lenguaje, sino el componente de tokenizacion que se acopla a un LLM para procesar texto en urdu de forma eficiente. Resuelve un problema concreto y medible: los tokenizadores multilingues genericos (XLM-RoBERTa, mBERT, Qwen2.5, GPT-2) presentan una fertilidad de tokens muy alta en urdu, consumiendo entre 1,15 y 4,89 veces mas tokens por palabra que este tokenizador dedicado.

El entrenamiento se realizo sobre 61,84 millones de palabras de texto urdu normalizado en Unicode, procedente de dos corpus: 177.483 articulos de Wikipedia en urdu (55,36M palabras) y 12.929 obras de literatura clasica urdu (6,48M palabras). Con 48.000 entradas de vocabulario, alcanza 1,221 tokens por palabra (3,98 caracteres por token) en Wikipedia y 1,269 tokens por palabra en literatura clasica, con decodificacion byte-level sin perdidas (round-trip exacto).

Su relevancia actual radica en que reduce el coste computacional de entrenar y servir LLMs en urdu: al necesitar menos tokens por palabra, amplia la ventana de contexto efectiva y reduce el gasto de inferencia. Es compatible directamente con `AutoTokenizer.from_pretrained` de Hugging Face y con la libreria `tokenizers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte-Level BPE (tokenizador, no modelo de lenguaje) |
| Parametros totales | no disponible (no aplica: es un tokenizador) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (no aplica a un tokenizador) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | urdu (ur); round-trip lossless para latin y numeros mezclados |
| Licencia | CC BY-SA 4.0 (script de entrenamiento `train_tokenizer.py` bajo MIT) |
| Formato de pesos | ficheros de tokenizer de Hugging Face (`tokenizer.json`, `tokenizer_config.json`) |
| Vocabulario | 48.000 tokens |
| Tokens especiales | `<|endoftext|>` (0), `<|pad|>` (1), `<|bos|>` (2), `<|eos|>` (3), `<|unk|>` (4) |
| Datos de entrenamiento | 61,84M palabras (Wikipedia urdu 55,36M + literatura clasica 6,48M) |
| Libreria | transformers, tokenizers |

## Arquitectura y entrenamiento

El tokenizador emplea Byte-Level BPE, un esquema de segmentacion subword que opera sobre bytes en lugar de caracteres Unicode, lo que garantiza cobertura completa de cualquier secuencia de entrada sin tokens desconocidos. El vocabulario final tiene 48.000 entradas, un tamano compacto comparado con tokenizadores multilingues como XLM-RoBERTa (250.002) o mBERT (119.547), lo que reduce el coste de la capa de embeddings en un LLM.

El corpus de entrenamiento combina dos fuentes curadas por el mismo autor: `qmmughal/urdu-wikipedia-2026-rag-sum` (177.483 articulos limpios, 55,36M palabras) y `qmmughal/urdu-open-literature` (12.929 obras clasicas, 6,48M palabras). El texto se normalizo en Unicode antes del entrenamiento. El autor destaca que la decodificacion es 100% lossless mediante round-trip byte-level, preservando ZWNJ urdu, diacriticos (Aerab), puntuacion y texto mixto con latin y numeros. No se menciona el uso de tecnicas como BPE con dropout, unigram o SentencePiece; el unico detalle de entrenamiento disponible es que el script `train_tokenizer.py` se publica bajo licencia MIT.

## Capacidades

- Tokenizacion y detokenizacion de texto urdu con round-trip exacto (lossless).
- Manejo de caracteres especiales del urdu: ZWNJ (zero-width non-joiner), diacriticos/Aerab y puntuacion.
- Procesamiento de texto mixto con caracteres latin y numeros dentro de cadenas urdu.
- Vocabulario compacto de 48.000 tokens, adecuado para reducir el tamano de la capa de embeddings de un LLM.
- Integracion directa con `AutoTokenizer.from_pretrained("qmmughal/urdu-bpe-tokenizer")`.
- Compatibilidad con la libreria `tokenizers`.
- No es un modelo generativo: no realiza generacion de texto, razonamiento, codigo, tool calling ni vision.

## Casos de uso

- Entrenamiento de LLMs en urdu desde cero: usar este tokenizador como capa de tokenizacion de un transformer propio reduce el numero de tokens por palabra a 1,221 frente a 3,121 de Qwen2.5-7B, lo que disminuye el coste de preentrenamiento y permite secuencias mas largas con la misma ventana de contexto.
- Fine-tuning de modelos existentes para urdu: al sustituir el tokenizador multilingue por este, se reduce la longitud media de las secuencias de entrenamiento, acelerando las epocas y bajando el consumo de memoria.
- Sistemas RAG sobre Wikipedia en urdu: el tokenizador encaja con el corpus `urdu-wikipedia-2026-rag-sum` del mismo autor; al consumir menos tokens por fragmento, caben mas documentos recuperados en el contexto del generador.
- Procesamiento de literatura clasica urdu: con 1,269 tokens por palabra en obras clasicas, es adecuado para indexar y analizar corpus como `urdu-open-literature` sin la inflacion de tokens de tokenizadores genericos.
- Reduccion de costes de inferencia en produccion: en servicios que atienden consultas en urdu, la menor fertilidad de tokens se traduce directamente en menos tokens de entrada y salida facturados por API.
- Pipeline de normalizacion y analisis linguistico: el round-trip lossless con ZWNJ y diacriticos permite tokenizar texto urdu para tareas de conteo, clasificacion o busqueda sin perder informacion ortografica.
- Construccion de datasets tokenizados: generar versiones pre-tokenizadas de corpus urdu para entrenamiento reproducible, aprovechando que los tokens especiales BOS/EOS/PAD/UNK estan definidos de forma estandar.

## Benchmarks y rendimiento

El autor publica un benchmark de fertilidad de tokens (menos tokens por palabra es mejor) evaluado sobre 1.000 resumenes de test de Wikipedia urdu 2026 y 500 obras de test de literatura clasica urdu:

| Tokenizador | Vocabulario | Wikipedia 2026 (tok/palabra) | Caracteres/token | Literatura clasica (tok/palabra) | Reduccion frente al nuestro |
|---|---:|---:|---:|---:|---|
| `qmmughal/urdu-bpe-tokenizer` | 48.000 | 1,221 | 3,98 | 1,269 | 1,00x (base) |
| `xlm-roberta-base` | 250.002 | 1,399 | 3,47 | 1,347 | 1,15x mas tokens (vocabulario 5,2x mayor) |
| `bert-base-multilingual-cased` | 119.547 | 1,750 | 2,77 | 1,685 | 1,43x mas tokens |
| `Qwen/Qwen2.5-7B` | 151.643 | 3,121 | 1,56 | 2,939 | 2,56x mas tokens |
| `gpt2` | 50.257 | 5,976 | 0,81 | 5,519 | 4,89x mas tokens |

El ejemplo de la model card muestra 20 palabras urdu convertidas en 21 tokens. No se han publicado resultados de benchmarks de tareas downstream (MMLU, HumanEval, GSM8K u otros); los unicos datos disponibles son los de fertilidad de tokens.

## Requisitos de hardware

- VRAM para inferencia: no aplica como modelo autonomo; al ser un tokenizador, su ejecucion es en CPU y el consumo de memoria es minimo (del orden de unos pocos MB para el vocabulario de 48.000 entradas).
- GPU recomendadas: no requiere GPU; funciona en CPU en cualquier maquina.
- GPU de consumo: cabe en cualquier equipo, incluido hardware sin GPU.
- Opciones de despliegue: `transformers` (`AutoTokenizer`), libreria `tokenizers` de Hugging Face; puede integrarse en cualquier pipeline de entrenamiento o inferencia que use tokenizadores de Hugging Face (por ejemplo, junto con vLLM, TGI o llama.cpp cuando el LLM asociado lo soporte).
- Latencia y throughput: no se han publicado mediciones; por la naturaleza del componente, la tokenizacion es de orden de microsegundos por frase en CPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Tokens/palabra Wikipedia urdu | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| `qmmughal/urdu-bpe-tokenizer` | 48.000 | 1,221 | CC BY-SA 4.0 | Hugging Face (`qmmughal/urdu-bpe-tokenizer`) |
| `xlm-roberta-base` | 250.002 | 1,399 | MIT | Hugging Face (`FacebookAI/xlm-roberta-base`) |
| `bert-base-multilingual-cased` | 119.547 | 1,750 | Apache 2.0 | Hugging Face (`google-bert/bert-base-multilingual-cased`) |
| `Qwen/Qwen2.5-7B` (tokenizador) | 151.643 | 3,121 | Apache 2.0 | Hugging Face (`Qwen/Qwen2.5-7B`) |
| `gpt2` | 50.257 | 5,976 | MIT | Hugging Face (`openai-community/gpt2`) |

La ventaja de `qmmughal/urdu-bpe-tokenizer` es la combinacion de vocabulario pequeno (48.000) y baja fertilidad (1,221 tok/palabra), frente a tokenizadores multilingues con vocabularios 2,5 a 5,2 veces mayores que aun asi consumen mas tokens. La contrapartida es que solo cubre urdu, mientras que los multilingues cubren decenas o cientos de idiomas. No se dispone de comparacion con otros tokenizadores especificos de urdu en la informacion proporcionada.

## Limitaciones y advertencias

- Es un tokenizador, no un modelo de lenguaje: no genera texto ni resuelve tareas; debe combinarse con un LLM.
- Cobertura limitada al urdu: no esta disenado para otros idiomas; el rendimiento en texto no urdu no esta documentado.
- Sesgos del corpus: entrenado sobre Wikipedia y literatura clasica, puede representar peor vocabulario de dominios como jerga tecnica, redes sociales o urdu coloquial contemporaneo.
- Licencia CC BY-SA 4.0: impone atribucion y compartir-igual en obras derivadas; conviene revisar las obligaciones antes de uso comercial. El script de entrenamiento es MIT, pero los datos de entrenamiento provienen de Wikimedia (CC BY-SA 4.0 / dominio publico), lo que refuerza las obligaciones de atribucion.
- Sin validacion externa: 0 descargas y 0 likes en el momento de la consulta; no hay evaluaciones independientes ni uso en produccion documentado.
- Sin datos de benchmarks downstream: solo existe el benchmark de fertilidad del propio autor, no resultados en tareas de LLM.
- Fecha de creacion y actualizacion (diciembre de 2026) muy reciente, sin historial de versiones ni mantenimiento comprobable.
- No se documenta el tratamiento de texto no normalizado en Unicode ni de errores de codificacion; el autor indica que el entrenamiento se hizo sobre texto normalizado.

## Enlaces

- Hugging Face: https://huggingface.co/qmmughal/urdu-bpe-tokenizer
- Dataset de Wikipedia urdu: https://huggingface.co/datasets/qmmughal/urdu-wikipedia-2026-rag-sum
- Dataset de literatura urdu: https://huggingface.co/datasets/qmmughal/urdu-open-literature
- Otros enlaces (paper, blog, repositorio de codigo, demo): no disponibles en la informacion proporcionada.
