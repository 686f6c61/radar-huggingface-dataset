# Xylolabs/Qwen3-4B-MLX-4bit

## Resumen

Xylolabs/Qwen3-4B-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Qwen3-4B de Alibaba (Qwen), pensada para ejecutarse de forma local en Apple Silicon mediante la librería `mlx-lm` sobre el framework MLX. El autor de la cuantización es Xylolabs, que publica una familia completa de builds (3, 4, 6 y 8 bits) con métricas de fidelidad frente a la referencia BF16.

El modelo base Qwen3-4B es un transformer denso de la familia Qwen3, con modo de razonamiento activado por defecto (etiquetas think) que puede desactivarse mediante configuración de plantilla de chat. Esta build ocupa 2,32 GB en disco, lo que permite cargarlo en portátiles Mac con memoria unificada moderada y una ventana de contexto de 32K.

Su relevancia práctica radica en que ofrece un compromiso intermedio de fidelidad/coste: frente a la versión de 3 bits gana entre 3 y 4 puntos porcentuales de acuerdo top-1, y frente a la de 8 bits reduce el tamaño a casi la mitad (2,32 GB frente a 4,27 GB) a costa de una divergencia KL mayor en WikiText-2 (0,060 frente a 0,0019). Es una opción a considerar cuando el objetivo es ejecución local en Mac con cuantización agresiva pero sin degradar drásticamente la calidad conversacional.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B) |
| Parametros totales | No verificado en la información disponible; el repo indica 4B en la nomenclatura del modelo base |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32K |
| Tipos de cuantizacion | 4 bits (formato MLX); la familia del autor publica también versiones en 3, 6 y 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3-4B) |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |

Tamaño del repositorio: 2,3 GB. Descargas: 329. Likes: 0. Fecha de creación: 2026-12-01; última actualización: 2026-12-26.

## Arquitectura y entrenamiento

El modelo es una cuantización de Qwen/Qwen3-4B, un transformer denso de la familia Qwen3. Xylolabs no publica detalles sobre dataset de entrenamiento original, número de tokens ni técnicas de alineación (RLHF/DPO); esa información reside en la model card del modelo base Qwen3-4B, no en el README de esta conversión. La model card del repositorio se centra exclusivamente en el proceso de cuantización y en las métricas de fidelidad frente a la referencia en BF16.

