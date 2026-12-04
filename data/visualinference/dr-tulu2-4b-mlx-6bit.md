# VisualInference/DR-Tulu2-4B-MLX-6bit

## Resumen

DR-Tulu2-4B es un agente de investigación profunda (deep research) de 4.000 millones de parámetros desarrollado por el Allen Institute for AI (Ai2). Se entrenó mediante aprendizaje por refuerzo a partir de Qwen3.5-4B y está diseñado para responder preguntas complejas mediante un bucle de múltiples turnos en el que busca en la web, lee los resultados y razona sobre ellos antes de responder. La versión que nos ocupa es una cuantización de 6 bits realizada por VisualInference para Apple Silicon en formato mlx-lm.

El modelo original se distribuye bajo licencia Apache 2.0 y está pensado exclusivamente para su uso como agente con herramientas de búsqueda, no como un modelo de chat generalista. Con 4.205.751.296 parámetros totales y un peso de 3,18 GiB tras la cuantización, esta build permite ejecutar un agente de investigación completo en cualquier Mac con Apple Silicon, incluidos equipos con 8 GB de memoria unificada.

La relevancia de esta ficha radica en que demuestra que es posible desplegar localmente un agente de razonamiento multi-turno con búsqueda web en hardware de consumo, sin depender de APIs en la nube, manteniendo la licencia permisiva del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-4B), con torre de visión Qwen3.5 no incluida en esta build |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 6 bits afín, grupos de 64 (6,50 bits por peso); existen builds de 4, 8 y bf16 del mismo autor |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato mlx-lm) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-4B, un transformer denso de aproximadamente 4.000 millones de parámetros. Ai2 lo adaptó mediante aprendizaje por refuerzo (RL) para convertirlo en un agente de deep research capaz de encadenar turnos de búsqueda, lectura de páginas y razonamiento. La model card original no detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset; sí confirma que el entrenamiento se basa en RL sobre el modelo base y que la licencia resultante es Apache 2.0.

La build de VisualInference aplica cuantización afín de 6 bits con grupos de 64 a todas las capas lineales del modelo de lenguaje, mediante `mlx_lm.convert -q --q-bits 6 --q-group-size 64` con redondeo al más cercano. El checkpoint original de Qwen3.5 incluye una torre de visión que Ai2 no utiliza (el modelo solo acepta texto) y que mlx-lm no carga, por lo que no se incluye en esta conversión. El chat template, el tokenizer y la configuración de generación son los ficheros originales de Ai2 sin modificar. La build se generó a partir de la revisión upstream `bde87918a225`.

## Capacidades

- Razonamiento multi-turno con modo de pensamiento (thinking) activado por defecto y cadenas de razonamiento largas (entre 662 y 3.453 tokens observados en pruebas cortas).
- Bucle de agente de investigación: búsqueda web, lectura de resultados y síntesis de respuestas a partir de múltiples fuentes.
- Generación de código: validado con una función correcta para fusionar intervalos solapados.
- Razonamiento aritmético y resolución de problemas verbales: validado con un problema de coste de lápices con resultado correcto.
- Traducción: validado con traducciones correctas al español y al chino.
- Soporte de tool calling y function calling: el modelo está diseñado para usar herramientas de búsqueda; el autor de la cuantización indica que las comprobaciones de tool-call están pendientes de medir.
- Capacidades multilingües limitadas: el modelo está etiquetado como inglés, aunque en pruebas puntuales tradujo correctamente a español y chino.
- No incluye visión: la torre de visión del Qwen3.5 original no se carga en esta build.

## Casos de uso

- Investigación web automatizada: el modelo puede actuar como agente que formula consultas de búsqueda, lee los resultados y sintetiza una respuesta con múltiples fuentes, gracias a su entrenamiento específico con RL para este bucle.
- Asistente de investigación local en portátiles Apple Silicon: al ocupar 3,18 GiB de pesos y requerir 3,4 GiB de memoria pico, cabe en Macs de 8 GB, lo que permite investigación con búsqueda web sin enviar datos a la nube.
- Verificación de hechos y respuestas documentadas: adecuado para preguntas que requieren consultar fuentes externas en lugar de responder solo con conocimiento paramétrico, que es precisamente el modo para el que fue entrenado.
- Generación de código auxiliar: puede resolver tareas de programación acotadas (como la función de fusión de intervalos validada), útil en scripts de automatización o prototipado rápido.
- Traducción puntual EN→ES y EN→ZH: en las pruebas realizadas produjo traducciones correctas en ambos idiomas, útil para tareas de traducción de frases o párrafos cortos.
- Servidor compatible con OpenAI para prototipos: mediante `mlx_lm.server` se puede exponer el modelo en localhost y conectarlo a clientes que hablen la API de OpenAI, facilitando la integración en pipelines de agentes existentes.
- Razonamiento aritmético en flujos de trabajo: resuelve problemas verbales de varias operaciones, útil para asistentes de cálculo o validación de presupuestos sencillos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor de la cuantización indica explícitamente que aún no se han medido la pérdida en held-out frente al original, los conjuntos de tareas (GSM8K, HumanEval), las comprobaciones de tool-call ni la memoria pico con prompts largos.

Los únicos datos de rendimiento disponibles son de velocidad de decodificación y memoria, medidos en pruebas de humo:

