# VisualInference/DR-Tulu2-4B-MLX-4bit

## Resumen

DR-Tulu2-4B-MLX-4bit es una compilación cuantizada a 4 bits del agente de investigación profunda DR-Tulu2-4B de Ai2 (Allen Institute for AI), empaquetada en formato MLX para su ejecución en Apple Silicon. El modelo base parte de Qwen3.5-4B y se ha entrenado con aprendizaje por refuerzo para responder preguntas mediante un bucle agéntico de búsqueda, lectura y razonamiento a lo largo de múltiples turnos. Esta versión, publicada por VisualInference, reduce los pesos de 8,4 GiB en bf16 a 2,24 GiB, lo que permite ejecutarlo en cualquier Mac con Apple Silicon, incluidos equipos con 8 GB de memoria unificada.

La relevancia de esta build radica en que hace accesible un agente de deep research de 4.205.751.296 parámetros en hardware de consumo, con una velocidad de decodificación medida de 89 tok/s frente a los 28 tok/s del original en bf16. El contexto y la arquitectura subyacente corresponden a Qwen3.5-4B; la model card no detalla la longitud de contexto del modelo base. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

Se trata, por tanto, de una pieza de infraestructura más que de un modelo nuevo: no se ha reentrenado ni modificado el tokenizador, la plantilla de chat ni la configuración de generación, que son los archivos originales de Ai2. La cuantización se aplica únicamente a las capas lineales del modelo de lenguaje, y la torre de visión de Qwen3.5 que arrastra el checkpoint original se ha eliminado porque Ai2 no la utiliza y mlx-lm no la carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B), agente de deep research entrenado con RL |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, grupos de 64, round to nearest (existe tambien build de 8 bits) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (mlx-lm); 2,24 GiB, 4,50 bits por peso |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-4B, un transformer denso de aproximadamente 4.200 millones de parámetros. Ai2 lo sometió a un entrenamiento con aprendizaje por refuerzo para convertirlo en un agente de investigación profunda: el modelo aprende a descomponer preguntas, emitir llamadas a herramientas de búsqueda y lectura web, y razonar sobre los resultados a lo largo de varios turnos antes de responder. La model card de esta build no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO adicionales; esa información correspondería a la ficha del modelo original de Ai2.

La innovación de esta compilación concreta es la cuantización: todas las capas lineales del modelo de lenguaje se convierten a 4 bits afines con grupos de 64 mediante `mlx_lm.convert -q --q-bits 4 --q-group-size 64`. Se ha eliminado la torre de visión heredada de Qwen3.5, que Ai2 no emplea y que mlx-lm no carga. El modelo conserva el modo de razonamiento (thinking) activado por defecto, con razonamientos de 2.000 a 4.000 tokens en preguntas cortas, y admite desactivarlo mediante la configuración de la plantilla de chat.

## Capacidades

- Generación de texto y razonamiento multi-turno orientado a investigación.
- Bucle agéntico de deep research: búsqueda, lectura y síntesis de información de múltiples fuentes.
- Llamada a herramientas de búsqueda y web a través del código de Ai2 (`allenai/dr-tulu2`).
- Modo de razonamiento (thinking) activado por defecto, con etiquetas think en la plantilla de chat.
- Capacidad de traducción verificada en las pruebas de validación (español y chino).
- Generación de código y resolución de problemas aritméticos verificada en pruebas puntuales.
- Servidor compatible con la API de OpenAI mediante `mlx_lm.server`.
- Soporte exclusivo de entrada de texto (sin visión, pese a heredar la arquitectura de Qwen3.5).

## Casos de uso

- Investigación profunda automatizada: el modelo puede recibir una pregunta compleja y ejecutar un bucle de búsquedas y lecturas sucesivas hasta sintetizar una respuesta fundamentada, que es exactamente el entrenamiento que recibió.
- Asistente de documentación técnica: integrado con herramientas de búsqueda sobre documentación interna, permite responder consultas que requieren consultar varias fuentes y razonar sobre ellas.
- Prototipado en local sobre Mac: con 2,24 GiB de pesos y 2,5 GiB de memoria pico, cabe en un Mac de 8 GB, lo que permite desarrollar y depurar agentes de búsqueda sin GPU dedicada.
- Servidor de inferencia ligero: `mlx_lm.server` expone una API compatible con OpenAI en localhost, útil para integrar el agente en aplicaciones existentes que ya consumen esa interfaz.
- Verificación de respuestas con fuentes: el patrón de búsqueda y lectura multi-turno encaja en flujos de fact-checking donde cada afirmación debe rastrearse hasta un documento consultado.
- Traducción asistida con razonamiento: las pruebas de validación confirman traducción correcta a español y chino, aunque el modelo está pensado para inglés y su uso multilingüe no es su objetivo principal.
- Automatización de informes de mercado o literatura: el agente puede recorrer fuentes dispersas y consolidar hallazgos en un informe, siempre que se le proporcionen las herramientas de búsqueda adecuadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han medido todavía la pérdida en conjuntos reservados frente al original, ni GSM8K, ni HumanEval, ni comprobaciones de tool-calling, ni memoria pico con prompts largos.

