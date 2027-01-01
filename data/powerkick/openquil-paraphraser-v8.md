# powerkick/openquil-paraphraser-v8

## Resumen

OpenQuil paraphraser-v8 es un modelo de parafraseo y simplificacion de texto desarrollado por powerkick, obtenido mediante ajuste fino supervisado de google/flan-t5-base (248M de parametros, arquitectura encoder-decoder T5). Resuelve el problema de reescribir oraciones en ingles controlando el estilo de salida mediante prefijos de modo (standard, fluency, formal, academic, simple, creative, expand, shorten) sin recurrir a modelos generativos de mayor tamano ni a datos sinteticos producidos por LLM.

Su relevancia actual reside en que el entrenamiento se ha realizado exclusivamente sobre pares escritos por humanos (31.744 pares procedentes de TAPACO, GLUE MRPC/STS-B, PAWS, JFLEG, ASSET y WikiAuto), lo que evita la deriva estilistica tipica de los datasets sinteticos y lo hace adecuado para asistentes de escritura con requisitos de fidelidad a entidades. El modelo se distribuye con licencia Apache 2.0, pesos en safetensors, y esta pensado para servirse junto a filtros externos de similitud semantica (MiniLM) y comprobaciones de entidades, tal como describe el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5), ajuste fino de google/flan-t5-base |
| Parametros totales | 247.577.856 (~248M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del T5 base, no especificada por el autor) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/flan-t5-base, un transformer encoder-decoder denso de ~248M de parametros preentrenado y posteriormente instruido por Google sobre tareas en lenguaje natural. El ajuste fino de powerkick se realizo durante 2 epocas con el optimizador Adafactor en precision bf16, sobre 31.744 pares de parafraseo con una particion agrupada por fuente (source-grouped) para evitar fugas de datos entre train y validacion.

Los datos de entrenamiento provienen integramente de fuentes publicas escritas por humanos: TAPACO (parafraseo cotidiano y de saludos), GLUE MRPC y STS-B (noticias y similitud semantica), PAWS labeled_final (pares adversarios), JFLEG (correcciones de fluidez) y ASSET junto con GEM/wiki_auto_asset_turk (pares Wikipedia ↔ Simple English). El pipeline de preparacion incluye detokenizacion, limpieza de separadores `<SEP>` y filtrado de fidelidad de entidades en los modos expand, formal, academic y creative. El autor reporta un `eval_loss` de 1.2020. No se menciona uso de RLHF ni DPO, ni innovaciones tecnicas como decodificacion especulativa o attention lineal.

## Capacidades

- Parafraseo controlado por modo mediante prefijos: `standard`, `fluency`, `formal`, `academic`, `simple`, `creative`, `expand` y `shorten`.
- Simplificacion de texto (pares Wikipedia ↔ Simple English), orientada a reescritura en ingles sencillo.
- Ajuste de registro: formalizacion, academizacion y estilo creativo.
- Expansion y compresion de oraciones con ratios de longitud documentados (1,38x en expand; 0,93x en shorten).
- Preservacion de entidades nombradas en todos los modos (100% reportado por el autor en su conjunto de validacion de 22 oraciones).
- Generacion de texto encoder-decoder de una sola pasada, sin razonamiento multi-paso ni modo thinking.
- No soporta tool calling, function calling, agentes ni capacidades multimodales (vision, audio).
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Asistente de escritura en ingles en produccion: el modelo reescribe borradores manteniendo entidades y longitud, con similitud semantica reportada por encima de 0,89 en todos los modos salvo creative (0,878), lo que permite integrarlo tras un filtro MiniLM de umbral.
- Simplificacion de documentacion tecnica para audiencias no expertas: el modo `simple` reduce la longitud a 0,92x y mantiene entidades, adecuado para generar versiones en lenguaje llano de articulos de ayuda.
- Ajuste de registro en correos y comunicaciones corporativas: el modo `formal` produce ratios de 1,05x con una tasa de aprobacion reportada del 96%, util para normalizar mensajes antes de su envio.
- Redaccion academica asistida: el modo `academic` expande a 1,31x con similitud 0,908, empleable para reformular abstracts y parrafos de revisión manteniendo terminologia y entidades.
- Generacion de variantes para pruebas A/B de copy: el modo `standard` con similitud 0,910 y ratio 0,97x permite producir alternativas de frases de marketing o descripciones de producto sin alterar nombres propios ni cifras.
- Correccion de fluidez en textos de estudiantes de ingles: hereda de JFLEG la capacidad de reescritura fluida, reportandose una similitud de 0,965 en modo `fluency`, el mas alto de la tabla.
- Compresion de resumenes y titulares: el modo `shorten` reduce a 0,93x con similitud 0,909, util para acortar descripciones en interfaces con limite de caracteres.
- Como componente de un pipeline de datos: al estar entrenado sin pares sinteticos, puede usarse para augmentar datasets de entrenamiento de modelos de NLI o similitud sin introducir artefactos de LLM, siempre que se filtre por entidades.

