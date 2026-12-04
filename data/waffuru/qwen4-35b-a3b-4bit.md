# Waffuru/Qwen4-35B-A3B-4bit

## Resumen

Waffuru/Qwen4-35B-A3B-4bit es una cuantizacion de 4 bits del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Waffuru. Se trata de una version comprimida del modelo original de Qwen, pensada para su ejecucion en hardware Apple Silicon mediante la libreria MLX. El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales de imagen-texto, orientado a tareas conversacionales y de generacion de texto a partir de imagenes.

La cuantizacion reduce el peso del modelo a aproximadamente 32,15 GB distribuidos en 8 fragmentos safetensors, de los cuales unos 10,2 GB corresponden a las tablas de embeddings n-grama por capa (PLE). Esta version mantiene en BF16 los pesos criticos para la estabilidad numerica, como las puertas del enrutador MoE, las normalizaciones RMSNorm, las convoluciones y el torre de vision, mientras que cuantiza a 4 bits las proyecciones lineales del decodificador, los embeddings, la cabeza de lenguaje y los expertos enrutados.

El modelo es relevante porque permite ejecutar un modelo MoE multimodal de gran tamano en equipos con memoria unificada de Apple, algo que la version completa en BF16 no permitiria. La licencia Apache 2.0 facilita su uso comercial y modificacion, aunque la informacion disponible sobre el modelo base es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con torre de vision |
| Parametros totales | 55.964.573.296 (dato real de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, group_size=64, mode="affine" (MLX); pesos criticos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 8 fragmentos, ~32,15 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidades multimodales, segun se deduce del pipeline image-text-to-text y de la presencia de una torre de vision (vision_tower) en el checkpoint. La arquitectura incluye componentes especificos como proyecciones de hiper-conexion (hyper-connection projections), proyecciones del indexador QSA, expertos compartidos y expertos enrutados (switch_mlp), asi como tablas de embeddings n-grama por capa (Per-Layer N-gram Embedding, PLE) con 16 tablas por cabeza. Estos elementos sugieren innovaciones en el mecanismo de atencion y en la representacion de contexto.

La cuantizacion realizada por Waffuru aplica 4 bits affine con group_size=64 a las proyecciones lineales del decodificador de texto, embeddings, lm_head, expertos MoE enrutados, expertos compartidos, proyecciones de hiper-conexion, proyecciones del indexador QSA y las 16 tablas PLE por cabeza. Se mantienen en BF16 las puertas del enrutador MoE, los pesos RMSNorm (con el factor 1+w plegado cuando aplica), las convoluciones GDN/PLE, los parametros A_log y dt_bias de GDN, y toda la torre de vision. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline conversational.
- Procesamiento de imagenes y texto combinados (image-text-to-text), lo que permite responder preguntas sobre imagenes.
- Razonamiento y generacion de codigo, presumiblemente heredados del modelo base Qwen4, aunque no se detallan en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se especifican idiomas soportados.
- Modo de pensamiento (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional multimodal en local: el modelo puede gestionar conversaciones que incluyan imagenes y texto, adecuado para prototipos en equipos Apple Silicon con memoria unificada suficiente (32 GB o mas).
- Analisis de documentos con imagenes: extraccion de informacion de capturas, diagramas o fotos combinada con texto, gracias a la torre de vision integrada.
- Generacion de codigo asistida en entornos de desarrollo sobre macOS: el modelo puede integrarse en editores o CLI mediante MLX, aunque no se confirma soporte de tool calling.
- Investigacion en cuantizacion y eficiencia: util como referencia para estudiar el impacto de la cuantizacion 4-bit en un MoE multimodal con componentes especiales (PLE, hiper-conexiones).
- Despliegue en estaciones de trabajo Apple con MLX: permite ejecutar un modelo de ~56B parametros totales en formato comprimido sin GPU dedicada.
- Experimentacion con modelos MoE multimodales en entornos con recursos limitados: la version 4-bit reduce el requisito de memoria frente al modelo original en BF16.
- Educacion y demos: al ser Apache 2.0, se puede usar en talleres y cursos sobre modelos multimodales y cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un modelo MLX para Apple Silicon, se usa memoria unificada. El repo pesa ~32,15 GB, por lo que se recomienda un equipo con al menos 36-48 GB de memoria unificada para dejar margen al contexto y a la cache KV.
- GPU recomendadas: Apple Silicon con memoria unificada (M1/M2/M3/M4 Pro, Max o Ultra). No esta pensado para GPU NVIDIA, ya que la libreria es MLX.
- Cabe en consumer GPU: si, en equipos Apple con memoria unificada suficiente; no en GPU consumer NVIDIA de 24 GB (RTX 4090) por el tamano del checkpoint.
- Opciones de despliegue: MLX con la herramienta Butter (comando `wbutter generate`), segun la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Waffuru/Qwen4-35B-A3B-4bit | 55.964.573.296 | no disponible | Apache 2.0 | safetensors MLX 4-bit | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | Apache 2.0 (segun tag) | no disponible | Hugging Face |
| Otros modelos MoE multimodales de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para comparar con alternativas concretas. La comparativa se limita al modelo base y a la ausencia de informacion sobre otros modelos comparables.

## Limitaciones y advertencias

- La cuantizacion 4-bit puede degradar la calidad respecto al modelo base en tareas sensibles, especialmente en razonamiento complejo o generacion de codigo, aunque no se han publicado evaluaciones.
- El modelo esta disenado para MLX y Apple Silicon; no es directamente compatible con ecosistemas CUDA como vLLM o TGI.
- No se especifican los idiomas soportados, por lo que el rendimiento en castellano es incierto.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base Qwen4-35B-A3B y las condiciones de los datos de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad; usar con cautela en produccion.
- La fecha de creacion (2026-12-04) es futura respecto a la informacion habitual, lo que puede indicar un artefacto de metadata; conviene verificar la integridad del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/Waffuru/Qwen4-35B-A3B-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta Butter (mencionada en la model card): no disponible enlace directo en la informacion proporcionada.
