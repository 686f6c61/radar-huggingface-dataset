# pbezerra/Qwen3.5-9B-NVFP4

## Resumen

`pbezerra/Qwen3.5-9B-NVFP4` es una version cuantizada a 8 bits en formato NVFP4 del modelo multimodal Qwen3.5-9B-Base, desarrollado originalmente por el equipo Qwen (Alibaba). El modelo original es un modelo de lenguaje causal con codificador de vision, pensado para tareas de razonamiento, codigo, agentes y comprension visual, con una arquitectura hibrida que combina Gated Delta Networks (atencion lineal) y atencion completa con mezcla dispersa de expertos.

La relevancia de esta variante concreta radica en su cuantizacion NVFP4 (8 bits) generada con NVIDIA ModelOpt, que reduce el peso del repositorio a 8,4 GB y facilita el despliegue en GPUs con soporte nativo de FP4, manteniendo los 262 144 tokens de contexto nativo del modelo base (extensible hasta 1 010 000). El modelo original esta disenado para 201 idiomas y dialectos, con entrenamiento de fusion temprana multimodal y RL a gran escala.

Al tratarse de un repositorio reciente (creado y actualizado el 31 de diciembre de 2026) con 0 descargas y 0 likes, debe considerarse una publicacion inicial sin validacion comunitaria extensa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida causal LM con Vision Encoder: 8 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)); atencion lineal + atencion completa + MoE disperso |
| Parametros totales | 9B (segun model card del modelo base) |
| Parametros activos | no disponible (la model card describe MoE disperso pero no indica numero de activos) |
| Longitud de contexto | 262 144 tokens nativos; extensible hasta 1 010 000 |
| Tipos de cuantizacion | NVFP4 (8 bits, generada con ModelOpt) |
| Idiomas soportados | 201 idiomas y dialectos (segun la model card del modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compatible con Transformers) |

Detalles arquitectonicos adicionales del modelo base: dimension oculta 4096, 32 capas, embedding de tokens 248 320 (padded), Gated DeltaNet con 32 cabezas lineales para V y 16 para QK (dimension de cabeza 128), Gated Attention con 16 cabezas Q y 4 KV (dimension 256, RoPE 64), FFN con dimension intermedia 12288, y MTP entrenado con multiples pasos.

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura hibrida en la que cada bloque de 4 capas combina 3 capas de Gated DeltaNet (atencion lineal recurrente) con 1 capa de Gated Attention (atencion completa), mas una red FFN por capa. Esta combinacion busca alto throughput de inferencia con baja latencia, reduciendo el coste cuadratico de la atencion clasica en contextos largos. Ademas, incorpora mezcla dispersa de expertos (MoE) en las FFN y fue entrenado con MTP (multi-token prediction) en varios pasos, lo que habilita decodificacion especulativa nativa.

El entrenamiento combina pre-entrenamiento y post-entrenamiento con fusion temprana multimodal (early fusion sobre tokens de imagen y texto), RL escalado a entornos con millones de agentes y distribuciones de tareas progresivamente complejas, y una infraestructura de entrenamiento asincrono de RL. La model card afirma paridad con Qwen3 en razonamiento y superacion de Qwen3-VL en comprension visual, razonamiento, codigo y agentes, aunque no se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset en la informacion disponible.

La variante NVFP4 ha sido cuantizada a 8 bits con ModelOpt, lo que reduce el tamano del repo a 8,4 GB. No se detalla el calibrado, la receta de cuantizacion ni si se aplico a pesos y activaciones.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso.
- Comprension de imagenes y entrada imagen-texto (`image-text-to-text`).
- Generacion y depuracion de codigo.
- Razonamiento matematico y tareas STEM.
- Soporte de contexto largo: 262 144 tokens nativos, extendible a 1 010 000.
- Capacidad multilingue amplia: 201 idiomas y dialectos segun la model card del base.
- Compatibilidad declarada con Transformers, vLLM, SGLang y KTransformers.
- Compatible con endpoints (tag `endpoints_compatible`).
- Capacidades de agente y entornos multi-agente derivadas del entrenamiento con RL a gran escala (segun la model card).
- No se confirma en la informacion disponible soporte explicito de tool calling, modo thinking, audio u otras modalidades.

## Casos de uso

- Atencion al cliente multilingue: el modelo puede gestionar conversaciones multi-turno en 201 idiomas y sostener contexto largo (262 144 tokens), lo que permite arrastrar historiales extensos y documentacion de producto en una sola ventana.
- Analisis de documentos con imagenes: al aceptar entrada imagen-texto, puede extraer informacion de capturas, formularios escaneados o graficos y responder preguntas sobre ellos en un mismo pipeline.
- Generacion de codigo asistida: integrable via Transformers o vLLM en herramientas de autocompletado y refactorizacion, aprovechando su rendimiento en benchmarks de codigo y su contexto extensible hasta 1M de tokens para repositorios grandes.
- Razonamiento sobre bases de codigo extensas: con contexto de hasta 1 010 000 tokens, es adecuado para revisiones de repositorios completos o analisis de incidencias con trazas largas.
- Agentes autonomos y flujos multi-paso: el entrenamiento con RL en entornos multi-agente y la arquitectura MoE orientada a throughput lo hacen adecuado para orquestacion de tareas con muchas llamadas.
- Despliegue en GPUs con soporte FP4: la cuantizacion NVFP4 reduce el peso a 8,4 GB, facilitando servir el modelo en infraestructura con aceleracion FP4 propia de NVIDIA para obtener mayor throughput.
- Asistente de analisis STEM: su rendimiento en MMLU-Pro (82,5) y MMLU-Redux (91,4 segun la tabla parcial de la model card) lo posiciona para tareas de explicacion tecnica y resolucion de problemas.
- Procesamiento de imagenes medicas o industriales asistido: combinando vision y contexto largo, puede revisar series de imagenes con informes textuales asociados, siempre con supervision humana.

