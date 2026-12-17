# netprojects/Loyal-6GB-MLX

## Resumen

Loyal-6GB-MLX es una conversión a MLX del modelo ternario Loyal 6GB de LoyalAI, un modelo de 27B parámetros construido sobre Qwen3.8-27B y orientado a asistentes personales: seguimiento de instrucciones, llamada a herramientas y ejecución de tareas de varios pasos con contexto de 262K tokens y modo de razonamiento. La conversión la publica netprojects (Paris Michalas) y está pensada para ejecutarse en Apple Silicon con mlx-lm estándar, sin motor parcheado ni código adicional.

El interés de esta build está en que los pesos ternarios del decodificador se conservan exactamente (cada valor -1, 0, +1 y cada escala son idénticos a los del fichero del publicador), reempaquetados en grupos afines de 2 bits de MLX de tamaño 128, y solo el embedding de tokens y la cabeza de salida se recuantizan a 4 bits. El resultado ocupa 8,3 GB en disco y mantiene el contexto completo de 262K.

La relevancia práctica es que permite probar un modelo ternario de 27B con capacidades de tool calling y razonamiento en un portátil Apple Silicon con mlx-lm, sin necesidad de GPUs de datacenter ni de motores de inferencia especializados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only ternario (base Qwen3.8-27B), con rotación Hadamard blockwise aplicada a las activaciones en tiempo de carga mediante el tipo de modelo `prism_hadamard_qwen35` de mlx-lm |
| Parametros totales | 27B (según la model card del modelo base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | Decodificador ternario (TQ1_0, valores -1/0/+1 con escala) reempaquetado en grupos afines MLX de 2 bits de tamaño 128; embedding y cabeza de salida en 4 bits con group size 64 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), librería mlx-lm |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 27B parámetros basado en Qwen3.8-27B, con pesos ternarios en el decodificador (cada peso toma los valores -1, 0 o +1 acompañado de una escala). La conversión a MLX repaqueta esos pesos TQ1_0 en grupos afines de 2 bits de tamaño 128 (valor t+1, escala d, bias -d), de modo que los valores numéricos son bit a bit los mismos que los del fichero original. La rotación Hadamard blockwise del publicador se aplica sobre las activaciones en el momento de la carga a través del tipo de modelo `prism_hadamard_qwen35` de mlx-lm, y los signos por columna del publicador se pliegan en los valores ternarios. El embedding de tokens y la cabeza de salida se recuantizan a 4 bits con group size 64 en la base estándar.

La conversión se hizo desde la revisión `0508997` de LoyalAI/loyal-6gb, con el tokenizador de Qwen/Qwen3.8-27B. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La model card indica que el modelo soporta modo de razonamiento (thinking) activado por defecto y que se puede desactivar mediante `chat_template_kwargs` con `enable_thinking: false`.

## Capacidades

- Generación de texto conversacional con plantilla de chat propia.
- Seguimiento de instrucciones, con resultados destacados en IFEval e IFBench según las cifras del publicador.
- Llamada a herramientas (tool calling / function calling), con soporte en el servidor compatible con OpenAI de mlx-lm usando la plantilla de chat del modelo.
- Razonamiento con modo thinking activado por defecto.
- Ejecución de tareas de varios pasos y uso de memoria en conversaciones con herramientas (según benchmarks BFCL v4 y τ³-bench del publicador).
- Contexto largo de hasta 262K tokens, adecuado para conversaciones multi-turno extensas y documentos largos.
- Capacidades multilingües: no disponible (no se especifican idiomas en la información proporcionada).

## Casos de uso

- Asistente personal en local sobre Apple Silicon: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 262K tokens y modo thinking, ejecutándose en mlx-lm sin dependencias de GPU dedicada, lo que encaja con el objetivo declarado del modelo base (asistentes personales).
- Automatización de tool calling en flujos internos: con BFCL v3 en 76,2 y BFCL v4 en 75,0 según el publicador, el modelo es adecuado para agentes que deben invocar APIs, consultar bases de datos o encadenar herramientas en un servidor local compatible con OpenAI (`mlx_lm.server`).
- Agentes de varios pasos con memoria: el resultado de τ³-bench (84,2) sugiere buen comportamiento en tareas que requieren completar un objetivo a lo largo de varias interacciones, útil para asistentes de soporte que mantienen estado entre turnos.
- Prototipado de agentes en portátil: al ocupar 8,3 GB en disco y ejecutarse con mlx-lm estándar, permite desarrollar y depurar pipelines de agentes con tool calling en un MacBook Pro sin infraestructura adicional.
- Procesamiento de documentos largos con preguntas y respuestas: el contexto de 262K tokens permite cargar contratos, informes o transcripciones extensas y hacer preguntas sobre ellos en una sola pasada.
- Evaluación de modelos ternarios en producción ligera: útil para equipos que quieren medir latencia, calidad y comportamiento de un modelo ternario de 27B antes de comprometerse con despliegues mayores.
- Generación de código asistida con herramientas: aunque no hay benchmarks de código en la información disponible, el soporte de tool calling y el contexto largo permiten integrarlo en asistentes de edición que consultan repositorios o ejecutan comandos.

