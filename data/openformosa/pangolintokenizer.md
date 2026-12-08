# OpenFormosa/PangolinTokenizer

## Resumen

PangolinTokenizer es un tokenizador de tipo byte-level BPE desarrollado por OpenFormosa, orientado especificamente a texto en chino tradicional, variantes linguisticas de Taiwan y contenido multilingue con transcripciones ricas. No es un modelo de lenguaje generativo, sino el componente de tokenizacion que acompana a la familia de modelos OpenFormosa y que define como se segmenta el texto antes de entrar en la red neuronal. Su relevancia practica radica en que el tratamiento del chino tradicional y de sistemas de escritura auxiliares taiwaneses (zhuyin, tailo) suele estar infrarepresentado en los tokenizadores de proposito general, lo que encarece y degrada la representacion de ese texto.

La revision actual incorpora los tokens de control requeridos por Open Formosa como tokens especiales, manteniendo un vocabulario BPE base de 114.688 entradas y una longitud efectiva de 114.822 al sumar los tokens anadidos. Declara 157 tokens especiales obligatorios, todos codificables como IDs unicos, y metadatos de longitud maxima de modelo de 131.072 tokens. No requiere `trust_remote_code`, lo que simplifica su integracion en pipelines estandar de Hugging Face Transformers.

El tokenizador esta pensado para acompanar a modelos que procesan texto con formato de control estructurado, salidas de OCR y transcripciones, e incluye explicitamente la ausencia de rangos de tokens para codecs de audio discretos y para marcas temporales densas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE (no es un modelo neuronal) |
| Parametros totales | no disponible (no aplica a un tokenizador) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | 131.072 tokens (metadatos de longitud maxima del modelo) |
| Tipos de cuantizacion | no disponible (no aplica a un tokenizador) |
| Idiomas soportados | no disponible como lista cerrada; orientado a chino tradicional, texto de Taiwan y multilingue |
| Licencia | other |
| Formato de pesos | ficheros de tokenizador de Hugging Face (vocabulario y merges BPE); no disponible el detalle exacto de ficheros |

## Arquitectura y entrenamiento

El componente es un tokenizador byte-level BPE, la variante de BPE que opera sobre la representacion en bytes del texto y evita por construccion los tokens fuera de vocabulario. El vocabulario BPE base tiene 114.688 entradas y, tras anadir los tokens especiales de control, la longitud efectiva del tokenizador es de 114.822. La model card no detalla el corpus de entrenamiento del tokenizador, el numero de documentos ni la composicion del dataset; esa informacion figura como no disponible.

La innovacion destacable de esta revision es la incorporacion de los 157 tokens especiales requeridos por Open Formosa, verificados como codificables en IDs unicos, junto con los tokens especiales estandar `<unk>`, `<s>`, `</s>` y `<pad>`. La model card indica explicitamente que no se incluyen rangos de tokens para codecs de audio discretos ni para marcas temporales densas, lo que acota el tipo de modalidades que el tokenizador cubre.

## Capacidades

- Segmentacion de texto en chino tradicional con cobertura de variantes de Taiwan.
- Soporte de notacion zhuyin (simbolos como ㄅㄆㄇ) y de romanizacion tailo (por ejemplo, Tâi-uân) dentro del mismo vocabulario.
- Tratamiento de texto multilingue y de transcripciones ricas.
- Manejo de texto derivado de OCR y de formatos de control genericos.
- Codificacion de 157 tokens especiales de control de Open Formosa como IDs unicos, apto para prompts con etiquetas de rol como `<|system|>`.
- Tokens especiales estandar de secuencia: `<unk>`, `<s>`, `</s>`, `<pad>`.
- Carga sin `trust_remote_code`, compatible con `AutoTokenizer` de Transformers.
- No cubre audio ni marcas temporales: no incluye rangos de tokens para codecs de audio ni para timestamps densos.

## Casos de uso

