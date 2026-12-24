# PleIAs/baguettotron-2.0-tokenizer

## Resumen

Baguettotron 2.0 tokenizer es el tokenizador oficial de la próxima generación de modelos Baguettotron, desarrollado por PleIAs. Se trata de un tokenizador BPE a nivel de byte con 131.072 entradas, diseñado específicamente para cubrir las 24 lenguas oficiales de la Unión Europea y otras 14 lenguas adicionales (árabe, catalán, chino, feroés, gallego, hindi, japonés, coreano, latín, luxemburgués, noruego, ruso, turco y ucraniano).

El problema que resuelve es el desequilibrio de coste entre lenguas que presentan los tokenizadores generalistas: en lugar de favorecer al inglés con secuencias más cortas, este tokenizador aplica un algoritmo de BPE con conciencia de paridad (parity-aware BPE) que reparte las fusiones entre las lenguas con peor compresión. El resultado es un coste casi uniforme entre idiomas (media de 36,2 tokens por frase en FLORES+ frente a los 27,7 del inglés), lo que reduce la longitud efectiva de las trazas de razonamiento y abarata el entrenamiento de modelos pequeños multilingües sobre el dataset SYNTH.

Es relevante ahora porque PleIAs lo publica como base para sus próximos modelos pequeños multilingües orientados a razonamiento, y porque es un tokenizador estándar de Hugging Face `tokenizers` (sin código personalizado) bajo licencia Apache 2.0, lo que facilita su integración en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE a nivel de byte (parity-aware BPE a partir de la fusión 65.536) |
| Parametros totales | No aplica (tokenizador, no modelo) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | 38 idiomas: bg, cs, da, de, el, en, es, et, fi, fr, ga, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, sk, sl, sv, ar, ca, fo, gl, hi, ja, ko, la, lb, no, ru, tr, uk, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | Ficheros de `tokenizers` / `transformers` (vocabulario de 131.072 entradas) |

## Arquitectura y entrenamiento

El tokenizador parte de unidades iniciales a nivel de carácter completo, con bytes como respaldo para caracteres raros. El pre-tokenizador segmenta donde cambia de escritura, no aplica reglas especiales para contracciones inglesas, trata el salto de línea como pieza separada y divide los dígitos en grupos de tres desde la derecha para que los grupos coincidan con los miles. El texto se normaliza a Unicode NFC, de modo que `decode(encode(text))` devuelve la forma NFC.

Las primeras 65.536 fusiones son BPE estándar; a partir de ahí se aplica parity-aware BPE (Foroutan et al.), que asigna cada nueva fusión a la lengua con peor compresión. Esto produce 2.000 super-tokens que pueden cruzar espacios (como `␣de␣la` o `␣is␣the`). El corpus de entrenamiento combina Wikipedia, SYNTH y Common Corpus con el mismo número de bytes por idioma, con un 3 % de código y un 2 % de JSON.

El tokenizador genera plantillas de chat con tokens especiales `<|im_start|>` y `<|im_end|>`, e introduce etiquetas think al final del prompt de generación. Los tokens especiales son `<|begin_of_text|>` (BOS), `<|end_of_text|>` (EOS) y `[PAD]` (padding), aunque el tokenizador no añade BOS ni EOS automáticamente. Se ha probado con `transformers` 4.57 y 5.23 y con `tokenizers` 0.22 y 0.23.

## Capacidades

- Tokenización multilingüe de 38 idiomas con coste casi uniforme entre lenguas.
- Compresión mejorada en lenguas no inglesas: por ejemplo, 7 tokens frente a 17 de Baguettotron (65k) y 12 de Llama 3 en una frase griega.
- Compresión específica de trazas de razonamiento: 11 tokens frente a 16 de Baguettotron (65k) y 15 de Llama 3 en un ejemplo de traza con formato de árbol.
- Manejo de dígitos agrupados en miles, útil para matemáticas y cantidades numéricas.
- Soporte de plantillas de chat con `apply_chat_template` y etiquetas think.
- Compatibilidad directa con `transformers.AutoTokenizer` y con la librería `tokenizers`.
- Normalización NFC integrada.

## Casos de uso

- Entrenamiento de modelos pequeños multilingües: el coste equilibrado entre lenguas permite entrenar modelos de pocos parámetros con un presupuesto de tokens más uniforme entre los 24 idiomas de la UE y los 14 adicionales, sin penalizar idiomas como el griego o el hindi.
- Sistemas de razonamiento con trazas largas: la compresión de las marcas de estructura (`├─`, `└─`, saltos de línea) reduce la longitud de las trazas y el coste de entrenamiento e inferencia en modelos de razonamiento sobre SYNTH.
- Procesamiento de documentos en lenguas minoritarias europeas (feroés, luxemburgués, maltés, irlandés, letón, lituano): el tokenizador evita la fragmentación en bytes que sufren los tokenizadores dominados por el inglés.
- Atención al cliente multilingüe en la UE: la plantilla de chat integrada con `<|im_start|>`/`<|im_end|>` y las etiquetas think permite desplegar modelos de conversación sin reentrenar el formato.
- Procesamiento de código y JSON en pipelines de datos: el 3 % de código y el 2 % de JSON en el entrenamiento aseguran una cobertura razonable para tareas de extracción estructurada.
- Transcriptores y OCR con cantidades numéricas: la agrupación de dígitos en miles mejora la tokenización de importes, fechas y referencias numéricas.
- Integración en pipelines de `transformers` o `tokenizers` sin código personalizado, lo que simplifica el despliegue en producción con vLLM, TGI o `transformers` directamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos en la información disponible. El autor sí publica un coste comparativo de tokens por frase en FLORES+ devtest (1.012 frases por idioma):

