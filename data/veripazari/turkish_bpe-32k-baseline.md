# veripazari/turkish_BPE-32k-baseline

## Resumen

`veripazari/turkish_BPE-32k-baseline` es un tokenizador BPE a nivel de bytes de 32.768 tokens entrenado específicamente sobre texto en turco. Lo desarrolló originalmente batuhanturkyilmaz y la plataforma VeriPazarı lo ha archivado y traducido su documentación al turco para la comunidad. Es el tokenizador base sobre el que se construye `turkish_superBPE-32k`, y se publica de forma independiente para que la comparación entre ambos sea reproducible.

El problema que resuelve es la ineficiencia de los tokenizadores genéricos (estilo multilingüe tipo BPE de 100k+) sobre turco: las lenguas aglutinantes con abundante sufijación generan una fragmentación excesiva en tokens, lo que encarece la inferencia y reduce la longitud efectiva de contexto. Con 32.768 tokens y pre-tokenización específica para turco (que preserva sufijos tras apóstrofo como `'dan` y reagrupa números en bloques de 3 dígitos), se obtiene una fertilidad de 1,616 tokens por palabra y 4,98 bytes por token en el corpus interno del proyecto.

No es un modelo generativo: es un componente de tokenización (`library_name: tokenizers`) que se integra con cualquier LLM, orientado a quienes entrenan o despliegan modelos en turco y buscan una base comparativa bien documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BPE a nivel de bytes (byte-level BPE), `tokenizers` 0.23.3 |
| Parametros totales | No aplica (no es un modelo neuronal; es un tokenizador) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica / no disponible |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | `tokenizer.json` (librería `tokenizers`) |

Datos adicionales del vocabulario y entrenamiento:

| Parametro | Valor |
|---|---|
| Tamano de vocabulario | 32.768 tokens (incluye 8 tokens especiales) |
| Tokens especiales | 0 `<\|pad\|>`, 1 `<\|unk\|>`, 2 `<\|bos\|>`, 3 `<\|eos\|>`, 4 `<\|system\|>`, 5 `<\|user\|>`, 6 `<\|assistant\|>`, 7 `<\|endofturn\|>` |
| Normalizacion | NFC (sin minúsculas automáticas) |
| Post-procesado | Ninguno (no añade BOS/EOS automáticamente; no tiene chat template) |
| Tamano de entrenamiento | 703.590 documentos, 2,0 GB de texto |
| Documentos en que se basa | `DATA_CARD.md` del proyecto SuperBPE |

## Arquitectura y entrenamiento

El tokenizador es BPE a nivel de bytes entrenado con `tokenizers` 0.23.3, frecuencia mínima de pares 2, normalización NFC, sin conversión a minúsculas y semilla 42. Emplea un pre-tokenizador propio, `tr-pretok-v1`, que trata los sufijos tras apóstrofo turco (`'dan`, `'te`) como unidades enteras, añade espacio inicial a palabras, números y secuencias de símbolos, y descompone los números en grupos de hasta 3 dígitos. La expresión regular del pre-tokenizador es: ` ?[\p{L}\p{M}]+|['’][\p{L}\p{M}]+| ?\p{N}{1,3}| ?[^\s\p{L}\p{N}'’]+[\r\n]*|['’]+|\s*[\r\n]+|\s+(?!\S)|\s+`.

El corpus de entrenamiento coincide con el de la primera fase del `turkish_superBPE-32k`, con 703.590 documentos y 2,0 GB de texto. La composición dominante es `AdaMLLab/TurMix` (489.088 documentos, 1,5 GB, 76,1 %) y `turkish-nlp-suite/ForumSohbetleri` (129.372 documentos, 453,4 MB, 23,0 %). El resto son corpus pequeños (<0,3 % cada uno): `winvoker/turkish-sentiment-analysis-dataset` (26.375 docs, 6,0 MB), `fthbrmnby/turkish_product_reviews` (35.100 docs, 6,0 MB), `TFLai/Turkish-Dialog-Dataset` (8.560 docs, 5,2 MB), `turkish-nlp-suite/MusteriYorumlari` (14.290 docs, 1,4 MB) y `3nesdeniz/turkish-daily-dialogues-5k` (805 docs, 252,4 KB).

Como innovación técnica destacable, la model card documenta la relación con SuperBPE: la variante SuperBPE hereda las primeras fusiones de este tokenizador (hasta t = 29.491) y luego aprende tokens que abarcan varias palabras, reduciendo un 6,5 % el número de tokens necesarios en el corpus de evaluación interno. Este tokenizador base se publica precisamente para hacer verificable esa comparación.

## Capacidades

