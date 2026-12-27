# qmmughal/urdu-bpe-tokenizer

## Resumen

`qmmughal/urdu-bpe-tokenizer` es un tokenizador Byte-Level BPE con un vocabulario de 48.000 tokens disenado especificamente para urdu. Lo desarrolla el autor qmmughal como parte de su coleccion Urdu Open NLP Suite, y se publica en Hugging Face bajo licencia CC BY-SA 4.0. No es un modelo de lenguaje, sino la pieza de tokenizacion que alimenta a un LLM; su funcion es reducir la fertilitud de tokens que los tokenizadores multilingues genericos producen sobre texto en urdu.

El problema que resuelve es concreto: los vocabularios multilingues amplios (XLM-RoBERTa, mBERT, Qwen2.5) y los heredados (GPT-2) fragmentan el urdu de forma agresiva, de modo que cada palabra se convierte en 1,4 a 6 tokens. Eso encoge la ventana de contexto efectiva y multiplica el coste de entrenamiento e inferencia. Este tokenizador se entrena desde cero sobre 61,84 millones de palabras de texto urdu normalizado en Unicode y alcanza 1,221 tokens por palabra con un vocabulario compacto de 48.000 entradas.

Su relevancia es practica para cualquiera que entrene, ajuste o sirva modelos en urdu: permite ampliar el contexto efectivo sin aumentar la longitud de secuencia, con decodificacion byte-level sin perdida (preserva ZWNJ, diacriticos y codificacion mixta Latin/numeros). Es un componente de infraestructura, no un modelo evaluado con benchmarks generativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte-level BPE (tokenizador; no es un modelo neuronal con pesos de red) |
| Parametros totales | no disponible (vocabulario de 48.000 tokens) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (el contexto lo fija el modelo que use el tokenizador) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | urdu (`ur`); codificacion byte-level sin perdida para cualquier byte UTF-8 |
| Licencia | CC BY-SA 4.0 (script de entrenamiento `train_tokenizer.py` adicionalmente MIT) |
| Formato de pesos | ficheros de tokenizador de Hugging Face `tokenizers`/`transformers`; no disponible el detalle de ficheros concretos |

Tokens especiales: `<|endoftext|>` (0), `<|pad|>` (1), `<|bos|>` (2), `<|eos|>` (3), `<|unk|>` (4).

## Arquitectura y entrenamiento

El tokenizador usa byte-level BPE: en lugar de partir de caracteres Unicode, parte de bytes, por lo que cualquier secuencia de bytes tiene una representacion reversible y no aparecen tokens desconocidos en la practica. El vocabulario cerrado de 48.000 tokens se obtiene mediante fusiones BPE aprendidas sobre el corpus de entrenamiento.

Los datos de entrenamiento son dos conjuntos publicados por el mismo autor: `qmmughal/urdu-wikipedia-2026-rag-sum` (177.483 articulos limpios, 55,36 millones de palabras) y `qmmughal/urdu-open-literature` (12.929 obras clasicas, 6,48 millones de palabras), sumando 61,84 millones de palabras de texto urdu normalizado en Unicode. Segun la model card, las fuentes son corpus de Wikimedia en dominio publico o CC BY-SA 4.0. No se menciona entrenamiento con RLHF, DPO ni ninguna etapa de aprendizaje neuronal: es un procedimiento puramente estadistico sobre el corpus. La innovacion destacable es la combinacion de un vocabulario reducido (48.000) con una fertilitud muy baja frente a tokenizadores de 119.000 a 250.000 entradas.

## Capacidades

- Segmentacion y decodificacion reversible de texto urdu a nivel de byte (round-trip sin perdida), incluyendo ZWNJ, diacriticos (Aerab), puntuacion y texto mixto con Latin y numeros.
- Integracion directa con `transformers`: `AutoTokenizer.from_pretrained("qmmughal/urdu-bpe-tokenizer")` y con la libreria `tokenizers`.
- Vocabulario compacto (48.000) con fertilitud baja: 1,221 tokens/palabra en texto tipo Wikipedia 2026 y 1,269 en literatura clasica.
- No incluye capacidades de generacion, razonamiento, codigo, vision, audio, tool calling ni agentes: es solo un componente de tokenizacion.
- No dispone de plantilla de chat ni de modo de razonamiento.
- Etiquetas think: no aplica; la model card no las menciona.

## Casos de uso

- Entrenamiento de LLMs en urdu desde cero: usar este tokenizador reduce la longitud media de secuencia entre 2,5 y 4,9 veces respecto a Qwen2.5 o GPT-2, lo que se traduce directamente en menos pasos de entrenamiento y coste de GPU.
- Ampliacion de vocabulario de un modelo multilingue: si se dispone de un modelo base con soporte deficiente de urdu, se puede sustituir el tokenizador por este y reanudar el preentrenamiento, ganando contexto efectivo sin cambiar la arquitectura.
- RAG sobre Wikipedia en urdu: 1,221 tokens/palabra permite introducir mas documentos en la ventana de contexto del modelo auxiliar; el tokenizador es adecuado para indexar y trocear chunks de forma consistente.
- Procesamiento de literatura clasica urdu: la preservacion sin perdida de diacriticos y ZWNJ es relevante en obras clasicas, donde estos caracteres son semanticamente significativos y suelen perderse con tokenizadores multilingues.
- Servicio de inferencia con presupuesto de contexto ajustado: al reducir el numero de tokens por palabra, permite mayor contenido util en ventanas de 4K u 8K sin reentrenar el modelo.
- Analisis lexico y estadisticas de corpus urdu: contar tokens y segmentar palabras para estudios de frecuencia, vocabularizacion o analisis morfologico preliminar.
- Pipelines de normalizacion y limpieza: el round-trip byte-level permite verificar que un proceso de normalizacion no ha alterado caracteres no evidentes en texto urdu.

