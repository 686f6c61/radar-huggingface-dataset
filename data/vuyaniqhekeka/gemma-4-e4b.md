# vuyaniqhekeka/gemma-4-E4B

## Resumen

Gemma 4 E4B es un modelo multimodal de la familia Gemma 4 desarrollada por Google DeepMind, publicado en el repositorio de Hugging Face por el usuario vuyaniqhekeka. Se trata de un modelo any-to-any que procesa texto, imagen y audio como entrada y genera texto como salida. Con 7.996.156.490 parametros totales segun los pesos en safetensors, corresponde a la variante "effective 4B" de la familia, que emplea tablas de embeddings por capa (Per-Layer Embeddings, PLE) para maximizar la eficiencia en despliegues on-device: 4,5B parametros efectivos y 8B contando embeddings.

El modelo resuelve tareas de generacion de texto, razonamiento, codigo y comprension multimodal en entornos con recursos limitados, desde telefonos de gama alta hasta portatiles. Incorpora una ventana de contexto de 128K tokens, soporte nativo del rol `system`, function calling y modos de razonamiento configurables. Su relevancia actual radica en que democratiza capacidades frontier en dispositivos de borde, con licencia Apache 2.0 y pesos abiertos.

La arquitectura combina atencion hibrida con ventanas deslizantes locales de 512 tokens intercaladas con atencion global, RoPE proporcional (p-RoPE) en las capas globales y claves/valores unificados para reducir el consumo de memoria en contextos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atencion hibrida (sliding window local + global), PLE |
| Parametros totales | 7.996.156.490 (~8B con embeddings; 4,5B efectivos) |
| Parametros activos | No aplica (modelo denso; la variante MoE es 26B A4B) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Mas de 140 idiomas (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas | 42 |
| Ventana deslizante | 512 tokens |
| Vocabulario | 262K tokens |
| Modalidades | Texto, imagen, audio (entrada); texto (salida) |
| Encoder de vision | ~150M parametros |
| Encoder de audio | ~300M parametros |
| Libreria | transformers |
| Pipeline | any-to-any |

## Arquitectura y entrenamiento

Gemma 4 E4B es un transformer decoder-only denso de 42 capas con un mecanismo de atencion hibrida que intercala capas de atencion local con ventana deslizante de 512 tokens y capas de atencion global, garantizando que la capa final sea siempre global. Las capas globales emplean claves y valores unificados junto con RoPE proporcional (p-RoPE) para optimizar el consumo de memoria en contextos largos de hasta 128K tokens. El vocabulario es de 262K tokens.

La innovacion clave de las variantes E2B y E4B es el uso de Per-Layer Embeddings (PLE): en lugar de anadir mas capas o parametros al decodificador, cada capa recibe su propia tabla de embeddings pequena por token. Estas tablas son grandes en numero de parametros pero solo se usan para consultas rapidas, lo que explica la diferencia entre los 8B parametros totales y los 4,5B efectivos. El modelo integra encoders dedicados de vision (~150M) y audio (~300M) que proyectan las modalidades al espacio de embeddings del LLM. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (thinking modes).
- Comprension de imagenes con soporte de relacion de aspecto y resolucion variables.
- Procesamiento de audio nativo, incluyendo entrada de voz.
- Comprension de video (segun la model card, todas las variantes procesan video).
- Generacion de codigo y capacidades agenticas mejoradas.
- Function calling / tool calling nativo.
- Soporte nativo del rol `system` para conversaciones estructuradas y controlables.
- Multilingue en mas de 140 idiomas.
- Capacidades de agente autonomo y razonamiento multi-paso.

## Casos de uso

- Asistencia en movil y portatil: el modelo, con 4,5B parametros efectivos, esta disenado para ejecucion local en telefonos de gama alta y portatiles, permitiendo asistentes personales sin conexion con contexto de 128K tokens.
- Atencion al cliente multimodal: puede gestionar conversaciones multi-turno con contexto largo e interpretar imagenes o audio enviados por el usuario (capturas, notas de voz) gracias a sus encoders de vision y audio.
- Transcripcion y analisis de audio: la entrada de audio nativa permite procesar reuniones o notas de voz y generar resumenes o respuestas textuales en el mismo modelo.
- Generacion de codigo en pipelines: el soporte de function calling y el rol `system` permiten integrarlo en herramientas de CI/CD o asistentes de IDE para autocompletado y refactorizacion.
- Agentes autonomos multi-paso: las capacidades agenticas y el razonamiento configurable lo hacen adecuado para flujos que requieren planificacion y llamadas a herramientas externas.
- Procesamiento de documentos con imagenes: extraccion de informacion de formularios, facturas o capturas mediante la comprension de imagen y el contexto extendido para documentos largos.
- Aplicaciones multilingues: con mas de 140 idiomas, sirve para traduccion y atencion en mercados internacionales desde un unico modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~8B parametros totales, en FP16 requeriria aproximadamente 16 GB, y en cuantizaciones de 8 bits o 4 bits se reduciria de forma proporcional (estimacion no confirmada en la informacion).
- GPU recomendadas: no especificadas en la informacion; por tamano, encaja en GPUs de consumo como RTX 4090 para FP16, y en GPUs profesionales (A100, H100) para despliegues de mayor throughput.
- Cabe en GPU de consumo: previsiblemente si, dado el diseno on-device de las variantes E; no confirmado con cifras oficiales.
- Opciones de despliegue: transformers (libreria indicada); no se detallan otras opciones como vLLM, llama.cpp u Ollama en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia |
|---|---|---|---|---|
| Gemma 4 E4B | 8B totales (4,5B efectivos) | 128K | Texto, imagen, audio | Apache 2.0 |
| Gemma 4 E2B | 5,1B totales (2,3B efectivos) | 128K | Texto, imagen, audio | Apache 2.0 |
| Gemma 4 12B Unified | 11,95B | 256K | Texto, imagen, audio | Apache 2.0 |
| Gemma 4 26B A4B (MoE) | 25,2B totales (3,8B activos) | 256K | Texto, imagen | Apache 2.0 |

No se dispone de datos de rendimiento comparativo (benchmarks) en la informacion proporcionada para contrastar con modelos de otros desarrolladores.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no cuantificado en la informacion.
- El contexto maximo es de 128K tokens, inferior a los 256K de las variantes 12B, 26B A4B y 31B.
- La licencia Apache 2.0 permite uso comercial, pero la model card enlaza a una licencia especifica de Gemma 4 (`license_link`); conviene verificar los terminos exactos antes de un despliegue comercial.
- El repositorio tiene solo 28 descargas y 0 likes, y fue publicado por un usuario individual (vuyaniqhekeka) en lugar de la organizacion oficial de Google; se recomienda validar la procedencia y autenticidad de los pesos antes de usarlos en produccion.
- No se dispone de informacion sobre cuantizaciones oficiales ni sobre el proceso de entrenamiento (tokens, dataset, RLHF/DPO), lo que limita la evaluacion de su comportamiento en dominios especificos.

## Enlaces

- Hugging Face: https://huggingface.co/vuyaniqhekeka/gemma-4-E4B
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de modelos Gemma de DeepMind: https://deepmind.google/models/gemma/
