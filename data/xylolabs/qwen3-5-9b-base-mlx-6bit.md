# Xylolabs/Qwen3.5-9B-Base-MLX-6bit

## Resumen

Qwen3.5-9B-Base-MLX-6bit es una cuantizacion de 6 bits del modelo base Qwen/Qwen3.5-9B-Base, publicada por Xylolabs para su uso con la libreria MLX de Apple (Apple Silicon). El modelo original, desarrollado por el equipo Qwen de Alibaba, es un transformer causal hibrido que combina capas de atencion lineal Gated DeltaNet con capas de atencion completa, e incorpora un codificador de vision para el procesamiento multimodal.

Esta version concreta no modifica la arquitectura ni el entrenamiento del modelo original: solo reduce el peso de los tensores mediante una tecnica de cuantizacion propia denominada Full-Hessian Block-OBS combinada con GPTQ intra-bloque, con un mapa de precision mixta (6 bits para la mayoria de proyecciones, 8 bits para embeddings, lm_head y proyecciones de atencion lineal, y BF16/FP32 para las normas).

Es relevante para desarrolladores que trabajan en Mac con chip Apple Silicon y quieren ejecutar un modelo de ~9.000 millones de parametros con una ventana de contexto amplia y capacidades multimodales, manteniendo una fidelidad alta respecto al modelo BF16 de referencia (KL de 0,001747 en WikiText-2 y 97,87 % de acuerdo top-1). El repositorio ocupa 7,8 GB y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido con atencion lineal Gated DeltaNet y atencion completa, mas codificador de vision |
| Parametros totales | 8.953.801.728 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (mayoria de proyecciones), 8 bits (embeddings, lm_head, in_proj_a/b), BF16/FP32 (normas, A_log, dt_bias, conv1d); group_size=64 |
| Idiomas soportados | 201 idiomas y dialectos (segun la model card del modelo base); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), cuantizacion affine de 6 y 8 bits |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B-Base emplea una arquitectura hibrida con 32 capas organizadas en 8 bloques de 4 capas cada uno: tres capas con Gated DeltaNet (atencion lineal) seguidas de una capa con atencion completa. La dimension oculta es 4096, el vocabulario tiene 248.320 tokens (con padding) y el layout de atencion combina 32 cabezas lineales para V y 16 para QK con dimension de cabeza 128 en las capas DeltaNet, frente a 16 cabezas Q y 4 KV con dimension 256 en las capas de atencion completa. La model card del modelo base menciona tambien un codificador de vision y un entrenamiento de fusion temprana sobre tokens multimodales, con paridad cruzada frente a Qwen3 y superacion de Qwen3-VL en benchmarks de razonamiento, codigo, agentes y comprension visual.

El entrenamiento incluye pre-entrenamiento y post-entrenamiento, con RL a escala de millones de entornos de agentes y soporte de 201 idiomas. Los tokens de control (etiquetas im_start e im_end) se entrenaron para permitir ajuste fino tipo LoRA con la plantilla de chat oficial. La version de Xylolabs aplica sobre estos pesos una cuantizacion post-entrenamiento con reconstruccion por bloques y dos pasadas OBS usando la Hessiana completa, midiendo la divergencia KL contra la referencia PyTorch BF16 (control de auto-KL de 0,000000) sobre WikiText-2 (80x512) y prosa reservada (40x512).

## Capacidades