## Benchmarks y rendimiento

Evaluacion de fertilitud de tokens declarada en la model card, sobre 1.000 resumenes de prueba de Urdu Wikipedia 2026 y 500 obras de prueba de literatura urdu clasica. Menos tokens por palabra es mejor.

| Tokenizador | Vocabulario | Wikipedia 2026 (tok/palabra) | Caracteres/token | Literatura clasica (tok/palabra) | Reduccion frente al propio |
|---|---:|---:|---:|---:|---|
| `qmmughal/urdu-bpe-tokenizer` | 48.000 | 1,221 | 3,98 | 1,269 | 1,00x (base) |
| `xlm-roberta-base` | 250.002 | 1,399 | 3,47 | 1,347 | 1,15x mas tokens |
| `bert-base-multilingual-cased` | 119.547 | 1,750 | 2,77 | 1,685 | 1,43x mas tokens |
| `Qwen/Qwen2.5-7B` | 151.643 | 3,121 | 1,56 | 2,939 | 2,56x mas tokens |
| `gpt2` | 50.257 | 5,976 | 0,81 | 5,519 | 4,89x mas tokens |

Advertencia del autor: los textos de evaluacion solapan con el corpus de entrenamiento, por lo que no constituyen un conjunto de prueba independiente y las cifras pueden ser algo optimistas. No se han publicado resultados de benchmarks generativos (MMLU, HumanEval, GSM8K) en la informacion disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM para inferencia: despreciable. El tokenizador es un componente CPU; el consumo de memoria corresponde solo al modelo que lo utilice.
- GPU recomendadas: no aplica al tokenizador en si; cualquier modelo que lo use se dimensiona segun sus propios parametros.
- Cabe en consumer GPU: si, el tokenizador no requiere GPU.
- Despliegue: compatible con `transformers` (`AutoTokenizer`), la libreria `tokenizers` y cualquier servidor que use Hugging Face Tokenizers (por ejemplo, servidores de inferencia que carguen el tokenizador del modelo). No aplica vLLM, llama.cpp u Ollama como tales para el tokenizador, aunque los pipelines que lo usen pueden desplegarse con esas herramientas.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un tokenizador BPE de 48.000 entradas, el coste es el habitual de un tokenizador byte-level orientado a CPU.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Tokens/palabra (Wikipedia 2026) | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| `qmmughal/urdu-bpe-tokenizer` | 48.000 | 1,221 | CC BY-SA 4.0 | Hugging Face, `transformers` | Especifico para urdu, sin perdida |
| `xlm-roberta-base` | 250.002 | 1,399 | MIT | Hugging Face | Multilingue, vocabulario 5,2 veces mayor |
| `bert-base-multilingual-cased` | 119.547 | 1,750 | Apache 2.0 | Hugging Face | Multilingue, peor fertilitud en urdu |
| `Qwen/Qwen2.5-7B` | 151.643 | 3,121 | Apache 2.0 | Hugging Face | Tokenizador de LLM generalista |
| `gpt2` | 50.257 | 5,976 | MIT | Hugging Face | Referencia historica, muy deficiente en urdu |

## Limitaciones y advertencias

- Los resultados de fertilitud se han medido sobre texto que solapa con el corpus de entrenamiento; no hay una evaluacion independiente publicada.
- Es un tokenizador, no un modelo: no genera texto ni resuelve tareas por si mismo. Cualquier expectativa de rendimiento en tareas depende del modelo que lo use.
- La licencia CC BY-SA 4.0 es copyleft y exige atribucion y compartir bajo la misma licencia las obras derivadas; puede ser restrictiva para productos cerrados. El script de entrenamiento se ofrece ademas bajo MIT, pero el tokenizador publicado mantiene CC BY-SA 4.0.
- Solo esta orientado al urdu; su comportamiento en otras lenguas del subcontinente o en romanizaciones del urdu no esta documentado en la informacion disponible.
- Vocabulario de 48.000 tokens: para algunos LLM puede ser pequeno si se espera cubrir codigo, otras lenguas o terminologia tecnica, lo que puede aumentar la longitud de esos segmentos.
- El repositorio tiene muy pocas descargas y 2 likes, con creacion el 22 de diciembre de 2026; no hay evidencia publica de uso en produccion ni de validacion por terceros.
- No tiene plantilla de chat ni tokens de turno, por lo que no sirve por si solo para definir un formato conversacional.
- La integracion con modelos existentes puede requerir reentrenamiento de las capas de embeddings, ya que el vocabulario no coincide con el de los modelos preentrenados.

## Enlaces

- Tokenizador en Hugging Face: https://huggingface.co/qmmughal/urdu-bpe-tokenizer
- Coleccion Urdu Open NLP Suite: https://huggingface.co/collections/qmmughal/urdu-open-nlp-suite-6b29fd1ddb19b86952673e0f
- Dataset de entrenamiento Urdu Wikipedia 2026: https://huggingface.co/datasets/qmmughal/urdu-wikipedia-2026-rag-sum
- Dataset de entrenamiento Urdu Open Literature: https://huggingface.co/datasets/qmmughal/urdu-open-literature