- Tokenización y detokenización byte-level BPE para texto en turco: sin pérdida de información (recorrido ida y vuelta del 100 % en el corpus de evaluación).
- Manejo eficiente de sufijos y casos con apóstrofo turco (`İstanbul'dan`, `Ankara'ya`) como unidades enteras, gracias al pre-tokenizador `tr-pretok-v1`.
- Separación en grupos de hasta 3 dígitos para números, lo que alinea los tokens con convenciones de formato turcas.
- Reserva de tokens especiales de conversación multi-turno (`<|system|>`, `<|user|>`, `<|assistant|>`, `<|endofturn|>`), aunque sin chat template predefinido.
- Compatible con la librería `tokenizers` de Hugging Face; carga directa desde `tokenizer.json`.
- No incluye capacidades de generación, visión, audio ni tool calling: no es un modelo generativo.
- No aplica normalización a minúsculas ni post-procesado BOS/EOS: el comportamiento debe gestionarse en el pipeline de entrenamiento o inferencia.

## Casos de uso

- Entrenamiento de LLMs en turco desde cero: proporción de tokens documentada (1,616 tokens/palabra) y tokenizador de 32k con tokens de chat ya reservados; adecuado como base para modelos de diálogo.
- Evaluación comparativa de tokenizadores turcos: la model card acompaña un script reproducible (`public_benchmark/public_benchmark.py`) para medir fertilidad sobre FLORES-101, WMT24++, UD_Turkish y otros corpus públicos sin redistribuir el texto.
- Pipeline de NLP turco de análisis de sentimiento sobre reseñas: los datasets de entrenamiento incluyen reseñas de productos y sentimiento, alineados con el pre-tokenizador de sufijos y números; útil para tokenizar entradas de forma coherente en producción.
- Tokenización de diálogo multi-turno en asistente conversacional: los tokens `<|system|>`, `<|user|>`, `<|assistant|>`, `<|endofturn|>` permiten construir plantillas sin colisiones con texto natural.
- Búsqueda y RAG en corpus turcos: 4,98 bytes por token y 1,616 tokens por palabra implican un ahorro de tokens frente a vocabularios multilingües de 100k+, mejorando la densidad de información por ventana de contexto en un LLM dado.
- Investigación sobre pre-tokenización en lenguas aglutinantes: `tr-pretok-v1` y sus cifras son reproducibles con `tokenizer.encode_special_tokens = True`, útil para experimentos fonéticos y morfológicos.
- Integración como tokenizador de referencia en benchmarks turcos: al ser Apache-2.0 y estar pensado para reproducir resultados exactos (`tokenizers` 0.23.3), sirve como línea base de comparaciones en papers o evaluaciones internas.

## Benchmarks y rendimiento

La model card publica dos conjuntos de medidas de tokenización (fertilidad = tokens / palabra, más bajo es mejor; bytes / token, más alto es mejor):

| Metrica | Este modelo | `batuhanturkyilmaz/turkish_superBPE-32k` |
|---|---:|---:|
| Fertilidad (conjunto interno, 50,0 MB, sin publicar) | 1,616 | 1,510 |
| Bytes por token (mismo conjunto) | 4,98 | 5,33 |
| Fertilidad tras excluir documentos del corpus | 1,618 | 1,512 |
| Recorrido ida y vuelta | 100,0 % | No disponible en la información proporcionada |

El conjunto de evaluación interno no está publicado; su desglose por categoría está en `evaluation.json` (no accesible en la información suministrada). El autor publica además un benchmark público reproducible sobre 11.783 documentos (1,0 MB) procedentes de FLORES-101, WMT24++ (literary, news, social, speech), y Universal Dependencies UD_Turkish (BOUN, Kenet, Tourism). Los resultados numéricos de este benchmark público por tokenizador no aparecen completos en la información proporcionada.

No se han publicado resultados de benchmarks de modelos generativos (MMLU, HumanEval, GSM8K, etc.) porque el artefacto no es un modelo generativo.

## Requisitos de hardware

- Inferencia sobre este tokenizador: CPU exclusivamente. No requiere GPU ni VRAM; es un componente de librería en Rust (`tokenizers` 0.23.3) con bindings Python.
- Recomendación de hardware: ninguno específico. Puede ejecutarse en un contenedor de pocos megabytes de RAM para tokenizar documentos en streaming.
- Cabe en cualquier equipo: portátiles, servidores, Raspberry Pi y funciones serverless.
- Opciones de despliegue: empaquetado dentro del pipeline del LLM al que sirve (vLLM, TGI, llama.cpp, Ollama, Transformers, ONNX) o como microservicio propio (`tokenizers` + FastAPI). También es compatible con `huggingface_hub` para descarga directa.
- Latencia y throughput estimados: no disponibles. El tiempo de tokenización en Rust/py es del orden de microsegundos por frase, pero no se publican cifras.
- Para ejecutar el benchmark público (`public_benchmark/public_benchmark.py`) se necesita `tokenizers`, `huggingface_hub`, `pyarrow` y `regex`, y descargar los corpus originales.

