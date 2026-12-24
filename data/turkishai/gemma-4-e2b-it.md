# turkishai/gemma-4-E2B-it

## Resumen

Gemma 4 E2B-it es la variante instructiva de menor tamano de la familia Gemma 4 de Google DeepMind, un modelo multimodal abierto que procesa texto, imagen y audio y genera texto. Su rasgo diferencial es el diseno "effective 2B": combina 2,3B de parametros efectivos con 5,1B totales incluyendo embeddings, mediante tablas de Per-Layer Embeddings (PLE) de consulta rapida, lo que permite ejecucion local en movil, portatil y dispositivos de borde con un coste de computo equivalente a un modelo de 2B.

El repositorio `turkishai/gemma-4-E2B-it` es un espejo comunitario de `google/gemma-4-E2B-it`: no modifica pesos, solo anade documentacion de atribucion y licencia. Incluye soporte de ventana de contexto de 128K tokens, mas de 140 idiomas, modos de razonamiento configurables through etiquetas think, llamada nativa a funciones y rol `system` nativo.

Su relevancia actual radica en que lleva capacidades de nivel frontera (razonamiento, codigo, agentes, audio e imagen) a un envelope de memoria compatible con GPU de consumo y telefonos, algo que hasta la generacion anterior requeria modelos sensiblemente mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only hibrida (atencion global + sliding window) con Per-Layer Embeddings (PLE) |
| Parametros totales | 5.123.178.051 (~5,1B, incluyendo embeddings) |
| Parametros activos | 2,3B efectivos (no es MoE; "E" = effective) |
| Longitud de contexto | 128K tokens (sliding window de 512 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Mas de 140 idiomas (segun la model card del modelo base) |
| Licencia | Apache 2.0 (con license_link a la licencia de Gemma 4) |
| Formato de pesos | Safetensors (libreria transformers; tamano del repo 10,3 GB) |

Datos adicionales: 35 capas, vocabulario de 262K tokens, codificador de vision de ~150M de parametros y codificador de audio de ~300M. Pipeline declarado: `any-to-any`.

## Arquitectura y entrenamiento

El modelo emplea una atencion hibrida que intercala capas de atencion local con ventana deslizante de 512 tokens y capas de atencion global completa, garantizando que la ultima capa sea siempre global. Las capas globales usan Keys y Values unificadas y Proportional RoPE (p-RoPE) para reducir el coste de memoria en contextos largos. La innovacion estructural clave son las Per-Layer Embeddings (PLE): en lugar de anadir capas o parametros densos, cada capa decodificadora dispone de su propia tabla de embeddings por token, de gran tamano pero de consulta barata, lo que explica la diferencia entre 2,3B efectivos y 5,1B totales.

La multimodalidad se resuelve con codificadores dedicados: uno de vision (~150M) con soporte de relacion de aspecto y resolucion variables, y uno de audio (~300M), ambos presentes de forma nativa en E2B, E4B y 12B. El modelo base se distribuye en variantes preentrenada e instruction-tuned; la model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF, DPO u otras tecnicas de alineamiento, por lo que esos datos no estan disponibles. El informe tecnico de referencia es el arXiv 2607.02770.

## Capacidades

- Generacion de texto multilingue en mas de 140 idiomas con soporte nativo del rol `system`.
- Razonamiento con modos de "thinking" configurables (etiquetas think en la model card).
- Comprension de imagen con relacion de aspecto y resolucion variables.
- Comprension de audio e integracion de video (segun la descripcion de la familia).
- Generacion de codigo y tareas de programacion con mejoras notables en benchmarks de coding respecto a la generacion anterior.
- Llamada nativa a funciones (function calling), orientada a flujos agente y multi-paso.
- Capacidad de agente autonomo con razonamiento multi-step y uso de herramientas.
- Contexto largo de 128K tokens, adecuado para documentos extensos y conversaciones largas.
- Optimizado para ejecucion on-device en portatiles y dispositivos moviles.

## Casos de uso

- Asistente en dispositivo movil sin conexion: con 2,3B efectivos y PLE, el modelo cabe en memoria de telefono o portatil y puede mantener conversaciones multi-turno de hasta 128K tokens sin enviar datos a la nube, lo que resulta util para privacidad y latencia.
- Atencion al cliente automatizada: el rol `system` nativo permite fijar politicas y tono de forma estructurada, y la ventana de 128K permite arrastrar historial y documentacion de producto en una sola sesion.
- Agentes con uso de herramientas: el function calling nativo y el razonamiento multi-paso permiten construir agentes que consulten APIs, bases de datos o sistemas internos y encadenen acciones con verificacion intermedia.
- Generacion de codigo en pipelines de desarrollo: el modelo puede actuar como asistente de autocompletado, revision de parches o generacion de tests integrado en CI/CD, con coste bajo por ejecucion al ser un modelo de 2,3B efectivos.
- Analisis de documentos con imagenes y audio: al aceptar imagen y audio de entrada, sirve para extraer informacion de capturas, formularios escaneados o notas de voz transcritas dentro de un flujo unico de decoder.
- Moderacion y clasificacion multilingue: los mas de 140 idiomas y la ventana larga permiten clasificar y resumir contenido en idiomas minoritarios con un unico modelo desplegado en borde.
- Accesibilidad: transcripcion y comprension de audio en local para subtitulado o asistencia a personas con discapacidad auditiva, sin depender de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona mejoras en benchmarks de coding y razonamiento respecto a la generacion anterior, pero no incluye cifras concretas comparables (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada (no disponible en la informacion proporcionada de forma explicita; estimacion coherente con el tamano): en bf16, los 5,1B parametros totales suponen del orden de 10-11 GB de pesos, por lo que caben en GPU de 16 GB o mas; con cuantizacion a 8 bits se situaria en torno a 5-6 GB y a 4 bits en torno a 3-4 GB.
- GPU recomendadas: para bf16, A100 40 GB, H100 o RTX 4090 (24 GB) dejan margen amplio para KV cache de 128K tokens; para cuantizado, RTX 3060 12 GB o GPUs integradas de portatil pueden ser suficientes.
- Cabe en GPU de consumo: si, previsiblemente en RTX 4090, 3090 y 4080 en bf16, y en GPUs de 8-12 GB con cuantizacion. El modelo esta explicitamente optimizado para on-device.
- Opciones de despliegue: transformers (libreria declarada); el resto de backends (vLLM, llama.cpp, Ollama, TGI) no estan confirmados en la informacion disponible para esta version.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E2B-it (este) | 5,1B totales / 2,3B efectivos | 128K | Texto, imagen, audio, video | Apache 2.0 | Hugging Face (mirror turkishai y original google) |
| Gemma 4 E4B-it | 8B totales / 4,5B efectivos | 128K | Texto, imagen, audio | Apache 2.0 | Hugging Face |
| Gemma 4 12B Unified | 11,95B | 256K | Texto, imagen, audio | Apache 2.0 | Hugging Face |
| Gemma 4 31B Dense | 30,7B | 256K | Texto, imagen | Apache 2.0 | Hugging Face |

Dentro de la familia, E2B-it es la opcion de menor huella de memoria con soporte de audio; E4B-it dobla parametros efectivos manteniendo 128K de contexto, y 12B Unified elimina codificadores separados (arquitectura encoder-free) a cambio de una huella mayor. No hay datos de rendimiento comparativo en la informacion disponible para contrastar con modelos de otros proveedores.

## Limitaciones y advertencias

- Sesgos: no se documentan en la model card; al ser un modelo entrenado de forma masiva, cabe esperar sesgos culturales y linguisticos, no cuantificados aqui.
- Riesgo de alucinacion: propio de modelos generativos pequenos; el mayor riesgo en tareas facticas sin verificacion externa.
- Contexto: 128K tokens es amplio, pero el sliding window de 512 tokens implica que la mayor parte de la atencion es local y la recuperacion de informacion dispersa en contextos muy largos dependera de las capas globales.
- Idioma: se declaran mas de 140 idiomas, pero el rendimiento por idioma puede variar ampliamente; no hay datos por idioma publicados.
- Licencia: el campo del repositorio indica Apache 2.0, pero el enlace de licencia apunta a la licencia especifica de Gemma 4 en ai.google.dev; conviene revisar los terminos aplicables antes de un uso comercial a gran escala.
- Duplicado comunitario: este repositorio es un espejo sin modificacion de pesos; para soporte, actualizaciones y trazabilidad se recomienda la referencia original google/gemma-4-E2B-it.
- Datos de cuantizacion y backends de inferencia no confirmados: hay que validar experimentalmente el despliegue elegido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/turkishai/gemma-4-E2B-it
- Modelo original: https://huggingface.co/google/gemma-4-E2B-it
- Revision original citada: https://huggingface.co/google/gemma-4-E2B-it/tree/4adf15748de9e1a0097b6274cee9c15836c41c37
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Pagina del fabricante: https://deepmind.google/models/gemma/
