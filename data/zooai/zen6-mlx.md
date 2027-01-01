# zooai/zen6-mlx

## Resumen

Zen 6 27B · MLX es la edición optimizada para Apple Silicon del modelo denso Zen 6 27B, publicada por Zoo Labs Foundation (organization `zooai`) como distribución de investigación abierta derivada del maestro canónico `zenlm/zen6-mlx`. Es un transformer denso de texto con 64 capas, dimensión oculta de 5.120 y una ventana de contexto de 262.144 tokens, empaquetado en formato MLX con cuantización afín mixta (4 y 8 bits) para inferencia nativa en memoria unificada de chips Apple.

El modelo se distribuye como fine-tune del maestro `zenlm/zen6-mlx` bajo licencia Apache 2.0, con librería `mlx` y soporte declarado para `mlx-lm` y el motor propietario `hanzo-engine`. Es relevante ahora porque traslada un modelo de 27.000 millones de parámetros con contexto largo a portátiles y equipos de sobremesa con Apple Silicon, un nicho donde hasta hace poco solo había alternativas de menor tamaño o cuantizaciones GGUF de terceros.

El repositorio ocupa 19,0 GB y contiene 1.847 tensores repartidos en 4 shards safetensors (18.939.374.677 bytes). No hay datos públicos de benchmarks, descargas ni likes en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 64 capas, hidden size 5.120 (derivado de Qwen3.5 segun etiquetas) |
| Parametros totales | 27B (segun nombre del modelo; recuento no verificado en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | MLX affine quantization mixta con `group_size=64`: 384 modulos a 4 bits y 114 modulos en capas 40-63 a 8 bits |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 1.847 tensores en 4 shards, 18.939.374.677 bytes |

## Arquitectura y entrenamiento

El modelo es una arquitectura transformer densa de 64 capas con dimensión oculta de 5.120 y 262.144 posiciones máximas, según `config.json`. La edición MLX aplica cuantización afín mixta con `group_size=64`: las capas 0-39 y la mayor parte de proyecciones quedan a 4 bits (384 módulos), mientras que 114 módulos de las capas 40-63 se mantienen a 8 bits para preservar la precisión de las capas superiores. Este esquema reduce el peso en disco a unos 19 GB manteniendo los tensores críticos con mayor fidelidad numérica.

No se detalla en la model card el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otra fase de alineación. Los enlaces de trazabilidad apuntan a los modelos base `zenlm/zen6-mlx`, `zenlm/zen6` (NVFP4/FP8 para NVIDIA) y `zenlm/zen6-gguf` (Ternary GGUF), de donde procede la cuantización. El autor atribuye el trabajo de cuantización a Hanzo AI, Inc. y Zoo Labs Foundation.

## Capacidades

- Generación de texto y conversación multilinge (ingles, chino, multilingue según `language`).
- Contexto largo de hasta 262.144 tokens, apto para documentos extensos, repositorios de código y conversaciones multi-turno.
- Generación de código (el ejemplo de quickstart pide una implementación en Rust de un ring buffer lock-free).
- `pipeline_tag: text-generation` con aplicaciones declaradas `text-generation` y `conversational`.
- No se documentan tool calling, function calling, agentes, modo thinking, visión ni audio en la información disponible.

## Casos de uso

- Asistente de código en local sobre Apple Silicon: el ejemplo oficial de `mlx_lm.generate` sugiere uso para generar código (por ejemplo, Rust, C o Python) sin salida a red, útil en equipos con M-series donde no se quiere depender de una API externa.
- Análisis de repositorios extensos: con 262.144 tokens de contexto se pueden cargar módulos completos, múltiples ficheros y el historial de issues en un único prompt para resúmenes, refactorizaciones o detección de patrones.
- Procesamiento de documentos largos en investigación (DeSci): la naturaleza de la distribución, ligada a Zoo Labs Foundation y `zoo.network`, encaja con casos de análisis de papers y datasets de ciencia abierta con contexto de cientos de miles de tokens.
- Chatbot multilingüe interno: soporte explícito de ingles y chino con capacidad multilingue declarada, adecuado para equipos mixtos o para atención en inglés/chino sobre documentación técnica.
- Prototipado rápido en MacBook con `hanzo-engine serve`: el comando de quickstart levanta un servidor HTTP local en el puerto 36900, útil para evaluaciones offline sin GPU NVIDIA.
- Distribución federada y replicación de experimentos: la tarjeta apunta a evolución federada en `zoo.network`, por lo que encaja en entornos donde se quiere verificar la integridad del modelo con `SHA256SUMS` antes de desplegar.
- Generación de propuestas o redacción técnica con estilo coherente: el modelo denso de 27B con contexto largo es apropiado para mantener consistencia en textos extensos generados en varias pasadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 19,0 GB en safetensors; en memoria unificada se necesitarán aproximadamente 20-24 GB para el modelo cargado con overhead de KV cache, y más según la longitud del contexto (la cache de atención escala con la ventana; no hay cifras oficiales).
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4 Max o Ultra con 32 GB o más de memoria unificada). El formato MLX no está diseñado para GPU NVIDIA/CUDA; para esas plataformas existen `zenlm/zen6` (NVFP4/FP8) y `zenlm/zen6-gguf`.
- Modelos consumer: funciona en equipos Mac con memoria unificada de 24-32 GB o superior; no está orientado a GPUs consumer NVIDIA arbitrarias.
- Opciones de despliegue: `hanzo-engine serve -m zooai/zen6-mlx --port 36900` y `mlx_lm.generate --model zooai/zen6-mlx`. vLLM, llama.cpp, Ollama y TGI no están indicados en la documentación, aunque los companions GGUF cubren parte de esos casos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Uso objetivo |
|---|---|---|---|---|---|
| zooai/zen6-mlx (esta ficha) | 27B (no verificado) | 262.144 | MLX safetensors, cuantización 4/8 bits mixta | Apache 2.0 | Apple Silicon (memoria unificada) |
| zenlm/zen6 | mismo modelo base | 262.144 (segun master) | NVFP4/FP8 para NVIDIA | Apache 2.0 | GPUs NVIDIA |
| zenlm/zen6-gguf | mismo modelo base | 262.144 (segun master) | GGUF ternario | Apache 2.0 | Inferencia CPU/GPU variada vía llama.cpp |

