# sankity/opus-mt-en-ru-ct2-int8

## Resumen

`sankity/opus-mt-en-ru-ct2-int8` es un artefacto convertido del modelo de traduccion automatica `Helsinki-NLP/opus-mt-en-ru` (familia OPUS-MT, Universidad de Helsinki), exportado al formato CTranslate2 con cuantizacion int8. No es un modelo nuevo: los pesos subyacentes son los mismos del checkpoint original, transformados para su despliegue en inferencia de CPU con menor huella de memoria y menor latencia. El modelo traduce de ingles a ruso.

La arquitectura de origen es un Transformer `transformer-align` con tokenizacion SentencePiece, entrenado sobre el corpus OPUS. El artefacto ocupa aproximadamente 0,1 GB en el repositorio, con un unico fichero de pesos `model.bin` de 78.276.475 bytes, lo que lo hace viable en entornos sin GPU y con recursos muy limitados. Su interes practico radica en que permite servir traduccion EN→RU de forma local, determinista y ligera, integrada en pipelines de procesamiento de texto.

El autor documenta la procedencia exacta (checkpoint upstream, version del conversor CTranslate2 4.9.4 y hashes SHA256 de cada fichero), lo que facilita la reproducibilidad y la verificacion de integridad en produccion. El modelo registra 64 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `transformer-align` (OPUS-MT), tokenizacion SentencePiece |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (CTranslate2) |
| Idiomas soportados | ingles (origen) y ruso (destino) |
| Licencia | Apache-2.0 (segun la model card de Helsinki-NLP; el proyecto OPUS-MT tambien declara CC BY 4.0) |
| Formato de pesos | CTranslate2 (`model.bin`), con `source.spm`, `target.spm`, `vocab.json`, `shared_vocabulary.json` y `config.json` |

## Arquitectura y entrenamiento

El modelo upstream es un Transformer encoder-decoder de la familia OPUS-MT, concretamente la variante `transformer-align` distribuida en el paquete `opus-2020-02-11.zip`. Emplea SentencePiece para la segmentacion en subpalabras, con ficheros `source.spm` y `target.spm` separados para ingles y ruso, y un vocabulario compartido (`shared_vocabulary.json`) mas `vocab.json`. La conversion a CTranslate2 se realizo con `ct2-transformers-converter` version 4.9.4, aplicando cuantizacion int8 y copiando los ficheros auxiliares de tokenizacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO; la model card no los detalla. La innovacion tecnica relevante en este artefacto es la propia conversion a CTranslate2 int8, que reduce el tamano de los pesos a 78,3 MB y habilita inferencia eficiente en CPU con decodificacion por beam search.

## Capacidades

- Traduccion automatica de texto de ingles a ruso.
- Tokenizacion SentencePiece integrada para origen y destino.
- Inferencia en CPU con bajo consumo de memoria gracias a la cuantizacion int8.
- Decodificacion configurable (beam search; la validacion del autor usa beam 1).
- Procesamiento por frases independientes; el autor valida con oraciones terminadas en `</s>` y sin prefijo de destino.
- No soporta tool calling, function calling ni agentes.
- No soporta vision, audio ni modo de razonamiento extendido.
- No hay indicacion de capacidades multilingues mas alla del par EN→RU.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede traducir articulos, manuales y README de ingles a ruso en local, sin depender de APIs externas, con un coste de memoria de unos 78 MB de pesos.
- Localizacion de interfaces y cadenas de software: integrado en un pipeline de CI/CD, permite generar cadenas en ruso a partir de las cadenas fuente en ingles antes del empaquetado de la aplicacion.
- Procesamiento por lotes de contenido editorial: con 46,0 ms de media por frase en CPU de 4 hilos, es adecuado para traducir volumenes grandes de texto de forma secuencial y determinista.
- Traduccion en entornos con recursos restringidos: al caber en CPU y no requerir GPU, es util en servidores pequenos, contenedores o dispositivos edge donde no hay acelerador disponible.
- Preprocesamiento para analisis de texto en ruso: sirve como paso previo para normalizar corpus en ingles hacia ruso antes de aplicar clasificadores, busqueda o indexacion.
- Traduccion de correos y mensajes en herramientas internas: puede incrustarse en un servicio HTTP ligero para traducir comunicaciones EN→RU bajo demanda con baja latencia (p95 de 54,6 ms en la validacion del autor).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica aportada por el autor es una validacion de latencia sobre 5 frases EN→RU seleccionadas, en CPU con 4 hilos y beam 1: media de 46,0 ms por frase y p95 de 54,6 ms. Ejemplo documentado: `Good morning, how are you today?` → `Доброе утро, как вы сегодня?`.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; los pesos int8 ocupan 78,3 MB, mas los ficheros de tokenizacion (en torno a 2,6 MB adicionales).
- GPU recomendadas: no disponibles; el artefacto esta orientado a CTranslate2 y su uso tipico es en CPU.
- Cabe en cualquier equipo consumer: el requisito de memoria es inferior a 1 GB, por lo que funciona en portatiles y contenedores pequenos.
- Opciones de despliegue: CTranslate2 (biblioteca nativa), con bindings de Python; el autor no documenta integracion con vLLM, llama.cpp, Ollama ni TGI, que no son el formato objetivo de este artefacto.
- Latencia y throughput estimados: 46,0 ms de media por frase (p95 54,6 ms) en CPU con 4 hilos y beam 1, segun la validacion del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sankity/opus-mt-en-ru-ct2-int8` | no disponible (78,3 MB en int8) | no disponible | 46,0 ms/frase en CPU (4 hilos, beam 1) | Apache-2.0 / CC BY 4.0 (discrepancia documentada) | Hugging Face, CTranslate2 |
| `Helsinki-NLP/opus-mt-en-ru` | no disponible | no disponible | no disponible | Apache-2.0 / CC BY 4.0 | Hugging Face, transformers |
| Otros modelos OPUS-MT EN→RU convertidos a CTranslate2 | no disponible | no disponible | no disponible | Apache-2.0 / CC BY 4.0 | Hugging Face |

La comparativa se limita al propio checkpoint upstream, ya que no se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto convertido, no un modelo nuevo: hereda todas las limitaciones del checkpoint `Helsinki-NLP/opus-mt-en-ru`.
- Riesgo de alucinacion y errores de traduccion en frases largas o ambiguas; no hay datos de evaluacion BLEU/COMET en la informacion disponible.
- La longitud de contexto no esta documentada, lo que dificulta planificar el troceado de textos largos.
- Solo cubre el par EN→RU; no traduce otros idiomas ni direccion inversa.
- Discrepancia de licencia: la model card de Helsinki-NLP declara Apache-2.0, mientras que el proyecto OPUS-MT describe sus modelos publicos como CC BY 4.0; el autor lo registra sin resolverlo. Para uso comercial conviene verificar la licencia aplicable y mantener la atribucion a OPUS-MT (Universidad de Helsinki).
- El autor indica que no se usan pesos de NLLB.
- La validacion se limita a 5 frases, por lo que la latencia reportada no constituye una evaluacion exhaustiva.
- No hay soporte de tool calling, agentes ni capacidades multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sankity/opus-mt-en-ru-ct2-int8
- Checkpoint upstream: https://huggingface.co/Helsinki-NLP/opus-mt-en-ru
- Paquete OPUS-MT original: https://object.pouta.csc.fi/OPUS-MT-models/en-ru/opus-2020-02-11.zip
- Proyecto OPUS-MT (Universidad de Helsinki): no disponible como enlace en la informacion proporcionada
- CTranslate2: no disponible como enlace en la informacion proporcionada