- Procesamiento de texto en chino tradicional para Taiwan: el tokenizador segmenta de forma nativa caracteres y variantes locales, lo que reduce el numero de tokens por palabra frente a vocabularios centrados en chino simplificado y abarata la inferencia en ese dominio.
- Normalizacion de transcripciones con notacion fonetica: permite tokenizar de forma coherente mezclas de caracteres, zhuyin y tailo en un mismo documento, util en corpus linguisticos y materiales educativos taiwaneses.
- Pipelines de OCR con texto posterior: al contemplar texto de estilo OCR y formatos de control, sirve como capa de tokenizacion en flujos que extraen texto de imagenes y lo envian a un modelo de lenguaje.
- Integracion con modelos de la familia OpenFormosa: al incluir los 157 tokens especiales requeridos y codificarlos como IDs unicos, es el tokenizador adecuado para prompts con estructura de roles y delimitadores propios de esos modelos.
- Preprocesado de corpus multilingues para entrenamiento o evaluacion: su tamano de vocabulario de 114.688 entradas y la cobertura multilingue permiten usarlo como tokenizador de referencia en experimentos comparativos.
- Construccion de conjuntos de datos con formato de control: los tokens especiales estandar y los de Open Formosa facilitan serializar conversaciones y campos estructurados sin colisiones con texto natural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un tokenizador y no de un modelo de lenguaje, las metricas habituales (MMLU, HumanEval, GSM8K) no aplican directamente; la model card no aporta tasas de compresion de tokens ni comparaciones de fertilidad con otros tokenizadores.

## Requisitos de hardware

- Un tokenizador no requiere VRAM ni GPU: la codificacion y decodificacion se ejecutan en CPU.
- El coste en memoria es el del vocabulario y las tablas de merges, del orden de unos pocos megabytes para 114.822 entradas; no disponible la cifra exacta.
- Se puede ejecutar en cualquier maquina capaz de correr Python y la libreria Transformers, incluidos portatiles sin GPU.
- Despliegue mediante `AutoTokenizer` de Transformers; no requiere `trust_remote_code`.
- La latencia depende del volumen de texto y del backend, no del tokenizador en si; no se han publicado cifras de throughput.
- El coste real de hardware recae en el modelo que consuma estos tokens, no en el tokenizador.

## Comparativa con modelos similares

| Tokenizador | Tipo | Vocabulario | Contexto declarado | Tokens especiales | Licencia |
|---|---|---|---|---|---|
| OpenFormosa/PangolinTokenizer | byte-level BPE | 114.688 base / 114.822 efectivo | 131.072 | 157 de Open Formosa + estandar | other |
| Tokenizadores BPE de proposito general (p. ej. familia GPT-2/Llama) | BPE / byte-level BPE | variable segun modelo | variable | variable | variable |
| Tokenizadores centrados en chino simplificado | BPE | variable | variable | variable | variable |

No se dispone en la informacion proporcionada de datos cuantitativos de otros tokenizadores para una comparacion de fertilidad o cobertura; las filas alternativas se indican de forma generica y sus valores figuran como no disponibles.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni razona; solo segmenta y reconstruye cadenas.
- La licencia es "other" y la model card no detalla condiciones; es necesario revisar los terminos de Open Formosa antes de un uso comercial.
- La model card no especifica la lista cerrada de idiomas soportados ni el corpus de entrenamiento, lo que dificulta evaluar su cobertura real fuera del chino tradicional y el multilingue generico.
- No incluye rangos de tokens para codecs de audio ni para marcas temporales densas, por lo que no es adecuado para modelos de audio o de marcas de tiempo.
- El ejemplo de uso de la model card referencia el identificador `voidful/PangolinTokenizer`, distinto del ID de este repositorio; conviene verificar cual cargar en produccion.
- Cualquier sesgo o limitacion linguistica del vocabulario (por ejemplo, menor eficiencia en chino simplificado u otras lenguas) no esta cuantificada en la informacion disponible.
- Al ser un componente de tokenizacion, los riesgos de alucinacion dependen del modelo que lo utilice, no del tokenizador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OpenFormosa/PangolinTokenizer
- Agradecimientos de Open Formosa: https://openformosa.com/community/#thanks
