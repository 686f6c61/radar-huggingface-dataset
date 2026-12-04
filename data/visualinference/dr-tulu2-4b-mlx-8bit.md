# VisualInference/DR-Tulu2-4B-MLX-8bit

## Resumen

DR-Tulu2-4B-MLX-8bit es una compilación cuantizada a 8 bits del agente de Deep Research DR-Tulu2-4B desarrollado por el Allen Institute for AI (Ai2), empaquetada en formato mlx-lm para su ejecución en Apple Silicon. El modelo original parte de Qwen3.5-4B y se entrena mediante aprendizaje por refuerzo para responder preguntas complejas realizando búsquedas, leyendo fuentes y razonando a lo largo de múltiples turnos. Esta variante, publicada por VisualInference, reduce los pesos de 8,4 GiB en bf16 a 4,19 GiB, lo que permite ejecutarlo en cualquier Mac con Apple Silicon y 8 GB o más de memoria unificada.

La relevancia de esta build radica en que traslada un agente de investigación profunda de 4.205.751.296 parámetros al hardware de consumo de Apple sin necesidad de GPU dedicada, manteniendo el tokenizador, la plantilla de chat y la configuración de generación originales de Ai2. La cuantización aplica 8 bits afines con grupos de 64 sobre todas las capas lineales del modelo de lenguaje, con redondeo al más cercano.

El modelo está pensado específicamente como agente de Deep Research con herramientas de búsqueda web, no como un modelo generalista de código o de respuesta desde conocimiento propio. Solo soporta inglés y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B) con torre de visión no incluida en esta build; agente entrenado con RL |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afines, grupos de 64 (MLX); existe build de 4 bits del mismo autor |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato mlx-lm (4,19 GiB), 8,50 bits por peso |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-4B, un transformer denso de aproximadamente 4.200 millones de parámetros. Ai2 lo somete a un proceso de aprendizaje por refuerzo para convertirlo en un agente de investigación profunda capaz de encadenar búsquedas, lecturas de páginas y razonamiento multi-turno hasta responder una pregunta. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas adicionales como DPO; esos datos no están disponibles en la información proporcionada.

Esta build concreta no modifica la arquitectura: cuantiza a 8 bits afines con grupos de 64 todas las capas lineales del modelo de lenguaje mediante `mlx_lm.convert`, con redondeo al más cercano, a partir de la revisión upstream `bde87918a225`. El checkpoint original incluye una torre de visión de Qwen3.5 que Ai2 no utiliza (el modelo recibe solo texto) y que mlx-lm no carga, por lo que se ha excluido del repositorio. El tokenizador, la plantilla de chat y la configuración de generación son los archivos de Ai2 sin cambios.

## Capacidades

- Generación de texto conversacional con plantilla de chat compatible con mlx-lm.
- Agente de Deep Research: búsqueda web, lectura de fuentes y razonamiento multi-turno mediante herramientas externas.
- Modo de razonamiento (thinking) activado por defecto, con cadenas de pensamiento largas (entre 2.000 y 4.000 tokens en preguntas cortas).
- Capacidad de desactivar el razonamiento mediante `enable_thinking: false` en la configuración de la plantilla de chat.
- Soporte de tool calling a través del bucle de agente de Ai2 (`github.com/allenai/dr-tulu2`), no verificado en esta build.
- Generación de código y aritmética básica validada en pruebas puntuales (función de fusión de intervalos y problema de tiempo de tren).
- Traducción a español y chino validada en pruebas del autor de la cuantización, aunque el modelo está declarado solo en inglés.
- Servidor compatible con OpenAI a través de `mlx_lm.server`.

## Casos de uso

- Investigación profunda asistida: el modelo encadena búsquedas y lecturas de fuentes para responder preguntas complejas, aprovechando su entrenamiento con RL específico para este flujo y su ventana de razonamiento largo.
- Asistente de búsqueda en escritorio Mac: al ocupar 4,19 GiB y requerir solo 4,4 GiB de memoria pico, puede ejecutarse en local en un Mac mini o MacBook con Apple Silicon, sin enviar consultas a la nube.
- Automatización de resúmenes de fuentes web: integrado en el bucle de agente de Ai2, permite recorrer varias páginas y sintetizar la información en una respuesta final.
- Prototipado de agentes con herramientas: su soporte de tool calling (vía el código de Ai2) permite construir pipelines de búsqueda y lectura en entornos de desarrollo locales antes de desplegar en producción.
- Servicio local compatible con OpenAI: mediante `mlx_lm.server` se puede exponer en `127.0.0.1:8080` y conectar clientes que esperen la API de OpenAI, útil para pruebas de integración sin coste de API.
- Evaluación de cuantizaciones en Apple Silicon: sirve como referencia para comparar latencia y calidad frente a la build de 4 bits y al original bf16 en tareas de agente.
- Generación de código puntual y aritmética: aunque no es su propósito principal, las pruebas del autor confirman resultados correctos en tareas sencillas, lo que permite usarlo como asistente ligero en scripts locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han medido todavía la pérdida en held-out frente al original, los conjuntos de tareas (GSM8K, HumanEval), las comprobaciones de tool-call ni la memoria pico con prompts largos.