| Idioma | Baguettotron 2.0 | Baguettotron (65k) | Llama 3 |
|---|---:|---:|---:|
| English | 27,7 (1,00×) | 27,8 (1,00×) | 26,8 (1,00×) |
| French | 35,8 (1,29×) | 38,2 (1,37×) | 43,0 (1,60×) |
| German | 36,8 (1,33×) | 38,9 (1,40×) | 42,5 (1,58×) |
| Dutch | 36,6 (1,32×) | 39,8 (1,43×) | 42,9 (1,60×) |
| Polish | 37,0 (1,34×) | 46,0 (1,65×) | 50,8 (1,89×) |
| Greek | 38,2 (1,38×) | 63,2 (2,27×) | 59,9 (2,23×) |
| Russian | 36,8 (1,33×) | 53,0 (1,91×) | 43,4 (1,62×) |
| Turkish | 37,5 (1,35×) | 54,0 (1,94×) | 37,6 (1,40×) |
| Arabic | 37,8 (1,36×) | 59,8 (2,15×) | 44,4 (1,65×) |
| Hindi | 36,6 (1,32×) | 99,0 (3,56×) | 67,7 (2,52×) |
| Chinese | 35,6 (1,28×) | 51,1 (1,84×) | 34,4 (1,28×) |
| Korean | 37,6 (1,36×) | 68,6 (2,47×) | 40,0 (1,49×) |

La media sobre los 37 idiomas de FLORES+ es de 36,2 tokens por frase con Baguettotron 2.0.

## Requisitos de hardware

- No aplica VRAM de modelo: es un tokenizador de vocabulario 131.072, el coste en memoria es de unos pocos megabytes.
- El requisito real depende del modelo Baguettotron que consuma el tokenizador; el tamaño del repositorio es de 0,0 GB.
- GPU no necesaria; el proceso de tokenización es CPU-bound.
- Compatible con cualquier despliegue que use `transformers` o `tokenizers` (vLLM, TGI, `transformers`, etc.).
- No se han publicado mediciones de latencia o throughput de tokenización.

## Comparativa con modelos similares

| Característica | Baguettotron 2.0 | Baguettotron (65k) | Llama 3 tokenizer |
|---|---|---|---|
| Vocabulario | 131.072 | 65.536 | 128.256 |
| Idiomas | 38 | 38 (según el ejemplo de la ficha) | 38 (según idiomas de LLM) |
| Tokens/frase medio en FLORES+ | 36,2 | No disponible | No disponible |
| Coste griego (tokens/frase) | 38,2 | 63,2 | 59,9 |
| Coste hindi (tokens/frase) | 36,6 | 99,0 | 67,7 |
| Licencia | Apache 2.0 | Apache 2.0 | Propietaria (Llama 3) |
| Formato | `tokenizers`/`transformers` | `tokenizers`/`transformers` | `tokenizers`/`transformers` |

## Limitaciones y advertencias

- Sesgos: no se han documentado sesgos en la información disponible; el corpus es Wikipedia, SYNTH y Common Corpus con el mismo número de bytes por idioma, lo que puede sesgar la cobertura hacia géneros enciclopédicos.
- Riesgo de alucinación: no aplica al tokenizador; depende del modelo que lo use.
- Limitaciones de idioma: la cobertura se limita a los 38 idiomas listados; puede tener un rendimiento pobre fuera de ese conjunto.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificaciones; no se indican restricciones adicionales.
- No añade BOS ni EOS automáticamente; hay que insertarlos donde el modelo lo requiera.
- Normaliza a NFC, por lo que la salida de `decode(encode(text))` puede diferir del texto original si no estaba en forma NFC.
- Los 2.000 super-tokens cruzan espacios, lo que puede sorprender a pipelines que asumen tokens sin espacio.
- El tokenizador no define por sí solo la longitud de contexto de los modelos; debe verificarse en cada modelo Baguettotron.
- Repositorio recién creado (24 de diciembre de 2026) con 0 descargas y 1 like en el momento de la ficha; no hay datos de producción.

## Enlaces

- Hugging Face: https://huggingface.co/PleIAs/baguettotron-2.0-tokenizer
- Repositorio del entrenador: https://github.com/Pleias/fast-parity-aware-bpe
- Baguettotron (modelo): https://huggingface.co/PleIAs/Baguettotron
- Dataset SYNTH: https://huggingface.co/datasets/PleIAs/SYNTH
- Paper parity-aware BPE (ACL 2026): https://aclanthology.org/2026.acl-long.342/
- arXiv: https://arxiv.org/abs/2503.13423
