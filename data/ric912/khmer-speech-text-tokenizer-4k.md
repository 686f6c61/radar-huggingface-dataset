# ric912/khmer-speech-text-tokenizer-4k

## Resumen

El Khmer speech-text tokenizer 4k es un tokenizador de subpalabras para jemer (km) basado en SentencePiece con modelo de lenguaje Unigram, desarrollado por el usuario ric912. No es un modelo de lenguaje generativo, sino un componente de segmentación de texto que convierte cadenas de jemer en identificadores enteros y viceversa. Su vocabulario de 4.000 entradas se aprendió a partir de las transcripciones de un corpus de habla leída, el Khmer ASR Cultural Dataset de Digital Divide Data, y se publica para que distintos modelos y aplicaciones compartan una misma segmentación e identificadores estables.

El tokenizador resuelve un problema concreto: la falta de una segmentación de referencia para texto jemer en el contexto de modelos de voz. El jemer no separa palabras con espacios de forma sistemática, de modo que la segmentación en subpalabras es una decisión de diseño que afecta a los identificadores que consume el modelo. Al liberar el vocabulario y los ficheros en formatos estándar (tokenizer.json, tokenizer.model y vocab.tsv), el autor facilita la reproducibilidad entre proyectos y la comparación de segmentaciones.

Es relevante porque es un componente pequeño y verificable, con comportamiento documentado de forma exhaustiva: sin normalización Unicode, con respaldo de bytes UTF-8 para caracteres fuera del vocabulario y con reversibilidad comprobada en las pruebas del autor. No obstante, su alcance es deliberadamente limitado: no es un modelo de pronunciación ni un segmentador de palabras lingüísticamente motivado, y su utilidad queda restringida a texto jemer preparado de forma similar al corpus de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SentencePiece Unigram (modelo de lenguaje de subpalabras) |
| Parametros totales | no disponible (no es un modelo neuronal; vocabulario de 4.000 entradas) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (tokenizador sin ventana de contexto) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | jemer (km) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | tokenizer.json (Hugging Face Tokenizers), tokenizer.model (SentencePiece), vocab.tsv |

## Arquitectura y entrenamiento

El tokenizador emplea el algoritmo SentencePiece Unigram, entrenado con SentencePiece 0.2.2 y un tamaño de vocabulario de 4.000 entradas. La cobertura de caracteres es 1.0, las piezas tienen como máximo 6 caracteres, los dígitos se dividen en caracteres individuales, se permiten piezas compuestas solo por espacios y el respaldo de bytes está activado. El vocabulario se organiza en cuatro tokens especiales (IDs 0-3), 256 piezas de byte (IDs 4-259), el marcador de frontera de palabra `▁` aislado (ID 260) y 3.739 piezas aprendidas (IDs 261-3999), de las cuales 3.714 son jemer, 23 son puntuación o símbolos y 2 son joiners de ancho cero (U+200C y U+200D). Un total de 156 piezas aprendidas comienzan con el marcador `▁`.

El entrenamiento se realizó sobre 108.242 frases únicas procedentes del Khmer ASR Cultural Dataset de Digital Divide Data. El texto de entrenamiento se preparó en NFC, sin espacios de ancho cero, con espacios simples y con los números escritos como palabras en jemer. No se aplica normalización Unicode, plegado de mayúsculas ni limpieza de espacios en la codificación: se antepone un `▁` al texto y cada espacio se convierte en `▁`, conservando los espacios repetidos, iniciales y finales. Los caracteres sin pieza propia se codifican como bytes UTF-8, lo que garantiza que `decode(encode(texto)) == texto` en todas las cadenas probadas por el autor, salvo las cadenas literales de tokens especiales. La innovación técnica destacable es la reversibilidad estricta y el respaldo de bytes, que evita la producción de `<unk>` en la práctica.

## Capacidades

- Segmentación de texto jemer en piezas de subpalabra con identificadores enteros estables.
- Codificación y decodificación reversibles para cualquier cadena, incluidos emojis, otros alfabetos, cadenas vacías y cadenas con solo espacios.
- Respaldo de bytes UTF-8 para caracteres fuera del vocabulario, sin generar `<unk>` en las pruebas del autor.
- Manejo de joiners de ancho cero (U+200C y U+200D) mediante piezas dedicadas.
- Conservación literal de espacios repetidos, iniciales y finales, y ausencia de normalización Unicode.
- Compatibilidad con tres rutas de carga: Hugging Face Tokenizers, Transformers y SentencePiece, con identificadores idénticos salvo en el caso de cadenas literales de tokens especiales.
- No incluye capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo más allá del jemer.

## Casos de uso

