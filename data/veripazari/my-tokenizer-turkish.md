# veripazari/my-tokenizer-turkish

## Resumen

`veripazari/my-tokenizer-turkish` no es un modelo de lenguaje, sino un tokenizador byte-level BPE entrenado especificamente para turco sobre un corpus de texto plano extraido de Wikipedia en turco. Lo desarrolla originalmente bilalabic y lo archiva y redistribuye VeriPazarı, una plataforma turca de datos, bajo licencia MIT. Su relevancia no esta en generar texto, sino en servir como componente de preprocesado para cualquier pipeline de NLP en turco que prefiera un vocabulario subword compacto frente a alternativas a nivel de caracter.

El tokenizador emplea un vocabulario de 32.768 tokens, pre-tokenizacion y decodificador ByteLevel, y tokens especiales `<unk>`, `<pad>`, `<bos>` y `<eos>`. Al ser byte-level, es robusto frente a puntuacion, simbolos y secuencias de caracteres no vistas durante el entrenamiento, lo que resulta especialmente util en una lengua aglutinante y con morfologia rica como el turco, donde la segmentacion subword reduce el numero de tokens por palabra frente a enfoques caracter a caracter.

El repositorio ocupa 3,0 GB, un tamano desproporcionado para un tokenizador (cuyos artefactos `tokenizer.json` y `tokenizer_config.json` pesan kilobytes), lo que sugiere que el corpus de entrenamiento en `.txt` se almacena junto a los ficheros del tokenizador. No se ha publicado pipeline, numero de descargas ni likes, y no hay informacion sobre benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE (no es un modelo neuronal) |
| Parametros totales | no disponible (no aplica: no es un modelo de lenguaje) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (no aplica a un tokenizador) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | `tokenizer.json`, `tokenizer_config.json` (formato Hugging Face `tokenizers`) |

## Arquitectura y entrenamiento

Se trata de un tokenizador BPE (Byte Pair Encoding) a nivel de byte, construido con la libreria `tokenizers` de Hugging Face. La pre-tokenizacion y el decodificador son ByteLevel, lo que garantiza cobertura completa de cualquier cadena de bytes UTF-8 y evita tokens de desconocido para caracteres fuera del vocabulario. El vocabulario resultante tiene 32.768 entradas y define cuatro tokens especiales: `<unk>`, `<pad>`, `<bos>` y `<eos>`.

El corpus de entrenamiento es un fichero de texto plano UTF-8 con contenido de Wikipedia en turco, almacenado en el mismo repositorio para permitir la inspeccion y reproduccion del entrenamiento. No se especifica el numero de tokens, el tamano exacto del corpus ni la composicion detallada del dataset. No hay RLHF, DPO ni innovaciones de decodificacion, ya que el artefacto no es un modelo generativo.

## Capacidades

- Segmentacion de texto turco en subpalabras mediante BPE byte-level.
- Carga directa con `AutoTokenizer` o `PreTrainedTokenizerFast` de la libreria `transformers`.
- Codificacion y decodificacion reversibles al nivel de byte, sin perdida de informacion en caracteres no vistos.
- Manejo robusto de puntuacion, simbolos y secuencias arbitrarias de caracteres.
- Definicion de tokens especiales (`<unk>`, `<pad>`, `<bos>`, `<eos>`) para tareas supervisadas.
- No soporta tool calling, agentes, vision, audio ni razonamiento multi-paso: no es un modelo de lenguaje.

## Casos de uso