## Comparativa con modelos similares

Comparación con el tokenizador emparentado del mismo autor y con una referencia genérica de vocabulario multilingüe.

| Tokenizador | Vocabulario | Pre-tokenizacion | Fertilidad (corpus interno) | Bytes/token | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| `veripazari/turkish_BPE-32k-baseline` | 32.768 | `tr-pretok-v1` | 1,616 | 4,98 | Apache-2.0 | Hugging Face (librería `tokenizers`) |
| `batuhanturkyilmaz/turkish_superBPE-32k` | 32.768 | SuperBPE (fusiona multi-palabra) | 1,510 (un 6,5 % menos de tokens) | 5,33 | No disponible en la información proporcionada | Hugging Face |
| Tokenizador multilingüe genérico tipo Llama/SentencePiece BPE | Típicamente ≥100k | Genérica | No disponible | No disponible | Variable | Amplia |

Notas: el `superBPE` se recomienda para modelos en producción según la model card, mientras que este baseline se publica para comparación. No se han encontrado en la información proporcionada cifras comparativas de otros tokenizadores turcos específicos (por ejemplo, tokenizadores turcos de universidades o proveedores comerciales).

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no razona, no hace tool calling ni agentes. No confundir con un LLM.
- Cobertura lingüística restringida a turco: su uso con otros idiomas o con código puede dar fertilidades pobres.
- No aplica minúsculas automáticas; si el pipeline espera case-folding, debe hacerse antes de tokenizar.
- No añade BOS/EOS ni tiene chat template: el pipeline de entrenamiento/inferencia debe construir las plantillas a mano usando los tokens especiales con forma `<|...|>`.
- Los tokens especiales con forma `<|...|>` presentes en texto crudo se convierten en tokens especiales salvo que se desactive con `encode_special_tokens = True` (o el ajuste equivalente); hay que tenerlo en cuenta con entradas de usuario no confiables.
- Posible fuga de datos del corpus de entrenamiento al corpus de evaluación interno: el propio autor reporta que, al excluir documentos presentes en entrenamiento, la fertilidad cambia de 1,616 a 1,618. El benchmark público se midió sobre corpus (FLORES, WMT24++, UD) que el autor indica que no fueron usados para entrenar, aunque algunos fragmentos pueden aparecer en la web.
- Riesgo de alucinación: no aplica (no genera texto).
- Licencia Apache-2.0: uso comercial permitido con atribución; el autor original figura como `creator: batuhanturkyilmaz` y VeriPazarı como archivo/traducción.
- El corpus de evaluación interno usado para las cifras de fertilidad no está publicado, lo que limita su verificación independiente; el benchmark público es la vía de reproducción.
- La model card está en turco y la documentación en castellano de este resumen es una paráfrasis; consultar la fuente para detalles literales.

## Enlaces

- Hugging Face (repositorio de este tokenizador): https://huggingface.co/veripazari/turkish_BPE-32k-baseline
- Repositorio original del autor: https://huggingface.co/batuhanturkyilmaz/turkish_BPE-32k-baseline
- Variante SuperBPE emparentada: https://huggingface.co/batuhanturkyilmaz/turkish_superBPE-32k
- Plataforma que archiva y traduce la documentación: https://veripazari.com.tr
- Datasets de entrenamiento citados:
  - https://huggingface.co/datasets/3nesdeniz/turkish-daily-dialogues-5k
  - https://huggingface.co/datasets/AdaMLLab/TurMix
  - https://huggingface.co/datasets/TFLai/Turkish-Dialog-Dataset
  - https://huggingface.co/datasets/fthbrmnby/turkish_product_reviews
  - https://huggingface.co/datasets/turkish-nlp-suite/ForumSohbetleri
  - https://huggingface.co/datasets/turkish-nlp-suite/MusteriYorumlari
  - https://huggingface.co/datasets/winvoker/turkish-sentiment-analysis-dataset
- Papers referenciados en los tags (arXiv): 2502.12404, 2512.18834, 2403.01308, 2506.20920, 2506.13487 (consultar https://arxiv.org/abs/<id> para cada uno)
- Articulos de referencia citados en la model card: FLORES-101, WMT24++, Universal Dependencies UD_Turkish-BOUN, UD_Turkish-Kenet, UD_Turkish-Tourism, y el algoritmo SuperBPE (no se incluyen URL directas en la información suministrada)
