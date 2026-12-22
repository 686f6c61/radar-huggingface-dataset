# sankity/opus-mt-en-pt-ct2-int8

## Resumen

`opus-mt-en-pt-ct2-int8` es un artefacto de traduccion automatica ingles-portugues derivado del checkpoint `Helsinki-NLP/opus-mt-en-ROMANCE` del proyecto OPUS-MT de la Universidad de Helsinki. No se trata de un modelo nuevo: es una conversion de los pesos originales a formato CTranslate2 con cuantizacion int8, pensada para inferencia eficiente en CPU.

El modelo emplea una arquitectura transformer encoder-decoder clasica de OPUS-MT, con tokenizacion SentencePiece y un prefijo de idioma destino (`>>pt<<`) para seleccionar el portugues dentro del checkpoint multilingue en-ROMANCE. El repositorio ocupa aproximadamente 0,1 GB y el binario `model.bin` pesa 79.567.635 bytes, lo que permite ejecutarlo en entornos con recursos muy limitados.

Su relevancia practica radica en que ofrece una alternativa ligera y de baja latencia (56,5 ms de media por frase en CPU con 4 hilos y beam 1) para traduccion EN→PT en produccion, con licencia Apache-2.0 declarada por el autor original, aunque el proyecto OPUS-MT tambien describe sus modelos publicos como CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (OPUS-MT, `transformer`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (CTranslate2) |
| Idiomas soportados | ingles como origen y portugues como destino (prefijo `>>pt<<`); el checkpoint upstream cubre varias lenguas romance |
| Licencia | Apache-2.0 (segun model card de Helsinki-NLP); OPUS-MT tambien declara CC BY 4.0 |
| Formato de pesos | CTranslate2 (`model.bin`), SentencePiece (`source.spm`, `target.spm`), `vocab.json`, `shared_vocabulary.json`, `config.json` |

## Arquitectura y entrenamiento

El modelo es un transformer seq2seq de OPUS-MT, la familia de sistemas de traduccion neuronal desarrollada por el grupo de investigacion de la Universidad de Helsinki. El checkpoint upstream `Helsinki-NLP/opus-mt-en-ROMANCE` corresponde al paquete `opus-2020-04-21.zip` y fue entrenado sobre datos del proyecto OPUS, un corpus multilingue paralelo de dominio publico. La tokenizacion se realiza con SentencePiece y el control del idioma destino se efectua mediante el prefijo `>>pt<<` insertado antes de los tokens de origen.

La conversion a CTranslate2 se realizo con `ct2-transformers-converter` (CTranslate2 4.9.4) aplicando cuantizacion int8, sin reentrenamiento ni ajuste fino. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; el modelo card no las detalla. La innovacion tecnica relevante es exclusivamente la cuantizacion int8 para CTranslate2, que reduce el tamano del binario a unos 80 MB y habilita inferencia rapida en CPU.

## Capacidades

- Traduccion automatica de texto de ingles a portugues.
- Seleccion de idioma destino mediante el prefijo `>>pt<<` (el checkpoint upstream soporta multiples lenguas romance).
- Tokenizacion SentencePiece integrada para origen y destino.
- Inferencia optimizada en CPU mediante CTranslate2 con cuantizacion int8.
- Ejecucion con beam search configurable (la validacion publicada usa beam 1).
- No dispone de tool calling, function calling, soporte de agentes, vision, audio ni modo de razonamiento.
- No se documentan capacidades multilingues adicionales mas alla de las del checkpoint upstream.

## Casos de uso

- Traduccion de documentacion tecnica EN→PT en pipelines de integracion continua: el modelo puede procesar lotes de cadenas de texto con SentencePiece y CTranslate2 en CPU, integrándose en scripts de build para generar versiones en portugues de manuales y README.
- Localizacion de interfaces y cadenas de aplicacion: con 56,5 ms de media por frase en CPU, es adecuado para traducir ficheros de recursos (JSON, YAML) en procesos batch sin depender de GPU.
- Atencion al cliente en portugues: puede traducir mensajes entrantes en ingles a portugues antes de pasarlos a un sistema de gestion de tickets, con latencia baja en entornos sin acelerador.
- Traduccion de correos y notificaciones transaccionales: el tamano reducido (0,1 GB) permite desplegarlo en contenedores pequenos o funciones serverless con memoria limitada.
- Preprocesado para analisis de sentimiento o clasificacion en portugues: se usa como paso previo para normalizar textos en ingles a portugues antes de alimentar modelos downstream entrenados en portugues.
- Traduccion de subtitulos o transcripciones en tiempo casi real: la latencia de decenas de milisegundos por frase en CPU lo hace viable para flujos donde no se requiere GPU dedicada.
- Prototipado e investigacion en traduccion neuronal de bajo coste: sirve como baseline reproducible con hashes SHA256 documentados para comparar con modelos de mayor tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (BLEU, MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica publicada es de latencia: 56,5 ms de media por frase (p95 87,5 ms) sobre 5 frases EN→PT seleccionadas, en CPU con 4 hilos y beam 1.

| Metrica | Valor | Condiciones |
|---|---|---|
| Latencia media por frase | 56,5 ms | CPU, 4 hilos, beam 1 |
| Latencia p95 | 87,5 ms | CPU, 4 hilos, beam 1 |
| Tamano del binario `model.bin` | 79.567.635 bytes | cuantizacion int8 |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en modo CPU; en GPU el binario int8 de ~80 MB requiere menos de 1 GB de VRAM, aunque no se han publicado mediciones.
- GPU recomendadas: no se especifican; el modelo esta orientado a CPU y no requiere GPU dedicada.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en CPU convencional con 4 hilos.
- Opciones de despliegue: CTranslate2 (formato nativo), con bindings de Python; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 56,5 ms de media por frase y p95 de 87,5 ms en CPU con 4 hilos y beam 1; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sankity/opus-mt-en-pt-ct2-int8` | no disponible | no disponible | 56,5 ms/frase en CPU (beam 1) | Apache-2.0 (declarada); CC BY 4.0 segun OPUS-MT | Hugging Face, 19 descargas |
| `Helsinki-NLP/opus-mt-en-ROMANCE` | no disponible | no disponible | no disponible | Apache-2.0 (declarada); CC BY 4.0 segun OPUS-MT | Hugging Face (upstream) |
| `Helsinki-NLP/opus-mt-en-pt` | no disponible | no disponible | no disponible | Apache-2.0 (declarada); CC BY 4.0 segun OPUS-MT | Hugging Face |

No se dispone de datos de parametros, contexto ni benchmarks de los modelos comparables en la informacion proporcionada. La diferencia principal del artefacto es la conversion a CTranslate2 int8, que reduce el tamano y optimiza la inferencia en CPU frente a los pesos originales en formato transformers.

## Limitaciones y advertencias

- Es un artefacto convertido, no un modelo nuevo; cualquier limitacion del checkpoint `opus-mt-en-ROMANCE` se hereda sin cambios.
- Riesgo de alucinacion y errores de traduccion propios de los modelos OPUS-MT de 2020, especialmente en terminologia especializada y frases largas.
- No se documenta la longitud maxima de contexto; se desconoce el limite operativo de tokens.
- La validacion publicada se basa en solo 5 frases, por lo que la latencia reportada no es representativa de cargas reales.
- Discrepancia de licencia: la model card de Helsinki-NLP declara Apache-2.0, mientras que el proyecto OPUS-MT describe sus modelos publicos como CC BY 4.0. El autor del artefacto registra la discrepancia sin resolverla; para uso comercial conviene verificar la atribucion a OPUS-MT (Universidad de Helsinki).
- El modelo no usa pesos de NLLB, segun la model card.
- No se documentan sesgos especificos, pero al entrenarse sobre corpus OPUS puede reflejar sesgos de los datos paralelos de origen.
- El prefijo `>>pt<<` es obligatorio para seleccionar portugues; omitirlo puede producir traducciones a otra lengua romance del checkpoint upstream.
- No hay soporte documentado para tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sankity/opus-mt-en-pt-ct2-int8
- Checkpoint upstream: https://huggingface.co/Helsinki-NLP/opus-mt-en-ROMANCE
- Paquete OPUS-MT original: https://object.pouta.csc.fi/OPUS-MT-models/en-fr+fr_BE+fr_CA+fr_FR+wa+frp+oc+ca+rm+lld+fur+lij+lmo+es+es_AR+es_CL+es_CO+es_CR+es_DO+es_EC+es_ES+es_GT+es_HN+es_MX+es_NI+es_PA+es_PE+es_PR+es_SV+es_UY+es_VE+pt+pt_br+pt_BR+pt_PT+gl+lad+an+mwl+it+it_IT+co+nap+scn+vec+sc+ro+la/opus-2020-04-21.zip
