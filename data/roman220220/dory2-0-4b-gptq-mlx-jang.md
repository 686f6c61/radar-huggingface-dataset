# roman220220/Dory2.0-4B-gptq-mlx-jang

## Resumen

Dory 2.0 4B es un modelo de lenguaje de NVIDIA con una arquitectura poco habitual: un bloque compartido de 24 capas que se ejecuta entre una y cuatro veces por token (modelo "looped" o recurrente). Esta ficha corresponde a una conversión cuantizada y adaptada a MLX realizada por el usuario roman220220 (IPSupport LLC), que reduce el tamaño de los pesos de 8,2 GB en BF16 a 4,1 GB sin pérdida medible de perplejidad según las mediciones del autor.

La relevancia de esta variante es práctica: permite ejecutar un modelo de 4B parámetros en Apple Silicon con un runtime MLX modificado, manteniendo la calidad del original. La cuantización combina GPTQ a 8 bits en capas de atención y delta y 6 bits en el MLP, con grupo de tamaño 64, y conserva en BF16 la condicionamiento de bucle, la actualización de estado y las puertas de la regla delta.

El modelo base está orientado a generación de texto conversacional y razonamiento en inglés, con soporte de tool calling. Su rasgo distintivo es el control del número de bucles en inferencia: más bucles mejoran la respuesta y acortan el razonamiento, usando los mismos pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloque compartido de 24 capas ejecutado en bucle (1 a 4 iteraciones por token) |
| Parametros totales | 4B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ: 8 bits en atención y capas delta, 6 bits en MLP, grupo 64; embeddings y cabeza de salida en 8 bits con redondeo simple; condicionamiento de bucle, actualización de estado y puertas de la regla delta en BF16 |
| Idiomas soportados | en (inglés) |
| Licencia | OpenMDW License Agreement 1.1 (etiqueta `other` en el repo) |
| Formato de pesos | safetensors para MLX (librería `mlx`) |

## Arquitectura y entrenamiento

El modelo base, NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, es un modelo "looped": dispone de un único bloque de 24 capas cuyos pesos se reutilizan en cada iteración, con un número de bucles configurable entre 1 y 4 por token. El valor por defecto es 4; NVIDIA recomienda empezar con 2 y usar 4 para tareas agénticas. El modelo razona extensamente antes de responder, a menudo entre 1000 y 3000 tokens en preguntas simples.

Esta variante no ha sido entrenada: es una conversión cuantizada del modelo base. El proceso de cuantización usó GPTQ con 8 bits para atención y capas delta y 6 bits para el MLP, con grupo de 64. Las estadísticas de GPTQ del bloque compartido agregan las entradas de todos los bucles, a partir de ejecuciones con 4 y con 2 bucles. Las escalas y sesgos se redondean a BF16 antes de elegir los códigos, de modo que GPTQ corrige también ese redondeo. La calibración empleó 128 secuencias de 512 tokens, mitad de wikitext-2 train y mitad de código Python. El port a MLX se validó frente a la rama de llama.cpp de NVIDIA sobre los pesos BF16, con KL de 0,00003 a 0,00005 en fp32 sobre los mismos tokens.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento extenso con modo de pensamiento implícito (el modelo genera cadenas de razonamiento largas antes de la respuesta final).
- Soporte de tool calling / function calling: el autor verificó una llamada correcta a herramienta en una prueba de humo.
- Control del esfuerzo de cómputo mediante el número de bucles (1 a 4), ajustable por petición con `recurrent_loops`.
- Razonamiento aritmético básico (verificado en prueba de humo con 2 bucles).
- Capacidad de razonamiento multi-paso orientada a flujos agénticos cuando se usan 4 bucles.
- No se documentan capacidades de visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Asistente conversacional local en macOS: el modelo se sirve con `mlx_lm.server` y una API compatible con OpenAI, adecuado para aplicaciones de chat en escritorio con modelos locales sin depender de la nube.
- Agente de código en repositorios: con 4 bucles y tool calling, puede integrarse en herramientas como IPSupport Code para analizar, corregir y probar código, aprovechando su razonamiento multi-paso.
- Automatización de tareas con herramientas: su soporte de function calling permite construir flujos que invocan APIs o scripts locales desde un entorno de escritorio.
- Evaluación e investigación de modelos recurrentes: el control de bucles por petición lo hace útil para estudiar el compromiso entre calidad y coste computacional en arquitecturas looped.
- Prototipado de pipelines de razonamiento: para preguntas que requieren varios pasos, el modo de 4 bucles ofrece respuestas más elaboradas sin cambiar de modelo.
- Inferencia en equipos con memoria limitada: la versión de 4,1 GB permite ejecutar un 4B en Apple Silicon donde el BF16 de 8,2 GB resultaría ajustado.
- Servidor local compatible con OpenAI para equipos de desarrollo: útil como backend de pruebas en estaciones de trabajo Mac antes de desplegar en infraestructura mayor.

