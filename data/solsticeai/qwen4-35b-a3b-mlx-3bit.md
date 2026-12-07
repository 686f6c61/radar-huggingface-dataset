# SolsticeAI/Qwen4-35B-A3B-MLX-3bit

## Resumen

Qwen4-35B-A3B-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo de Qwen y cuantizado por SolsticeAI. Se trata de un modelo de arquitectura MoE (mixture of experts) con capacidades de vision y texto (pipeline image-text-to-text), pensado para ejecutarse en hardware Apple Silicon mediante la libreria MLX. El repositorio pesa 25,2 GB y contiene los pesos en 5 shards, lo que lo hace manejable en equipos con memoria unificada de gama alta.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE multimodal de gran tamano en Macs con memoria unificada, algo que las cuantizaciones tradicionales en otros formatos no facilitan. La cuantizacion es de tipo affine con group size 64, manteniendo los routers y las compuertas de shared-expert en 8 bits y la torre de vision en BF16, lo que preserva parte de la calidad del modelo original.

Cabe destacar que este checkpoint no incluye el drafter MTP (multi-token prediction), por lo que no habilita decodificacion especulativa. Ademas, el autor no ha publicado resultados de calidad de generacion para esta cuantizacion concreta, por lo que las evaluaciones de rendimiento deben tomarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (qwen4_moe), transformer con torre de vision |
| Parametros totales | 55.964.637.075 (55,96 mil millones, dato real de safetensors) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3 mil millones activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit affine, group size 64 (routers y shared-expert gates en 8-bit, vision tower en BF16) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 5 shards, 25,2 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE (mixture of experts) de tipo transformer con capacidades multimodales, incluyendo una torre de vision que procesa imagenes y las integra con el texto. La cuantizacion realizada por SolsticeAI mediante `mlx-vlm` aplica cuantizacion affine de 3 bits con group size 64 sobre el modelo de lenguaje, incluyendo la tabla n-gram/engram, mientras que los routers y las compuertas de shared-expert se mantienen en 8 bits y la torre de vision permanece en BF16. El checkpoint contiene los 3263 tensores del layout BF16 original, excluyendo los tensores MTP.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base, ya que la model card de esta cuantizacion no los detalla. Tampoco se confirma el mecanismo de atencion ni innovaciones como decodificacion especulativa; de hecho, se indica explicitamente que esta cuantizacion no incluye drafter MTP y que nada en el repositorio habilita decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto de forma conjunta (image-text-to-text), gracias a la torre de vision en BF16.
- Capacidades multilingues limitadas a ingles (en) y chino (zh).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Modo thinking: no confirmado en la informacion disponible.
- Capacidades de codigo y matematicas: no confirmadas en la informacion disponible.

## Casos de uso

- Asistente multimodal en local para Mac: el modelo puede procesar imagenes y texto en un equipo Apple Silicon con memoria unificada suficiente, permitiendo describir imagenes, responder preguntas sobre capturas o documentos escaneados sin enviar datos a la nube.
- Prototipado de aplicaciones de vision-lenguaje: investigadores pueden cargar el checkpoint con `mlx-vlm` y evaluar rapidamente el comportamiento del modelo base Qwen4-35B-A3B en tareas de image-text-to-text antes de desplegar la version completa en BF16.
- Analisis de documentos con imagenes en entornos con requisitos de privacidad: al ejecutarse localmente, permite procesar capturas, diagramas o formularios sin exposicion externa, adecuado para entornos con datos sensibles.
- Desarrollo de demos interactivas en macOS: la integracion con `mlx-vlm` permite lanzar ejemplos de generacion multimodal con pocos comandos, util para talleres, docencia o validacion de conceptos.
- Evaluacion comparativa de cuantizaciones: al existir variantes GGUF y MLX del mismo modelo base, sirve para comparar calidad y velocidad entre formatos en hardware Apple frente a otros backends.
- Investigacion sobre degradacion por cuantizacion: al ser una cuantizacion agresiva de 3 bits, es un caso de estudio para medir la perdida de calidad frente al modelo base en tareas multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay resultados de calidad de generacion para esta cuantizacion.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 25,2 GB, por lo que se recomienda un minimo de 32 GB de memoria unificada para cargar los pesos con margen para el contexto y el procesador de vision.
- Hardware recomendado: equipos Apple Silicon con memoria unificada de 32 GB o superior (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max); idealmente 48-64 GB para contextos largos o procesamiento de imagenes de alta resolucion.
- Cabe en GPU consumer: no aplica directamente, ya que el formato MLX esta pensado para Apple Silicon; no se ejecuta en GPUs NVIDIA/AMD mediante MLX.
- Opciones de despliegue: `mlx-vlm` (requerido, con soporte para `qwen4_moe`); `mlx-lm` no soporta esta arquitectura. Existe una variante GGUF para llama.cpp en el repositorio de SolsticeAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SolsticeAI/Qwen4-35B-A3B-MLX-3bit | 55,96 mil millones | no disponible | 3-bit MLX | apache-2.0 | Hugging Face (MLX) |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | BF16 | apache-2.0 | Hugging Face |
| SolsticeAI/Qwen4-35B-A3B-GGUF | no disponible | no disponible | GGUF (varias) | apache-2.0 | Hugging Face (llama.cpp) |
| SolsticeAI/Qwen4-35B-A3B-MLX (multi-quant) | no disponible | no disponible | varias MLX | apache-2.0 | Hugging Face (MLX) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 3 bits es agresiva y puede degradar la calidad de generacion frente al modelo base en BF16; el autor no ha publicado evaluaciones de calidad para esta variante.
- El modelo solo declara soporte para ingles y chino; el rendimiento en castellano no esta garantizado.
- No incluye drafter MTP, por lo que no se puede usar decodificacion especulativa con este checkpoint.
- Requiere `mlx-vlm` con soporte para `qwen4_moe`; `mlx-lm` no es compatible, lo que limita las herramientas de despliegue disponibles.
- Requiere `trust_remote_code` para cargar el tokenizer de Qwen4 incluido en el repositorio.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas para esta cuantizacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base Qwen4-35B-A3B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria de su funcionamiento.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio multi-quant MLX: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-MLX
- Variante GGUF: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF
- X: https://x.com/TheSolsticeAI
- Discord: https://discord.gg/rhE9zdKyE4
- GitHub: https://github.com/Solstice-Labs
- Sitio web: https://solsticeai.ml
