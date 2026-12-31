# PiotrSty/HIP-kazakh-64k-v2

## Resumen

HIP-kazakh-64k-v2 es un tokenizador byte-level BPE para kazajo (kk, alfabeto cirílico) con un vocabulario de 64.000 entradas, publicado por el usuario PiotrSty (Piotr Styla) bajo licencia Apache-2.0. No es un modelo de lenguaje, sino el componente de tokenización que convierte texto UTF-8 en secuencias de identificadores para modelos entrenados sobre kazajo. Su objetivo es reducir la fertilidad (tokens por palabra) frente a los tokenizadores genéricos multilingües, que fragmentan agresivamente el cirílico kazajo.

La versión v2 es la sucesora mejorada de PiotrSty/HIP-kazakh-64k y se entrena sobre una mezcla equilibrada de datos abiertos en kazajo (132.730.992 caracteres, 108.563 documentos). Frente al mejor resultado previo del benchmark, kk-bpe-32k, reduce el número de tokens un 13,85% en la validación de Abzalbek89/corpus_clean y un 25,60% en el conjunto de test reservado de PiotrSty/kazakh-open-corpus. Frente a o200k_base (el tokenizador de la familia GPT-4o/5) la reducción alcanza el 44,3% y el 50,0% respectivamente.

Es relevante ahora porque la tokenización sigue siendo el cuello de botella de coste y contexto para lenguas de bajos recursos: con una fertilidad de 1,2815 frente a 2,5621 del tokenizador de OpenAI, el mismo texto kazajo ocupa aproximadamente la mitad de tokens, lo que se traduce directamente en menor coste por petición y mayor contenido útil dentro de una ventana de contexto fija. El repositorio incluye scripts reproducibles (train.py, benchmark.py) y resultados en JSON con intervalos de confianza bootstrap.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador ByteLevel BPE (no es un modelo neuronal; no dispone de arquitectura transformer) |
| Parametros totales | No disponible (no aplica; se trata de un tokenizador con vocabulario de 64.000 entradas: 256 simbolos de byte + 63.744 fusiones) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica a un tokenizador) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | kazajo (kk) y ingles (en); cobertura completa de todos los bytes UTF-8 |
| Licencia | Apache-2.0 |
| Formato de pesos | tokenizer.json y tokenizer_config.json (formato de la libreria Hugging Face tokenizers) |

## Arquitectura y entrenamiento

El tokenizador emplea ByteLevel BPE con un vocabulario de 64.000 entradas: 256 símbolos de byte que cubren el alfabeto ByteLevel completo y 63.744 fusiones aprendidas. La configuración fija min_frequency=2, no define tokens especiales, usa initial_alphabet=ByteLevel.alphabet() y no aplica normalizador. El pre-tokenizador es idéntico al de v1: una división con la expresión regular (?m:.{1,16384}) seguida de ByteLevel con add_prefix_space=False y use_regex=False, lo que garantiza que la tokenización sea determinísticamente reversible sobre bytes UTF-8 sin pérdida.

El entrenamiento se realizó sobre 132.730.992 caracteres y 108.563 documentos de datos abiertos en kazajo, sin tocar los splits de test y validación. Las fuentes son Abzalbek89/corpus_clean (split train, 9 shards parquet muestreados de forma uniforme a unos 5,56 M de caracteres por shard, 50.067.005 caracteres y 32.152 documentos, Apache-2.0) y PiotrSty/kazakh-open-corpus (split train, estratificado sobre 50 fuentes, con las fuentes legales limitadas a 10 M de caracteres, 82.663.987 caracteres y 76.411 documentos, con licencias abiertas por registro). El ajuste del BPE tardó 850 segundos en 12 núcleos de CPU. El procedimiento completo está documentado en train.py.

## Capacidades

- Codificación y decodificación sin pérdida de texto UTF-8, verificada con 0 documentos con pérdida en todos los corpus del benchmark y en 8/8 casos límite (bytes NUL y de control, alfabeto cirílico kazajo, emoji con ZWJ y banderas, U+07FF, U+40000, U+100000, espacios en blanco y saltos de línea).
- Segmentación eficiente de kazajo escrito en cirílico, con fertilidad de 1,2815 tokens por palabra en el test de PiotrSty/kazakh-open-corpus.
- Cobertura del alfabeto ByteLevel completo: 0 símbolos de byte ausentes, lo que permite codificar cualquier secuencia UTF-8 arbitraria sin tokens desconocidos.
- Uso en inglés con calidad inferior a la especializada pero mejor que las alternativas kazajas evaluadas: fertilidad de 1,7601 en WikiText-103 raw test frente a 2,2888 de kk-bpe-32k y 1,1901 de o200k_base.
- Integración con la librería tokenizers de Hugging Face mediante Tokenizer.from_file("tokenizer.json").
- No soporta tool calling, function calling, razonamiento multi-paso ni generación de texto: no es un modelo generativo.