La innovación técnica de esta publicación es el propio proceso de cuantización a 4 bits en MLX, acompañado de una evaluación sistemática de fidelidad comparando 3, 4, 6 y 8 bits contra el modelo BF16 de referencia. Se reportan tres métricas: divergencia KL en WikiText-2, divergencia KL en conjunto de chat y divergencia KL en un conjunto held-out, junto con el acuerdo top-1 correspondiente. Además, el modelo hereda el comportamiento de razonamiento por defecto de Qwen3 ("the model thinks by default"), configurable a través de `--chat-template-config` para desactivar el modo thinking.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`).
- Razonamiento en modo "thinking" activado por defecto; desactivable con la opción `enable_thinking: false` en la configuración de plantilla de chat.
- Capacidad de registro de chat conversacional (tag `conversational`).
- Ejecución local en Apple Silicon mediante `mlx-lm` (comandos `mlx_lm.generate` y `mlx_lm.chat`).
- Las capacidades específicas del modelo base (código, matemáticas, tool calling, agentes, multilingüismo, etc.) no están documentadas en el README de esta cuantización y deben consultarse en la model card de Qwen/Qwen3-4B.
- La model card menciona un flujo de uso orientado a agentes de programación: se puede instruir a un agente con un prompt que ejecute este modelo en `mlx-lm`.

## Casos de uso

- Ejecución local en portátiles Mac: el modelo ocupa 2,32 GB y está diseñado para `mlx-lm`; un desarrollador puede lanzar `mlx_lm.chat --model Xylolabs/Qwen3-4B-MLX-4bit` en Apple Silicon para conversar sin GPU dedicada ni conexión a la nube.
- Prototipado de asistentes conversacionales con contexto largo: la ventana de 32K permite mantener hilos extensos de conversación en local antes de mover la carga a un entorno de producción.
- Razonamiento en local con aislamiento de datos: al ejecutarse íntegramente en el Mac, es adecuado para asistentes que trabajen sobre información sensible que no debe salir del dispositivo.
- Evaluación de cuantizaciones: la model card incluye métricas KL y top-1 frente a BF16 para 3/4/6/8 bits; un equipo puede usar esta familia para decidir trade-offs entre tamaño y fidelidad en su pipeline.
- Integración con agentes de código locales: el README sugiere un prompt reutilizable para que un agente instale y ejecute este modelo vía `mlx-lm`.
- Chat conversacional de baja latencia en Apple Silicon: al estar cuantizado a 4 bits, el footprint es reducido y encaja en los perfiles de memoria unificada listados por el autor (128 GB, 256 GB y 512 GB).
- Educación e investigación sobre cuantización MLX: las métricas publicadas y el CSV adjunto ofrecen una base para estudiar cómo la cuantización en 3/4/6/8 bits afecta a la calidad en tareas de chat y lenguaje general.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente a la referencia BF16 del modelo base. Se comparan build de 3, 4, 6 y 8 bits de Xylolabs MLX en WikiText-2 KL / top-1, Chat KL / top-1 y held-out KL / top-1.

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit (este modelo) | 2,32 GB | 0,060429 | 89,18 % | 0,047676 | 92,04 % | 0,067858 | 88,93 % |
| Xylolabs MLX 8-bit | 4,274 GB | 0,001937 | 97,88 % | 0,001214 | 98,56 % | 0,001736 | 97,89 % |
| Xylolabs MLX 6-bit | 3,366 GB | 0,004043 | 97,16 % | - | - | 0,003486 | 97,42 % |
| Xylolabs MLX 3-bit | 2,039 GB | 0,157093 | 84,89 % | - | - | 0,138248 | 85,34 % |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible. Esas cifras corresponden al modelo base y deben consultarse en su model card.

## Requisitos de hardware

- Tamaño en disco: 2,32 GB (build 4-bit). La referencia BF16 no se incluye en este repo.
- El autor publica una tabla de "Which file for your hardware" orientada a Apple silicon con memoria unificada de 128 GB, 256 GB y 512 GB, todos usando esta build de 4 bits con contexto 32K. No se listan perfiles para GPUs dedicadas (NVIDIA/AMD) ni para equipos con menos memoria unificada.
- Como el modelo es MLX, no es directamente desplegable en vLLM, TGI, llama.cpp u Ollama; el runtime previsto es `mlx-lm` sobre Mac con Apple silicon.
- VRAM/RAM estimada: no disponible en la información proporcionada más allá del tamaño del repo. Conviene dimensionar el espacio para pesos (2,32 GB) más buffers de activación y caché KV para el contexto configurado hasta 32K.
- Latencia y throughput: no disponibles en la información proporcionada.
- El autor no reporta GPU recomendadas (A100, H100, RTX 4090, etc.) porque el modelo está orientado a Apple silicon.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-MLX-4bit | 4 bits, 2,32 GB en disco | 32K | Apache 2.0 | MLX (`mlx-lm`) | Hugging Face |
| Xylolabs/Qwen3-4B-MLX-3bit | 3 bits, 2,04 GB | 32K (heredado) | Apache 2.0 | MLX (`mlx-lm`) | Hugging Face |
| Xylolabs/Qwen3-4B-MLX-6bit | 6 bits, 3,37 GB | 32K (heredado) | Apache 2.0 | MLX (`mlx-lm`) | Hugging Face |
| Xylolabs/Qwen3-4B-MLX-8bit | 8 bits, 4,27 GB | 32K (heredado) | Apache 2.0 | MLX (`mlx-lm`) | Hugging Face |
| Qwen/Qwen3-4B (referencia BF16) | 4B (nomenclatura del modelo base) | 32K (según build) | Apache 2.0 | Múltiple | Hugging Face |

La comparativa natural es con las demás builds de la misma familia Xylolabs, ya que el autor presenta todas con las mismas métricas de fidelidad. No se han publicado comparaciones con modelos de terceros (Llama, Gemma, etc.) en la información disponible.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce degradación medible frente a la referencia BF16: KL de 0,0604 en WikiText-2 y 0,0477 en chat, con acuerdo top-1 de ~89 % y ~92 % respectivamente. Si el caso de uso es sensible a errores, valorar la build de 6 u 8 bits.
- El modelo "piensa" por defecto (etiquetas think): si se desea respuesta directa ha de configurarse `enable_thinking: false` en la plantilla de chat; de lo contrario pueden aparecer trazas de razonamiento en la salida.
- El modelo está específicamente empaquetado para MLX y Apple silicon. No hay instrucciones ni garantías para otros entornos (GPU NVIDIA, servidores Linux estándar, etc.).
- Idiomas soportados: no disponibles en la información proporcionada. La cobertura multilingüe del modelo base Qwen3-4B debe verificarse en la model card original.
- Sesgos y riesgo de alucinación: no documentados en esta model card; se heredan del modelo base y deben consultarse en Qwen/Qwen3-4B.
- La licencia Apache 2.0 la hereda del modelo base; el autor indica que los cambios respecto al original están en el fichero `NOTICE` del repositorio.
- El recuento de parámetros no está verificado según la metadata del repo; no inferir tamaño ni VRAM a partir de ese dato.
- La model card indica que las tablas de hardware solo cubren Apple silicon con 128/256/512 GB de memoria unificada; no hay perfiles para configuraciones más modestas.
- Este repo no incluye benchmarks de tareas estándar (MMLU, HumanEval, GSM8K): las cifras publicadas son únicamente métricas de fidelidad de la cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-4bit
- Model card del modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Build de 8 bits: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-8bit
- Build de 6 bits: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-6bit
- Build de 3 bits: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-3bit
- Model Zoo del autor: https://modelzoo.xylolabs.com/m/qwen3-4b-mlx-4bit/
- Librería MLX: https://github.com/ml-explore/mlx
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