- Preprocesado de corpus turcos para entrenamiento de modelos de lenguaje: el tokenizador convierte texto de Wikipedia u otras fuentes en secuencias de IDs subword listas para un transformer, con un vocabulario de 32.768 entradas que equilibra compacidad y cobertura.
- Analisis morfologico y stemming ligero en turco: al ser una lengua aglutinante, la segmentacion BPE separa raices y sufijos de forma consistente, lo que ayuda en tareas de etiquetado morfologico y busqueda lexica.
- Construccion de pipelines de clasificacion de texto en turco (sentimiento, temas, spam): sirve como capa de tokenizacion para modelos encoder como BERT turco o clasificadores propios.
- Sistemas de busqueda y recuperacion de informacion en turco: la tokenizacion subword permite indexar y emparejar terminos con variantes morfologicas sin normalizacion manual extensa.
- Prototipado de modelos de lenguaje pequenos desde cero en turco: util para experimentos academicos o de investigacion que necesiten un tokenizador ligero y reproducible con el corpus incluido.
- Traduccion automatica y sistemas multilingues con turco como lengua de origen o destino: se puede integrar como tokenizador especifico de la rama turca en arquitecturas encoder-decoder.
- Normalizacion y limpieza de texto para TTS o ASR en turco: la robustez byte-level evita fallos ante caracteres especiales (ç, ğ, ı, ö, ş, ü) y simbolos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el tokenizador se ejecuta en CPU y los artefactos (`tokenizer.json`, `tokenizer_config.json`) ocupan kilobytes.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier consumer GPU: si, aunque no es necesario; funciona en CPU en cualquier maquina.
- Opciones de despliegue: carga via `transformers` (`AutoTokenizer`, `PreTrainedTokenizerFast`) o directamente con la libreria `tokenizers`; integrable en cualquier pipeline de NLP, servidor de inferencia o preprocesado por lotes.
- Latencia y throughput: no disponibles de forma oficial; al ser BPE byte-level en CPU, el coste por documento es de orden de microsegundos a milisegundos segun longitud, sin necesidad de aceleracion hardware.
- Nota: el repositorio de 3,0 GB incluye el corpus de entrenamiento; para uso en produccion basta con descargar los ficheros del tokenizador, no el corpus completo.

## Comparativa con modelos similares

| Tokenizador | Tipo | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| veripazari/my-tokenizer-turkish | Byte-level BPE | 32.768 | Turco | MIT | Hugging Face |
| bilalabic/my-tokenizer-turkish (original) | Byte-level BPE | 32.768 | Turco | MIT | Hugging Face |
| Tokenizadores multilingues de modelos como XLM-R o mBERT | SentencePiece / BPE | 250.000 aprox. (XLM-R) | Multilingue | MIT / Apache 2.0 segun modelo | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos tokenizadores en la informacion proporcionada; la comparacion se limita a parametros estructurales y licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no responde a prompts; solo tokeniza.
- La calidad del vocabulario depende del corpus de entrenamiento (Wikipedia en turco), por lo que puede estar sesgado hacia el registro enciclopedico y cubrir peor jerga, dialectos o texto tecnico especializado.
- Entrenado exclusivamente para turco; su rendimiento en otros idiomas es debil o inexistente.
- El repositorio incluye el corpus de entrenamiento en texto plano (de ahi los 3,0 GB), lo que puede plantear consideraciones de derechos sobre el contenido de Wikipedia y de espacio en disco si se descarga completo.
- La model card original esta en turco y ha sido traducida por VeriPazarı; conviene verificar el repositorio original de bilalabic para la version canonica.
- Aunque la licencia es MIT, el uso comercial debe revisarse tambien respecto a la licencia del corpus de Wikipedia subyacente (CC BY-SA en la mayoria de casos).
- No hay informacion publicada sobre descargas, likes ni validacion externa, por lo que su adopcion en produccion requiere evaluacion propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/veripazari/my-tokenizer-turkish
- Repositorio original de bilalabic: https://huggingface.co/bilalabic/my-tokenizer-turkish
- Plataforma VeriPazarı: https://veripazari.com.tr
- Libreria `tokenizers` de Hugging Face: https://github.com/huggingface/tokenizers
- Documentacion de `AutoTokenizer`: https://huggingface.co/docs/transformers/main_classes/tokenizer
