# zeekay/zen7-35b-a3b-mlx-4bit

## Resumen

Zen 7 Base 35B-A3B · MLX 4-bit es la edición de servicio para memoria unificada de Apple Silicon del modelo MoE Zen 7 (`35B` de parámetros totales, `3B` activos por token), derivada del checkpoint canónico `zenlm/zen7-35b-a3b`. La réplica publicada aquí es el fork de investigación personal de Zach Kelling (zeekay), un finetune de la versión MLX 4-bit original de zenlm.

El modelo emplea una arquitectura híbrida de mezcla de expertos con 40 capas, 256 expertos enrutados (8 activos por token) y una ventana máxima declarada de 1.048.576 posiciones en `config.json`. Se distribuye cuantizado con cuantización afín de MLX (`group_size=64`), con 586 módulos en 4 bits y 76 módulos en 8 bits, pensado para ejecutarse con `mlx_lm` o el motor Hanzo Engine en equipos Mac con memoria unificada.

Es relevante ahora porque combina un tamaño de activación bajo (3B) con una ventana de contexto declarada muy grande y soporte declarado para *agentic coding* y MCP, lo que lo sitúa en la categoría de modelos locales para agentes de programación sobre hardware Apple, con licencia Apache-2.0 y pesos safetensors verificables mediante SHA256SUMS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (transformer con expertos enrutados), 40 capas, 256 expertos, 8 activos por token, `ple_layer_ids = [2]` |
| Parametros totales | 35B (según nombre y model card) |
| Parametros activos | 3B por token (según nombre y model card) |
| Longitud de contexto | 1.048.576 posiciones máximas en `config.json` |
| Tipos de cuantizacion | MLX afín con `group_size=64`: 586 módulos a 4 bits y 76 módulos a 8 bits |
| Idiomas soportados | Inglés (`en`), chino (`zh`), multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 2.271 tensores en 7 shards; pesos de recurrencia complementarios en `extras/zen7_loop_weights.safetensors` |

Datos adicionales de empaquetado: tamaño del repo 31,4 GB; pesos principales `31.391.799.657` bytes; pesos de recurrencia `24.549.787` bytes; total declarado de 8 archivos `31.416.349.444` bytes. Librería: `mlx`. Pipeline: `text-generation`.

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos híbrida con 40 capas y 256 expertos enrutados, de los cuales se activan 8 por token, lo que explica la relación 35B totales / 3B activos. La configuración incluye `ple_layer_ids = [2]` (capa de embeddings posicionales o de tipo PLE en la capa 2) y una ventana máxima configurada de 1.048.576 posiciones. Además de los pesos principales, el repositorio incluye un fichero complementario de pesos de recurrencia (`extras/zen7_loop_weights.safetensors`), lo que sugiere un componente recurrente o de bucle acoplado al bloque MoE; la model card no detalla su función ni el mecanismo exacto.

La model card no publica el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. Tampoco describe innovaciones de decodificación (decodificación especulativa, atención lineal, etc.) más allá de la propia arquitectura MoE y del fichero de pesos de recurrencia. Sí se declara que la cuantización es afín de MLX con `group_size=64` y una mezcla de módulos a 4 y 8 bits, presumiblemente para preservar capas sensibles (embeddings o cabezas) en 8 bits. La model card menciona diagnósticos formales (Satori Witness Explorer con `Cl(4,1)` y Cayley–Dickson) y pruebas verificadas por máquina en `proofs.hanzo.ai`, pero no se aportan detalles técnicos sobre cómo afectan al entrenamiento.

## Capacidades

