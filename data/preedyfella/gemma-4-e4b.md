# Preedyfella/gemma-4-E4B

## Resumen

Gemma 4 E4B es un modelo multimodal desarrollado por Google DeepMind, publicado bajo licencia Apache 2.0. Forma parte de la familia Gemma 4, que incluye variantes densas y Mixture-of-Experts en cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B). El E4B es un modelo denso orientado a despliegue en dispositivo (telefonos de gama alta, portatiles), con 4.5B parametros efectivos y 8B contando las tablas de embeddings.

El modelo procesa texto, imagen y audio como entrada, y genera texto como salida. Incorpora una ventana de contexto de 128K tokens, soporte multilingue en mas de 140 idiomas y modos de razonamiento (thinking) configurables. Su arquitectura emplea atencion hibrida que intercala ventanas deslizantes locales con atencion global, ademas de Proportional RoPE (p-RoPE) para optimizar memoria en contextos largos.

La relevancia del modelo radica en su eficiencia: las tablas de Per-Layer Embeddings (PLE) permiten maximizar el rendimiento por parametro en despliegues locales, mientras que el soporte nativo de function calling, system prompt y agentes lo posiciona para flujos de trabajo autonomos en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida (sliding window + global), Per-Layer Embeddings (PLE), Proportional RoPE (p-RoPE) |
| Parametros totales | 7.996.156.490 (8B con embeddings; 4.5B efectivos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 42 capas con un mecanismo de atencion hibrida que intercala atencion de ventana deslizante local (512 tokens) con atencion global completa, garantizando que la capa final sea siempre global. Las capas globales emplean claves y valores unificados y Proportional RoPE (p-RoPE) para reducir el consumo de memoria en contextos largos. La innovacion clave son las Per-Layer Embeddings (PLE): cada capa decodificadora dispone de su propia tabla de embeddings por token, lo que eleva el total de parametros a 8B pero mantiene el coste computacional efectivo en 4.5B, ya que las tablas solo se usan para busquedas rapidas.

El modelo integra un codificador de vision de aproximadamente 150M de parametros y un codificador de audio de aproximadamente 300M de parametros. El vocabulario es de 262K tokens. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La model card indica que existen variantes pre-entrenadas e instruction-tuned.

## Capacidades

- Generacion de texto, razonamiento con modos de thinking configurables, codigo y matematicas.
- Procesamiento de imagen con soporte de relacion de aspecto y resolucion variables.
- Procesamiento de audio nativo (entrada de audio, salida de texto).
- Soporte nativo de function calling / tool calling.
- Capacidades agenticas y razonamiento multi-paso.
- Soporte multilingue en mas de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones estructuradas y controlables.
- Capacidad de procesar video (mencionada en la model card de la familia).

## Casos de uso

- Asistente en dispositivo movil: el modelo cabe en telefonos de gama alta gracias a sus 4.5B parametros efectivos y su diseno optimizado para ejecucion local, permitiendo asistentes con contexto de 128K tokens sin conexion a servidores.
- Atencion al cliente multimodal: puede gestionar conversaciones multi-turno con contexto largo, aceptando capturas de pantalla o notas de voz del usuario y respondiendo en mas de 140 idiomas.
- Transcripcion y analisis de audio: gracias a su codificador de audio de ~300M de parametros, puede procesar grabaciones y generar resumenes o respuestas textuales en un solo pipeline.
- Agentes autonomos con function calling: el soporte nativo de tool calling y razonamiento multi-paso permite construir agentes que consultan APIs, ejecutan busquedas y encadenan acciones en entornos de recursos limitados.
- Generacion de codigo asistida en portatiles: con 128K de contexto y capacidades de codigo mejoradas, puede integrarse en editores locales para autocompletado y refactorizacion sin depender de la nube.
- Analisis de documentos con imagenes: la entrada de imagen con resolucion variable permite procesar facturas, formularios o graficos y extraer informacion estructurada mediante salida de texto.
- Prototipado rapido en investigacion: al ser Apache 2.0 y ejecutable en hardware de consumo, sirve para experimentar con tecnicas de razonamiento, multimodalidad y agentes sin costes de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 8B parametros totales, en FP16 requeriria aproximadamente 16 GB, y en cuantizacion de 4 bits alrededor de 4-5 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: el modelo esta disenado para ejecucion en dispositivos de gama alta y portatiles; en servidor se beneficiaria de GPUs con al menos 16 GB de VRAM para FP16.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas en cuantizacion reducida, aunque no hay datos oficiales confirmados.
- Opciones de despliegue: transformers (libreria indicada en la model card); no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia |
|---|---|---|---|---|
| Gemma 4 E4B | 4.5B efectivos (8B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 |
| Gemma 4 E2B | 2.3B efectivos (5.1B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 |
| Gemma 4 12B Unified | 11.95B | 256K | Texto, imagen, audio | Apache 2.0 |
| Gemma 4 26B A4B (MoE) | 25.2B totales / 3.8B activos | 256K | Texto, imagen | Apache 2.0 |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado datos de sesgos en la informacion disponible; como modelo entrenado con datos web a gran escala, es probable que herede sesgos presentes en esos datos.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan tasas especificas.
- La ventana de contexto es de 128K tokens, inferior a los 256K de las variantes de mayor tamano de la familia.
- No se especifican los idiomas concretos soportados dentro de los "mas de 140" mencionados.
- La licencia Apache 2.0 permite uso comercial, pero la model card enlaza a una licencia especifica de Gemma 4 (`gemma_4_license`) que conviene revisar para confirmar terminos adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado en la misma fecha; se trata de una publicacion reciente sin validacion de la comunidad.
- No se confirma soporte de herramientas de despliegue habituales (vLLM, llama.cpp, Ollama), lo que puede limitar opciones de produccion.
- No hay informacion sobre cuantizaciones oficiales ni sobre el proceso de entrenamiento (RLHF/DPO), lo que dificulta evaluar su alineacion.

## Enlaces

- Hugging Face: https://huggingface.co/Preedyfella/gemma-4-E4B
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de modelos Gemma: https://deepmind.google/models/gemma/