## Casos de uso

- Entrenamiento de modelos de lenguaje en kazajo: usar el tokenizador como capa de entrada reduce la longitud de las secuencias un 25,6% frente a kk-bpe-32k en el corpus de test, lo que permite entrenar con la misma ventana de contexto sobre más contenido real o reducir la ventana necesaria.
- Reducción de coste en APIs de inferencia: al ocupar aproximadamente la mitad de tokens que o200k_base para el mismo texto kazajo (96,44 frente a 192,81 tokens por 1.000 bytes), el coste por petición en servicios facturados por token cae en la misma proporción.
- Sistemas de búsqueda y recuperación (RAG) sobre documentos en kazajo: la menor fertilidad permite indexar más documentos en el mismo espacio de vectores dispersos o dentro de la ventana del modelo generador, y la reversibilidad byte a byte garantiza que los pasajes recuperados se reconstruyan exactamente.
- Procesamiento de corpus y estadísticas léxicas: con 10,369 bytes por token de media y 0 documentos con pérdida, es adecuado para pipelines de conteo, deduplicación y análisis de frecuencia sobre corpus kazajos a gran escala.
- Preprocesado de voz a texto para kazajo: los transcripts de ASR en cirílico se tokenizan con menos fragmentación, lo que reduce la longitud de las secuencias de entrenamiento de modelos de corrección o resumen posteriores.
- Clasificación de texto y moderación de contenido en kazajo: al reducir la longitud de entrada, los clasificadores basados en transformers caben en ventanas más cortas y con menor latencia, manteniendo el texto íntegro gracias a la codificación sin pérdida.
- Reproducibilidad de investigación: el repositorio publica train.py, benchmark.py, benchmark_results.json y benchmark_report.md con commits fijados de los corpus y del tokenizador base, lo que permite replicar exactamente las métricas publicadas.

## Benchmarks y rendimiento

Conjunto de test reservado de PiotrSty/kazakh-open-corpus (6.853 documentos, 24,99 MB, 1,88 M palabras):

| Tokenizador | Tokens | Fertilidad (IC 95%) | Tokens/1k bytes | Bytes/token | Documentos con pérdida |
|---|---:|---:|---:|---:|---:|
| HIP-kazakh-64k-v2 | 2.410.130 | 1,2815 [1,2307; 1,3330] | 96,44 | 10,369 | 0 |
| kk-bpe-32k (referencia previa) | 3.239.397 | 1,7224 [1,6767; 1,7777] | 129,63 | 7,715 | 0 |
| o200k_base (GPT-4o/5) | 4.818.515 | 2,5621 [2,5132; 2,6085] | 192,81 | 5,186 | 0 |

Validación de Abzalbek89/corpus_clean (15.177 documentos, 42,14 MB, 2,97 M palabras):

| Tokenizador | Tokens | Fertilidad (IC 95%) | Tokens/1k bytes | Bytes/token | Documentos con pérdida |
|---|---:|---:|---:|---:|---:|
| HIP-kazakh-64k-v2 | 4.291.448 | 1,4468 [1,4309; 1,4650] | 101,84 | 9,820 | 0 |
| kk-bpe-32k (referencia previa) | 4.981.192 | 1,6793 [1,6652; 1,6944] | 118,20 | 8,460 | 0 |
| o200k_base (GPT-4o/5) | 7.707.849 | 2,5986 [2,5833; 2,6143] | 182,91 | 5,467 | 0 |

WikiText-103 raw test, contexto en inglés (2.891 líneas no vacías):

| Tokenizador | Tokens | Fertilidad en inglés (IC 95%) | Tokens/1k bytes | Bytes/token |
|---|---:|---:|---:|---:|
| HIP-kazakh-64k-v2 | 424.557 | 1,7601 [1,7530; 1,7676] | 329,71 | 3,033 |
| kk-bpe-32k | 552.089 | 2,2888 [2,2813; 2,2974] | 428,76 | 2,332 |
| o200k_base | 287.070 | 1,1901 [1,1859; 1,1950] | 222,94 | 4,486 |

