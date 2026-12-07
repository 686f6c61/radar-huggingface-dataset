# SolsticeAI/Qwen4-35B-A3B-8bit-MLX

## Resumen

Qwen4-35B-A3B-8bit-MLX es una cuantizacion de 8 bits en formato MLX del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen y cuantizado por SolsticeAI. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con capacidades de vision y lenguaje, pensado para ejecutarse en hardware Apple Silicon mediante la libreria MLX. El repositorio es una copia independiente de la carpeta `8bit/` del repo multi-cuantizacion de SolsticeAI, con los ficheros en la raiz para que las herramientas y las estadisticas de descarga de Hugging Face lo traten como un modelo normal.

El modelo resuelve el problema de desplegar un modelo MoE multimodal de gran tamano en equipos Apple con memoria unificada, reduciendo el peso de los pesos de BF16 a aproximadamente 59,88 GB mediante cuantizacion afin de 8 bits con group size 64. Mantiene la licencia Apache-2.0 del modelo base y soporta los idiomas ingles y chino.

Es relevante porque permite ejecutar localmente un modelo de ~56.000 millones de parametros totales (con solo una fraccion activa por token, al ser MoE) en Macs de gama alta, sin depender de GPUs NVIDIA ni de servicios en la nube. No obstante, la model card indica que no hay resultados de calidad de generacion publicados para esta cuantizacion concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`qwen4_moe`), con torre de vision |
| Parametros totales | 55.964.637.075 (~56 B) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3 B activos, dato no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afin (affine), group size 64; torre de vision en BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 12 shards, 59,88 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts (MoE) con componentes multimodales: un modelo de lenguaje con enrutadores y compuertas de expertos compartidos, una tabla n-gram/engram, y una torre de vision. La cuantizacion realizada por SolsticeAI afecta al modelo de lenguaje (incluida la tabla n-gram/engram, cuantizada con el mismo modo que el resto), mientras que los enrutadores y las compuertas de expertos compartidos se mantienen en 8 bits por los valores por defecto de `mlx-vlm`, y la torre de vision permanece en BF16. Estan presentes los 3263 tensores del layout BF16 original, excluyendo los tensores MTP; esta cuantizacion no incluye drafter MTP ni habilita decodificacion especulativa.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO. La model card de esta cuantizacion no detalla el proceso de entrenamiento del modelo base, solo el proceso de cuantizacion (receta, scripts, versiones de paquetes y logs disponibles en la carpeta `reproduce/` del repositorio).

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto conjuntamente (pipeline `image-text-to-text`), gracias a la torre de vision.
- Capacidades multilingues limitadas a ingles y chino.
- Soporte de conversacion (tag `conversational`).
- No se confirma en la informacion disponible soporte de tool calling, function calling, agentes, modo de razonamiento explicito (etiquetas think), audio ni otras capacidades especiales.
- Compatible con `mlx-vlm` (no con `mlx-lm`, que no soporta la arquitectura `qwen4_moe`).

## Casos de uso

- Inferencia local en Mac: el modelo puede ejecutarse en equipos Apple Silicon con memoria unificada suficiente mediante `mlx-vlm`, aprovechando la cuantizacion de 8 bits para reducir el peso a ~60 GB. Es adecuado para desarrolladores que quieren un MoE multimodal sin GPU dedicada.
- Asistentes conversacionales multimodales: al aceptar imagen y texto, puede emplearse para responder preguntas sobre capturas, diagramas o documentos escaneados en un flujo de chat multi-turno.
- Prototipado de aplicaciones de vision-lenguaje: util para experimentar con tareas de image-text-to-text en local antes de desplegar en infraestructura mayor.
- Procesamiento de documentacion tecnica en ingles y chino: el soporte bilingue permite resumir o extraer informacion de documentos en ambos idiomas.
- Investigacion y evaluacion de cuantizaciones: el repositorio incluye la receta de reproduccion, lo que permite estudiar el impacto de la cuantizacion 8-bit en un MoE multimodal.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente, los datos no salen del equipo, lo que encaja en escenarios con datos sensibles.
- Generacion de codigo y texto tecnico: aunque no se confirma un rendimiento especifico, la naturaleza del modelo base permite tareas de generacion de texto y codigo en conversacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay resultados de calidad de generacion para esta cuantizacion ("No generation-quality results yet for this quant").

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 59,88 GB en 8 bits; se necesita memoria unificada suficiente para cargar los 12 shards mas el overhead de inferencia (torre de vision en BF16 incluida).
- Hardware objetivo: Apple Silicon (MLX). No esta pensado para GPU NVIDIA ni CUDA.
- Cabe en consumer hardware: solo en Macs con memoria unificada de gama alta (por encima de 64 GB recomendable); no cabe en GPUs de consumo tipo RTX 4090 (24 GB).
- Opciones de despliegue: `mlx-vlm` (requerido, con soporte `qwen4_moe`); `mlx-lm` no es compatible. Existe una version GGUF para llama.cpp en otro repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-8bit-MLX (este) | ~56 B totales | no disponible | 8-bit MLX | apache-2.0 | Hugging Face, MLX |
| Qwen/Qwen4-35B-A3B (base) | ~56 B totales | no disponible | BF16 | apache-2.0 | Hugging Face |
| SolsticeAI/Qwen4-35B-A3B-GGUF | ~56 B totales | no disponible | GGUF (llama.cpp) | apache-2.0 | Hugging Face, llama.cpp |
| SolsticeAI/Qwen4-35B-A3B-MLX (multi-quant) | ~56 B totales | no disponible | varias (MLX) | apache-2.0 | Hugging Face, MLX |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No hay resultados de calidad de generacion publicados para esta cuantizacion; el autor solo verifico integridad (shards, 3263 tensores, config con bloque de cuantizacion, sha256 y tamano).
- La cuantizacion 8-bit puede degradar la calidad respecto al modelo base BF16; no se ha medido el impacto.
- Idiomas limitados a ingles y chino; no se garantiza un buen rendimiento en castellano.
- Requiere `mlx-vlm` con soporte `qwen4_moe`; no funciona con `mlx-lm`.
- El tokenizer requiere `trust_remote_code`.
- No incluye drafter MTP ni decodificacion especulativa.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los componentes de terceros.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; aplican los del modelo base.
- Uso practico limitado a hardware Apple Silicon con memoria unificada elevada.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-8bit-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo multi-cuantizacion MLX: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-MLX
- Version GGUF: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF
- X: https://x.com/TheSolsticeAI
- Discord: https://discord.gg/rhE9zdKyE4
- GitHub: https://github.com/Solstice-Labs
- Sitio web: https://solsticeai.ml
