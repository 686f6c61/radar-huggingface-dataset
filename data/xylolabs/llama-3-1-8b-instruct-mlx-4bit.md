# Xylolabs/Llama-3.1-8B-Instruct-MLX-4bit

## Resumen

Llama-3.1-8B-Instruct-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por Xylolabs. Está pensada para ejecutarse en Apple Silicon mediante la librería mlx-lm, lo que permite desplegar un modelo de 8.000 millones de parámetros con instrucciones en portátiles y equipos de escritorio con chip M de Apple sin necesidad de GPUs dedicadas.

El modelo conserva el pipeline de generación de texto conversacional del original y soporta ocho idiomas (inglés, alemán, francés, italiano, portugués, hindi, español y tailandés). La cuantización a 4 bits reduce el tamaño del repositorio a 4,7 GB, con una divergencia KL media de aproximadamente 0,049 y una coincidencia top-1 del 88,5 % frente al modelo BF16 en WikiText-2, según los datos publicados por el autor.

Es relevante porque demuestra una vía práctica de despliegue local de un modelo instructivo de 8B en hardware de consumo Apple, con métricas de fidelidad publicadas y una licencia heredada de Llama 3.1 que permite uso comercial bajo condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.1, decoder-only) |
| Parametros totales | 8.000 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Llama 3.1 soporta 128K, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | 4 bits (MLX); el autor publica también variantes de 3, 6 y 8 bits |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (formato MLX) |
| Libreria | mlx |
| Tamano del repo | 4,7 GB |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantización post-entrenamiento del modelo Llama-3.1-8B-Instruct original de Meta, que es un transformer decoder-only de 8.000 millones de parámetros con atención por grupos (GQA) y entrenamiento instructivo mediante ajuste supervisado y optimización por preferencias. Los detalles completos de entrenamiento (número de tokens, composición del dataset) no se incluyen en la información proporcionada y corresponden al modelo base de Meta.

La innovación técnica de esta publicación es la conversión a MLX y la cuantización a 4 bits, con métricas de fidelidad frente al modelo BF16 publicadas por el autor: divergencia KL de 0,049026 y coincidencia top-1 del 88,53 % en WikiText-2, KL de 0,045901 y top-1 del 91,61 % en el conjunto de chat, y KL de 0,046646 y top-1 del 89,28 % en el conjunto held-out. El autor también publica variantes de 3, 6 y 8 bits con sus respectivas métricas, lo que permite elegir el compromiso entre tamaño y fidelidad.

## Capacidades

