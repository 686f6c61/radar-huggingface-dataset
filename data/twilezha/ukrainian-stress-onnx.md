# twilezha/ukrainian-stress-onnx

## Resumen

Ukrainian stress front end in ONNX es un paquete de modelos ONNX que implementa el front end de texto de una tubería de síntesis de voz (TTS) en ucraniano: tokenización, expansión de tokens multi-palabra, etiquetado gramatical (POS y rasgos) y asignación de acento léxico. No es un modelo entrenado desde cero, sino un conjunto de conversiones a ONNX de modelos existentes (Stanza 1.14.0 para el procesamiento lingüístico y ukrainian-accentor 0.1.1 para el respaldo neuronal de acentuación), empaquetadas junto con sus tablas y diccionarios para poder ejecutarse sin Python ni PyTorch, únicamente con cualquier runtime de ONNX.

El paquete resuelve un problema muy concreto en el preprocesado de TTS para ucraniano: determinar la sílaba tónica de cada palabra, algo crítico para la prosodia, y hacerlo con un diccionario (marisa-trie) más una red neuronal de respaldo para palabras fuera de vocabulario. Está pensado para integrarse en aplicaciones que necesitan un front end ligero y portable, como la función de audiolibros de Book Translator, que descarga estos archivos bajo demanda.

El repositorio ocupa aproximadamente 0,2 GB, se distribuye con licencia dual Apache-2.0 y MIT según el componente, y está etiquetado como `text-to-speech` en el Hub. No se dispone de información sobre arquitectura de los grafos más allá de su origen (Stanza y accentor), ni sobre parámetros totales o longitud de contexto, por lo que esos datos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafos ONNX convertidos desde Stanza 1.14.0 (tokenizador, MWT, POS/tagger con charLM) y ukrainian-accentor 0.1.1 (red de acentuación); diccionario marisa-trie |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos ONNX sin indicar cuantización) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Apache-2.0 y MIT (dual por componente; textos en `LICENSES/`) |
| Formato de pesos | ONNX (`.onnx`), tablas JSON (`stanza.json`, `accentor.json`) y diccionario marisa-trie (`stress.trie`) |

## Arquitectura y entrenamiento

El paquete no entrena ningún modelo nuevo: cada archivo es una conversión a ONNX de un modelo publicado, con su licencia original. La cadena de procesamiento se compone de: `tokenize.onnx` (división de frases y tokens, de Stanza 1.14.0 `tokenize` iu), `mwt_encoder.onnx` y `mwt_decoder.onnx` (expansión de tokens multi-palabra, Stanza `mwt` iu), `pos.onnx` (etiquetador POS y de rasgos, con vectores de palabra y modelos de lenguaje de caracteres `iu_charlm`, `pretrain` conll17 y `forward_charlm`/`backward_charlm` conll17), y `stanza.json` con los vocabularios y tablas que leen los grafos Stanza.

Para el acento léxico se emplean dos mecanismos: `stress.trie`, un diccionario en formato marisa-trie procedente de ukrainian-word-stress 1.1.1 (MIT), y `accentor.onnx` junto con `accentor.json`, una red neuronal de respaldo para palabras ausentes del diccionario, convertida desde ukrainian-accentor 0.1.1 (`accentor-lite.pt`, MIT). Los pesos Stanza solo se modificaron por conversión a ONNX. El repositorio incluye `SHA256SUMS` con las sumas de verificación de cada archivo, lo que facilita la validación de integridad en despliegues. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF/DPO, ya que el autor no los detalla y remite a los modelos originales.

## Capacidades

- Tokenización de frases y tokens en ucraniano.
- Expansión de tokens multi-palabra (MWT).
- Etiquetado gramatical: parte de la oración (POS) y rasgos morfológicos, con apoyo de vectores de palabra y modelos de lenguaje de caracteres.
- Asignación de acento léxico mediante diccionario (marisa-trie) con respaldo neuronal para palabras fuera de vocabulario.
- Ejecución sin Python ni PyTorch, con cualquier runtime de ONNX (ONNX Runtime, etc.).
- Integración como front end de texto previo al modelo acústico en una tubería TTS.
- Descarga bajo demanda para aplicaciones cliente (caso de uso declarado: función de audiolibros de Book Translator).
- No incluye generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente.

## Casos de uso

