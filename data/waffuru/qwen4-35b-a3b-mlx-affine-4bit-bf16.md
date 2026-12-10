# Waffuru/Qwen4-35B-A3B-mlx-affine-4bit-bf16

## Resumen

Waffuru/Qwen4-35B-A3B-mlx-affine-4bit-bf16 es una cuantizacion de 4 bits en formato MLX del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario Waffuru. Se trata de una variante orientada a la inferencia eficiente en hardware Apple Silicon y otras plataformas con soporte nativo de BF16, que reduce el peso del modelo original hasta unos 32,64 GB distribuidos en ocho shards de safetensors. El modelo base pertenece a la familia Qwen4, una arquitectura Mixture of Experts (MoE) con capacidades multimodales de imagen-texto a texto.

La cuantizacion emplea el modo affine de MLX con `bits=4` y `group_size=64`, manteniendo escalas y sesgos en BF16, ademas de preservar en BF16 (o F32 para `A_log`) componentes sensibles como las puertas del router MoE, los pesos RMSNorm, las convoluciones GDN/PLE y el tower de vision. Esto permite conservar la fidelidad numerica en las partes criticas del modelo mientras se reduce drasticamente el coste de memoria de las proyecciones lineales y los expertos enrutados.

El interes actual de esta ficha radica en que ofrece una via practica para ejecutar un MoE multimodal de gran tamano en equipos de consumo con Apple Silicon (M4/M5 con BF16 nativo) mediante la herramienta Butter, y en hardware NVIDIA Ampere o superior. La licencia Apache 2.0 facilita su adopcion en entornos comerciales, aunque la informacion publica sobre el modelo base y sus capacidades es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con Multi-Token Prediction (MTP), hyper-connections, QSA indexer y Per-Layer N-gram Embedding (PLE) |
| Parametros totales | 56.823.198.064 (~56,8 mil millones, segun safetensors) |
| Parametros activos | no disponible (el nombre indica 35B-A3B, es decir, ~3 mil millones activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine MLX (`bits=4`, `group_size=64`, escalas y sesgos BF16); existe variante F16 del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 8 shards, ~2.674 tensores, ~32,64 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts que incorpora varios componentes tecnicos destacables segun la model card de la cuantizacion: hyper-connections (proyecciones de conexion entre capas), un indexer QSA (proyecciones de indexado), tablas de Per-Layer N-gram Embedding (PLE) por cabeza (16 tablas) y una cabeza de Multi-Token Prediction (MTP) con su propio decoder. Ademas incluye un tower de vision, lo que lo convierte en un modelo multimodal de imagen-texto a texto.

La cuantizacion de Waffuru aplica 4-bit affine a las proyecciones lineales del decoder de texto, embeddings, `lm_head`, expertos MoE enrutados (`switch_mlp`), expertos compartidos, proyecciones de hyper-connection, proyecciones del indexer QSA, la cabeza y decoder de MTP y las 16 tablas PLE. Se mantienen en BF16 las puertas del router MoE, los pesos RMSNorm (con el truco `1 + w` plegado), las convoluciones GDN/PLE, los parametros `A_log` (en F32) y `dt_bias`, y el tower de vision completo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo chat, segun el ejemplo de uso con Butter.
- Procesamiento de imagen-texto a texto (pipeline `image-text-to-text`), con tower de vision preservado en BF16.
- Razonamiento multi-paso y decodificacion con Multi-Token Prediction (MTP), que acelera la generacion al predecir varios tokens por paso.
- Capacidades de codigo y matematicas: no confirmadas explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas no esta cumplimentado.
- Modo thinking: no disponible en la informacion proporcionada.
- Ejecucion local en Apple Silicon mediante MLX y la herramienta Butter, con soporte de decodificacion especulativa (`WBUTTER_SPEC_EXEC=1`).

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y la cuantizacion 4-bit permiten ejecutar un MoE de ~56,8 mil millones de parametros en equipos M4/M5 con BF16 nativo, usando Butter como runtime y sin necesidad de GPU dedicada.
- Asistente conversacional multimodal en escritorio: al conservar el tower de vision en BF16, el modelo puede procesar imagenes junto con texto para tareas de descripcion, respuesta a preguntas visuales o analisis de capturas, en un flujo de chat local.
- Prototipado de agentes con MTP: la cabeza de Multi-Token Prediction y la decodificacion especulativa de Butter reducen la latencia por token, lo que resulta util para iterar rapidamente en prototipos de agentes y pipelines multi-paso.
- Despliegue en hardware NVIDIA Ampere o superior: la variante BF16 es adecuada para GPUs con soporte nativo de BF16, permitiendo servir el modelo cuantizado en entornos con CUDA.
- Investigacion sobre cuantizacion MoE: el repositorio documenta con detalle que tensores se cuantizan y cuales se preservan, lo que lo convierte en un caso de estudio para evaluar el impacto de la cuantizacion selectiva en modelos con router, hyper-connections y PLE.
- Evaluacion comparativa de variantes de cuantizacion: al existir una version F16 del mismo autor, se puede comparar fidelidad y velocidad entre BF16 nativo y F16 emulado en hardware Apple M1-M3.
- Generacion de codigo en produccion: no confirmado; no hay evidencia en la informacion disponible de capacidades especificas de codigo ni de integracion en CI/CD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa ~32,64 GB en safetensors; se necesita al menos esa cantidad de memoria unificada o VRAM, mas overhead del runtime, para cargar el modelo cuantizado.
- GPU recomendadas: Apple M4/M5 (BF16 nativo) para la variante BF16; en Apple M1-M3 se recomienda la variante F16 del mismo autor para evitar conversion en tiempo de carga. En NVIDIA, Ampere o superior (A100, H100, RTX 30/40 series) por soporte nativo de BF16.
- Cabe en GPU de consumo: si, en GPUs con al menos ~33-40 GB de VRAM o en equipos Apple Silicon con memoria unificada suficiente (configuraciones de 48 GB o mas recomendables). No cabe en GPUs de 24 GB sin offloading.
- Opciones de despliegue: MLX con la herramienta Butter (`wbutter generate`), que soporta modo chat y decodificacion especulativa. Otras opciones como vLLM, llama.cpp, Ollama o TGI no estan confirmadas para este formato MLX.
- Latencia y throughput: no disponibles; no se proporcionan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Waffuru/Qwen4-35B-A3B-mlx-affine-4bit-bf16 | ~56,8 B totales (MoE) | no disponible | apache-2.0 | safetensors MLX 4-bit | Cuantizacion MLX para Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | ~56,8 B totales (MoE) | no disponible | apache-2.0 | safetensors | Modelo original sin cuantizar |
| Waffuru/Qwen4-35B-A3B-mlx-affine-4bit-f16 | ~56,8 B totales (MoE) | no disponible | apache-2.0 | safetensors MLX 4-bit | Variante F16 para M1-M3 |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede degradar la calidad respecto al modelo base, especialmente en tareas de razonamiento complejo o generacion de codigo; no se han publicado evaluaciones que cuantifiquen esta perdida.
- El modelo base Qwen4-35B-A3B no cuenta con informacion publica detallada en esta ficha sobre sesgos, datos de entrenamiento o alineacion; se desconoce el riesgo de alucinacion especifico.
- El campo de idiomas no esta cumplimentado, por lo que no se puede garantizar un rendimiento multilingue homogeneo.
- La longitud de contexto no esta disponible, lo que limita la planificacion de cargas con ventanas largas.
- La variante BF16 requiere hardware con soporte nativo de BF16; en Apple M1-M3 se recomienda usar la variante F16 para evitar conversion en tiempo de carga.
- El formato MLX restringe el despliegue a ecosistemas compatibles (Apple Silicon y Butter); no hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen4-35B-A3B y de los pesos originales antes de desplegar en produccion.
- El repositorio tiene pocas descargas (512) y un solo like, lo que sugiere validacion comunitaria limitada; conviene probar exhaustivamente antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Waffuru/Qwen4-35B-A3B-mlx-affine-4bit-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante F16 del mismo autor: https://huggingface.co/Waffuru/Qwen4-35B-A3B-mlx-affine-4bit-f16
- Herramienta Butter: no se proporciona enlace directo en la informacion disponible.