## Benchmarks y rendimiento

Evaluacion interna del autor sobre `eval_v7_vs_v8.json` (conjunto de 22 oraciones reservadas):

| Modo | Similitud | Ratio de longitud | Tasa de aprobacion | Entidades preservadas |
|---|---|---|---|---|
| standard | 0,910 | 0,97x | 82% | 100% |
| fluency | 0,965 | 0,98x | 59% | 100% |
| formal | 0,893 | 1,05x | 96% | 100% |
| academic | 0,908 | 1,31x | 86% | 100% |
| simple | 0,913 | 0,92x | 86% | 100% |
| creative | 0,878 | 0,96x | 86% | 100% |
| expand | 0,889 | 1,38x | 96% | 100% |
| shorten | 0,909 | 0,93x | 86% | 100% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El `eval_loss` reportado es 1,2020 tras 2 epocas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,5 GB para los pesos (248M parametros) mas la memoria del framework y del batch; en la practica 1-2 GB es suficiente.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo y tambien en CPU para inferencia de baja latencia en lotes pequenos.
- Opciones de despliegue: el repo contiene safetensors, por lo que es compatible con Transformers, TGI (si se convierte a formato de servido), vLLM (compatibilidad T5 parcial) y llama.cpp si se exporta a GGUF; Ollama lo soporta mediante importacion de GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Para referencia general de un encoder-decoder de 248M en fp16, la generacion de una frase corta suele situarse en decenas de milisegundos en GPU consumer, pero el autor no publica mediciones.
- El tamano del repo es de 1,0 GB, lo que sugiere que incluye checkpoints intermedios o pesos en multiples formatos ademas de los safetensors finales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openquil-paraphraser-v8 | 248M | No disponible | Parafraseo multi-modo controlado por prefijo, datos solo humanos | Apache 2.0 | Hugging Face (repo propio) |
| google/flan-t5-base | 248M | 512 tokens (estandar T5) | Generacion instruida generalista | Apache 2.0 | Hugging Face |
| T5-base | 220M | 512 tokens | Modelo base sin instrucciones | Apache 2.0 | Hugging Face |
| PEGASUS paraphrase (variantes) | No disponible | No disponible | Parafraseo especifico | Segun variante | Hugging Face |

Nota: los datos de contexto de google/flan-t5-base y T5-base corresponden a la especificacion estandar de la arquitectura T5; el autor de openquil-paraphraser-v8 no explicita la longitud de contexto de su modelo final. No se dispone de benchmarks comparativos directos publicados por el autor frente a estos modelos.

## Limitaciones y advertencias

- Sesgos: el entrenamiento en ingles y sobre datasets especificos (noticias, Wikipedia, MRPC) puede sesgar el estilo hacia el registro periodistico-academico y penalizar expresiones coloquiales o slang; el autor indica que entradas muy cortas o coloquiales pueden devolver el texto original por las puertas de seguridad.
- Alucinacion: al ser un modelo de reescritura, el riesgo principal no es inventar hechos sino alterar entidades o cifras; el autor reporta 100% de preservacion de entidades en su evaluacion, pero el conjunto es pequeno (22 oraciones) y requiere verificacion externa en produccion.
- Limitaciones de contexto e idioma: solo ingles; longitud de contexto no documentada; el modo `fluency` presenta la tasa de aprobacion mas baja (59%), por lo que puede requerir filtrado adicional.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion, pero se debe conservar la atribucion al proyecto original y al modelo base google/flan-t5-base.
- Caveats para produccion: el autor recomienda explicitamente servir el modelo junto con un filtro de similitud (MiniLM), comprobaciones de entidades y, opcionalmente, un pulido gramatical; no esta pensado para uso standalone sin validacion.
- El conjunto de evaluacion es muy reducido (22 oraciones) y de autoria propia; las metricas no son directamente comparables con benchmarks estandar.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y no tiene pipeline declarado en el Hub, lo que limita la interoperabilidad out-of-the-box con la API de Inference.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/powerkick/openquil-paraphraser-v8
- Modelo base: https://huggingface.co/google/flan-t5-base
- Repo de integracion (MY-QUILBOT): https://github.com/pavanpoojary348/MY-QUILBOT
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/community-datasets/tapaco
  - https://huggingface.co/datasets/nyu-mll/glue
  - https://huggingface.co/datasets/google-research-datasets/paws
  - https://huggingface.co/datasets/jfleg
  - https://huggingface.co/datasets/facebook/asset
  - https://huggingface.co/datasets/GEM/wiki_auto_asset_turk