Los únicos datos de rendimiento publicados son mediciones de velocidad y memoria en un Mac mini M4 Pro de 48 GB con mlx 0.32.5 y decodificación greedy:

| Build | Pesos | Bits por peso | Velocidad de decodificacion | Memoria pico |
|---|---|---|---|---|
| Original bf16 | 8,4 GiB | 16 | 28 tok/s | 8,0 GiB |
| 4bit (esta build) | 2,24 GiB | 4,50 | 89 tok/s | 2,5 GiB |
| 8bit | 4,19 GiB | 8,50 | 51 tok/s | 4,4 GiB |

Las pruebas de validación cualitativa con tres prompts fijos (código de fusión de intervalos, problema aritmético de tiempo de tren y traducción a español y chino) dieron resultados correctos en todos los casos.

## Requisitos de hardware

- Memoria unificada: 2,5 GiB de pico en las pruebas, por lo que cabe en Mac con 8 GB.
- Hardware recomendado: cualquier Apple Silicon; las mediciones se hicieron en un Mac mini M4 Pro de 48 GB.
- GPU dedicadas: no aplica, el formato MLX está pensado para Apple Silicon; para NVIDIA o AMD habría que recurrir al modelo original en safetensors.
- Despliegue: `mlx-lm` (CLI `mlx_lm.generate` y servidor `mlx_lm.server` con API compatible con OpenAI).
- Latencia y throughput: 89 tok/s en decodificación greedy con thinking desactivado, pregunta de 23 tokens y límite de 256 tokens; con thinking activado el coste real es mucho mayor porque el modelo genera entre 2.000 y 4.000 tokens de razonamiento por turno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DR-Tulu2-4B-MLX-4bit (esta build) | 4.205.751.296 | no disponible | MLX safetensors 4-bit | apache-2.0 | Hugging Face, 47 descargas |
| DR-Tulu2-4B (original Ai2) | 4.205.751.296 | no disponible | bf16 safetensors | apache-2.0 | Hugging Face |
| DR-Tulu2-4B-MLX-8bit | 4.205.751.296 | no disponible | MLX safetensors 8-bit | apache-2.0 | Hugging Face |

La comparativa con modelos de otras familias (por ejemplo, agentes de búsqueda de tamaño similar) no está disponible en la información proporcionada. La diferencia práctica entre las tres builds es exclusivamente de memoria y velocidad: el original bf16 exige 8 GiB de pico, la versión de 8 bits 4,4 GiB y esta de 4 bits 2,5 GiB, con velocidades respectivas de 28, 51 y 89 tok/s.

## Limitaciones y advertencias

- El modelo está diseñado para usarse como agente de deep research con herramientas de búsqueda; no se recomienda para programación abierta ni para responder solo con su conocimiento interno.
- Solo soporta inglés; el uso en otros idiomas no está garantizado pese a que las pruebas de traducción salieran correctas.
- El modo de razonamiento está activado por defecto y es largo (2.000 a 4.000 tokens por turno), lo que dispara el coste y la latencia si no se desactiva explícitamente.
- No se ha medido la degradación de calidad frente al original bf16 en conjuntos de evaluación; la validación se limita a tres prompts fijos.
- Las mediciones de rendimiento provienen de una única máquina (M4 Pro, 48 GB) y pueden no extrapolarse a otros equipos.
- Riesgo de alucinación inherente a un modelo de 4B, mitigado en parte por el patrón de búsqueda y lectura, pero no eliminado.
- La torre de visión ha sido eliminada: el modelo no procesa imágenes.
- Licencia Apache 2.0, sin restricciones para uso comercial; se recomienda revisar las Responsible Use Guidelines de Ai2.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/VisualInference/DR-Tulu2-4B-MLX-4bit
- Modelo base de Ai2: https://huggingface.co/allenai/DR-Tulu2-4B
- Build de 8 bits: https://huggingface.co/VisualInference/DR-Tulu2-4B-MLX-8bit
- Código del bucle agéntico de Ai2: https://github.com/allenai/dr-tulu2
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Responsible Use Guidelines de Ai2: https://allenai.org/responsible-use