Reducción de tokens frente a kk-bpe-32k: −13,85% en la validación de Abzalbek89/corpus_clean (ratio 0,8615, IC 95% 0,8577–0,8661) y −25,60% en el test de PiotrSty/kazakh-open-corpus (ratio 0,7440, IC 95% 0,7296–0,7580). Frente a o200k_base: −44,3% y −50,0% respectivamente. Para referencia, la fertilidad en inglés de la versión v1 era 1,0911.

## Requisitos de hardware

- VRAM: no disponible; el artefacto es un tokenizer.json de vocabulario 64.000 y no requiere GPU. La carga en memoria es de unos pocos megabytes, acorde al tamaño del fichero de vocabulario.
- GPU recomendadas: no aplica; se ejecuta en CPU.
- Cabe en cualquier equipo: el ajuste del BPE tardó 850 segundos en 12 núcleos de CPU, y la inferencia de tokenización es una operación de CPU sin requisitos de memoria significativos.
- Despliegue: librería tokenizers de Hugging Face (Tokenizer.from_file), con carga directa del tokenizer.json; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible; el autor no publica mediciones de velocidad de codificación, solo tiempos de entrenamiento (850 s en 12 núcleos de CPU).

## Comparativa con modelos similares

| Tokenizador | Tipo | Vocabulario | Idiomas | Licencia | Fertilidad kazaja (validación corpus_clean) | Fertilidad kazaja (test kazakh-open-corpus) | Disponibilidad |
|---|---|---|---|---|---|---|---|
| HIP-kazakh-64k-v2 | ByteLevel BPE | 64.000 | kk, en | Apache-2.0 | 1,4468 | 1,2815 | Hugging Face (PiotrSty) |
| HIP-kazakh-64k (v1) | ByteLevel BPE | 64.000 | kk, en | Apache-2.0 | No disponible | No disponible | Hugging Face (PiotrSty) |
| kk-bpe-32k | BPE | 32.000 | kk | No disponible en esta ficha | 1,6793 | 1,7224 | Hugging Face (Abzalbek89) |
| o200k_base | BPE | 200.000 aprox. | multilingüe | No disponible en esta ficha | 2,5986 | 2,5621 | Distribuido con la familia GPT-4o/5 |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes. Su uso se limita a codificar y decodificar texto.
- El rendimiento en inglés es notablemente peor que el de v1 (fertilidad 1,7601 frente a 1,0911) y que el de o200k_base (1,1901). Para cargas de trabajo mixtas con predominio de inglés, v2 puede no ser la mejor opción.
- Solo está optimizado para kazajo y, de forma secundaria, inglés; no se han publicado evaluaciones en otras lenguas túrquicas ni en ruso, pese a la prominencia del ruso en la región.
- No define tokens especiales (BOS, EOS, PAD, máscara de relleno): cualquier pipeline que los necesite debe añadirlos y reentrenar o reconfigurar el vocabulario, lo que invalida la compatibilidad con modelos preentrenados sobre este tokenizador.
- El pre-tokenizador divide con (?m:.{1,16384}), lo que introduce dependencia de los límites de fragmento en secuencias muy largas; el comportamiento en documentos de más de 16.384 caracteres sin espacios no está validado en la información disponible.
- Las métricas publicadas provienen del propio autor del tokenizador y de su script de benchmark; no se han encontrado evaluaciones independientes.
- Aunque la licencia Apache-2.0 permite uso comercial, las fuentes de entrenamiento son de "licencias abiertas por registro" en PiotrSty/kazakh-open-corpus, sin un listado desglosado por registro en la información disponible; conviene auditar las obligaciones de atribución de las fuentes subyacentes antes de un uso comercial a gran escala.
- El repositorio registra 0 descargas y 0 "likes" en el momento de la consulta, por lo que no existe validación de la comunidad sobre su comportamiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/PiotrSty/HIP-kazakh-64k-v2
- Versión anterior: https://huggingface.co/PiotrSty/HIP-kazakh-64k
- Corpus de entrenamiento y test: PiotrSty/kazakh-open-corpus (commit c5f7b8f8)
- Corpus de validación: Abzalbek89/corpus_clean (commit ef295ff9) y Abzalbek89/kk-tokenizer-bpe-32k (commit a75d8c67)
- DOI: doi:10.57967/hf/12894
- Ficheros incluidos en el repositorio: tokenizer.json (SHA-256 9f288acc929cb61bf338db2d448486651e5817b0e16dd526079328350e72c62f), tokenizer_config.json, benchmark_report.md, benchmark_results.json, benchmark.py, train.py, LICENSE
