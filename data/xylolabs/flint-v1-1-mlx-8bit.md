# Xylolabs/flint-v1.1-MLX-8bit

## Resumen

Flint v1.1 MLX 8-bit es una conversión cuantizada a 8 bits del modelo RecursiveSI/flint-v1.1, un transformer decoder-only de tipo mixture-of-experts (MoE) desarrollado por Recursive para tareas de agentes de código. El modelo original cuenta con 39.800 millones de parámetros totales y aproximadamente 2.500 millones activos por token, lo que lo sitúa en un régimen de cómputo por token propio de un modelo mucho más pequeño. Esta versión, publicada por Xylolabs, convierte los pesos a formato MLX para su uso con `mlx-lm` en Apple Silicon, manteniendo la licencia Apache 2.0 del modelo base.

La relevancia de esta ficha radica en que permite ejecutar un MoE de casi 40.000 millones de parámetros en hardware de Apple con memoria unificada, algo inviable con los pesos en BF16 (que ocuparían del orden de 80 GB). El precio es una degradación medible pero acotada: la divergencia KL media frente al BF16 es de 0,29 en WikiText-2 y el acuerdo top-1 se sitúa en el 87,07 %, con un tamaño de repositorio de 42,3 GB.

El modelo base está orientado a investigación de codebases, corrección de bugs, implementación de funcionalidades y escritura de tests, con soporte de razonamiento y uso de herramientas multi-turno. La cuantización a 8 bits busca preservar esas capacidades de agente con una pérdida de fidelidad inferior a la de la variante de 4 bits del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only mixture-of-experts (MoE) |
| Parametros totales | 39.785.285.888 (39,8B) |
| Parametros activos | Aproximadamente 2,5B por token, incluida la cabeza de salida |
| Longitud de contexto | 256K tokens (124K en Mac Studio M5 Max de 64 GB con este fichero) |
| Tipos de cuantizacion | 8 bits (este repositorio); existe variante 4-bit mix del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only con 49 capas: 2 capas densas seguidas de 47 capas MoE. Los 39,8B parámetros totales se activan de forma dispersa, con unos 2,5B activos por token incluyendo la cabeza de salida. Esta relación de activación (aproximadamente 1:16) reduce el coste de inferencia por token respecto a un modelo denso del mismo tamaño, a costa de requerir memoria para todos los expertos. El repositorio original incluye el checkpoint BF16, la configuración, el tokenizer, la plantilla de chat y un kit de servicio para SGLang; las variantes cuantizadas se preparan por separado para NVIDIA y Apple Silicon.

No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni del detalle del proceso de alineación (RLHF/DPO). Lo que sí se documenta es la evaluación del modelo base con temperatura 1.0, top-p 0.95 y top-k 20, y una innovación relevante en el plano de la cuantización: Recursive reporta que la cuantización NVFP4 de 4 bits (simulada en BF16) reduce la tasa de resolución en 1,2 puntos sobre Flint 1.1 (92,0 % a 90,8 %), frente a 3,4 puntos en Flint (81,6 % a 78,2 %), con errores de tool-call prácticamente nulos (0,1 % en BF16, 0,0 % en 4 bits). Esta robustez frente a la cuantización es la que hace viable una conversión a 8 bits con pérdida moderada. La conversión MLX se realizó con la herramienta `tensix-bfp-gptq` de Xylolabs y el soporte de Flint en `mlx-lm` está disponible en la rama principal a partir de la etiqueta v0.32.2.

## Capacidades

- Generación de texto y razonamiento: el modelo base soporta entrada y salida de texto con modo de razonamiento (etiquetas think en la model card del modelo base).
- Codificación agéntica: investigar codebases, corregir bugs, implementar funcionalidades y escribir tests.
- Uso de herramientas multi-turno (tool calling / function calling), con generalización entre distintos arneses de agente.
- Razonamiento multi-paso orientado a tareas de agente de código.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de visión ni de audio.
- Ejecución local en Apple Silicon mediante `mlx-lm` (`mlx_lm.generate` y `mlx_lm.chat`).

## Casos de uso

- Reparación de bugs en repositorios reales: el modelo puede explorar un codebase, localizar el fallo y proponer un parche, apoyándose en su rendimiento de 76,6 % en SWE-bench Verified y 91,5 % en SWE-bench Pro v2 del modelo base.
- Implementación de funcionalidades guiadas por especificación: con 256K de contexto puede ingerir varios ficheros y trazas relevantes en una sola ventana y generar cambios coherentes con el resto del proyecto.
- Escritura de tests automatizada: generar suites de pruebas a partir del código existente y de los requisitos, usando el modo de razonamiento para justificar los casos límite.
- Agente de terminal y automatización de tareas de sistema: su 64,5 % en Terminal-Bench 2.1 lo hace adecuado para pipelines donde el modelo ejecuta comandos y corrige errores a partir de la salida.
- Integración en arneses de agente tipo Claude Code, Cline, Codex o Mini-SWE-Agent: el modelo base mantiene tasas de resolución del 91,0 % al 93,5 % con errores de tool-call inferiores al 0,4 % en esos seis arneses, lo que permite usarlo como motor intercambiable.
- Búsqueda y síntesis de información técnica: su 66,6 % de Item F1 en WideSearch y el 66,8 % en MCP-Atlas (filtrado) permiten usarlo en flujos de recuperación y respuesta sobre documentación o bases de conocimiento.
- Desarrollo local en portátiles y estaciones de trabajo Apple: con 42,3 GB de pesos en 8 bits cabe en un Mac Studio de 64 GB o superior, permitiendo trabajar sin conexión ni envío de código a servicios externos.

