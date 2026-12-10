# Waffuru/Qwen4-35B-A3B-4bit

## Resumen

Waffuru/Qwen4-35B-A3B-4bit es una cuantizacion de 4 bits en formato MLX affine del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario Waffuru. Se trata de una variante orientada a la inferencia eficiente en hardware Apple Silicon (y tambien en GPUs NVIDIA Ampere o superiores), que reduce el peso del modelo original manteniendo las escalas y sesgos en BF16 para preservar la precision numerica en equipos con soporte nativo de BF16.

El modelo base es un Mixture-of-Experts (MoE) de Qwen con arquitectura qwen4_moe, disenado para tareas multimodales de imagen-texto a texto. La cuantizacion afecta a las proyecciones lineales del decodificador de texto, embeddings, lm_head, expertos enrutados y compartidos, proyecciones de hyper-connection, el indexador QSA, la cabeza de Multi-Token Prediction (MTP) y las tablas de Per-Layer N-gram Embedding (PLE). Se mantienen en BF16 las puertas del router MoE, los pesos RMSNorm, las convoluciones GDN/PLE, los parametros A_log/dt_bias y la torre de vision.

Es relevante ahora porque permite ejecutar un modelo MoE de gran tamano (56.8 mil millones de parametros totales) en entornos con memoria limitada, como equipos Apple con M4/M5, y porque incorpora innovaciones del modelo base como hyper-connections, atencion QSA, Multi-Token Prediction y embeddings n-gram por capa, que mejoran la eficiencia del decodificado y la calidad del razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (Mixture-of-Experts, transformer multimodal) |
| Parametros totales | 56.823.198.064 (~56.8 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine (group_size=64), escalas y sesgos en BF16; variante f16 disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 8 shards, ~32.64 GB; repo de 34.2 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con enrutamiento por token, en la que solo se activan un subconjunto de expertos por paso (el sufijo A3B sugiere aproximadamente 3 mil millones de parametros activos, aunque este dato no se confirma en la informacion disponible). Incluye componentes avanzados: hyper-connections en las proyecciones, un indexador QSA (probablemente attention con indexado disperso), una cabeza de Multi-Token Prediction (MTP) para decodificacion especulativa, y tablas de Per-Layer N-gram Embedding (PLE) de 16 cabezas que representan unos 10.2 GB del total de pesos. Tambien incorpora una torre de vision para el procesamiento de imagenes, lo que habilita la pipeline image-text-to-text.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La cuantizacion realizada por Waffuru mantiene en BF16 los elementos criticos para la estabilidad numerica (puertas del router, normalizaciones, convoluciones y parametros de control GDN), mientras que cuantiza a 4 bits affine las proyecciones densas y los expertos MoE, logrando una reduccion de tamano significativa (de un modelo original presumiblemente de mas de 100 GB a ~32.64 GB) con perdida de precision controlada.

## Capacidades

- Generacion de texto y razonamiento multimodal: acepta entradas de imagen y texto y produce respuestas textuales.
- Procesamiento de imagenes: la torre de vision se mantiene en BF16, lo que preserva la calidad de las representaciones visuales.
- Razonamiento multi-paso y decodificacion especulativa: la cabeza MTP permite generar varios tokens por paso, acelerando la inferencia.
- Embeddings n-gram por capa (PLE): mejora la modelizacion de dependencias locales y la eficiencia en contexto largo.
- Soporte de conversacion multi-turno: pipeline conversational y plantilla de chat incluida (chat_template.jinja).
- Capacidades multilingues: no disponible (los idiomas no se detallan en la informacion).
- Tool calling / function calling: no disponible (no se menciona en la model card).
- Modo thinking: no disponible (no se menciona en la informacion).
- Cuantizacion eficiente: disenado para ejecucion en MLX con soporte BF16 nativo; variante f16 para hardware que emula BF16.

## Casos de uso

- Asistente multimodal en local para Apple Silicon: gracias a la cuantizacion 4-bit y al soporte MLX, el modelo puede ejecutarse en equipos Mac con M4/M5 para tareas de descripcion de imagenes, respuesta a preguntas visuales y generacion de texto, sin necesidad de GPU dedicada.
- Analisis de documentos con imagenes: el modelo puede procesar capturas, diagramas o figuras junto con texto para extraer informacion y generar resumenes, aprovechando la torre de vision en BF16.
- Generacion de codigo asistida en entornos de desarrollo: aunque no se confirma tool calling, el modelo puede emplearse para autocompletar codigo y explicar fragmentos, integrándose en editores o pipelines locales.
- Prototipado rapido de aplicaciones conversacionales: la plantilla de chat y el pipeline conversational permiten desplegar chatbots multi-turno en entornos de investigacion con recursos limitados.
- Investigacion en eficiencia de modelos MoE: la cuantizacion selectiva (BF16 en router y normas, 4-bit en expertos) sirve como caso de estudio para analizar el impacto de la cuantizacion en modelos con enrutamiento disperso.
- Evaluacion de decodificacion especulativa: la cabeza MTP cuantizada permite experimentar con generacion multi-token en MLX y medir aceleraciones en hardware Apple.
- Despliegue en estaciones de trabajo con GPU NVIDIA Ampere o superior: la variante BF16 es adecuada para servidores con soporte nativo de BF16, permitiendo inferencia multimodal en entornos con memoria de GPU limitada (por ejemplo, 24-48 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repo ocupa ~32.64 GB en safetensors; en MLX se carga en memoria unificada, por lo que se recomienda al menos 36-40 GB de RAM unificada para margen de trabajo.
- GPU recomendadas: Apple M4/M5 (soporte BF16 nativo) para la variante bf16; Apple M1-M3 deben usar la variante f16 para evitar conversion en carga. En NVIDIA, GPUs Ampere o superiores (A100, H100, RTX 3090/4090) con al menos 40 GB de VRAM para la variante bf16.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) no cabria completa en VRAM, pero podria ejecutarse con offloading a RAM del sistema; en Apple Silicon con 64 GB o mas es viable sin problemas.
- Opciones de despliegue: MLX (libreria nativa), Butter (herramienta de generacion con soporte WBUTTER_SPEC_EXEC=1 para decodificacion especulativa). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Waffuru/Qwen4-35B-A3B-4bit | 56.8 B | no disponible | Apache 2.0 | safetensors MLX 4-bit | Cuantizacion MLX, vision, MTP, PLE |
| Qwen/Qwen4-35B-A3B (base) | no disponible (presumiblemente similar) | no disponible | Apache 2.0 | safetensors BF16 | Modelo original sin cuantizar, mayor peso |
| Waffuru/Qwen4-35B-A3B-mlx-affine-4bit-f16 | 56.8 B | no disponible | Apache 2.0 | safetensors MLX 4-bit f16 | Variante para hardware que emula BF16 (M1-M3) |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede introducir perdida de precision en tareas que requieren alta fidelidad numerica, especialmente en razonamiento matematico complejo o generacion de codigo muy tecnico.
- El modelo base puede presentar sesgos conocidos en datos de entrenamiento; no se detallan en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos generativos, agravado potencialmente por la cuantizacion.
- Longitud de contexto no especificada; se desconoce si la cuantizacion afecta a la ventana maxima.
- Idiomas soportados no disponibles; no se garantiza un rendimiento uniforme en castellano.
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base y de los datos de entrenamiento originales.
- El modelo esta disenado para MLX y Butter; no se garantiza compatibilidad con otros runners (vLLM, llama.cpp) sin conversion adicional.
- La variante bf16 requiere hardware con soporte nativo de BF16; en M1-M3 se recomienda la variante f16 para evitar conversion en carga.
- No se han publicado benchmarks que validen el rendimiento tras la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Waffuru/Qwen4-35B-A3B-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante f16: https://huggingface.co/Waffuru/Qwen4-35B-A3B-mlx-affine-4bit-f16
- Herramienta Butter: no disponible (no se proporciona URL en la informacion)
