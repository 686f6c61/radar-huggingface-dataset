# tysirai/PARSeq-STR

## Resumen

PARSeq-STR es un modelo de reconocimiento de texto en escena (Scene Text Recognition, STR) publicado por tysirai bajo el identificador `tysirai/PARSeq-STR`. Se trata de un modelo de imagen a texto especializado en transcribir palabras o lineas de texto presentes en imagenes naturales, no un modelo generativo de proposito general. El nombre remite a la familia PARSeq, una arquitectura de reconocimiento de texto basada en permutaciones auto-regresivas.

El modelo cuenta con 23.832.671 parametros y un repositorio de apenas 0,1 GB, lo que lo situa en la categoria de modelos ligeros orientados a desplegarse en pipelines de vision por computador. Su relevancia actual radica en que ofrece resultados declarados de alta precision en los conjuntos de evaluacion clasicos de STR (IIIT5K, SVT, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y los subconjuntos de Union14M-L), con una licencia Apache-2.0 permisiva para codigo y pesos.

Se distribuye como modelo "hosted" en la biblioteca `tysirai`, con pesos en formato safetensors, y su model card declara el entrenamiento sobre un conjunto amplio de datasets de texto en escena (COCO-Text, RCTW17, Uber-Text, ArT, LSVT, MLT19, ReCTS, TextOCR y OpenVINO).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PARSeq (reconocimiento de texto en escena; detalles internos no disponibles) |
| Parametros totales | 23.832.671 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se identifica como PARSeq-STR, dentro de la tarea `str/recognition` y con pipeline `image-to-text`. La familia PARSeq se caracteriza por un esquema de decodificacion basado en permutaciones que combina contexto visual y linguistico para refinar la transcripcion; sin embargo, la model card proporcionada no detalla la arquitectura interna concreta (encoder visual, decoder, mecanismo de atencion) ni el numero exacto de capas o dimensiones.

Respecto al entrenamiento, la model card lista los datasets empleados: COCO-Text, RCTW17, Uber-Text, ArT, LSVT, MLT19, ReCTS, TextOCR y OpenVINO. No se indica el numero total de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en modelos de reconocimiento de texto). La licencia del conjunto de datos de entrenamiento figura como "unknown". No se reporta ninguna innovacion tecnica adicional mas alla de las propias de PARSeq.

## Capacidades

- Reconocimiento de texto en escena (scene text recognition) sobre imagenes naturales, con salida image-to-text.
- Transcripcion de palabras y lineas de texto en condiciones variadas: texto curvado, multi-orientado, artistico, baja resolucion y escenas complejas.
- Evaluado en conjuntos con texto horizontal, vertical y deformado (Union14M-L: curve, multi-oriented, artistic, entre otros).
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Tool calling o function calling: no disponible (no aplica a este tipo de modelo).
- Capacidades de agente o razonamiento multi-paso: no disponibles.
- Modo "thinking": no disponible.

## Casos de uso

- Digitalizacion de documentos fotografiados: el modelo transcribe palabras o lineas capturadas con camara movil, adecuado por su precision declarada en IC13 (98,26 % de word accuracy) e IC03 (97,66 %).
- Lectura de rotulos y senales en imagenes de calle: util en sistemas de navegacion o cartografia asistida, con rendimiento declarado en SVT (97,53 %) y SVTP (94,73 %).
- Extraccion de texto en imagenes de productos y comercio electronico: permite recuperar nombres de marca o etiquetas sobre fondos variados, apoyado en los resultados de COCO-Text-V2 (81,21 %) y TextOCR.
- Moderacion o indexacion de contenido visual: transcripcion automatica de texto incrustado en imagenes subidas por usuarios para busqueda, clasificacion o deteccion de contenido no permitido.
- Procesamiento de imagenes de baja resolucion o texto deformado: soportado por los resultados en TextZoom (95,31 %) y los subconjuntos artistic y multi-oriented de Union14M-L.
- Reconocimiento de digitos en escenas reales (por ejemplo, numeracion de vehiculos o placas en contextos controlados): aplicable con cautela por el rendimiento declarado en SVHN (87,46 %).
- Integracion en pipelines de OCR completo como etapa de reconocimiento por recorte (crop), alimentando un detector de texto previo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`), segun el model-index de la model card:

| Dataset | Word accuracy | 1 - NED |
|---|---|---|
| IIIT5K | 98,37 | 99,62 |
| SVT | 97,53 | 99,39 |
| IC03 | 97,66 | 98,93 |
| IC13 | 98,26 | 99,43 |
| IC15 | 89,65 | 96,70 |
| SVTP | 94,73 | 98,48 |
| CUTE80 | 98,61 | 99,74 |
| SVHN | 87,46 | 88,00 |
| COCO-Text-V2 (valid) | 81,21 | 91,36 |
| TextZoom | 95,31 | 97,96 |
| Union14M-L curve | 92,42 | 98,19 |
| Union14M-L multi-oriented | 90,94 | 97,23 |
| Union14M-L artistic | 82,89 | no disponible |

Nota: la informacion proporcionada trunca la lista de resultados en el subconjunto `artistic` de Union14M-L; el resto de metricas no estan disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 23,8 M de parametros y pesos en safetensors, el modelo es muy ligero (el repositorio ocupa 0,1 GB), por lo que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no disponibles; por tamano, cualquier GPU consumer moderna (incluidas RTX 20/30/40 y superiores) deberia ser suficiente, aunque no hay datos oficiales.
- Cabe en consumer GPU: si, segun el tamano del repositorio (0,1 GB), aunque no se especifican requisitos minimos.
- Opciones de despliegue: no se indican frameworks de inferencia concretos (vLLM, llama.cpp, Ollama, TGI, etc.). Se lista como modelo "hosted" en la biblioteca `tysirai`; no hay informacion sobre soporte en otros motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/PARSeq-STR | 23.832.671 | no disponible | ver tabla de benchmarks | Apache-2.0 | Hugging Face (`tysirai/PARSeq-STR`) |
| Alternativas STR similares | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta analisis de sesgos.
- Riesgo de alucinacion: en reconocimiento de texto, el modelo puede producir transcripciones incorrectas o inventar caracteres cuando la imagen es ambigua, especialmente en escenas complejas (COCO-Text-V2 cae a 81,21 % de word accuracy; artistic en Union14M-L a 82,89 %).
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; los datasets de entrenamiento incluyen mayoritariamente texto latino, pero no se confirma cobertura multilingue.
- Restricciones de licencia: codigo y pesos bajo Apache-2.0, pero la licencia de los datos de entrenamiento figura como "unknown", lo que introduce incertidumbre sobre uso comercial en escenarios que exijan trazabilidad completa de los datos.
- Resultados no verificados: todos los benchmarks declarados tienen `verified: false` y provienen de una ejecucion del autor (`TysirAI str board 2026.6, run 7a22922b1d7e7299`), por lo que deben considerarse autoinformados.
- Para produccion: no hay informacion sobre latencia, throughput, requisitos de hardware ni soporte en frameworks estandar, lo que exige validacion adicional antes de un despliegue critico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/PARSeq-STR
- Resultados del leaderboard: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Paper referenciado en tags: arXiv 2207.06966 (https://arxiv.org/abs/2207.06966)
- Repositorio del modelo: no disponible
- Demo: no disponible