- Generación de texto conversacional y de tipo base en inglés, chino y multilingüe.
- Razonamiento y programación agéntica: las etiquetas del repositorio incluyen `agentic-coding`, `mcp` y `freehand`.
- Soporte declarado de MCP (Model Context Protocol) para integración con herramientas y servidores de herramientas.
- Uso en modo agente y razonamiento multi-paso (según las etiquetas del repositorio; no hay detalles de mecanismo en la model card).
- Ventana de contexto declarada de 1.048.576 posiciones en `config.json` (sin validación publicada de rendimiento efectivo a esa longitud).
- Ejecución local en Apple Silicon mediante `mlx_lm` o Hanzo Engine.
- No se declaran capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Agentes de programación locales en Mac: el modelo puede ejecutarse con `mlx_lm` o Hanzo Engine sobre memoria unificada y, gracias a sus etiquetas `agentic-coding` y `mcp`, integrarse en flujos de edición de código con herramientas externas vía MCP.
- Asistente de desarrollo integrado en el IDE: con 3B activos por token el coste por token es bajo para un modelo de 35B, lo que permite respuestas interactivas en portátiles Apple con memoria unificada suficiente.
- Procesamiento de repositorios o documentación extensa: la ventana máxima declarada de 1.048.576 posiciones permite, en teoría, pasar ficheros o transcripciones muy largos, aunque no hay mediciones publicadas de calidad a longitudes extremas.
- Automatización de tareas multi-paso con herramientas: el soporte de MCP permite conectar el modelo a servidores de herramientas locales y encadenar llamadas dentro de un flujo agéntico.
- Servicio de generación de texto autoalojado: el despliegue con `hanzo-engine serve -m zeekay/zen7-35b-a3b-mlx-4bit --port 36900` expone una API local para prototipos y pruebas internas.
- Evaluación e investigación de arquitecturas MoE: al ser un fork de investigación con pesos verificables por SHA256 y diagnósticos publicados, sirve para reproducir experimentos de enrutamiento de expertos y comparar cuantizaciones 4/8 bits.
- Traducción y generación bilingüe inglés–chino: el modelo declara soporte de `en`, `zh` y multilingüe, adecuado para tareas de generación y resumen en esos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card enlaza a `zenlm.io/benchmarks` (HIP-0311 SEI v1.0 y RSI Bench) y a `zenlm.io/witness`, pero no incluye cifras concretas (MMLU, HumanEval, GSM8K, etc.) en el repositorio.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 31,4 GB en disco; los pesos principales suman 31,39 GB, por lo que se necesita al menos ~32 GB de memoria unificada para cargar los pesos, más margen para la caché KV y el runtime de MLX.
- GPU recomendadas: Apple Silicon con memoria unificada de 32 GB o superior (Mac Studio, MacBook Pro de gama alta); no es un formato orientado a GPU NVIDIA (para eso existen las ediciones NVFP4 y BF16 de zenlm).
- ¿Cabe en GPU de consumo? No aplica en el sentido habitual: está empaquetado para MLX/Apple Silicon, no para CUDA. En equipos Apple, 32 GB es el mínimo práctico; 64 GB o más deja margen para contextos largos.
- Opciones de despliegue: `mlx_lm` (`mlx_lm.generate --model zeekay/zen7-35b-a3b-mlx-4bit ...`) y Hanzo Engine (`hanzo-engine serve -m ... --port 36900`). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI para esta réplica MLX.
- Latencia y throughput: no disponibles en la información proporcionada.
- Descarga y verificación: `hf download zeekay/zen7-35b-a3b-mlx-4bit --local-dir ./zen7-35b-a3b-mlx-4bit` seguido de `shasum -a 256 -c SHA256SUMS`; se recomienda fijar `--revision <full-commit-sha>`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zeekay/zen7-35b-a3b-mlx-4bit (este) | 35B totales, 3B activos | 1.048.576 declarado en `config.json` | MLX safetensors, 4/8 bits | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| zenlm/zen7-35b-a3b | 35B totales, 3B activos | no disponible en esta ficha | BF16 | Apache-2.0 (según NOTICE del repo base) | Hugging Face (modelo base) |
| zenlm/zen7-35b-a3b-nvfp4 | 35B totales, 3B activos | no disponible en esta ficha | NVFP4 | Apache-2.0 (según NOTICE del repo base) | Hugging Face (edición NVIDIA) |
| zenlm/zen7-mini-35b-a3b-GGUF | 35B totales, 3B activos | no disponible en esta ficha | GGUF ternario | Apache-2.0 (según NOTICE del repo base) | Hugging Face (edición GGUF) |

No se dispone de datos de rendimiento ni de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado por el autor; el tamaño real debe inferirse del tamaño de los pesos (31,4 GB), no del nombre.
- La ventana de 1.048.576 posiciones está declarada en `config.json`, pero no hay evaluación publicada de calidad o coste a longitudes extremas; la memoria necesaria para la caché KV a esa longitud puede exceder la disponible en muchos equipos.
- La model card no documenta datos de entrenamiento, sesgos conocidos ni riesgos de alucinación; al ser un modelo base/finetune sin informe de alineación publicado, cabe esperar alucinaciones y sesgos propios de los datos de origen.
- Idiomas documentados: inglés, chino y multilingüe; no hay garantía de calidad en castellano.
- Es un fork personal de investigación con 0 descargas y 0 likes; no hay evidencia de uso en producción ni de mantenimiento continuado.
- Aunque la licencia es Apache-2.0 (permisiva para uso comercial), conviene revisar el NOTICE del repositorio base para atribuciones de terceros.
- El formato MLX solo es utilizable en Apple Silicon; en otras plataformas debe recurrirse a las ediciones BF16, NVFP4 o GGUF de zenlm.
- No se declaran capacidades de visión, audio ni modo de razonamiento; no asumir funcionalidades no documentadas.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/zeekay/zen7-35b-a3b-mlx-4bit
- Modelo base MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Modelo canónico BF16: https://huggingface.co/zenlm/zen7-35b-a3b
- Edición NVFP4: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Edición GGUF ternaria: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- SHA256SUMS: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit/raw/main/NOTICE
- Benchmarks: https://zenlm.io/benchmarks
- Satori Witness Explorer: https://zenlm.io/witness
- Pruebas formales: https://proofs.hanzo.ai
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo · https://zoo.network
- Perfil del autor: https://zeekay.io · https://blog.zeekay.io