## Benchmarks y rendimiento

Cifras del publicador (model card del modelo base LoyalAI/loyal-6gb), comparadas con Bonsai 2.5 27B y Qwen3.8-27B en 16 bits:

| Capacidad | Benchmark | Qwen 3.8 27B | Bonsai 2.5 27B | Loyal 6GB |
|---|---|---:|---:|---:|
| Seguimiento de instrucciones | IFEval | 91,3 | 90,8 | 91,8 |
| Seguimiento de instrucciones (reglas nuevas) | IFBench | 71,0 | 71,0 | 75,9 |
| Resolución de problemas del usuario | τ²-bench | 80,6 | 82,0 | 82,4 |
| Llamada a herramientas | BFCL v3 | 71,2 | 72,6 | 76,2 |
| Herramientas y memoria | BFCL v4 | 70,8 | 67,2 | 75,0 |
| Completar tareas | τ³-bench | 72,8 | 73,9 | 84,2 |

No se han publicado en la información disponible resultados de benchmarks de código, matemáticas o multilingüismo para esta build MLX.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo ocupa 8,3 GB en disco; en Apple Silicon los pesos se cargan en memoria unificada, por lo que se necesita al menos ese espacio más overhead de contexto KV (que crece con la longitud de contexto, hasta 262K tokens).
- GPU recomendadas: Apple Silicon (la model card indica que las comprobaciones de carga y prompt se hicieron en un MacBook Pro M5 Max). No está pensado para GPUs NVIDIA/AMD, ya que usa MLX.
- Cabe en consumer: sí, en equipos Apple Silicon con memoria unificada suficiente; no aplica a RTX 4090 ni similares por la dependencia de MLX.
- Opciones de despliegue: `mlx_lm.generate` para CLI y `mlx_lm.server` para servidor compatible con OpenAI, ambos con `mlx-lm>=0.32.2`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible (no se publican cifras).
- Parámetros de muestreo sugeridos por LoyalAI: temperature 1,0, top-p 0,95, top-k 20, min-p 0; para conversaciones con tool calls, presence penalty de 1,5 (bajarla hacia 0 si el modelo empieza a cambiar nombres, IDs o código que debe repetir exactamente).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Loyal-6GB-MLX (esta build) | 27B (ternario) | 262K | Apache-2.0 | Hugging Face, mlx-lm | Conversión MLX de LoyalAI/loyal-6gb, 8,3 GB en disco |
| LoyalAI/loyal-6gb (original) | 27B (ternario) | 262K | Apache-2.0 | Hugging Face | Modelo base del que deriva esta build; pesos TQ1_0 originales |
| Bonsai 2.5 27B | 27B | no disponible | no disponible | no disponible | Usado como referencia en los benchmarks del publicador |
| Qwen 3.8 27B (16 bits) | 27B | no disponible | no disponible | no disponible | Usado como referencia en los benchmarks del publicador |

## Limitaciones y advertencias

- El recuento de parámetros no está verificado en la información de Hugging Face; el tamaño de 27B procede de la model card del modelo base.
- No se especifican idiomas soportados; no hay garantía de calidad en castellano ni en otros idiomas distintos del inglés.
- No hay benchmarks de código, matemáticas, visión ni audio en la información disponible.
- La cuantización ternaria y la recuantización a 4 bits del embedding y la cabeza de salida pueden degradar la calidad respecto al modelo original en tareas sensibles; no se publican comparativas de esta build MLX frente al original.
- El modelo está atado al ecosistema MLX y a Apple Silicon; no es directamente desplegable en GPUs NVIDIA con vLLM o llama.cpp.
- El contexto de 262K implica un consumo de memoria KV considerable que puede superar la memoria unificada disponible en equipos con poca RAM; no se publican cifras de memoria por token.
- Riesgo de alucinación no cuantificado en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero la build no está afiliada a LoyalAI según indica el autor de la conversión; conviene revisar el fichero NOTICE para entender el alcance de la conversión.
- El modelo tiene thinking activado por defecto, lo que aumenta el consumo de tokens y la latencia si no se desactiva explícitamente.
- Para tool calls se recomienda presence penalty de 1,5, pero el autor advierte de que puede provocar cambios en nombres, IDs o código que deben repetirse literalmente.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/netprojects/Loyal-6GB-MLX
- Modelo base: https://huggingface.co/LoyalAI/loyal-6gb
- Tokenizador de referencia: https://huggingface.co/Qwen/Qwen3.8-27B
- NetProjects: https://netprojects.com