## Benchmarks y rendimiento

Resultados del modelo base RecursiveSI/flint-v1.1 (BF16), según la model card upstream. Temperatura 1.0, top-p 0.95, top-k 20; pass@1 medio sobre 5 intentos salvo donde se indica.

| Benchmark | Resultado |
|---|---|
| Terminal-Bench 2.1 | 64,5 % |
| SWE-bench Pro v2 | 91,5 % |
| SWE-bench Verified | 76,6 % |
| MCP-Atlas (filtrado, 407/500) | 66,8 % (pass@0.75) |
| WideSearch | 66,6 % (Item F1) |
| IFEval | 96,2 % |

Fidelidad de la cuantización de este repositorio frente al BF16 en MLX (chunks de 512 tokens de WikiText-2, chat y texto reservado):

| Cuantización | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit (este repo) | 42,30 GB | 0,290489 | 87,07 % | 0,214646 | 89,98 % | 0,276756 | 87,82 % |
| MLX 4-bit mix | 24,94 GB | 0,812588 | 74,33 % | 0,611345 | 80,43 % | 0,765404 | 75,95 % |

Generalización de tool-calling del modelo base en seis arneses de código (200 tareas cada uno, un intento): tasas de resolución entre 91,0 % y 93,5 % y errores de tool-call no ejecutables iguales o inferiores al 0,4 % en Pi, Mini-SWE-Agent (argumentos por defecto y renombrados), Claude Code, Cline y Codex.

## Requisitos de hardware

- VRAM/memoria unificada: los pesos en 8 bits ocupan 42,3 GB; se necesita memoria adicional para el contexto KV, por lo que el mínimo práctico es un equipo con 64 GB de memoria unificada.
- Mac Studio M5 Max (40-core GPU, 64 GB): fichero 8-bit con contexto de 124K.
- Mac Studio M5 Max (40-core GPU, 48 GB): se recomienda la variante 4-bit mix (24,9 GB) con contexto de 256K.
- Mac Studio M5 Ultra (96 GB o más): fichero 8-bit con contexto completo de 256K; también en M5 Max de 128 GB y en M5 Ultra de 256 GB y 512 GB (80-core GPU).
- GPU NVIDIA: el modelo base incluye kit de servicio SGLang y variantes cuantizadas para NVIDIA; esta conversión concreta es específica de MLX y no se ejecuta en CUDA.
- Despliegue: `mlx-lm` en la rama principal posterior a la etiqueta v0.32.2 (probado con el commit `2d4df8d9` y MLX 0.32.5), mediante `mlx_lm.generate` y `mlx_lm.chat`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| Flint v1.1 MLX 8-bit (este) | 39,8B | ~2,5B | 256K (124K en 64 GB) | MLX safetensors 8-bit | Apache 2.0 | KL 0,29 y top-1 87,07 % frente a BF16 |
| Flint v1.1 MLX 4-bit mix | 39,8B | ~2,5B | 256K | MLX safetensors 4-bit | Apache 2.0 | 24,9 GB; KL 0,81 y top-1 74,33 % |
| RecursiveSI/flint-v1.1 (BF16) | 39,8B | ~2,5B | No disponible | safetensors BF16 | Apache 2.0 | Referencia de calidad; kit SGLang incluido |

No se dispone en la información proporcionada de comparativas con modelos de otros desarrolladores del mismo tamaño o tarea.

## Limitaciones y advertencias

- La cuantización introduce degradación: el acuerdo top-1 frente al BF16 es del 87,07 % en WikiText-2, del 89,98 % en chat y del 87,82 % en texto reservado; no es un sustituto exacto del checkpoint original.
- El contexto efectivo depende de la memoria: en un Mac Studio M5 Max de 64 GB se limita a 124K tokens, no a los 256K máximos.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; como modelo generativo de código, puede producir APIs o firmas inexistentes, por lo que conviene validar los parches con tests.
- Idiomas soportados: no documentados; la evaluación publicada se centra en tareas de código y agentes en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la conversión y cuantización están registradas en el fichero NOTICE, que debe conservarse.
- Dependencia de versión: requiere `mlx-lm` posterior a v0.32.2; versiones anteriores no soportan la arquitectura Flint.
- Solo Apple Silicon: esta conversión no es utilizable en GPUs NVIDIA ni en entornos CUDA; para esos casos hay que acudir a las variantes del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/flint-v1.1-MLX-8bit
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Variante 4-bit mix: https://huggingface.co/Xylolabs/flint-v1.1-MLX-4bit
- Benchmarks completos: https://huggingface.co/Xylolabs/flint-v1.1-MLX-8bit/blob/main/BENCHMARKS.md
- Organización Recursive en Hugging Face: https://huggingface.co/RecursiveSI
- Motor local de Recursive: https://github.com/recursive-oss/rec
- Documentación de Recursive: https://docs.recursive.com/getting-started
- MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Herramienta de conversión de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