## Benchmarks y rendimiento

El autor publica mediciones de perplejidad y divergencia KL frente al modelo BF16 en el mismo código MLX, sobre 20 × 512 tokens de wikitext-2 test y de código de la biblioteca estándar de Python:

| Bucles | Corpus | PPL BF16 | PPL esta build | KL | Mismo token top |
|---|---|---|---|---|---|
| 4 | wikitext | 8,528 | 8,528 (0,0 %) | 0,0027 | 96,9 % |
| 4 | código | 4,615 | 4,612 (-0,1 %) | 0,0028 | 98,1 % |
| 2 | wikitext | 8,818 | 8,817 (0,0 %) | 0,0028 | 96,8 % |
| 2 | código | 4,727 | 4,720 (-0,2 %) | 0,0028 | 98,3 % |

El port a MLX sobre pesos BF16 se comparó con la rama de llama.cpp de NVIDIA: KL de 0,00003 a 0,00005 en fp32. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta build; las puntuaciones de NVIDIA corresponden al modelo BF16 y no se incluyen en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,1 GB de pesos en disco para esta build de 6/8 bits; el modelo BF16 ocupa 8,2 GB.
- GPU recomendadas: Apple Silicon con runtime MLX (el autor no especifica modelos concretos de chip).
- No hay datos sobre ejecución en GPU NVIDIA o AMD con esta build; el formato es MLX y requiere el fork de mlx-lm.
- Opciones de despliegue: `mlx_lm.server` del fork `ipsupport-llc/mlx-lm` (PR #79), o LLMTray tras una actualización de su runtime. Existe una variante GGUF (`Dory2.0-4B-GGUF-jang-imatrix`) para llama.cpp.
- Latencia y throughput: no medidos en Mac según el autor.
- La build pequeña (3,4 GB) sacrifica entre 0,6 y 1,1 % de perplejidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Dory2.0-4B-gptq-mlx-jang (esta build) | 4B | no disponible | MLX safetensors, 6/8 bits | OpenMDW 1.1 | Requiere fork de mlx-lm; 4,1 GB |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4B | no disponible | BF16 | OpenMDW 1.1 | Modelo base; 8,2 GB |
| Dory2.0-4B-gptq-mlx-jang-small | 4B | no disponible | MLX safetensors | OpenMDW 1.1 | 3,4 GB, +0,6 a +1,1 % PPL |
| Dory2.0-4B-GGUF-jang-imatrix | 4B | no disponible | GGUF | OpenMDW 1.1 | Para llama.cpp |

No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- El modelo razona de forma muy extensa (1000 a 3000 tokens en preguntas simples), lo que consume presupuesto de contexto y aumenta la latencia; hay que dejar margen en el límite de tokens.
- Requiere un fork no publicado oficialmente de mlx-lm (PR #79); mlx-lm estándar y LLMTray no pueden cargarlo todavía.
- La temperatura debe mantenerse en 1,0 según el autor.
- La cuantización introduce pequeñas diferencias (KL ~0,0028, coincidencia de token top del 96,8–98,3 %); no es idéntica al BF16.
- La licencia OpenMDW 1.1 es la del modelo base; deben revisarse sus términos para uso comercial.
- El repositorio es una conversión de terceros sin garantía; IPSupport LLC no formó el modelo ni responde por sus salidas.
- Riesgo de alucinación no evaluado en la información disponible.
- No hay mediciones de velocidad ni de rendimiento en benchmarks estándar para esta build.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/roman220220/Dory2.0-4B-gptq-mlx-jang
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Fork de mlx-lm (PR #79): https://github.com/ipsupport-llc/mlx-lm/pull/79
- Build pequeña: https://huggingface.co/roman220220/Dory2.0-4B-gptq-mlx-jang-small
- Build GGUF: https://huggingface.co/roman220220/Dory2.0-4B-GGUF-jang-imatrix
- LLMTray: https://www.ipsupport.us/llmtray/
- IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