| Build | Pesos (GiB) | Bits por peso | Velocidad de decodificacion | Memoria pico | Equipo |
|---|---|---|---|---|---|
| Original bf16 | 8,4 | 16 | 28 tok/s | 8,0 GiB | Mac mini M4 Pro, 48 GB |
| 4 bits | 2,24 | 4,50 | 89 tok/s | 2,5 GiB | Mac mini M4 Pro, 48 GB |
| 6 bits (esta build) | 3,18 | 6,50 | 92 tok/s | 3,4 GiB | MacBook Pro M5 Max, 36 GB |
| 8 bits | 4,19 | 8,50 | 51 tok/s | 4,4 GiB | Mac mini M4 Pro, 48 GB |
| bf16 MLX | 7,83 | 16 | 46 tok/s | 8,1 GiB | MacBook Pro M5 Max, 36 GB |

Las velocidades se midieron con decodificación greedy, mlx 0.32.5, una pregunta de 23 tokens con thinking desactivado y límite de 256 tokens (mediana de 3 ejecuciones en las filas del portátil). El autor advierte que las filas de 4 y 8 bits se midieron en un Mac mini y las de 6 bits y bf16 en un MacBook Pro, por lo que las velocidades solo son comparables dentro de la misma máquina; además, otro proceso compartió la GPU del portátil durante parte de las pruebas, lo que puede infravalorar ligeramente esas cifras.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 3,4 GiB de memoria pico durante las pruebas de humo; los pesos ocupan 3,18 GiB.
- Cabe en cualquier Mac con Apple Silicon, incluidos equipos con 8 GB de memoria unificada, según el autor.
- GPU recomendadas: cualquier chip de la familia Apple M (probado en M4 Pro y M5 Max); no está pensado para GPU NVIDIA ni CUDA.
- Despliegue: mlx-lm (CLI `mlx_lm.generate` y API Python `mlx_lm.load`/`generate`), servidor compatible con OpenAI mediante `mlx_lm.server`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, al estar en formato MLX.
- Latencia y throughput: 92 tok/s de decodificación en MacBook Pro M5 Max (36 GB) con la configuración indicada; 3,18 GiB de pesos y 3,4 GiB de memoria pico.
- Requisito de tokens de salida: al menos 4.096 tokens por turno (6.000 para seguridad) si se mantiene el thinking activado, ya que las cadenas de razonamiento observadas alcanzaron 3.453 tokens en prompts cortos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DR-Tulu2-4B-MLX-6bit (esta build) | 4,2 B | no disponible | Apache 2.0 | Hugging Face, formato MLX | Agente de deep research, solo Apple Silicon |
| allenai/DR-Tulu2-4B (original) | 4,2 B | no disponible | Apache 2.0 | Hugging Face, bf16 | Modelo base sin cuantizar, requiere más memoria (8,4 GiB de pesos) |
| VisualInference/DR-Tulu2-4B-MLX-4bit | 4,2 B | no disponible | Apache 2.0 | Hugging Face, MLX | Menor precisión (4,50 bits/peso), 2,24 GiB, 89 tok/s en M4 Pro |
| VisualInference/DR-Tulu2-4B-MLX-8bit | 4,2 B | no disponible | Apache 2.0 | Hugging Face, MLX | Mayor precisión (8,50 bits/peso), 4,19 GiB, 51 tok/s en M4 Pro |

No se dispone de datos de benchmarks que permitan comparar el rendimiento en tareas con modelos de la misma categoría, por lo que la comparación se limita a parámetros, memoria, licencia y velocidad de decodificación.

## Limitaciones y advertencias

- El modelo está pensado para usarse como agente de deep research con herramientas de búsqueda, no para programación abierta ni para responder únicamente con su conocimiento paramétrico, según las notas de Ai2.
- Solo inglés: el modelo está etiquetado como `en` y no se garantiza un rendimiento fiable en otros idiomas, aunque en pruebas puntuales tradujo correctamente al español y al chino.
- Riesgo de alucinación: al ser un modelo de 4 B y estar diseñado para buscar fuera, las respuestas sin herramientas de búsqueda pueden ser inexactas.
- Thinking activado por defecto y muy largo: con decodificación greedy puede razonar más de 4.000 tokens en prompts simples; es necesario limitar los tokens de salida o desactivar el thinking con `--chat-template-config '{"enable_thinking": false}'`.
- La cuantización de 6 bits no se ha validado contra el original en held-out loss ni en conjuntos de tareas, por lo que se desconoce la degradación exacta de calidad.
- Solo se ha probado en una máquina (MacBook Pro, M5 Max, 36 GB); el rendimiento en otros equipos puede variar.
- No es compatible con ecosistemas CUDA (vLLM, TGI, llama.cpp); requiere Apple Silicon y mlx-lm.
- Licencia Apache 2.0: permite uso comercial, pero se deben respetar las Responsible Use Guidelines de Ai2 enlazadas en la model card original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación de la comunidad.

## Enlaces

- Repositorio Hugging Face de esta build: https://huggingface.co/VisualInference/DR-Tulu2-4B-MLX-6bit
- Modelo base original: https://huggingface.co/allenai/DR-Tulu2-4B
- Build de 4 bits: https://huggingface.co/VisualInference/DR-Tulu2-4B-MLX-4bit
- Build de 8 bits: https://huggingface.co/VisualInference/DR-Tulu2-4B-MLX-8bit
- Build bf16 en MLX: https://huggingface.co/VisualInference/DR-Tulu2-4B-MLX-bf16
- Código del bucle de agente de Ai2: https://github.com/allenai/dr-tulu2
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Responsible Use Guidelines de Ai2: https://allenai.org/responsible-use
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
