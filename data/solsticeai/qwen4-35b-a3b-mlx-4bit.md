# SolsticeAI/Qwen4-35B-A3B-MLX-4bit

## Resumen

Qwen4-35B-A3B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen y cuantizado por SolsticeAI mediante la libreria `mlx-vlm`. Se trata de un modelo de arquitectura MoE (mixture of experts) con capacidades de vision y lenguaje, pensado para ejecucion eficiente en hardware Apple Silicon a traves del framework MLX. El checkpoint mantiene la licencia Apache-2.0 del modelo base.

El modelo resuelve el problema de desplegar un modelo multimodal de gran tamano en equipos con memoria unificada de Apple, reduciendo el peso de los pesos a 32,14 GB en 7 shards. La cuantizacion es affine de 4 bits con group size 64, aplicada al modelo de lenguaje (incluida la tabla de n-gramas/engram), mientras que los routers y las puertas de los expertos compartidos se mantienen en 8 bits y la torre de vision permanece en BF16.

Es relevante porque permite ejecutar localmente un modelo multimodal MoE de aproximadamente 56.000 millones de parametros totales en Macs con suficiente memoria unificada, sin depender de GPUs dedicadas ni de servicios en la nube. No obstante, el autor indica que no se han publicado resultados de calidad de generacion para esta cuantizacion concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (qwen4_moe) con torre de vision; requiere mlx-vlm |
| Parametros totales | 55.964.637.075 (segun safetensors) |
| Parametros activos | no disponible (el nombre indica A3B, ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Affine 4-bit, group size 64 (LLM); routers y puertas de expertos compartidos en 8-bit; torre de vision en BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 32,14 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos (MoE), segun la etiqueta `qwen4_moe`, e incorpora una torre de vision que lo convierte en un modelo image-text-to-text. La cuantizacion realizada por SolsticeAI conserva los 3263 tensores del layout BF16 original (excluyendo los tensores MTP), aplicando cuantizacion affine de 4 bits con group size 64 al modelo de lenguaje, incluida la tabla de n-gramas/engram, que se cuantiza con el mismo modo. Los routers y las puertas de los expertos compartidos se mantienen en 8 bits por los valores por defecto de `mlx-vlm`, y la torre de vision permanece en BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base dentro de la informacion proporcionada. Esta cuantizacion concreta no incluye el drafter MTP, por lo que no habilita decodificacion especulativa. El autor indica que la receta de construccion, scripts, versiones de paquetes y logs estan disponibles en la carpeta `reproduce/` del repositorio.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Procesamiento multimodal image-text-to-text: acepta imagenes junto con texto gracias a la torre de vision en BF16.
- Razonamiento y respuesta conversacional (pipeline `conversational`).
- Arquitectura MoE con expertos enrutados, lo que reduce el coste computacional por token respecto a un modelo denso del mismo tamano.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues limitadas a en y zh segun la model card.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Asistencia conversacional local en Mac: el modelo puede gestionar dialogos multi-turno en ingles y chino ejecutandose integramente en Apple Silicon mediante MLX, sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Analisis de imagenes con descripcion textual: al ser image-text-to-text, permite tareas como captioning, respuesta a preguntas sobre imagenes (VQA) o extraccion de informacion de capturas y documentos escaneados, aprovechando la torre de vision en BF16.
- Prototipado de aplicaciones multimodales en macOS: desarrolladores que necesiten iterar rapidamente sobre pipelines vision-lenguaje pueden usar `mlx-vlm` con este checkpoint sin depender de GPUs CUDA.
- Investigacion en eficiencia de cuantizacion: el repositorio incluye receta y logs de reproduccion, lo que lo hace util para estudiar el impacto de la cuantizacion affine 4-bit gs64 en un MoE multimodal.
- Procesamiento de documentacion tecnica bilingue: con soporte para en y zh, puede emplearse para resumir o traducir contenido entre ambos idiomas en flujos locales.
- Evaluacion comparativa de cuantizaciones: al existir variantes GGUF y MLX del mismo modelo base en el ecosistema de SolsticeAI, sirve para comparar rendimiento y calidad entre formatos en hardware Apple frente a llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no hay resultados de calidad de generacion para esta cuantizacion, y que las comprobaciones realizadas se limitan a integridad de shards, presencia de los 3263 tensores, bloque de cuantizacion en `config.json` y coincidencia de sha256 y tamano con la build de origen.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos 32,14 GB solo para los pesos; conviene reservar margen adicional para KV cache y activaciones, por lo que se recomienda un equipo con 48 GB o mas de memoria unificada.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4 y variantes Pro, Max y Ultra) mediante MLX. No esta pensado para GPUs NVIDIA ni CUDA.
- Cabe en consumer hardware Apple de gama alta; no es compatible con GPUs de consumo tipo RTX 4090 a traves de MLX (para esas plataformas habria que usar la variante GGUF).
- Opciones de despliegue: `mlx-vlm` (obligatorio, ya que `mlx-lm` no soporta la arquitectura `qwen4_moe`). Comandos de ejemplo: `python -m mlx_vlm.generate --model SolsticeAI/Qwen4-35B-A3B-MLX-4bit`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requiere `trust_remote_code` por el codigo del tokenizer de Qwen4 incluido en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| SolsticeAI/Qwen4-35B-A3B-MLX-4bit | 55,96 B (MoE) | no disponible | safetensors MLX 4-bit | Apache-2.0 | Apple Silicon (MLX) |
| Qwen/Qwen4-35B-A3B (base) | ~56 B (MoE) | no disponible | BF16 | Apache-2.0 | Multiples |
| SolsticeAI/Qwen4-35B-A3B-GGUF | ~56 B (MoE) | no disponible | GGUF | Apache-2.0 | llama.cpp (CPU/GPU) |
| SolsticeAI/Qwen4-35B-A3B-MLX (multi-quant) | ~56 B (MoE) | no disponible | safetensors MLX (varias cuantizaciones) | Apache-2.0 | Apple Silicon (MLX) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No hay resultados publicados de calidad de generacion para esta cuantizacion; la cuantizacion a 4 bits puede degradar la calidad respecto al modelo BF16 original.
- No incluye el drafter MTP, por lo que no se puede usar decodificacion especulativa con este checkpoint.
- Solo soporta ingles y chino segun la model card; el rendimiento en castellano no esta garantizado.
- Requiere `mlx-vlm` con soporte de `qwen4_moe`; no funciona con `mlx-lm` ni con herramientas que no reconozcan esta arquitectura.
- Requiere `trust_remote_code` para cargar el tokenizer, lo que implica ejecutar codigo del repositorio.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de sesgo o robustez para esta variante.
- Aunque la licencia es Apache-2.0 y permite uso comercial, conviene verificar las condiciones del modelo base y de las dependencias (mlx-vlm) antes de desplegar en produccion.
- Al ser hardware Apple Silicon, no es desplegable en infraestructura CUDA estandar; para servidores con GPU habria que recurrir a la variante GGUF u otra cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo multi-quant MLX: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-MLX
- Variante GGUF: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF
- X: https://x.com/TheSolsticeAI
- Discord: https://discord.gg/rhE9zdKyE4
- GitHub: https://github.com/Solstice-Labs
- Sitio web: https://solsticeai.ml
