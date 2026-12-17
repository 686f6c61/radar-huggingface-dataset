# netprojects/Ternary-Bonsai-8B-mlx-1.75bit

## Resumen

Ternary-Bonsai-8B-mlx-1.75bit es un reempaquetado sin pérdida (lossless) de los pesos del modelo prism-ml/Ternary-Bonsai-8B-mlx-2bit, publicado por el usuario netprojects (Paris Michalas, NetProjects) y orientado a Apple silicon mediante la herramienta mlx-ternary-pack. El modelo subyacente es un transformer ternario de 8B parámetros derivado de la familia Qwen3 (según los tags del repositorio), en el que cada peso empaquetado toma valores -1, 0 o +1 multiplicados por una escala por grupo.

La aportación de este repositorio no es un nuevo entrenamiento ni una nueva cuantización, sino un cambio de formato de empaquetado: frente a los códigos de 2 bits del build original de MLX, este repack almacena 5 pesos por byte (1,75 bits por peso incluyendo la escala fp16 de grupo), lo que reduce los ficheros de pesos de 2,30 GB a 1,83 GB (aproximadamente un 20% menos). El autor indica que los pesos empaquetados son exactamente los originales y que los primeros 32 tokens en decodificación greedy coincidieron con el modelo de partida en ambos modos, por lo que las métricas de calidad del modelo base se mantienen sin cambios.

Es relevante ahora porque permite ejecutar un modelo de 8B en memoria muy reducida sobre hardware Apple con una librería ligera y un servidor compatible con la API de OpenAI, aunque requiere un loader específico: ni mlx-lm ni mlx-vlm estándar pueden cargar esta carpeta por sí solos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según tags del repo); pesos ternarios (-1, 0, +1) con escala por grupo |
| Parametros totales | 8B (según denominación del modelo; el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria empaquetada a 1,75 bits por peso (5 pesos por byte) con escala fp16 por grupo; modo alternativo que desempaqueta a 2 bits estándar de MLX al cargar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, requiere mlx-ternary-pack para la carga) |

## Arquitectura y entrenamiento

El modelo es un transformer de 8B parámetros con pesos ternarios: cada peso empaquetado vale -1, 0 o +1 multiplicado por una escala por grupo. El build original de PrismML almacenaba esos pesos como códigos de 2 bits en MLX; este repositorio los reempaqueta a 5 pesos por byte (1,75 bits por peso con la escala fp16 de grupo), con 253 capas empaquetadas. No hay reentrenamiento ni recuantización: el autor afirma que los pesos empaquetados son idénticos a los originales y que la comprobación de los primeros 32 tokens greedy coincidió en ambos modos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esos datos corresponden al modelo base de PrismML y no aparecen en la información proporcionada. La innovación técnica destacable de este repositorio es el formato de empaquetado ternario de 1,75 bits y el loader mlx-ternary-pack, que ofrece dos modos de ejecución sobre los mismos ficheros: `small` (pesos empaquetados en memoria, menor consumo, decodificación al 90-95% de la velocidad del 2-bit estándar) y `fast` (desempaqueta a 2-bit estándar al cargar, velocidad y memoria del build original).

## Capacidades

- Generación de texto y conversación (pipeline text-generation, tag conversational).
- Razonamiento y conocimiento general propios de un modelo de 8B de la familia Qwen3; no hay métricas publicadas en la información disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas del repo está vacío).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.
- Ejecución en Apple silicon con dos modos de memoria/velocidad y servidor compatible con la API de OpenAI mediante `mlx-ternary-pack server`.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse íntegramente en Apple silicon con `mlx-ternary-pack chat`, manteniendo los pesos empaquetados en memoria (modo `small`) para minimizar el consumo en equipos con memoria unificada limitada.
- Servidor compatible con OpenAI en estación de trabajo: `mlx-ternary-pack server --port 8080` expone el modelo como endpoint HTTP, lo que permite integrarlo en aplicaciones existentes que ya hablan el protocolo de OpenAI sin cambiar el cliente.
- Prototipado de aplicaciones de texto en portátiles Apple: con 1,83 GB de ficheros de pesos, el modelo cabe en equipos de gama alta con memoria unificada y permite iterar sobre prompts y pipelines sin depender de GPU dedicada ni de servicios en la nube.
- Evaluación de cuantización ternaria en investigación: el repositorio sirve para estudiar el compromiso entre tamaño de pesos (1,75 frente a 2 bits), consumo de memoria y velocidad de decodificación (90-95% de la velocidad del 2-bit estándar en modo `small`) sobre el mismo modelo y los mismos pesos.
- Despliegue en entornos con restricciones de memoria: el modo `small` reduce la huella en memoria respecto al build de 2 bits, útil en máquinas con memoria unificada compartida entre CPU y GPU.
- Integración en pipelines de generación de texto con requisitos de licencia permisiva: al conservar la licencia Apache 2.0 del modelo base, puede incorporarse a productos y servicios propios respetando los avisos de atribución incluidos en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta una comprobación de equivalencia: los primeros 32 tokens en decodificación greedy coincidieron con el modelo original en ambos modos, y la decodificación en modo `small` alcanza aproximadamente el 90-95% de la velocidad del build 2-bit estándar.