## Benchmarks y rendimiento

La model card del modelo base incluye una tabla comparativa parcial. Los datos disponibles para Qwen3.5-9B son:

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80,8 | 74,8 | 82,7 | 80,9 | 82,5 | 79,1 |
| MMLU-Redux | 91,0 | 87,8 | 92,5 | 91,4 | 91,4 | no disponible |

El resto de la tabla de benchmarks (codigo, matematicas, vision, agentes) no esta disponible en la informacion proporcionada: la model card se corta tras la fila de MMLU-Redux. No se han publicado resultados especificos de la version NVFP4 en la informacion disponible; los valores anteriores corresponden al modelo base Qwen3.5-9B y no deben atribuirse directamente a la variante cuantizada.

## Requisitos de hardware

- VRAM estimada: el repo pesa 8,4 GB en NVFP4 (8 bits). A esa cifra hay que sumar la cache KV y los buffers de inferencia, que crecen con la longitud de contexto (hasta 262 144 tokens nativos). Para contexto corto y batch pequeno, el modelo deberia caber en GPUs de 12-16 GB; para contextos muy largos se requiere mas memoria.
- GPUs recomendadas: tarjetas NVIDIA con soporte nativo de FP4 (generacion Blackwell) para aprovechar la cuantizacion NVFP4; en GPUs Ampere/Hopper el formato puede requerir de-cuantizacion o kernels especificos y perder ventaja.
- GPU de consumo: es probable que quepa en RTX 4090 (24 GB) en contexto moderado, siempre que el runtime soporte NVFP4; en GPUs sin soporte FP4 el rendimiento y la compatibilidad no estan garantizados.
- Opciones de despliegue: Transformers, vLLM, SGLang y KTransformers segun la model card; llama.cpp y Ollama no se mencionan para esta variante NVFP4.
- Latencia y throughput: no disponibles; no se han publicado mediciones para la version NVFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B (base) | 9B | 262 144 (ext. 1M) | 82,5 | apache-2.0 | Hugging Face |
| Qwen3.5-9B-NVFP4 (este) | 9B (8 bits) | 262 144 (ext. 1M) | no disponible para la variante | apache-2.0 | Hugging Face (0 descargas) |
| Qwen3.5-4B | no disponible | no disponible | 79,1 | apache-2.0 | Hugging Face |
| GPT-OSS-20B | 20B | no disponible | 74,8 | no disponible | no disponible |
| Qwen3-30BA3B-Thinking-2507 | 30B (MoE) | no disponible | 80,9 | no disponible | no disponible |

La comparativa se limita a los datos de la tabla de la model card; no hay informacion sobre el rendimiento de la variante NVFP4 frente a otras cuantizaciones (GGUF, AWQ, GPTQ) del mismo modelo.

## Limitaciones y advertencias

- Repositorio sin validacion: 0 descargas, 0 likes y creado el mismo dia de la consulta; no hay evidencia comunitaria de que la cuantizacion NVFP4 preserve la calidad del modelo base.
- Riesgo de degradacion por cuantizacion: no se publican evaluaciones de la variante NVFP4; el rendimiento real en tareas sensibles (codigo, matematicas, vision) puede diferir de los benchmarks del base.
- Dependencia de hardware: NVFP4 requiere soporte especifico (idealmente GPUs Blackwell); en otras GPUs puede no cargar o perder eficiencia.
- Alucinacion: como todo LLM, puede generar contenido incorrecto, especialmente en contextos muy largos o tareas de conocimiento especifico; no hay datos de tasas de alucinacion.
- Sesgos: no se documentan sesgos conocidos del modelo base ni de la cuantizacion en la informacion disponible.
- Idiomas: se declaran 201 idiomas y dialectos, pero no hay evaluaciones por idioma; el rendimiento en idiomas de baja资源 puede ser desigual.
- Licencia: apache-2.0 permite uso comercial, pero el enlace de licencia apunta al repositorio de Qwen3.5-9B; conviene verificar terminos del modelo base antes de produccion.
- Metadatos incompletos: la model card se corta y no incluye la seccion completa de benchmarks ni detalles de cuantizacion; los parametros activos del MoE no se especifican.
- No se confirma soporte de tool calling ni modo thinking en la informacion disponible, por lo que no deben asumirse en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/pbezerra/Qwen3.5-9B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia (apuntada por la model card): https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
