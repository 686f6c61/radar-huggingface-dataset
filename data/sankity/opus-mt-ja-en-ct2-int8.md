# sankity/opus-mt-ja-en-ct2-int8

## Resumen

`sankity/opus-mt-ja-en-ct2-int8` es un artefacto de traduccion automatica japones a ingles en formato CTranslate2 con cuantizacion int8, generado a partir del checkpoint `Helsinki-NLP/opus-mt-ja-en` del proyecto OPUS-MT de la Universidad de Helsinki. No se trata de un modelo nuevo: es una conversion de los mismos pesos upstream, optimizada para inferencia en CPU mediante CTranslate2 4.9.4 con `ct2-transformers-converter`.

El modelo resuelve la traduccion unidireccional JA a EN con un tamano de repositorio de aproximadamente 0,1 GB, lo que lo hace adecuado para despliegues ligeros en entornos sin GPU. La arquitectura subyacente es `transformer-align` con tokenizacion SentencePiece, y la cuantizacion int8 reduce el peso del fichero `model.bin` a unos 77 MB.

Su relevancia actual reside en la facilidad de integracion en pipelines de traduccion de bajo coste y en la trazabilidad completa de la conversion: la model card documenta comandos, ficheros, hashes SHA256 y una validacion con latencia media de 46,2 ms por frase en CPU con 4 hilos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (`transformer-align`), tokenizacion SentencePiece |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (CTranslate2) |
| Idiomas soportados | japones (origen) e ingles (destino) |
| Licencia | Apache-2.0 (el proyecto OPUS-MT tambien declara CC BY 4.0; discrepancia documentada por el autor) |
| Formato de pesos | CTranslate2 (`model.bin`), mas `source.spm`, `target.spm`, `vocab.json`, `shared_vocabulary.json`, `config.json` |

## Arquitectura y entrenamiento

El modelo es una conversion directa del checkpoint `Helsinki-NLP/opus-mt-ja-en` (OPUS-MT, `opus-2019-12-18.zip`), que emplea una arquitectura `transformer-align` con tokenizacion SentencePiece. La conversion se realizo con `ct2-transformers-converter` de CTranslate2 4.9.4, aplicando cuantizacion int8 y copiando los ficheros de tokenizacion (`source.spm`, `target.spm`, `vocab.json`).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo upstream. La model card indica explicitamente que no se usan pesos de NLLB. El autor documenta los hashes SHA256 de todos los ficheros y una validacion con 5 frases JA a EN curadas, en CPU con 4 hilos, beam 1 y tokens de origen terminados en `</s>`, sin prefijo de destino, obteniendo una latencia media de 46,2 ms por frase (p95 de 53,7 ms).

## Capacidades

- Traduccion automatica unidireccional de japones a ingles.
- Generacion de texto traducido a nivel de frase y parrafo (sin datos especificos de contexto maximo).
- Inferencia en CPU con CTranslate2, con latencia baja (46,2 ms de media por frase en la validacion del autor).
- No dispone de soporte documentado de tool calling, function calling ni agentes.
- No dispone de capacidades multimodales (vision, audio) ni modo de razonamiento extendido.
- Soporte multilingue limitado al par JA a EN.

## Casos de uso