## Requisitos de hardware

- VRAM/memoria: los ficheros de pesos ocupan 1,83 GB (frente a 2,30 GB del build 2-bit). En modo `small` los pesos permanecen empaquetados en memoria; en modo `fast` se desempaquetan a 2-bit estándar al cargar, con el consumo de memoria del build original. No se indica el pico de memoria total con KV cache.
- GPU recomendadas: hardware Apple silicon (el repositorio está etiquetado como apple-silicon y usa la librería MLX); no se especifican modelos concretos de chip.
- GPU consumer: no está pensado para GPU NVIDIA; no hay información sobre ejecución en CUDA.
- Opciones de despliegue: `mlx-ternary-pack` (comandos `generate`, `chat` y `server` con API compatible con OpenAI); requiere instalar la librería desde el repositorio de GitHub. Ni mlx-lm ni mlx-vlm estándar cargan esta carpeta sin el loader adicional (o sin llamar a `mlx_ternary_pack.patch_mlx_lm()` antes de `mlx_lm.load`).
- Latencia y throughput: no se publican cifras absolutas; solo la relación relativa del 90-95% de velocidad en modo `small` respecto al 2-bit estándar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Ternary-Bonsai-8B-mlx-1.75bit | 8B (no verificado) | no disponible | MLX safetensors, ternario 1,75 bits (1,83 GB) | Apache 2.0 | Hugging Face, requiere mlx-ternary-pack |
| prism-ml/Ternary-Bonsai-8B-mlx-2bit | 8B (no verificado) | no disponible | MLX safetensors, ternario 2 bits (2,30 GB) | Apache 2.0 | Hugging Face, modelo base |
| Otros modelos de 8B en MLX (p. ej. Qwen3-8B en 4/8 bits) | 8B | no disponible | MLX safetensors, cuantización 4/8 bits | según modelo | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no es un modelo nuevo: hereda íntegramente las limitaciones, sesgos y riesgos de alucinación del modelo base prism-ml/Ternary-Bonsai-8B-mlx-2bit, sobre el que no se aportan detalles.
- La cuantización ternaria (1,75 bits por peso) implica una pérdida de precisión frente a pesos en fp16/bf16; no hay benchmarks publicados que cuantifiquen esa pérdida en esta ficha.
- Requiere la librería mlx-ternary-pack: mlx-lm y mlx-vlm estándar no pueden cargar la carpeta por sí solos, lo que añade una dependencia externa al despliegue.
- El modo `small` reduce la velocidad de decodificación al 90-95% del build 2-bit estándar; el modo `fast` recupera la velocidad pero consume la memoria del 2-bit.
- Solo está orientado a Apple silicon (MLX); no hay soporte documentado para CUDA, vLLM, llama.cpp, Ollama ni TGI.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el recuento de parámetros no está verificado; conviene validar el comportamiento en producción antes de adoptarlo.
- La licencia Apache 2.0 permite uso comercial, pero deben conservarse los ficheros de licencia y aviso del modelo original incluidos en el repositorio.
- No hay información sobre idiomas soportados, longitud de contexto ni capacidades de tool calling o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Ternary-Bonsai-8B-mlx-1.75bit
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-8B-mlx-2bit
- Herramienta de empaquetado: https://github.com/internet-projects/mlx-ternary-pack
- NetProjects: https://netprojects.com