- Síntesis de voz en ucraniano: el paquete proporciona la acentuación y el etiquetado necesarios para que el modelo acústico genere prosodia correcta; se ejecuta antes de la inferencia TTS y determina la sílaba tónica de cada palabra.
- Audiolibros y lectura asistida: integración en aplicaciones de lectura que convierten texto ucraniano en audio, descargando los archivos ONNX bajo demanda para no empaquetar el front end en el binario principal.
- Procesamiento lingüístico ligero en el cliente: al ejecutarse solo con ONNX Runtime, permite tokenizar y etiquetar texto ucraniano en entornos sin Python ni PyTorch (aplicaciones de escritorio, móviles o servicios mínimos).
- Enriquecimiento de corpus y anotación: generación de anotaciones POS, rasgos morfológicos y acentuación para corpus ucranianos en pipelines de NLP.
- Verificación de pronunciación y diccionarios: uso del diccionario de acento y del respaldo neuronal para validar o completar entradas léxicas de palabras poco frecuentes.
- Preprocesado para otros modelos de voz o de lenguaje: reutilización del tokenizador y del etiquetador como etapa previa en sistemas de ASR, traducción o TTS que necesiten análisis morfológico en ucraniano.
- Despliegue reproducible con verificación de integridad: el manifiesto `SHA256SUMS` permite validar los artefactos en entornos de producción o en actualizaciones automáticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al tratarse de grafos ONNX pequeños (repositorio de 0,2 GB en total, con varios archivos), la huella en memoria es reducida, pero el autor no publica cifras.
- GPU recomendadas: no disponible; el paquete está diseñado para ejecutarse con cualquier runtime de ONNX, por lo que puede funcionar en CPU y en GPU compatibles con ONNX Runtime.
- ¿Cabe en GPU de consumo? No se especifica, pero por el tamaño del repositorio es plausible que funcione en hardware de consumo; no hay confirmación del autor.
- Opciones de despliegue: ONNX Runtime (cualquier lenguaje con bindings), integración directa en aplicaciones que carguen los `.onnx` y las tablas JSON; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| twilezha/ukrainian-stress-onnx | Front end TTS (tokenización, POS, acento) en ONNX | Ucraniano | Apache-2.0 + MIT | ONNX, JSON, marisa-trie | Hugging Face |
| stanfordnlp/stanza-uk | Pipeline Stanza original (tokenización, MWT, POS) | Ucraniano | Apache-2.0 | PyTorch | Hugging Face |
| patriotyk/ukrainian-word-stress | Diccionario de acento ucraniano | Ucraniano | MIT | marisa-trie | GitHub |
| ukrainian-accentor | Red neuronal de acentuación | Ucraniano | MIT | PyTorch (`accentor-lite.pt`) | PyPI / GitHub |

La comparativa se limita a los proyectos de origen, ya que no se dispone de información sobre otros paquetes ONNX equivalentes de front end TTS para ucraniano. La ventaja diferencial de este paquete es la portabilidad (sin Python ni PyTorch) y el empaquetado conjunto de tokenización, POS y acento con verificación de integridad.

## Limitaciones y advertencias

- Cobertura limitada al ucraniano; no soporta otros idiomas.
- No es un modelo generativo: no produce texto, código ni respuestas; su función es exclusivamente de preprocesado lingüístico y acentuación.
- La precisión del acento depende del diccionario y del respaldo neuronal; para palabras fuera de vocabulario, la red de respaldo puede producir acentuaciones incorrectas, y no se publican métricas de error.
- No se dispone de información sobre sesgos, alucinación o robustez ante dominios específicos (nombres propios, neologismos, jerga).
- Licencia dual por componente (Apache-2.0 para Stanza, MIT para el diccionario y accentor); es necesario revisar `LICENSES/` antes de uso comercial y respetar las condiciones de cada archivo.
- Al ser una conversión de modelos existentes, las limitaciones de los originales (Stanza 1.14.0 y ukrainian-accentor 0.1.1) se heredan.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se especifican requisitos de versión de ONNX Runtime ni compatibilidad con cuantizaciones; conviene validar los grafos en el runtime objetivo antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/twilezha/ukrainian-stress-onnx
- Licencias del repositorio: https://huggingface.co/twilezha/ukrainian-stress-onnx/tree/main/LICENSES
- Stanza (modelo original): https://huggingface.co/stanfordnlp/stanza-uk
- ukrainian-word-stress: https://github.com/patriotyk/ukrainian-word-stress
- ukrainian-accentor: no disponible en la información proporcionada (referenciado como paquete 0.1.1)