Los únicos datos de rendimiento publicados son de velocidad y memoria en un Mac mini M4 Pro con 48 GB, mlx 0.32.5 y decodificación greedy:

| Build | Pesos | Bits por peso | Velocidad de decodificación | Memoria pico |
|---|---|---|---|---|
| Original bf16 | 8,4 GiB | 16 | 28 tok/s | 8,0 GiB |
| 4 bits | 2,24 GiB | 4,50 | 89 tok/s | 2,5 GiB |
| 8 bits (esta build) | 4,19 GiB | 8,50 | 51 tok/s | 4,4 GiB |

Las velocidades se midieron con una pregunta de 23 tokens, thinking desactivado y límite de 256 tokens.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 4,4 GiB de memoria pico durante las pruebas; requiere un Mac con Apple Silicon y 8 GB o más de memoria unificada.
- GPU recomendadas: cualquier chip Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max, Ultra). No se ejecuta en GPU NVIDIA ni AMD a través de mlx-lm.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; no aplica a GPU dedicadas de consumo tipo RTX 4090, que requerirían otra build (por ejemplo GGUF o el original en bf16).
- Opciones de despliegue: `mlx_lm.generate` para CLI, `mlx_lm.server` para servidor compatible con OpenAI, y el bucle de agente de Ai2 para búsqueda web.
- Latencia y throughput: 51 tok/s de decodificación en un M4 Pro con 48 GB, con decodificación greedy y thinking desactivado. Con thinking activado, el modelo puede generar entre 2.000 y 4.000 tokens de razonamiento por turno, lo que incrementa la latencia total de forma notable.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DR-Tulu2-4B-MLX-8bit (esta build) | 4.205.751.296 | no disponible | 51 tok/s, 4,4 GiB pico (M4 Pro) | Apache 2.0 | Hugging Face, formato mlx-lm |
| DR-Tulu2-4B-MLX-4bit | 4.205.751.296 (aprox.) | no disponible | 89 tok/s, 2,5 GiB pico (M4 Pro) | Apache 2.0 | Hugging Face, formato mlx-lm |
| DR-Tulu2-4B (original bf16) | 4.205.751.296 | no disponible | 28 tok/s, 8,0 GiB pico (M4 Pro) | Apache 2.0 | Hugging Face, safetensors bf16 |

No se dispone de datos de benchmarks que permitan comparar la calidad frente a otros agentes de investigación de tamaño similar. Las tres variantes comparten el mismo modelo base y difieren únicamente en la cuantización y el formato de pesos.

## Limitaciones y advertencias

- El modelo está diseñado para usarse como agente de Deep Research con herramientas de búsqueda; no es adecuado para programación abierta ni para responder únicamente desde su conocimiento interno.
- Solo soporta inglés de forma declarada, aunque las pruebas del autor muestran traducciones correctas a español y chino.
- El modo de razonamiento está activado por defecto y genera entre 2.000 y 4.000 tokens por turno en preguntas cortas; es necesario permitir al menos 4.096 tokens de salida por turno o desactivar el thinking.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente si se usa sin herramientas de búsqueda que anclen las respuestas.
- No se han publicado mediciones de pérdida frente al original, de tareas de evaluación ni de tool-call en esta build; la validación se limita a tres prompts fijos.
- La cuantización a 8 bits puede introducir degradaciones frente al bf16 original, no cuantificadas todavía.
- Solo se ha probado en una máquina (M4 Pro, 48 GB); el rendimiento en otros chips Apple Silicon puede variar.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las Responsible Use Guidelines de Ai2.
- La torre de visión del checkpoint original no está incluida y el modelo no procesa imágenes.

## Enlaces

- Repositorio Hugging Face de esta build: https://huggingface.co/VisualInference/DR-Tulu2-4B-MLX-8bit
- Modelo original de Ai2: https://huggingface.co/allenai/DR-Tulu2-4B
- Build de 4 bits del mismo autor: https://huggingface.co/VisualInference/DR-Tulu2-4B-MLX-4bit
- Código del bucle de agente de Ai2: https://github.com/allenai/dr-tulu2
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Responsible Use Guidelines de Ai2: https://allenai.org/responsible-use
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
