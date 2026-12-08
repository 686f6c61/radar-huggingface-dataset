# Reeirl/reel-irl-models

## Resumen

Reel IRL on-device models es un paquete de modelos ONNX de 8 bits disenado para ejecutarse localmente en telefonos moviles como parte de la aplicacion Reel IRL, desarrollada por Reeirl (con copyright atribuido a HAL-X AI). El repositorio no contiene un unico modelo generativo, sino un conjunto de artefactos de inferencia orientados a dos tareas concretas de procesamiento de lenguaje natural: la clasificacion de la categoria de un lugar (modelo THX-01) y el etiquetado de nombres de lugar y direcciones dentro de pies de foto de redes sociales (place-tagger-v1).

El modelo THX-01 es una red de 8 bits en formato ONNX que sugiere la categoria de un sitio, construida a partir de mmBERT (jhu-clsp/mmBERT-base), un encoder multilingue. El componente place-tagger-v1 es un modelo de etiquetado de secuencias (NER) afinado a partir de microsoft/Multilingual-MiniLM-L12-H384 con el tokenizer de xlm-roberta-base, tambien cuantizado a 8 bits y exportado a ONNX.

La relevancia de este paquete reside en su enfoque on-device: los modelos se descargan una sola vez y se ejecutan en el telefono sin enviar datos del usuario a servidores externos. El repositorio ocupa 0,5 GB y cubre 14 idiomas, lo que lo hace adecuado para aplicaciones de extraccion de informacion y clasificacion ligera en movilidad. No se trata de un modelo de proposito general ni de un LLM conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoders transformer (mmBERT-base para THX-01; Multilingual-MiniLM-L12-H384 para place-tagger-v1) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (ONNX) |
| Idiomas soportados | en, de, fr, es, it, ar, zh, ja, ko, th, vi, id, ms, tl |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (model.onnx), vocab.json, merges.bin, norm.json |

## Arquitectura y entrenamiento

El paquete agrupa dos modelos independientes. THX-01 es un clasificador de categoria de lugar derivado de mmBERT-base (jhu-clsp/mmBERT-base), un encoder multilingue de la familia BERT; se distribuye como un unico `model.onnx` en 8 bits junto con `vocab.json` y `merges.bin` para la tokenizacion. Place-tagger-v1 es un modelo de etiquetado de secuencias afinado a partir de microsoft/Multilingual-MiniLM-L12-H384, empleando el tokenizer de xlm-roberta-base; sus etiquetas son O, B-NAME, I-NAME, B-ADDR e I-ADDR, siguiendo el esquema BIO para nombre de lugar y direccion. Se sirve en 8 bits ONNX con un vocabulario unigram representado como pares [piece, score] en `vocab.json` y una normalizacion por caracter en `norm.json`.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales mas alla de la cuantizacion a 8 bits y la exportacion a ONNX para inferencia en dispositivo. La model card indica explicitamente que estos archivos no contienen datos de usuario y que se descargan una sola vez en la aplicacion.

## Capacidades

- Clasificacion de categoria de lugares (THX-01): sugiere la categoria de un sitio a partir de texto de entrada.
- Etiquetado de entidades tipo NER (place-tagger-v1): identifica nombres de lugar y direcciones en pies de foto de redes sociales con etiquetas BIO.
- Procesamiento multilingue en 14 idiomas: en, de, fr, es, it, ar, zh, ja, ko, th, vi, id, ms y tl.
- Inferencia on-device: ejecucion local en el telefono mediante ONNX, sin envio de datos a servidores.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Clasificacion automatica de lugares en una app de descubrimiento: THX-01 asigna una categoria a un sitio a partir de su descripcion, permitiendo organizar y filtrar lugares dentro de la aplicacion movil sin llamadas a la nube.
- Extraccion de direcciones desde pies de foto: place-tagger-v1 procesa el texto de una publicacion social y devuelve los tramos correspondientes a nombre de lugar y direccion, lo que permite geolocalizar o enlazar el contenido a un sitio concreto.
- Enriquecimiento de contenido generado por usuarios: al detectar nombres y direcciones en captions, la app puede construir fichas de lugares a partir de publicaciones existentes.
- Privacidad por diseno en aplicaciones de viajes: al ejecutarse en ONNX sobre el dispositivo, el texto del usuario no sale del telefono, lo que facilita el cumplimiento de requisitos de proteccion de datos en mercados europeos.
- Moderacion y estructura de contenido multilingue: el etiquetado NER funciona en 14 idiomas, util para normalizar publicaciones de una comunidad internacional antes de indexarlas.
- Preprocesado ligero en pipelines moviles: los modelos de 8 bits sirven como etapa previa de extraccion de entidades o categorias antes de enviar solo los datos estructurados a un backend, reduciendo ancho de banda y coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de modelos ONNX de 8 bits pensados para movil, el consumo es bajo y se ejecuta en CPU del telefono.
- GPU recomendadas: no aplica para el caso de uso previsto (inferencia en dispositivo). Para servidor no se especifican requisitos.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU moderna, dado el tamano reducido del paquete (0,5 GB de repositorio) y la cuantizacion a 8 bits; no se aportan cifras concretas.
- Opciones de despliegue: ONNX Runtime (formato nativo del paquete); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Reel IRL on-device models | Encoders ONNX 8 bits (clasificacion + NER) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| jhu-clsp/mmBERT-base | Encoder multilingue (base de THX-01) | no disponible | no disponible | no disponible | Hugging Face |
| microsoft/Multilingual-MiniLM-L12-H384 | Encoder multilingue (base de place-tagger-v1) | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo ni conversacional: solo realiza clasificacion de categoria y etiquetado de entidades; no debe emplearse para generacion de texto.
- Ambito restringido a las tareas declaradas (categoria de lugar y NER de nombre/direccion); su comportamiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si de falsos positivos y negativos en la deteccion de entidades y en la asignacion de categorias.
- Sesgos conocidos: no documentados; al derivar de encoders multilingues, pueden heredar sesgos de los corpus de preentrenamiento de mmBERT y Multilingual-MiniLM.
- Cobertura idiomatica limitada a los 14 idiomas listados; el rendimiento por idioma no se especifica.
- Licencia Apache-2.0 permite uso comercial, pero el paquete incluye componentes de terceros (mmBERT, Multilingual-MiniLM-L12-H384, tokenizer xlm-roberta-base) cuyas condiciones deben revisarse en `LICENSE` y `NOTICE`.
- No se documentan limitaciones de longitud de contexto ni de tamano de entrada.
- Repositorio sin descargas ni likes y creado en diciembre de 2026: madurez y soporte de la comunidad no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/Reeirl/reel-irl-models
- mmBERT (jhu-clsp): https://huggingface.co/jhu-clsp/mmBERT-base
- Multilingual-MiniLM-L12-H384 (microsoft): https://huggingface.co/microsoft/Multilingual-MiniLM-L12-H384
- Tokenizer xlm-roberta-base: https://huggingface.co/xlm-roberta-base
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