- Generacion de texto y razonamiento de proposito general, al ser un modelo base pre-entrenado.
- Capacidades multimodales de vision heredadas del modelo base (codificador de vision con fusion temprana).
- Razonamiento sobre codigo, matematicas y tareas de agentes, segun los benchmarks declarados por Qwen para la familia 3.5.
- Soporte multilingue amplio (201 idiomas y dialectos declarados).
- Punto de partida para ajuste fino supervisado, LoRA y experimentos de aprendizaje en contexto; no esta pensado para interaccion directa segun la model card.
- Soporte de tool calling y function calling: no confirmado de forma explicita para esta variante base en la informacion disponible.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Ajuste fino en Mac con Apple Silicon: al ser un modelo base cuantizado a 6 bits y compatible con MLX, se puede usar como punto de partida para LoRA o SFT en equipos con memoria unificada de 16-32 GB, con la ventaja de que el formato MLX permite entrenamiento e inferencia en el mismo stack.
- Experimentos de aprendizaje en contexto: la ventana de contexto del modelo base (no especificada en esta ficha) permite incluir ejemplos largos en el prompt para evaluar capacidades de few-shot sin reentrenar.
- Prototipado de asistentes multimodales: el codificador de vision del modelo base permite experimentar con tareas de descripcion de imagenes o respuesta a preguntas visuales en local, aunque la cuantizacion de 6 bits puede degradar ligeramente la fidelidad visual.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye metricas de KL y acuerdo top-1 frente a BF16, lo que lo convierte en un banco de pruebas util para comparar metodos de cuantizacion en modelos de ~9B.
- Generacion de codigo en local: el modelo base soporta tareas de programacion segun los benchmarks de Qwen3.5; con MLX se puede integrar en editores o scripts de automatizacion en macOS sin depender de la nube.
- Investigacion multilingue: con 201 idiomas declarados, sirve para estudios comparativos de rendimiento por idioma o para construir datasets sinteticos en lenguas de bajos recursos.
- Despliegue en entornos con recursos limitados: los 7,8 GB del repositorio permiten ejecutar el modelo en un MacBook Pro con 16 GB de memoria unificada, algo inviable con el BF16 original (~18 GB).

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion publicadas por el autor (contra referencia PyTorch BF16):

| Variante | Tamano (GB) | KL WikiText-2 | top-1 WikiText-2 | KL prosa reservada | top-1 prosa reservada | Verificacion de respuesta |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 7,786 | 0,001747 | 97,87 % | 0,001935 | 97,92 % | 7/7 |
| Xylolabs MLX 8-bit | 9,515 | 0,000765 | 97,94 % | 0,000736 | 98,19 % | no disponible |
| Xylolabs MLX 4-bit | 5,038 | 0,026754 | 90,88 % | 0,032558 | 90,96 % | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta variante cuantizada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~7,8 GB para los pesos en 6 bits, mas overhead de activaciones y cache KV; se recomienda un minimo de 16 GB de memoria unificada.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con MLX; no es compatible de forma nativa con CUDA sin conversion a otro formato.
- Cabe en GPU de consumo: si, en cualquier Mac con 16 GB o mas de memoria unificada; no esta pensado para GPUs NVIDIA consumer en su formato actual.
- Opciones de despliegue: `mlx_lm` (libreria oficial de MLX), con comandos como `mlx_lm.generate`; para otros entornos seria necesaria una conversion a GGUF o safetensors estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---:|---|---|---|
| Xylolabs Qwen3.5-9B-Base MLX 6-bit | ~9B | no disponible | 6/8 bits mixta | Apache 2.0 | MLX safetensors |
| Xylolabs Qwen3.5-9B-Base MLX 8-bit | ~9B | no disponible | 8 bits | Apache 2.0 | MLX safetensors |
| Xylolabs Qwen3.5-9B-Base MLX 4-bit | ~9B | no disponible | 4 bits | Apache 2.0 | MLX safetensors |
| Qwen/Qwen3.5-9B-Base (original) | ~9B | no disponible | BF16 | Apache 2.0 | safetensors Transformers |

Las tres variantes de Xylolabs comparten arquitectura y licencia; difieren en tamano, fidelidad (KL y top-1) y requisitos de memoria. El modelo original en BF16 ocupa aproximadamente el doble que la variante de 6 bits y requiere mas memoria unificada para ejecutarse en Apple Silicon.

## Limitaciones y advertencias

- Es un modelo base pre-entrenado: no esta alineado para conversacion directa y puede producir texto incoherente o no seguir instrucciones sin ajuste fino previo.
- La cuantizacion de 6 bits introduce una divergencia medible respecto a BF16 (KL de 0,001747 en WikiText-2), superior a la de 8 bits pero muy inferior a la de 4 bits; en tareas sensibles a precision puede notarse.
- El codificador de vision y las capacidades multimodales no estan verificadas en esta variante cuantizada; la model card no detalla como afecta la cuantizacion a la torre visual.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por el caracter base del modelo.
- Idiomas: aunque el modelo base declara 201 idiomas, no se especifica el rendimiento por idioma ni la cobertura real en esta variante.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion ni sobre la fidelidad de la cuantizacion en dominios distintos a los medidos.
- El formato MLX limita el despliegue a entornos Apple Silicon; para otros backends hay que convertir los pesos.
- Creado y actualizado el 2026-12-11, con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad sobre esta variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-4bit
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
