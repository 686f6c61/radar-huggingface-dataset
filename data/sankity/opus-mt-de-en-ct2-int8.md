# sankity/opus-mt-de-en-ct2-int8

## Resumen

`opus-mt-de-en-ct2-int8` es una conversión a formato CTranslate2 con cuantización int8 del modelo de traducción alemán-inglés `Helsinki-NLP/opus-mt-de-en`, desarrollado por el grupo de investigación OPUS-MT de la Universidad de Helsinki. No se trata de un modelo nuevo, sino de un artefacto derivado de los mismos pesos originales, optimizado para inferencia en CPU mediante CTranslate2.

El modelo resuelve la tarea de traducción automática de alemán a inglés con una arquitectura `transformer-align` y tokenización SentencePiece. Su relevancia práctica radica en que el formato int8 reduce el tamaño del checkpoint a unos 76 MB (0,1 GB en el repositorio), lo que permite desplegarlo en entornos con recursos limitados, sin GPU, con latencias de decenas de milisegundos por frase.

La conversión se realizó con `ct2-transformers-converter` de CTranslate2 4.9.4, cuantizando a int8 y copiando los ficheros de vocabulario y tokenizadores (`source.spm`, `target.spm`, `vocab.json`). El autor documenta los hashes SHA256 de cada fichero y una validación sobre cinco frases con una media de 47,2 ms por frase en CPU con cuatro hilos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer-align (OPUS-MT) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (CTranslate2) |
| Idiomas soportados | aleman a ingles (DE→EN) |
| Licencia | Apache-2.0 (la model card original tambien menciona CC BY 4.0; discrepancia documentada por el autor) |
| Formato de pesos | CTranslate2 (`model.bin`), con SentencePiece (`source.spm`, `target.spm`) y `vocab.json` |

## Arquitectura y entrenamiento

El modelo subyacente es `Helsinki-NLP/opus-mt-de-en`, un transformer de tipo `transformer-align` entrenado por el proyecto OPUS-MT de la Universidad de Helsinki sobre corpus paralelos del proyecto OPUS. La tokenización utiliza SentencePiece con vocabularios separados de origen y destino. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO.

La conversión a CTranslate2 introduce cuantización int8 sobre los pesos, lo que reduce el tamaño del modelo a aproximadamente 76 MB (`model.bin` de 75.979.635 bytes) y acelera la inferencia en CPU. El autor especifica la fuente exacta (`opus-2020-02-26.zip`), la herramienta de conversión y los hashes SHA256 de todos los ficheros, lo que facilita la reproducibilidad y la verificación de integridad.

## Capacidades

- Traducción automática de alemán a inglés, tanto de frases sueltas como de párrafos.
- Inferencia en CPU con CTranslate2, sin necesidad de GPU.
- Tokenización SentencePiece integrada mediante `source.spm` y `target.spm`.
- Uso con beam search configurable (la validación documentada emplea beam 1).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo más allá del par DE→EN.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Traducción de documentación técnica en alemán a inglés: el modelo procesa párrafos con SentencePiece y puede integrarse en pipelines de preprocesado para normalizar contenido antes de indexarlo o publicarlo.
- Localización de sitios web y aplicaciones: al ser un modelo ligero (76 MB en int8) y ejecutable en CPU, es adecuado para traducir cadenas de interfaz o contenido dinámico en entornos con recursos limitados.
- Traducción de correos y comunicaciones internas: la latencia media de 47,2 ms por frase en CPU permite procesar mensajes en tiempo real dentro de flujos de atención al cliente o herramientas internas.
- Preprocesado en pipelines de datos multilingües: puede usarse para traducir corpus alemanes a inglés antes de entrenar o evaluar otros modelos, reduciendo la dependencia de APIs externas.
- Traducción en dispositivos edge o contenedores pequeños: el tamaño reducido y la ausencia de requisitos de GPU facilitan el despliegue en Raspberry Pi, contenedores Docker ligeros o funciones serverless.
- Evaluación comparativa de traducción automática: al ser un artefacto reproducible con hashes verificables, sirve como baseline en experimentos de traducción DE→EN con cuantización int8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (BLEU, MMLU, HumanEval, GSM8K ni similares) en la información disponible. El autor solo documenta una validación cualitativa y de latencia sobre cinco frases:

| Metrica | Valor |
|---|---|
| Frases evaluadas | 5 frases DE→EN |
| Entorno | CPU, 4 hilos, beam 1 |
| Latencia media | 47,2 ms por frase |
| Latencia p95 | 52,2 ms por frase |
| Ejemplo | `Guten Morgen, wie geht es Ihnen heute?` → `Good morning, how are you today?` |

## Requisitos de hardware

- VRAM estimada: no aplica en inferencia CPU; el modelo ocupa aproximadamente 76 MB en disco en formato int8.
- GPU recomendadas: no se especifican; CTranslate2 puede ejecutarse en CPU y, opcionalmente, en GPU, pero el autor solo documenta validación en CPU.
- Cabe en cualquier GPU consumer y en CPU convencional; el tamaño de 76 MB permite ejecutarlo en dispositivos con poca memoria.
- Opciones de despliegue: CTranslate2 (formato nativo del artefacto). No se documenta compatibilidad directa con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `model.bin` de CTranslate2 es específico.
- Latencia y throughput: 47,2 ms de media por frase en CPU con 4 hilos y beam 1 (p95 de 52,2 ms), según la validación del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `sankity/opus-mt-de-en-ct2-int8` | no disponible | no disponible | Apache-2.0 / CC BY 4.0 (discrepancia) | CTranslate2 int8 | Conversion del checkpoint OPUS-MT DE→EN |
| `Helsinki-NLP/opus-mt-de-en` | no disponible | no disponible | Apache-2.0 (segun model card) | Transformers / safetensors | Checkpoint original sin cuantizar |
| Otros modelos OPUS-MT DE→EN | no disponible | no disponible | Apache-2.0 / CC BY 4.0 | Transformers | Variantes del proyecto OPUS-MT |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto convertido, no un modelo nuevo; hereda las limitaciones del checkpoint original `Helsinki-NLP/opus-mt-de-en`.
- Solo traduce de alemán a inglés; no soporta otros pares de idiomas ni direcciones inversas.
- No se documentan sesgos específicos, pero al ser un modelo de traducción entrenado sobre corpus OPUS puede reflejar sesgos presentes en esos datos.
- Riesgo de alucinación en traducción: como cualquier modelo neuronal, puede generar traducciones plausibles pero incorrectas en frases ambiguas o dominios especializados.
- Discrepancia de licencia: la model card original declara Apache-2.0, mientras que el proyecto OPUS-MT describe sus modelos públicos como CC BY 4.0; el autor registra la discrepancia sin resolverla. Para uso comercial conviene verificar la licencia aplicable.
- La validación se limita a cinco frases; no hay evaluación sistemática de calidad (BLEU u otras métricas).
- El formato CTranslate2 no es directamente compatible con frameworks como Transformers, vLLM o llama.cpp; requiere el runtime de CTranslate2.
- No se documenta la longitud máxima de contexto soportada.

## Enlaces

- Hugging Face: https://huggingface.co/sankity/opus-mt-de-en-ct2-int8
- Checkpoint original: https://huggingface.co/Helsinki-NLP/opus-mt-de-en
- OPUS-MT modelo fuente: https://object.pouta.csc.fi/OPUS-MT-models/de-en/opus-2020-02-26.zip
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/OPUS-MT
- CTranslate2: https://github.com/OpenNMT/CTranslate2