No se dispone en la información proporcionada de benchmarks ni de modelos competidores de terceros con los que comparar rendimiento numérico; la comparativa se limita a los tres artefactos del mismo linaje publicados por el autor.

## Limitaciones y advertencias

- No hay benchmarks públicos que respalden las cifras de rendimiento ni la calidad del fine-tune; las afirmaciones de arquitectura provienen de `config.json` y la model card.
- El tamaño real de parámetros no está verificado: la ficha de Hugging Face avisa explícitamente de que el recuento de parámetros no está verificado y no se debe inferir tamaño de pesos ni VRAM de él.
- Sesgos conocidos: no documentados. Al entrenar sobre datos multilingües en ingles y chino, cabe esperar sesgos propios del corpus, pero no hay análisis público.
- Riesgo de alucinación: no documentado, estándar en modelos generativos densos sin benchmarks publicados.
- Idiomas declarados limitados a ingles, chino y "multilingual"; el soporte real en castellano no está verificado.
- Licencia Apache 2.0 permite uso comercial con atribución, pero el componente propietario `hanzo-engine` y las referencias a Zoo Labs Foundation implican revisar `NOTICE` para atribuciones de terceros antes de redistribuir.
- Dependencia de Apple Silicon: no es utilizable directamente en GPUs NVIDIA ni AMD con MLX; hay que usar los companions.
- La model card incluye etiquetas think en el ejemplo de inferencia; el comportamiento del modo razonamiento no está documentado.
- El repositorio es una distribución "edition" con 0 descargas al momento de la captura, por lo que no hay evidencia pública de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zooai/zen6-mlx
- Modelo base canónico: https://huggingface.co/zenlm/zen6-mlx
- Edición NVIDIA NVFP4/FP8: https://huggingface.co/zenlm/zen6
- Edición GGUF ternaria: https://huggingface.co/zenlm/zen6-gguf
- Verificación SHA256SUMS: https://huggingface.co/zenlm/zen6-mlx/raw/main/SHA256SUMS
- NOTICE y atribuciones: https://huggingface.co/zenlm/zen6-mlx/raw/main/NOTICE
- Licencia Apache 2.0: https://huggingface.co/zenlm/zen6-mlx/raw/main/LICENSE
- Sitio de Zen LM: https://zenlm.io
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Red comunitaria: https://zoo.network
