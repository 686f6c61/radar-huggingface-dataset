# stukenov/sozuz-vocab-bpe-6k-uz-manual-v1

## Resumen

SozUZ Manual 6K es un tokenizador BPE (Byte-Pair Encoding) para uzbeko estándar escrito en alfabeto latino, desarrollado por el usuario stukenov. A diferencia de los tokenizadores BPE convencionales, que se entrenan sobre grandes corpus, este se construye a partir de un conjunto de raíces, sufijos, reglas de adjunción y excepciones seleccionados manualmente a partir de gramáticas y referencias ortográficas del uzbeko. El constructor compila esas reglas en fusiones BPE ordenadas, sin entrenamiento sobre corpus.

El vocabulario resultante tiene 6.216 entradas y 5.853 fusiones, derivadas de 525 raíces y 122 grafías de afijos distintas. El objetivo es preservar la segmentación morfológica del uzbeko (raíz más cadena de sufijos) en lugar de optimizar únicamente la longitud de la secuencia, algo que los tokenizadores entrenados sobre corpus tienden a sacrificar.

Es relevante para quienes trabajan con procesamiento de lengua uzbeka y necesitan un tokenizador transparente, auditable y con alineación morfológica explícita, aunque su ratio de compresión es notablemente peor que el de alternativas entrenadas sobre corpus. No incluye pesos de modelo: es únicamente un tokenizador y su conjunto de reglas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE con capa morfológica basada en gramática (raíces, afijos y reglas de adjunción) |
| Parametros totales | No aplica (no contiene pesos de modelo) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Uzbeko (uz), alfabeto latino; cirílico codificado sin segmentación morfológica |
| Licencia | MIT |
| Formato de pesos | `bpe.json` (motor BPE), `grammar.yaml` (reglas morfológicas), `sozuz_tokenizer.py` (cargador Python) |

## Arquitectura y entrenamiento

El tokenizador no se entrena sobre corpus. En su lugar, un constructor compila un conjunto de reglas morfológicas escritas a mano —525 raíces y 122 grafías de afijos distintas— en fusiones BPE ordenadas. La capa morfológica se conecta antes de la codificación mediante la función `load_uzbek_bpe`, de modo que la segmentación respeta la estructura raíz-afijos del uzbeko. El motor BPE subyacente reside en `bpe.json`; usarlo directamente con `Tokenizer.from_file` omite la gramática.

La ortografía de referencia proviene de la Resolución n.º 339 de LexUZ. El tokenizador acepta texto Unicode y devuelve IDs de token, piezas y offsets, con respaldo de bytes UTF-8 sin pérdida para caracteres fuera del alfabeto definido. Los IDs especiales son EOS 0, PAD 1 y BOS 2, y el tokenizador no inserta BOS ni EOS automáticamente. La versión publicada es la v1, con fecha de 7 de diciembre de 2026.

## Capacidades

- Tokenización BPE de texto uzbeko en alfabeto latino con segmentación morfológica explícita.
- Descomposición de palabras en raíz y afijos según reglas gramaticales: por ejemplo, `kitoblarimizdan` se segmenta como `kitob · lar · imiz · dan`.
- Codificación sin pérdida de caracteres fuera del alfabeto definido mediante respaldo de bytes UTF-8.
- Codificación de texto en cirílico sin segmentación morfológica (solo a nivel de bytes).
- Devolución de IDs, piezas y offsets para alineación con el texto original.
- Reconstrucción exacta del texto de entrada (1.012 de 1.012 frases en la prueba de referencia).
- No incluye generación de texto, tool calling, razonamiento ni capacidades multimodales: es exclusivamente un tokenizador.

## Casos de uso

- Preprocesamiento para modelos de lenguaje en uzbeko: sirve como tokenizador de entrada en pipelines de entrenamiento o inferencia donde se quiera una segmentación morfológica auditable, aunque su peor ratio de compresión implica secuencias más largas.
- Análisis morfológico y lingüística computacional: la segmentación explícita en raíz y afijos facilita tareas de etiquetado morfológico, lematización y estudio de la derivación en uzbeko.
- Sistemas de búsqueda y recuperación léxica: la separación consistente de afijos permite normalizar variantes flexivas de una misma raíz antes de indexar.
- Verificación y depuración de pipelines de tokenización: al no depender de un corpus opaco, las reglas son inspeccionables y reproducibles, lo que ayuda a auditar por qué una palabra se segmenta de una forma concreta.
- Enseñanza y documentación del uzbeko: la tokenización raíz-afijo sirve como herramienta didáctica para mostrar la estructura morfológica de las palabras.
- Investigación sobre tokenizadores de baja资源: como referencia reproducible para comparar estrategias manuales frente a entrenadas sobre corpus en lenguas con pocos recursos.
- Integración en herramientas que requieren offsets: al devolver offsets, encaja en tareas de anotación y alineación sobre texto original.

