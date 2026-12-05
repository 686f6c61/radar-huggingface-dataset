# Waffuru/Qwen4-35B-A3B-mlx-affine-4bit-bf16

## Resumen

Waffuru/Qwen4-35B-A3B-mlx-affine-4bit-bf16 es una cuantizacion de 4 bits en formato MLX del modelo Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen (Alibaba). Se trata de una variante MoE (mixture of experts) multimodal de tipo image-text-to-text, pensada para ejecucion local en hardware de Apple Silicon con soporte nativo de BF16, como los chips M4 y M5. La cuantizacion la firma el usuario Waffuru y emplea cuantizacion afin de 4 bits con group_size=64 y escalas y sesgos en BF16.

El modelo resuelve el problema de desplegar un MoE multimodal de gran tamano (55.964.573.296 parametros totales segun los pesos safetensors, con 35B nominales y 3B activos por token) en equipos de sobremesa y portatiles con memoria unificada, reduciendo el repositorio a unos 32,2 GB repartidos en 8 shards de safetensors. Es relevante ahora porque permite inferencia local de un modelo multimodal con arquitectura MoE en Macs modernos, sin depender de GPUs dedicadas de centro de datos.

La licencia es Apache 2.0, lo que facilita el uso comercial. La model card no detalla la longitud de contexto ni los idiomas soportados, y no se han publicado resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con GDN, hyper-connections, QSA indexer y Per-Layer N-gram Embedding (PLE) |
| Parametros totales | 55.964.573.296 (segun safetensors); denominacion comercial 35B-A3B |
| Parametros activos | 3B (segun el nombre del modelo; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, group_size=64, escalas y sesgos en BF16; pesos no cuantizados en BF16; A_log en F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), 8 shards, ~32,15 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE multimodal con innovaciones tecnicas especificas que se deducen de la model card: hyper-connections en las proyecciones, un QSA indexer, capas GDN con convoluciones conv1d y parametros A_log/dt_bias, y tablas Per-Layer N-gram Embedding (PLE) por cabeza (16 tablas). El modelo original combina un decodificador de texto con una torre de vision (model.vision_tower.*), lo que habilita la tarea image-text-to-text. La cuantizacion mantiene en BF16 los gates del router MoE, los pesos RMSNorm (con el factor 1 + w plegado), las convoluciones GDN/PLE y la torre de vision completa, mientras que cuantiza a 4 bits las proyecciones lineales del decodificador, embeddings, lm_head, expertos enrutados (switch_mlp), expertos compartidos, proyecciones de hyper-connection, proyecciones del QSA indexer y las 16 tablas PLE.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. La model card de esta variante solo documenta el proceso de cuantizacion, no el entrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional y multimodal (image-text-to-text): acepta imagenes y texto como entrada.
- Razonamiento y respuesta en modo chat, con plantilla de chat incluida (chat_template.jinja).
- Procesamiento de imagenes mediante torre de vision mantenida en BF16.
- Arquitectura MoE con 3B parametros activos, lo que reduce el coste computacional por token frente a un denso del mismo tamano total.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking: la model card no lo menciona; no disponible.

## Casos de uso

- Inferencia local multimodal en Mac: el modelo puede procesar imagenes y texto directamente en equipos Apple Silicon M4/M5 con memoria unificada suficiente, gracias a la cuantizacion de 4 bits y al soporte nativo de BF16.
- Asistentes conversacionales con entrada de imagenes: integrable en aplicaciones de escritorio que necesiten describir o razonar sobre capturas, diagramas o fotografias, usando la torre de vision incluida.
- Prototipado de aplicaciones MoE en local: util para desarrolladores que quieran experimentar con arquitecturas MoE multimodales sin acceso a GPUs de centro de datos, aprovechando los 3B parametros activos.
- Analisis de documentos con imagenes: el modelo puede recibir paginas escaneadas o capturas y generar texto descriptivo o respuestas, en un flujo image-text-to-text.
- Evaluacion de cuantizaciones: sirve como referencia para comparar la variante BF16 frente a la variante F16 del mismo autor en hardware M1-M3, midiendo degradacion y velocidad de carga.
- Despliegue en pipelines de investigacion: al estar en formato MLX y safetensors, se integra en flujos de experimentacion con la libreria Butter (comando wbutter) para pruebas de generacion en modo chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa ~32,15 GB en disco; en memoria unificada se necesita espacio para los pesos cuantizados mas overhead de activaciones, por lo que se recomienda al menos 36-48 GB de memoria unificada.
- GPU recomendadas: Apple Silicon M4/M5 con soporte nativo de BF16 (memoria unificada de 48 GB o superior recomendable). En NVIDIA Ampere o superior tambien es compatible con BF16, aunque el formato MLX esta orientado a Apple.
- En hardware que emula BF16 (Apple M1-M3) el autor recomienda la variante F16 (Waffuru/Qwen4-35B-A3B-mlx-affine-4bit-f16) para carga sin conversion en tiempo de ejecucion.
- Cabe en GPU consumer: si, en configuraciones de memoria unificada alta; no se especifica compatibilidad con GPUs discretas de 24 GB.
- Opciones de despliegue: libreria MLX y la herramienta Butter (wbutter generate). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Waffuru/Qwen4-35B-A3B-mlx-affine-4bit-bf16 | 55.964.573.296 | no disponible | Apache 2.0 | MLX safetensors 4-bit | Variante BF16 para M4/M5 |
| Waffuru/Qwen4-35B-A3B-mlx-affine-4bit-f16 | no disponible | no disponible | Apache 2.0 | MLX safetensors 4-bit | Variante F16 para M1-M3 |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede introducir degradacion en la calidad de generacion frente al modelo base en BF16; no se han publicado metricas de esa perdida.
- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma; se desconoce el comportamiento en castellano.
- La longitud de contexto no esta disponible, lo que impide planificar casos de uso con ventanas largas.
- El formato MLX esta orientado a Apple Silicon; en otras plataformas la compatibilidad no esta garantizada.
- En Apple M1-M3, que emulan BF16, el autor recomienda usar la variante F16 para evitar conversion en tiempo de carga.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de desplegar en produccion.
- El modelo tiene 305 descargas y 0 likes en el momento de la consulta, por lo que su validacion por la comunidad es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Waffuru/Qwen4-35B-A3B-mlx-affine-4bit-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante F16: https://huggingface.co/Waffuru/Qwen4-35B-A3B-mlx-affine-4bit-f16