- Generación de texto conversacional en modo instructivo.
- Razonamiento y respuesta a instrucciones complejas en ocho idiomas.
- Generación de código y resolución de problemas matemáticos (capacidades heredadas del modelo base).
- Soporte de tool calling y function calling (heredado de Llama 3.1 Instruct).
- Capacidad de seguir conversaciones multi-turno.
- Ejecución local en Apple Silicon mediante mlx-lm.
- No se ha confirmado en la información proporcionada soporte de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional local en macOS: se puede ejecutar con `mlx_lm.chat` en un MacBook con chip M para mantener conversaciones privadas sin conexión a servicios en la nube, aprovechando que el modelo cabe en 4,7 GB de memoria.
- Generación y revisión de código en el editor: el modelo soporta instrucciones y tool calling, por lo que puede integrarse en extensiones locales de edición para autocompletar, explicar o refactorizar código sin enviar datos a terceros.
- Prototipado rápido de aplicaciones de IA en Apple Silicon: con `mlx_lm.generate` y una única dependencia (mlx-lm), es adecuado para validar prompts y pipelines antes de pasar a producción.
- Atención al cliente en varios idiomas: el soporte de ocho idiomas y el formato instructivo permiten gestionar conversaciones multi-turno en español, inglés, francés, alemán, italiano, portugués, hindi y tailandés.
- Procesamiento de documentos y resúmenes en local: al ejecutarse íntegramente en el dispositivo, es apto para resumir y extraer información de documentos sensibles que no deben salir del equipo.
- Educación y experimentación: sirve como modelo de referencia para estudiar el efecto de la cuantización a 4 bits frente a BF16 gracias a las métricas KL y top-1 publicadas por el autor.
- Automatización de tareas con agentes sencillos: el soporte de function calling permite construir flujos de varios pasos que invocan herramientas locales (calendario, ficheros, APIs internas) desde un Mac.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente al modelo BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 4,64 GB | 0,049026 | 88,53 % | 0,045901 | 91,61 % | 0,046646 | 89,28 % |
| Xylolabs MLX 8-bit | 8,53 GB | 0,000373 | 99,147 % | 0,000300 | 99,020 % | 0,000483 | 98,588 % |
| Xylolabs MLX 6-bit | 6,52 GB | 0,002071 | 97,995 % | no disponible | no disponible | 0,002190 | 97,569 % |
| Xylolabs MLX 3-bit | 4,22 GB | 0,098257 | 86,025 % | no disponible | no disponible | 0,103999 | 84,873 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 4,7 GB, por lo que se necesita al menos esa cantidad de memoria unificada más el espacio de trabajo para el contexto y la caché KV.
- Hardware objetivo: Apple Silicon (chips M1, M2, M3 y M4 en sus variantes base, Pro, Max y Ultra) mediante MLX; no está pensado para GPUs NVIDIA.
- Cabe en equipos de consumo Apple: un Mac con 8 GB de memoria unificada puede cargarlo, aunque 16 GB o más ofrece margen para contextos largos.
- Opciones de despliegue: mlx-lm (versión 0.32.2 según la model card) con los comandos `mlx_lm.generate` y `mlx_lm.chat`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Llama-3.1-8B-Instruct MLX 4-bit | 8B | no disponible | MLX safetensors 4-bit | llama3.1 | Hugging Face (345 descargas) |
| Xylolabs Llama-3.1-8B-Instruct MLX 8-bit | 8B | no disponible | MLX safetensors 8-bit | llama3.1 | Hugging Face (enlazado por el autor) |
| Xylolabs Llama-3.1-8B-Instruct MLX 6-bit | 8B | no disponible | MLX safetensors 6-bit | llama3.1 | Hugging Face (enlazado por el autor) |
| Xylolabs Llama-3.1-8B-Instruct MLX 3-bit | 8B | no disponible | MLX safetensors 3-bit | llama3.1 | Hugging Face (enlazado por el autor) |
| meta-llama/Llama-3.1-8B-Instruct (BF16) | 8B | 128K (según Meta) | safetensors BF16 | llama3.1 | Hugging Face |

La comparativa se limita a las variantes del mismo autor y al modelo base, ya que no se dispone de datos de otros modelos comparables en la información proporcionada. La variante de 4 bits ofrece el mejor equilibrio entre tamaño (4,64 GB) y fidelidad (88,53 % top-1 en WikiText-2) frente a la de 3 bits (4,22 GB, 86,03 %), mientras que la de 6 bits duplica la fidelidad (97,995 %) a cambio de 1,9 GB adicionales.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce una divergencia apreciable frente al modelo BF16: coincidencia top-1 del 88,53 % en WikiText-2, por lo que puede degradar tareas sensibles a la precisión como matemáticas o código complejo.
- Riesgo de alucinación inherente al modelo base Llama 3.1 Instruct; la cuantización puede amplificarlo en contextos largos.
- La longitud de contexto efectiva no se confirma en la información proporcionada; no se debe asumir la ventana de 128K del modelo base sin verificar.
- Restricciones de licencia: la Llama 3.1 Community License impone condiciones de uso comercial, política de uso aceptable (USE_POLICY.md) y obligaciones de atribución ("Built with Llama").
- Dependencia exclusiva de MLX: no es directamente ejecutable en CUDA, ROCm ni CPU genérica sin reconversión.
- El repositorio tiene solo 345 descargas y 0 likes en el momento de la consulta, por lo que el soporte de la comunidad es limitado.
- No se han publicado benchmarks de tareas estándar (MMLU, HumanEval, GSM8K) para esta cuantización concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Variante 8-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-3bit
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): no disponible como URL directa en la información proporcionada
- Licencia y política de uso: incluidas en el repositorio como LICENSE y USE_POLICY.md