## Benchmarks y rendimiento

Resultados medidos sobre 1.012 frases en uzbeko latino del conjunto FLORES-200 `uzn_Latn/devtest` (18.209 palabras separadas por espacios), sin añadir tokens especiales. Los recuentos incluyen espacios y puntuación. La medida de afijos cuenta cuántas veces el intervalo de caracteres anotado corresponde a un solo token sobre 106 palabras anotadas a mano; según el autor, esos ejemplos se usaron para validar las reglas, por lo que es una comprobación de reglas y no una puntuación morfológica sobre datos reservados.

| Tokenizador | Vocabulario | Tokens por palabra (menor es mejor) | Caracteres por token (mayor es mejor) | Reconstrucción exacta | Afijos en un solo token |
|---|---:|---:|---:|---:|---:|
| SozUZ Manual 6K | 6.216 | 4,229 | 1,939 | 1.012 / 1.012 | 194 / 194 |
| Uzbek BPE 50K (EXP-065 local) | 50.257 | 1,923 | 4,265 | 1.012 / 1.012 | 44 / 194 |
| GPT-2 | 50.257 | 3,418 | 2,399 | 1.012 / 1.012 | 57 / 194 |
| Qwen2.5 | 151.665 | 3,255 | 2,519 | 1.012 / 1.012 | 59 / 194 |

SozUZ preserva los afijos seleccionados en la comprobación de reglas, pero en FLORES-200 consume 2,20 veces más tokens que el tokenizador uzbeko de 50K entrenado sobre corpus. El autor advierte que estas medidas describen la tokenización y no establecen la calidad de un modelo de lenguaje.

## Requisitos de hardware

- No requiere GPU: es un tokenizador, no un modelo de lenguaje, y se ejecuta en CPU.
- Huella de memoria mínima: el vocabulario de 6.216 entradas y 5.853 fusiones ocupa muy pocos kilobytes.
- Dependencias de software: `huggingface-hub`, `tokenizers` y `pyyaml` para cargar el paquete completo con la gramática.
- Despliegue: carga mediante el cargador incluido `sozuz_tokenizer.py`; el motor BPE aislado puede cargarse con `Tokenizer.from_file("bpe.json")`, aunque sin la capa morfológica.
- Latencia y throughput: no se han publicado mediciones en la información disponible. Al operar en CPU y sobre un vocabulario pequeño, la latencia esperada es baja, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Tokens por palabra | Afijos en un solo token | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| SozUZ Manual 6K | 6.216 | 4,229 | 194 / 194 | MIT | Hugging Face |
| Uzbek BPE 50K (EXP-065) | 50.257 | 1,923 | 44 / 194 | No disponible | Local, no redistribuido |
| GPT-2 | 50.257 | 3,418 | 57 / 194 | MIT | Hugging Face |
| Qwen2.5 | 151.665 | 3,255 | 59 / 194 | No disponible en la información | Hugging Face |

La comparación es de tokenizadores, no de modelos de lenguaje. SozUZ destaca en preservación morfológica y transparencia de reglas, pero pierde frente a los entrenados sobre corpus en compresión de secuencia.

## Limitaciones y advertencias

- Ratio de compresión deficiente: 4,229 tokens por palabra frente a 1,923 del tokenizador uzbeko de 50K entrenado sobre corpus, lo que encarece el entrenamiento e inferencia de cualquier modelo que lo use.
- Cobertura morfológica limitada al uzbeko en alfabeto latino; el cirílico se codifica sin segmentación morfológica.
- Las reglas analizan cada palabra sin contexto de frase, por lo que no resuelven ambigüedades dependientes del contexto.
- La comprobación de afijos se realizó sobre ejemplos usados para validar las reglas, no sobre datos reservados; no debe interpretarse como una puntuación morfológica generalizable.
- Al ser un tokenizador y no un modelo, no genera texto ni razona; no debe confundirse con un modelo de lenguaje.
- El tokenizador no inserta BOS ni EOS automáticamente; hay que gestionarlos explícitamente en el pipeline.
- Para restaurar texto que pueda contener marcadores especiales literales, debe usarse `skip_special_tokens=False`.
- Licencia MIT, que permite uso comercial, pero el autor no redistribuye el texto de FLORES ni los tokenizadores de comparación, solo las puntuaciones agregadas y el fixture propio.
- No se han publicado mediciones de latencia ni de throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stukenov/sozuz-vocab-bpe-6k-uz-manual-v1
- FLORES-200: https://github.com/facebookresearch/flores/tree/main/flores200
- GPT-2 (OpenAI): https://huggingface.co/openai-community/gpt2
- Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Resolución n.º 339 de LexUZ (ortografía uzbeka): https://lex.uz/uz/docs/-1625271