- Entrenamiento de modelos de reconocimiento automático de voz en jemer: el tokenizador proporciona los identificadores de texto de referencia para las transcripciones, de modo que el decodificador del modelo acústico y el vocabulario de texto comparten la misma segmentación. Es adecuado porque se entrenó precisamente sobre transcripciones de habla leída.
- Sistemas de síntesis de voz (TTS) en jemer: el texto de entrada se convierte en piezas e identificadores que alimentan el modelo acústico, con la ventaja de que la decodificación devuelve el texto original sin pérdidas.
- Comparación y evaluación de segmentaciones: al publicar vocab.tsv y los ficheros estándar, permite medir cómo distintas estrategias de segmentación afectan a métricas posteriores, tal como indica el propio autor en su uso previsto.
- Preprocesamiento en pipelines de datos jemer: la reversibilidad estricta y el respaldo de bytes permiten usar el tokenizador como paso de serialización de texto sin riesgo de pérdida de información en caracteres raros o símbolos.
- Integración en modelos de lenguaje de pequeño tamaño para jemer: el vocabulario de 4.000 entradas requiere una tabla de embeddings de al menos 4.000 filas, lo que resulta manejable en modelos compactos o en experimentos académicos.
- Herramientas de anotación y alineación texto-audio: los identificadores estables facilitan la alineación entre transcripciones y segmentos de audio en corpus de habla leída, al mantener una correspondencia uno a uno con el texto original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: es un tokenizador de SentencePiece con 4.000 entradas y un fichero de pesos de tamaño despreciable (el repositorio ocupa 0.0 GB).
- Se ejecuta en CPU sin problemas, con latencia de microsegundos a milisegundos por cadena en Python.
- Cabe en cualquier equipo consumer, incluidos portátiles de gama baja y dispositivos embebidos.
- Opciones de despliegue: biblioteca tokenizers de Hugging Face, Transformers (AutoTokenizer) y SentencePiece. No requiere código remoto.
- Versiones verificadas por el autor: Python 3.12.14, tokenizers 0.23.2, transformers 5.22.1 y sentencepiece 0.2.2.
- Throughput y latencia concretos: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Vocabulario | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ric912/khmer-speech-text-tokenizer-4k | SentencePiece Unigram | 4.000 | jemer | CC BY-SA 4.0 | Hugging Face |
| Tokenizadores multilingües de SentencePiece (p. ej. XLM-R) | SentencePiece Unigram/BPE | 250.000 | multilingüe | MIT | Hugging Face |
| Tokenizadores específicos de jemer en SentencePiece | SentencePiece | variable | jemer | variable | no disponible |

La comparación con tokenizadores multilingües de gran vocabulario resulta poco informativa: este tokenizador está especializado en jemer y su vocabulario es dos órdenes de magnitud menor. No se dispone de datos de benchmarks que permitan comparar la calidad de la segmentación con alternativas.

## Limitaciones y advertencias

- No es un modelo de pronunciación, un segmentador de palabras ni un tokenizador validado para texto jemer en general; sus piezas son unidades estadísticas del texto de entrenamiento y pueden dividir sílabas y palabras.
- No aplica normalización Unicode: las formas precompuestas y descompuestas del mismo carácter producen identificadores distintos, por lo que conviene normalizar el texto antes de usarlo.
- Las cadenas literales `<unk>`, `<s>`, `</s>` y `<pad>` se interpretan como tokens especiales con tokenizer.json, y la decodificación las elimina; el texto de entrenamiento no contiene el carácter `<`, pero si la entrada puede incluirlo, hay que eliminarlo o escaparlo.
- El tokenizador nunca emite `<pad>` ni añade `<s>`/`</s>`: el modelo consumidor debe gestionar el padding y los tokens de secuencia por su cuenta.
- La licencia CC BY-SA 4.0 impone atribución y compartir igual: las obras derivadas deben distribuirse bajo la misma licencia, lo que puede condicionar el uso comercial.
- El alcance lingüístico se limita al jemer y a texto preparado de forma similar al corpus (NFC, sin espacios de ancho cero, espacios simples y números escritos como palabras); otros formatos quedan fuera de la validación del autor.
- No se han publicado evaluaciones de precisión en tareas posteriores, por lo que no hay garantías sobre el impacto en el rendimiento de los modelos que lo adopten.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopción externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ric912/khmer-speech-text-tokenizer-4k
- Dataset de entrenamiento: https://huggingface.co/datasets/Digital-Divide-Data/khmer-speech-dataset
- Repositorio de SentencePiece: https://github.com/google/sentencepiece
- Biblioteca tokenizers de Hugging Face: https://github.com/huggingface/tokenizers
