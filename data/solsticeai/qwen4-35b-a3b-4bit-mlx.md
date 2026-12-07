# SolsticeAI/Qwen4-35B-A3B-4bit-MLX

## Resumen

Qwen4-35B-A3B-4bit-MLX es una cuantizacion de 4 bits en formato MLX del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollado por el equipo Qwen y cuantizado por SolsticeAI. El modelo base emplea una arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parametros activos sobre un total de aproximadamente 56.000 millones (segun los tensores safetensors del repo, 55.964.637.075 parametros), lo que lo situa en la categoria de modelos MoE de gran tamano pero con coste de inferencia contenido.

La relevancia de esta ficha radica en que es una distribucion optimizada para Apple Silicon: los pesos se empaquetan en 32,14 GB repartidos en 7 shards, con cuantizacion affine de 4 bits y group size 64, y se ejecutan mediante la libreria `mlx-vlm` (no `mlx-lm`, que no soporta la arquitectura `qwen4_moe`). El modelo conserva la torre de vision en BF16 y mantiene routers y gates de expertos compartidos en 8 bits.

Se trata de un checkpoint de tipo image-text-to-text, con soporte para ingles y chino, licencia Apache-2.0 heredada del modelo base. No incluye drafter MTP ni decodificacion especulativa. No hay resultados de calidad de generacion publicados para esta cuantizacion concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`qwen4_moe`), con torre de vision |
| Parametros totales | 55.964.637.075 (segun safetensors del repo) |
| Parametros activos | 35.000 millones (A3B, segun denominacion del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Affine 4 bits, group size 64 (MLX); routers y gates de expertos compartidos en 8 bits; torre de vision en BF16 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 32,14 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con capacidades multimodales (entrada de imagen y texto). La cuantizacion de SolsticeAI preserva los 3263 tensores del layout BF16 original, excluyendo los tensores MTP (multi-token prediction). Los routers y los gates de los expertos compartidos se mantienen en 8 bits por defecto de `mlx-vlm`, mientras que la torre de vision permanece en BF16. La tabla de n-gramas/engram del modelo de lenguaje se cuantiza con el mismo modo que el resto de pesos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineacion (RLHF/DPO) empleadas en el modelo base, ya que la model card del repo cuantizado no las detalla. Esta version no incluye drafter MTP, por lo que no habilita decodificacion especulativa. El proceso de cuantizacion se documenta en la carpeta `reproduce/` del repo, con scripts, versiones de paquetes y logs.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Razonamiento y generacion de codigo (capacidades propias del modelo base Qwen4).
- Soporte multilingue limitado a ingles y chino.
- Compatibilidad con el ecosistema `mlx-vlm` para inferencia en Apple Silicon.
- No se documenta soporte explicito de tool calling, function calling ni modos de agente en la informacion disponible.
- No se documenta modo thinking, audio ni otras capacidades especiales en la informacion disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo cabe en 32,14 GB de pesos y puede ejecutarse con `mlx-vlm` en equipos con memoria unificada suficiente (por ejemplo, Mac Studio con 64 GB o superiores), permitiendo prototipado sin GPU dedicada.
- Asistentes conversacionales multimodales en local: al aceptar imagen y texto, sirve para construir interfaces de chat que describan capturas, diagramas o documentos escaneados sin enviar datos a la nube.
- Procesamiento de documentacion tecnica en ingles y chino: util para equipos que trabajan con documentacion bilingue y necesitan resumen o extraccion sobre imagenes de paginas.
- Evaluacion e investigacion de cuantizaciones MoE: el repo incluye la receta de reproduccion, lo que permite comparar la calidad de la cuantizacion 4-bit frente al modelo BF16 en tareas controladas.
- Desarrollo de demos y prototipos offline: al no requerir conexion, es adecuado para entornos con requisitos de privacidad o sin acceso a red.
- Pruebas de integracion con pipelines MLX: sirve como banco de pruebas para validar el soporte de `qwen4_moe` en `mlx-vlm` antes de desplegar variantes GGUF en otros entornos.
- Generacion de codigo asistida en local: aprovecha las capacidades del modelo base para autocompletado y explicacion de fragmentos, con la ventaja de no depender de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay resultados de calidad de generacion para esta cuantizacion, solo comprobaciones de integridad (shards presentes, 3263 tensores, coincidencia sha256 y de tamano con la build de origen).

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 32,14 GB solo para pesos; se recomienda al menos 40-48 GB de memoria unificada para margen de contexto y activaciones.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M2 Ultra, M3 Ultra, M4 Max con 64 GB o mas). No esta pensado para GPUs NVIDIA/AMD, ya que el formato es MLX.
- Cabe en consumer GPU: no aplica en el sentido habitual; el equivalente es Mac con memoria unificada de 64 GB o superior.
- Opciones de despliegue: `mlx-vlm` (obligatorio; `mlx-lm` no soporta `qwen4_moe`). Para llama.cpp existe la variante GGUF del mismo autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SolsticeAI/Qwen4-35B-A3B-4bit-MLX | 55,96 B totales / 35 B activos | no disponible | MLX safetensors 4-bit | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 55,96 B totales / 35 B activos | no disponible | safetensors BF16 | Apache-2.0 | Hugging Face |
| SolsticeAI/Qwen4-35B-A3B-GGUF | 55,96 B totales / 35 B activos | no disponible | GGUF | Apache-2.0 | Hugging Face |
| SolsticeAI/Qwen4-35B-A3B-MLX (multi-quant) | 55,96 B totales / 35 B activos | no disponible | MLX varios | Apache-2.0 | Hugging Face |

Las tres variantes de SolsticeAI comparten pesos y difieren en formato y nivel de cuantizacion; el modelo base es la referencia BF16. No se dispone de datos de rendimiento comparado.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay soporte declarado de castellano ni de otros idiomas.
- No se han publicado evaluaciones de calidad para esta cuantizacion; la cuantizacion a 4 bits puede degradar tareas sensibles a precision (matematicas, codigo complejo).
- Riesgo de alucinacion inherente al modelo base; no cuantificado en esta version.
- Requiere `trust remote code` por el codigo del tokenizer Qwen4 incluido en el repo.
- Dependencia estricta de `mlx-vlm`; no funciona con `mlx-lm` ni con stacks de inferencia genericos.
- Sin drafter MTP: no se puede usar decodificacion especulativa con este checkpoint.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4 por si hubiera terminos adicionales.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-4bit-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo multi-quant MLX: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-MLX
- Variante GGUF: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF
- X: https://x.com/TheSolsticeAI
- Discord: https://discord.gg/rhE9zdKyE4
- GitHub: https://github.com/Solstice-Labs
- Sitio web: https://solsticeai.ml
