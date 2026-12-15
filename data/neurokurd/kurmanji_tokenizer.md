# NeuroKurd/kurmanji_tokenizer

## Resumen

`NeuroKurd/kurmanji_tokenizer` es un tokenizador byte-level BPE desarrollado por NeuroKurd para kurmancí (kurdo septentrional, escritura latina), diseñado específicamente para modelos generativos de lenguaje en un idioma de bajos recursos. No es un modelo de lenguaje en sí, sino el componente de tokenización que se acopla a un transformer para entrenar o hacer fine-tuning sobre texto kurmancí.

Su relevancia radica en la eficiencia: con un vocabulario de 40.002 tokens logra una fertilidad de 1,44 tokens por palabra en FLORES-200 (`kmr_Latn`), frente a 1,85 de XLM-R, 2,62 de Qwen2.5 y 2,91 de GPT-2. Al reducir el número de tokens por palabra, disminuye el coste computacional y aumenta la longitud efectiva de contexto disponible para el modelo que lo utilice. Además es lossless (la decodificación recupera exactamente el texto original) y no requiere token `<unk>` gracias al fallback a nivel de byte.

El tokenizador se entrenó sobre aproximadamente 1,2 millones de líneas (unos 270 MB de texto) extraídas del corpus público `kurdish-tech/KurdishCorpus-clean`, con normalización Unicode NFC y variantes ortográficas sin circunflejos y en mayúsculas para mejorar la robustez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte-level BPE (librería Hugging Face `tokenizers`) |
| Parametros totales | No aplica (tokenizador; vocabulario de 40.002 tokens) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (el contexto lo define el modelo que lo use) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Kurmancí (kmr, kurdo septentrional, escritura latina) |
| Licencia | Apache 2.0 |
| Formato de pesos | Ficheros de tokenizador de Hugging Face (`tokenizer.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento

El tokenizador emplea un esquema byte-level BPE con normalización Unicode NFC y un pre-tokenizador basado en regex que separa palabras (incluyendo apóstrofos internos `'`, `’` y guiones `-`), dígitos individuales, secuencias de puntuación y espacios en blanco. El decodificador es `ByteLevel`, lo que garantiza que cualquier secuencia de bytes pueda representarse sin token de desconocido. El vocabulario final tiene 40.002 entradas: 40.000 tokens aprendidos más dos tokens especiales de chat (`<|im_start|>` y `<|im_end|>`) añadidos tras el entrenamiento BPE y que ocupan los dos IDs más altos. Los tokens especiales estándar son `<s>`, `</s>`, `<unk>`, `<pad>` y `<mask>`, y el tokenizador distingue mayúsculas de minúsculas.

Los datos de entrenamiento proceden de `kurdish-tech/KurdishCorpus-clean`, filtrado a documentos con `dialect == "Kurmanji"`, `lid_label == "kmr_Latn"` y `lid_prob >= 0.8`. Se descartaron líneas de menos de 20 o más de 2.000 caracteres, líneas con menos del 60 % de letras, líneas con caracteres en escritura árabe y duplicados exactos (insensible a mayúsculas). Un 1 % de los documentos se reservó como conjunto de evaluación. Se añadieron variantes sintéticas: aproximadamente un 12 % de líneas con `ê î û` sustituidas por `e i u`, un 4 % adicional con `ç ş` sustituidas por `c s`, y un 1,5 % en mayúsculas. El resultado fueron unas 1,2 millones de líneas de entrenamiento y unas 10.000 líneas de evaluación. Cabe señalar que el corpus se leyó en streaming y el proceso se detuvo tras leer aproximadamente 400.000 documentos (de los que unos 125.000 pasaron los filtros), por lo que la mezcla de fuentes no está balanceada.

## Capacidades

- Tokenización y detokenización lossless de texto kurmancí en escritura latina: `decode(encode(text)) == text` para todas las líneas de evaluación y casos límite (tabuladores, saltos de línea, espacios repetidos, emoji, otras escrituras).
- Fallback a nivel de byte: cualquier entrada puede codificarse sin necesidad de token `<unk>`.
- Robustez ante variantes ortográficas: maneja texto sin circunflejos (`e i u` en lugar de `ê î û`) y texto en mayúsculas.
- Separación de dígitos uno a uno, útil para tareas numéricas y de razonamiento.
- Mantiene unidas las palabras con apóstrofo o guion interno antes de aplicar las fusiones BPE.
- Tokens especiales de chat (`<|im_start|>` y `<|im_end|>`) reservados para modelos de instrucción, con formato ChatML habitual.
- No incluye plantilla de chat predefinida: el usuario debe definir el formato al hacer fine-tuning.
- No es un modelo generativo: no genera texto, no razona, no ejecuta tool calling ni soporta visión o audio.

## Casos de uso

- Entrenamiento de modelos de lenguaje en kurmancí desde cero: el tokenizador reduce el número de tokens por palabra a 1,44 en FLORES-200, lo que abarata el preentrenamiento y permite que un modelo de contexto fijo cubra más texto real en kurmancí.
- Fine-tuning de modelos multilingües existentes: sustituir el tokenizador original por este y reajustar las embeddings permite adaptar un transformer ya entrenado a kurmancí con un vocabulario más eficiente para ese idioma.
- Sistemas de traducción automática kurmancí-castellano o kurmancí-inglés: la menor fertilidad reduce la longitud de las secuencias y acelera la inferencia en pipelines de traducción neuronal.
- Modelos de chat en kurmancí: los tokens `<|im_start|>` y `<|im_end|>` permiten construir plantillas ChatML para asistentes conversacionales en kurdo septentrional.
- Procesamiento de texto ruidoso en redes sociales: la robustez ante variantes sin circunflejos y en mayúsculas lo hace adecuado para normalizar y tokenizar texto escrito informalmente.
- Indexación y búsqueda semántica en corpus kurmancí: al ser lossless y sin `<unk>`, permite construir índices invertidos o embeddings de documento sin pérdida de información.
- Análisis de corpus lingüísticos: la separación de dígitos y la preservación de apóstrofos y guiones facilitan tareas de conteo, estadística léxica y anotación morfológica.

## Benchmarks y rendimiento

La model card reporta la fertilidad (tokens por palabra, menor es mejor) sobre FLORES-200 `kmr_Latn` (dev + devtest, 2.009 frases), conjunto no utilizado en el entrenamiento:

| Tokenizador | Vocabulario | Fertilidad |
|---|---|---|
| Este tokenizador (v4) | 40.002 | 1,44 |
| XLM-R | no disponible en la información | 1,85 |
| Qwen2.5 | no disponible en la información | 2,62 |
| GPT-2 | no disponible en la información | 2,91 |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un tokenizador y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica. Un tokenizador no requiere GPU; se ejecuta en CPU con un coste de memoria del orden de decenas de megabytes para el vocabulario de 40.002 tokens.
- GPU recomendadas: no aplica.
- Cabe en consumer GPU: sí, aunque no es necesario; funciona en cualquier CPU.
- Opciones de despliegue: integración con la librería `transformers` de Hugging Face mediante `PreTrainedTokenizerFast.from_pretrained("NeuroKurd/kurmanji_tokenizer")`. También puede cargarse con la librería `tokenizers` directamente. No se han documentado integraciones específicas con vLLM, llama.cpp, Ollama o TGI, aunque al ser un tokenizador estándar de Hugging Face es compatible con los pipelines que lo acepten.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Fertilidad en FLORES-200 `kmr_Latn` | Licencia | Disponibilidad |
|---|---|---|---|---|
| NeuroKurd/kurmanji_tokenizer v4 | 40.002 | 1,44 | Apache 2.0 | Hugging Face |
| XLM-R | no disponible | 1,85 | MIT (según información pública del modelo) | Hugging Face |
| Qwen2.5 | no disponible | 2,62 | Apache 2.0 (según información pública del modelo) | Hugging Face |
| GPT-2 | 50.257 | 2,91 | MIT (según información pública del modelo) | Hugging Face |

La comparativa se limita a la fertilidad en kurmancí, único dato de evaluación publicado. No se dispone de comparativas de cobertura de vocabulario, robustez ortográfica ni rendimiento en otros idiomas para los tokenizadores alternativos en la información proporcionada.

## Limitaciones y advertencias

- El tokenizador está especializado exclusivamente en kurmancí en escritura latina; no cubre soraní, zazaki ni otras variantes del kurdo, y su rendimiento en otros idiomas no está evaluado.
- El corpus de entrenamiento se leyó en streaming y se detuvo tras aproximadamente 400.000 documentos, con una mezcla de fuentes no balanceada; el propio autor indica que una muestra más equilibrada está prevista para una versión posterior.
- Los tokens de chat (`<|im_start|>`, `<|im_end|>`) se añadieron tras el entrenamiento BPE y nunca aparecieron durante el mismo, por lo que un modelo debe aprender sus embeddings durante el fine-tuning.
- No se incluye plantilla de chat en el tokenizador; el formato debe definirse manualmente.
- El tokenizador es sensible a mayúsculas y minúsculas, y una palabra al inicio de un texto se tokeniza de forma distinta que en mitad de una frase (comportamiento estándar en tokenizadores byte-level como GPT-2).
- El texto de origen tiene sus propias condiciones de uso; debe consultarse la model card de `kurdish-tech/KurdishCorpus-clean` y las licencias de las fuentes originales antes de reutilizar el trabajo más allá del propio tokenizador.
- La licencia Apache 2.0 permite uso comercial del tokenizador, pero no exime de las obligaciones derivadas de los datos de entrenamiento.
- No es un modelo de lenguaje: no genera texto, no razona ni ejecuta herramientas; cualquier capacidad generativa depende del modelo al que se acople.

## Enlaces

- Hugging Face: https://huggingface.co/NeuroKurd/kurmanji_tokenizer
- Dataset de entrenamiento: https://huggingface.co/datasets/kurdish-tech/KurdishCorpus-clean
- Paper de referencia citado en los tags (arXiv:2207.04672): https://arxiv.org/abs/2207.04672
- FLORES-200 (conjunto de evaluación): https://huggingface.co/datasets/facebook/flores
