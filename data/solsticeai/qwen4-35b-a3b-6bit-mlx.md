# SolsticeAI/Qwen4-35B-A3B-6bit-MLX

## Resumen

Qwen4-35B-A3B-6bit-MLX es una cuantización de 6 bits en formato MLX (affine, group size 64) del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollado por el equipo Qwen y cuantizado por SolsticeAI mediante `mlx-vlm`. El modelo base es un transformer de mezcla de expertos (MoE) con capacidades de vision y lenguaje (pipeline image-text-to-text), orientado a generacion de texto, razonamiento y comprension de imagenes sobre hardware Apple Silicon.

La relevancia de esta publicacion es practica: reduce el peso de los pesos del modelo base a 46,01 GB distribuidos en 9 shards, lo que permite ejecutar un modelo MoE multimodal de gran tamano en equipos Mac con memoria unificada suficiente. La cuantizacion mantiene el tower de vision en BF16 y los routers y gates de expertos compartidos en 8 bits, mientras que el resto del language model (incluida la tabla n-gram/engram) se cuantiza a 6 bits.

El repositorio es una copia independiente de la carpeta `6bit/` del repo multi-cuant SolsticeAI/Qwen4-35B-A3B-MLX, con verificacion sha256. No incluye drafter MTP ni decodificacion especulativa, y el autor no ha publicado resultados de calidad de generacion para esta cuantizacion concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`qwen4_moe`), con tower de vision y tabla n-gram/engram |
| Parametros totales | 55.964.637.075 (55,96 mil millones, segun safetensors) |
| Parametros activos | no disponible (el nombre del modelo indica A3B, pero la model card no detalla el conteo activo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits affine, group size 64 (MLX); routers y gates de expertos compartidos en 8 bits; vision tower en BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 9 shards, 46,01 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidad multimodal: procesa texto e imagenes mediante un tower de vision separado y un language model con enrutamiento por expertos. La model card de esta cuantizacion menciona una tabla n-gram/engram integrada en el language model, que se cuantiza con el mismo modo que el resto de pesos. El tower de vision permanece en BF16 y los routers y gates de expertos compartidos se mantienen en 8 bits por defecto de `mlx-vlm`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO, ya que la model card proporcionada solo cubre el proceso de cuantizacion. La cuantizacion se realizo con `mlx-vlm` y conserva los 3263 tensores del layout BF16 original (excluidos los tensores MTP). Esta version no incluye drafter MTP y no habilita decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes y texto combinados (image-text-to-text).
- Razonamiento y respuesta a instrucciones en ingles y chino.
- Procesamiento multimodal con tower de vision en BF16.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a en y zh segun la model card.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local en Mac: el modelo permite conversar sobre imagenes y texto directamente en Apple Silicon gracias al formato MLX y a sus 46 GB de pesos, sin necesidad de GPU dedicada.
- Analisis de documentos con imagenes: se puede usar para extraer y razonar sobre contenido de capturas, diagramas o documentos escaneados en flujos de trabajo locales.
- Prototipado de aplicaciones de vision-lenguaje: investigadores pueden validar pipelines image-text-to-text en equipos de sobremesa Apple antes de escalar a infraestructura mayor.
- Desarrollo de chatbots bilingues en/zh: adecuado para productos dirigidos a mercados angloparlantes y chinos, con conversaciones multi-turno.
- Evaluacion de cuantizaciones: sirve como referencia para comparar la calidad de la cuantizacion 6-bit MLX frente al modelo base BF16 en tareas de vision y lenguaje.
- Investigacion en eficiencia de inferencia: util para estudiar el impacto de la cuantizacion selectiva (6 bits en LM, 8 bits en routers, BF16 en vision) sobre el rendimiento y la calidad.
- Despliegue en entornos con memoria unificada: equipos Mac Studio o MacBook Pro con memoria suficiente pueden ejecutar el modelo de forma local para tareas de razonamiento multimodal sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay resultados de calidad de generacion para esta cuantizacion.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos 46 GB solo para los pesos; se recomienda 64 GB o mas de memoria unificada para margen de contexto y overhead.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M2 Ultra, M3 Ultra, M4 Max con 64 GB o superior). No es compatible con CUDA de forma nativa en este formato.
- Cabe en consumer GPU: no en GPUs convencionales de consumo; requiere hardware Apple con memoria unificada suficiente.
- Opciones de despliegue: `mlx-vlm` (obligatorio; `mlx-lm` no soporta la arquitectura `qwen4_moe`). Para GGUF existe SolsticeAI/Qwen4-35B-A3B-GGUF con llama.cpp.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SolsticeAI/Qwen4-35B-A3B-6bit-MLX | 55,96 mil millones | no disponible | MLX safetensors 6-bit | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 55,96 mil millones | no disponible | BF16 | apache-2.0 | Hugging Face |
| SolsticeAI/Qwen4-35B-A3B-GGUF | 55,96 mil millones | no disponible | GGUF | apache-2.0 | Hugging Face |
| SolsticeAI/Qwen4-35B-A3B-MLX (multi-cuant) | 55,96 mil millones | no disponible | MLX varios bits | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No hay resultados de calidad de generacion publicados para esta cuantizacion; el autor solo verifico integridad de shards, tensores y checksums.
- La cuantizacion a 6 bits puede degradar la calidad respecto al modelo base BF16, especialmente en tareas de razonamiento complejo o vision.
- Idiomas soportados limitados a ingles y chino; no se garantiza un buen rendimiento en castellano.
- Requiere `mlx-vlm` con soporte `qwen4_moe`; no funciona con `mlx-lm`.
- El tokenizer requiere `trust_remote_code`.
- No incluye drafter MTP ni decodificacion especulativa, lo que puede afectar al throughput.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones especificas para esta cuantizacion.
- Sesgos conocidos del modelo base: no disponible en la informacion proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen4-35B-A3B.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-6bit-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo multi-cuant MLX: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-MLX
- GGUF (llama.cpp): https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF
- X: https://x.com/TheSolsticeAI
- Discord: https://discord.gg/rhE9zdKyE4
- GitHub: https://github.com/Solstice-Labs
- Sitio web: https://solsticeai.ml
