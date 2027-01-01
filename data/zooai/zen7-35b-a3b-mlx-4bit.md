# zooai/zen7-35b-a3b-mlx-4bit

## Resumen

Zen 7 Base 35B-A3B (MLX 4-bit) es la edición distribuida por Zoo Labs Foundation dentro de su línea "Zoo Edition", derivada del modelo maestro `zenlm/zen7-35b-a3b-mlx-4bit` mediante un ajuste fino sobre la base `zenlm/zen7-35b-a3b`. Es un modelo de lenguaje de arquitectura Mixture-of-Experts híbrida con 35.000 millones de parámetros totales y 3.000 millones activos por token, empaquetado en cuantización MLX afín de 4 bits para su despliegue sobre memoria unificada de Apple Silicon.

El modelo declara una longitud máxima de 1.048.576 posiciones en su `config.json` y está orientado a generación de texto conversacional, programación agéntica y uso de MCP (Model Context Protocol). La distribución corre bajo licencia Apache 2.0 por parte de Hanzo AI, Inc. y Zoo Labs Foundation (organización 501(c)(3)), lo que la hace apta para uso comercial.

Su relevancia actual radica en que combina un ratio de activación muy bajo (3B activos sobre 35B totales), una ventana de contexto de un millón de posiciones y un formato de pesos ya cuantizado y verificado criptográficamente (SHA256SUMS), lo que simplifica la reproducibilidad en entornos de investigación federada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (transformer) con 40 capas, 256 expertos enrutados y 8 activos por token; `ple_layer_ids = [2]` |
| Parametros totales | 35B (el recuento de parámetros no está verificado por la plataforma) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 posiciones máximas (según `config.json`) |
| Tipos de cuantizacion | MLX cuantización afín 4-bit (`group_size=64`): 586 módulos a 4-bit y 76 módulos a 8-bit |
| Idiomas soportados | Inglés (en), chino (zh) y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 2.271 tensores repartidos en 7 shards; pesos de recurrencia auxiliares en `extras/zen7_loop_weights.safetensors` |

## Arquitectura y entrenamiento

La arquitectura es una Mixture-of-Experts híbrida de 40 capas con 256 expertos enrutados y 8 expertos activos por token, lo que da un ratio de activación aproximado de 3B sobre 35B parámetros (en torno al 8,6 %). El `config.json` declara 1.048.576 posiciones máximas y un conjunto de capas identificadas en `ple_layer_ids = [2]`. El empaquetado incluye pesos de recurrencia auxiliares separados (`extras/zen7_loop_weights.safetensors`, 24.549.787 bytes), lo que sugiere un componente recurrente o de "loop" añadido al bloque transformer principal, aunque la model card no detalla su función.

La cuantización se aplica con el esquema afín de MLX con `group_size=64`, dejando 586 módulos en 4-bit y 76 módulos en 8-bit, presumiblemente las capas más sensibles a la precisión. El repositorio ocupa 31,4 GB repartidos en 8 ficheros (7 shards de pesos principales más los pesos de recurrencia), con un total de 31.416.349.444 bytes verificables mediante `SHA256SUMS`.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se emplearon técnicas de RLHF, DPO o refuerzo por retroalimentación en el ajuste fino respecto al modelo base.

## Capacidades

- Generación de texto conversacional multi-turno.
- Programación agéntica ("agentic-coding") declarada explícitamente en los tags del modelo.
- Soporte de MCP (Model Context Protocol) según los tags, orientado a integración con herramientas externas.
- Capacidad de razonamiento multi-paso con contexto de hasta 1.048.576 posiciones.
- Multilingüe, con inglés y chino como idiomas principales declarados.
- Generación de texto en pipeline `text-generation`.
- Modo "freehand" (etiqueta de la model card; no se detalla su funcionamiento).
- No se declaran capacidades de visión, audio ni tool calling estándar JSON, aunque MCP y agentic-coding implican invocación de herramientas.

## Casos de uso

