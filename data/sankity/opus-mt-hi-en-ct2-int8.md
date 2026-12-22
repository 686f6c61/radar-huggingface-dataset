# sankity/opus-mt-hi-en-ct2-int8

## Resumen

`opus-mt-hi-en-ct2-int8` es un artefacto de traducción automática hindi → inglés en formato CTranslate2 cuantizado a int8. No es un modelo nuevo: es una conversión del checkpoint `Helsinki-NLP/opus-mt-hi-en` del proyecto OPUS-MT de la Universidad de Helsinki, una arquitectura `transformer-align` con tokenización SentencePiece. El autor de la conversión es el usuario de Hugging Face `sankity`.

El valor practico del artefacto esta en el empaquetado: el `model.bin` ocupa 77,5 MB, lo que permite ejecutar traduccion hi→en en CPU con CTranslate2 y latencias del orden de 110 ms por frase (medido por el autor con 4 hilos y beam 1). El repositorio incluye los ficheros `source.spm`, `target.spm`, `vocab.json` y `shared_vocabulary.json` necesarios para la tokenizacion, junto con un `config.json` de 287 bytes.

Es relevante para despliegues ligeros de traduccion bidireccional de bajo coste donde no se requiere un LLM generativo: el modelo es determinista, pequeno y con licencia permisiva, aunque con la advertencia de que la model card original declara Apache-2.0 mientras el proyecto OPUS-MT describe sus modelos publicos como CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con alineamiento (`transformer-align`), tokenizacion SentencePiece |
| Parametros totales | no disponible (el fichero `model.bin` int8 pesa 77.553.155 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (CTranslate2) |
| Idiomas soportados | hindi (origen) → ingles (destino) |
| Licencia | Apache-2.0 (segun la model card; el proyecto OPUS-MT declara CC BY 4.0 en sus modelos publicos) |
| Formato de pesos | CTranslate2 (`model.bin`) + SentencePiece (`source.spm`, `target.spm`) + `vocab.json` |

## Arquitectura y entrenamiento

El modelo subyacente es `Helsinki-NLP/opus-mt-hi-en`, un transformer encoder-decoder con mecanismo de alineamiento (`transformer-align`) y tokenizacion SentencePiece compartida entre origen y destino. El checkpoint procede del paquete `opus-2019-12-18.zip` del proyecto OPUS-MT, entrenado sobre corpus paralelos de OPUS. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de tecnicas de alineamiento reforzado (RLHF/DPO).

La conversion se realizo con `ct2-transformers-converter` de CTranslate2 4.9.4 mediante el comando documentado en la model card, con `--quantization int8` y copia de los ficheros `source.spm`, `target.spm` y `vocab.json`. El autor incluye hashes SHA256 de todos los ficheros del repositorio (por ejemplo, `model.bin`: `d6230c2d1789548608efcc79e93fd34e04e8b3204c61e2ddd8e14c15c12d10f9`), lo que permite verificar la integridad del artefacto.

## Capacidades

- Traduccion de texto hindi a ingles, frase a frase, con tokenizacion SentencePiece.
- Inferencia en CPU con CTranslate2, sin necesidad de GPU.
- Ejecucion con beam search configurable (la validacion del autor usa beam 1).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo agente.
- No tiene capacidades de vision, audio ni generacion de codigo.
- Multilingue limitado: solo el par hindi → ingles.
- No dispone de modo "thinking" ni etiquetas think.

## Casos de uso

- Traduccion de contenido de soporte al cliente: procesar tickets o mensajes en hindi y generar respuestas en ingles para equipos de atencion en paises angloparlantes, con latencias de ~110 ms por frase en CPU.
- Localizacion de documentacion tecnica: traducir manuales o guias en hindi a ingles dentro de un pipeline batch, aprovechando el bajo coste de ejecucion en CPU y el tamano reducido del modelo (77 MB).
- Procesamiento de reseñas y comentarios de usuarios: normalizar texto en hindi procedente de foros o marketplaces a ingles para analisis de sentimiento y clasificacion posterior.
- Traduccion en dispositivos con recursos limitados: integracion en aplicaciones de escritorio o moviles mediante CTranslate2 con cuantizacion int8, donde no hay GPU disponible.
- Preprocesado en pipelines de NLP: traducir corpus hindi a ingles antes de aplicar modelos downstream (embeddings, clasificadores, RAG) que solo funcionan bien en ingles.
- Traduccion de subtitulos o transcripciones: procesar segmentos cortos de audio transcritos en hindi y generar subtitulos en ingles con el formato SentencePiece y beam 1 para minimizar latencia.
- Servicio de traduccion por lotes en servidores modestos: desplegar con CTranslate2 en contenedores sin GPU para traducir volumenes moderados de texto con coste de infraestructura bajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (BLEU, MMLU, etc.) en la informacion disponible. El autor solo reporta una validacion cualitativa:

| Metrica | Valor |
|---|---|
| Frases de validacion | 5 frases curadas hi→en |
| Hardware | CPU, 4 hilos |
| Beam | 1 |
| Latencia media | 109,7 ms por frase |
| Latencia p95 | 177,2 ms |

Ejemplo documentado: `सुप्रभात, आज आप कैसे हैं?` → `Good morning, how are you today?`

## Requisitos de hardware

- VRAM estimada: 0 GB (modelo disenado para inferencia en CPU; el `model.bin` int8 pesa 77,5 MB).
- GPU recomendadas: no aplica; el artefacto esta pensado para CPU. Podria ejecutarse en GPU con CTranslate2, pero no se reportan datos de rendimiento en GPU.
- Cabe en cualquier GPU consumer (RTX 4090, etc.) y en CPUs modestas, dado el tamano del fichero.
- Opciones de despliegue: CTranslate2 (libreria nativa), servidor de traduccion de CTranslate2, o integracion via Python con `ctranslate2.Translator`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplican a este formato).
- Latencia estimada: 109,7 ms de media y 177,2 ms p95 por frase en CPU con 4 hilos y beam 1. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sankity/opus-mt-hi-en-ct2-int8` | no disponible (77 MB int8) | no disponible | 109,7 ms/frase en CPU (5 frases) | Apache-2.0 (card) / CC BY 4.0 (proyecto) | Hugging Face |
| `Helsinki-NLP/opus-mt-hi-en` | no disponible | no disponible | no disponible | Apache-2.0 (card) / CC BY 4.0 (proyecto) | Hugging Face |
| Otros modelos OPUS-MT hi-en en CTranslate2 | no disponible | no disponible | no disponible | variable | Hugging Face |

El modelo es una conversion del checkpoint de Helsinki-NLP; la comparativa con otros modelos de traduccion hi→en (por ejemplo, NLLB de Meta, que el autor indica explicitamente que no se ha usado) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto convertido, no un modelo nuevo: cualquier limitacion del checkpoint `Helsinki-NLP/opus-mt-hi-en` se hereda.
- Discrepancia de licencia: la model card declara Apache-2.0, pero el proyecto OPUS-MT describe sus modelos publicos como CC BY 4.0. El autor registra la discrepancia sin resolverla; para uso comercial conviene verificar la licencia aplicable.
- Requiere atribucion a OPUS-MT (Universidad de Helsinki) donde aplique.
- Solo traduce hindi → ingles; no soporta otros pares de idiomas ni direccion inversa.
- No se dispone de metricas BLEU ni evaluacion cuantitativa sobre corpus estandar; la validacion se limita a 5 frases.
- No apto para tareas generativas, razonamiento, codigo ni agentes.
- Riesgo de alucinacion y errores de traduccion en dominios especializados (terminologia tecnica, nombres propios) no evaluado.
- Longitud de contexto no documentada; el modelo esta pensado para frases o parrafos cortos.
- El modelo fue creado y actualizado el 21 de diciembre de 2026 segun los metadatos del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sankity/opus-mt-hi-en-ct2-int8
- Checkpoint original: https://huggingface.co/Helsinki-NLP/opus-mt-hi-en
- Paquete OPUS-MT: https://object.pouta.csc.fi/OPUS-MT-models/hi-en/opus-2019-12-18.zip
- CTranslate2: https://github.com/OpenNMT/CTranslate2