- Traduccion de documentacion tecnica japonesa a ingles en pipelines de integracion continua: el modelo puede procesar ficheros Markdown o comentarios de codigo en lotes sobre CPU, con latencia de decenas de milisegundos por frase, lo que permite traducir documentacion en cada commit sin depender de GPU.
- Localizacion de interfaces y cadenas de aplicaciones: al ser un modelo de 0,1 GB en int8, puede desplegarse en contenedores pequenos o en el propio servidor de aplicaciones para traducir cadenas JA a EN bajo demanda.
- Procesamiento de tickets de soporte en japones: integrado en un backend de atencion al cliente, traduce las consultas entrantes antes de pasarlas a un sistema de clasificacion o a un agente en ingles.
- Analisis de resenas y contenido generado por usuarios: permite normalizar texto japones a ingles para alimentar modelos de analisis de sentimiento o busqueda semantica entrenados en ingles.
- Traduccion de correos y mensajes en herramientas internas: el modelo puede actuar como servicio HTTP ligero (por ejemplo, con el servidor de CTranslate2) para traducir comunicaciones JA a EN en tiempo real.
- Generacion de subtitulos o transcripciones traducidas: combinado con un ASR que produzca texto japones, el modelo traduce cada segmento a ingles con latencia compatible con flujos casi en tiempo real en CPU.
- Preprocesado para pipelines de recuperacion de informacion: traducir consultas o documentos japoneses a ingles para reutilizar indices y modelos de embeddings en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica proporcionada por el autor es la validacion de latencia: 5 frases JA a EN curadas, CPU, 4 hilos, beam 1, tokens de origen terminados en `</s>` y sin prefijo de destino, con una media de 46,2 ms por frase y p95 de 53,7 ms. Ejemplo incluido: `おはようございます、今日の調子はいかがですか。` traducido como `Good morning, how are things today?`.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, el fichero `model.bin` ocupa unos 77 MB en int8, por lo que la huella de memoria es inferior a 1 GB incluyendo tokenizadores y buffers.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o profesional (A100, H100) puede ejecutarlo, aunque el modelo esta pensado para CPU.
- Cabe en cualquier GPU consumer y tambien en CPU sin GPU dedicada.
- Opciones de despliegue: CTranslate2 (Python API o servidor HTTP de CTranslate2), integracion con `ctranslate2` y `sentencepiece`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de la familia llama ni GGUF.
- Latencia y throughput estimados: 46,2 ms de media por frase en CPU con 4 hilos y beam 1 (p95 de 53,7 ms), segun la validacion del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sankity/opus-mt-ja-en-ct2-int8` | no disponible | no disponible | 46,2 ms/frase en CPU (4 hilos, beam 1) | Apache-2.0 (CC BY 4.0 segun OPUS-MT) | Hugging Face, formato CTranslate2 int8 |
| `Helsinki-NLP/opus-mt-ja-en` | no disponible | no disponible | no disponible | Apache-2.0 / CC BY 4.0 | Hugging Face, formato Transformers |
| Otros modelos OPUS-MT ja-en convertidos a CTranslate2 | no disponible | no disponible | no disponible | Apache-2.0 / CC BY 4.0 | Hugging Face |

No se dispone de datos comparativos de benchmarks frente a alternativas como NLLB o modelos de traduccion neuronales mas grandes en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto convertido, no un modelo nuevo: cualquier limitacion del checkpoint `Helsinki-NLP/opus-mt-ja-en` se hereda integramente.
- Traduccion unidireccional JA a EN; no soporta EN a JA ni otros pares de idiomas.
- No se documenta la longitud maxima de contexto; frases o parrafos muy largos pueden degradar la calidad o requerir segmentacion previa.
- Riesgo de alucinacion y errores de traduccion en dominios especializados (terminologia juridica, medica o tecnica muy especifica) no evaluado en la model card.
- Sesgos conocidos: no documentados; al proceder de OPUS-MT, puede reflejar sesgos de los corpus paralelos utilizados en el entrenamiento upstream.
- Discrepancia de licencia: el modelo upstream declara Apache-2.0, mientras que el proyecto OPUS-MT describe sus modelos publicos como CC BY 4.0; el autor registra la discrepancia sin resolverla, por lo que conviene verificar los terminos antes de uso comercial.
- Requiere atribucion a OPUS-MT (Universidad de Helsinki) donde aplique CC BY 4.0.
- El modelo no incluye soporte de tool calling ni agentes; su uso en produccion debe limitarse a traduccion.
- La validacion publicada se limita a 5 frases, por lo que no constituye una evaluacion exhaustiva de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/sankity/opus-mt-ja-en-ct2-int8
- Checkpoint upstream: https://huggingface.co/Helsinki-NLP/opus-mt-ja-en
- OPUS-MT modelo original: https://object.pouta.csc.fi/OPUS-MT-models/ja-en/opus-2019-12-18.zip
- Proyecto OPUS-MT (Universidad de Helsinki): no disponible como enlace directo en la informacion proporcionada
- CTranslate2: no disponible como enlace directo en la informacion proporcionada