- Programación agéntica sobre Apple Silicon: el modelo se distribuye en MLX 4-bit, por lo que puede ejecutarse en un Mac con memoria unificada amplia y actuar como agente de código mediante MCP en flujos de edición y ejecución de tareas.
- Análisis de repositorios completos: la ventana declarada de 1.048.576 posiciones permite cargar codebases extensos o documentación técnica larga en una sola pasada para tareas de revisión y resumen.
- Atención al cliente bilingüe inglés-chino: la combinación de contexto largo y soporte multilingüe lo hace adecuado para conversaciones multi-turno con historial extenso en ambos idiomas.
- Generación de código en pipelines locales: al ejecutarse en MLX sobre hardware Apple, se puede integrar en scripts de desarrollo sin depender de GPU NVIDIA ni de servicios en la nube.
- Investigación federada y DeSci: la distribución Zoo Labs Foundation está pensada para investigación colectiva en `zoo.network`, con verificación por SHA256SUMS y licencia Apache 2.0 que permite redistribución.
- Documentación técnica y resumen de normativa extensa: el ratio de activación bajo (3B) reduce el coste por token en inferencia, lo que abarata tareas de resumen de documentos de cientos de miles de tokens.
- Evaluación de modelos MoE en entornos de investigación: el empaquetado con pesos de recurrencia separados y diagnósticos publicados (Satori Witness Explorer) facilita estudios sobre enrutamiento de expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card enlaza a `zenlm.io/benchmarks` (HIP-0311 SEI v1.0 y RSI Bench) y a `zenlm.io/witness`, pero los valores concretos no aparecen en el repositorio.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio completo pesa 31,4 GB en 4-bit (31.416.349.444 bytes en 8 ficheros). La memoria unificada necesaria para inferencia será del orden de esa cifra más la caché KV, que crece con la longitud de contexto.
- Hardware objetivo: Apple Silicon con memoria unificada (el título declara explícitamente "Apple Silicon unified-memory serving edition"). No se indica modelo concreto de chip en la información disponible.
- GPU NVIDIA: no es el destino principal de esta edición MLX; existen ediciones hermanas BF16 (`zenlm/zen7-35b-a3b`), NVFP4 (`zenlm/zen7-35b-a3b-nvfp4`) y GGUF ternaria (`zenlm/zen7-mini-35b-a3b-GGUF`) para otros backends.
- Cabe en consumer GPU: no aplica directamente para la edición MLX; el peso en 4-bit de 31,4 GB excede la VRAM de GPUs de consumo típicas (24 GB).
- Opciones de despliegue: MLX LM (`mlx_lm.generate`), Hanzo Engine (`hanzo-engine serve -m zooai/zen7-35b-a3b-mlx-4bit --port 36900`), y descarga con `hf download` más verificación con `shasum -a 256 -c SHA256SUMS`.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento en esta ficha, por lo que la comparativa se limita a especificaciones estructurales frente a las ediciones hermanas del mismo modelo.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Backend |
|---|---|---|---|---|---|
| zooai/zen7-35b-a3b-mlx-4bit | 35B totales / 3B activos | 1.048.576 | MLX 4-bit | Apache 2.0 | Apple Silicon |
| zenlm/zen7-35b-a3b | 35B totales / 3B activos | no disponible | BF16 | Apache 2.0 (según fuente) | GPU general |
| zenlm/zen7-35b-a3b-nvfp4 | 35B totales / 3B activos | no disponible | NVFP4 | Apache 2.0 (según fuente) | NVIDIA |
| zenlm/zen7-mini-35b-a3b-GGUF | 35B totales / 3B activos | no disponible | GGUF ternaria | Apache 2.0 (según fuente) | llama.cpp y similares |

No hay datos comparativos de benchmarks ni modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado por la plataforma; no se debe inferir tamaño de pesos ni VRAM a partir de él.
- El repositorio ocupa 31,4 GB, lo que descarta su despliegue en equipos con menos de 32 GB de memoria unificada si se quiere contexto largo.
- El formato MLX es específico de Apple Silicon; no es portable a vLLM, TGI o llama.cpp sin conversión.
- La longitud de contexto de 1.048.576 posiciones figura en `config.json`, pero no hay evidencia publicada de rendimiento efectivo a esa longitud.
- Los idiomas principales declarados son inglés y chino; el comportamiento en castellano no está verificado.
- No se detallan datos de entrenamiento ni de alineación (RLHF/DPO), por lo que no se puede evaluar el riesgo de sesgos ni de alucinación.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero `NOTICE` y las atribuciones de terceros antes de redistribuir.
- La edición "Zoo Edition" declara estar destinada a investigación federada; aunque la licencia es permisiva, la model card no aclara si las modificaciones derivadas deben retroalimentarse al repositorio canónico.
- No hay información sobre latencia, throughput ni requisitos de memoria KV a distintas longitudes de contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zooai/zen7-35b-a3b-mlx-4bit
- Modelo base canónico: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Modelo original (BF16): https://huggingface.co/zenlm/zen7-35b-a3b
- Edición NVFP4: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Edición GGUF ternaria: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- SHA256SUMS: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit/raw/main/NOTICE
- Benchmarks: https://zenlm.io/benchmarks
- Satori Witness Explorer: https://zenlm.io/witness
- Pruebas formales: https://proofs.hanzo.ai
- Zen LM: https://zenlm.io
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Red federada: https://zoo.network
- Perfil de Antje Worring (CEO): https://www.linkedin.com/in/antje-worring/
- Perfil de Zach Kelling (Founding CTO): https://www.linkedin.com/in/zeekay/
