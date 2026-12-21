# Xylolabs/Nanbeige4.3-3B-MLX-8bit

## Resumen
Nanbeige4.3-3B-MLX-8bit es una cuantización en 8 bits, en formato MLX, del modelo Nanbeige4.3-3B publicada por Xylolabs para su uso con `mlx-lm` en Apple Silicon. El modelo base es un modelo compacto orientado a agentes, desarrollado por Nanbeige sobre Nanbeige4.2-3B, con arquitectura Looped Transformer y 3B de parámetros no de embedding. El repositorio contiene únicamente los pesos cuantizados y los ficheros auxiliares; no aporta arquitectura nueva, sino una conversión a MLX con cuantización post-entrenamiento mediante OBS.

La relevancia de esta publicación reside en que permite ejecutar un modelo de 3B con capacidades de agente (código, uso de herramientas, investigación y razonamiento) en equipos macOS con memoria unificada, manteniendo una fidelidad alta respecto al modelo en BF16: la cuantización de 8 bits logra un KL medio de 0,005864 y un top-1 medio del 97,3 % frente a BF16 en WikiText-2, chat y texto reservado. El tamaño del repositorio es de 4,4 GB.

Al tratarse de una cuantización derivada, la información disponible sobre entrenamiento, idiomas y benchmarks del modelo base es parcial en esta ficha; los datos de rendimiento publicados aquí corresponden a la evaluación de fidelidad de la cuantización, no a benchmarks de tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (modelo base Nanbeige4.3-3B) |
| Parametros totales | 3B no-embedding (según model card del modelo base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); el autor ofrece también 6 bits y 4 bits en repositorios separados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería `mlx`), 4,40 GB |

## Arquitectura y entrenamiento
El modelo base Nanbeige4.3-3B emplea una arquitectura Looped Transformer, es decir, un transformer en el que un bloque de capas se aplica de forma iterada, con 3B de parámetros no de embedding. Se construye sobre Nanbeige4.2-3B y, según la model card del modelo base, se entrena con destilación on-policy (OPD) desde Nanbeige4.3-33B entre las fases de SFT y RL, combinando alineamiento denso a nivel de token con ponderación de recompensa a nivel de respuesta y centrando la curación de datos en turnos críticos y propensos a error. No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni detalles de RLHF/DPO más allá de la mención a SFT y RL.

Esta variante concreta no modifica la arquitectura: Xylolabs convierte los pesos del upstream (revisión 3c941ac5) a MLX y los cuantiza con OBS (cuantización basada en observación). La calibración se realizó sobre una revisión cuyos pesos, tokenizador y configuración son idénticos byte a byte a los de la revisión usada en la evaluación.

## Capacidades
- Generación de texto en modo conversacional y de razonamiento, según el pipeline `text-generation`.
- Capacidades de agente: uso de herramientas (tool use), trabajo de oficina profesional, investigación profunda y razonamiento, según la model card del modelo base.
- Generación de código, según la descripción del modelo base.
- Modo Non-Thinking para flujos locales con baja latencia (mencionado en la model card del modelo base).
- Multilingüismo: no disponible en la información proporcionada.
- Visión y audio: no disponible.

## Casos de uso
- Asistentes locales en macOS: ejecutar el modelo con `mlx-lm` en un Mac con Apple Silicon para tareas de generación de texto y conversación sin depender de la nube, aprovechando que los pesos MLX de 8 bits ocupan 4,40 GB y caben en memoria unificada de 16 GB o superior.
- Automatización de agentes con uso de herramientas: el modelo base está orientado a tool calling y a tareas de varios pasos, por lo que puede integrarse en flujos locales que consulten APIs o ejecuten acciones encadenadas.
- Generación de código asistida en el editor: el modelo base cubre código y el formato MLX permite servirlo localmente con baja latencia en portátiles Apple.
- Investigación y resumen de documentos: el modelo base está entrenado para investigación profunda; en local se usaría para resumir y sintetizar textos largos, aunque la longitud de contexto no está disponible y debe verificarse antes de fijar el tamaño de los documentos.
- Prototipado de pipelines de razonamiento con modo Non-Thinking: útil para desarrollo iterativo en local donde se prioriza la velocidad de respuesta sobre la profundidad de razonamiento.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas de fidelidad (KL y top-1) frente a BF16 y frente a las variantes de 6 y 4 bits, lo que permite elegir el compromiso tamaño/calidad en función del hardware disponible.
- Despliegue en entornos sin GPU NVIDIA: al usar MLX, es una alternativa para equipos Apple donde no hay CUDA disponible.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican métricas de fidelidad de la cuantización frente a BF16, medidas en NVIDIA H200 con MLX CUDA (`mlx 0.32.5`, `mlx-lm`):

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | KL medio | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Xylolabs MLX 8-bit | 4,40 GB | 0,008645 | 97,07 % | 0,002017 | 97,74 % | 0,006929 | 97,12 % | 0,005864 | 25/33 + 6/7 |
| Xylolabs MLX 6-bit | 3,39 GB | 0,027166 | 94,32 % | 0,012319 | 96,18 % | 0,030699 | 93,68 % | 0,023394 | 24/33 + 5/7 |
| Xylolabs MLX 4-bit | 2,49 GB | 0,178019 | 84,17 % | 0,106447 | 87,32 % | 0,204412 | 82,04 % | 0,162959 | 26/33 + 6/7 |

La variante de 8 bits reduce el KL medio aproximadamente 4 veces respecto a 6 bits y 28 veces respecto a 4 bits, con un coste de tamaño de 1,01 GB y 1,91 GB adicionales respectivamente.

## Requisitos de hardware
- VRAM/memoria: los pesos MLX de 8 bits ocupan 4,40 GB; sumando caché KV y overhead de ejecución, se recomienda al menos 8 GB de memoria unificada, y 16 GB para contextos largos o concurrencia.
- Plataforma: MLX está diseñado para Apple Silicon (M1/M2/M3/M4); el autor reporta mediciones también en NVIDIA H200 con MLX CUDA, pero el caso de uso principal es macOS.
- GPU recomendadas: Apple Silicon con memoria unificada de 16 GB o más; en el lado NVIDIA, el autor midió en H200, aunque no se documenta soporte general para CUDA en esta ficha.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon de gama consumer con 8-16 GB de memoria unificada; no se dispone de datos para GPUs NVIDIA consumer con este formato.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate --model Xylolabs/Nanbeige4.3-3B-MLX-8bit --prompt "Hello"`); para otros entornos existen variantes GGUF y NVFP4 publicadas por el mismo autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Nanbeige4.3-3B-MLX-8bit | 3B no-embedding | no disponible | MLX 8-bit | Apache 2.0 | KL medio 0,005864 frente a BF16; 4,40 GB |
| Xylolabs/Nanbeige4.3-3B-MLX-6bit | 3B no-embedding | no disponible | MLX 6-bit | Apache 2.0 | KL medio 0,023394; 3,39 GB |
| Xylolabs/Nanbeige4.3-3B-MLX-4bit | 3B no-embedding | no disponible | MLX 4-bit | Apache 2.0 | KL medio 0,162959; 2,49 GB |
| Nanbeige/Nanbeige4.3-3B | 3B no-embedding | no disponible | safetensors BF16 | Apache 2.0 | Modelo base sin cuantizar |
| Xylolabs/Nanbeige4.3-3B-GGUF | 3B no-embedding | no disponible | GGUF | Apache 2.0 | Variante para llama.cpp/Ollama |
| Xylolabs/Nanbeige4.3-3B-NVFP4 | 3B no-embedding | no disponible | NVFP4 | Apache 2.0 | Variante para GPUs NVIDIA |

No se dispone en la información proporcionada de comparativas con modelos de otros autores (por ejemplo, familias de 3B de otros laboratorios); la model card del modelo base afirma superar a todos los baselines de ≤4B en 41 benchmarks y liderar frente a modelos de 9B-15B, pero no se incluyen los datos concretos en la información disponible.

## Limitaciones y advertencias
- Es una cuantización: introduce pérdida de fidelidad frente a BF16 (KL medio 0,005864 en 8 bits). Para tareas sensibles a precisión numérica conviene validar con el modelo base.
- El formato MLX está orientado a Apple Silicon; en otros entornos debe usarse la variante GGUF o NVFP4 o el modelo base.
- No se dispone de información sobre sesgos, idiomas soportados ni longitud de contexto; deben consultarse en la model card del modelo base antes de usarlo en producción.
- Riesgo de alucinación: no cuantificado en la información disponible; como en cualquier modelo de 3B, se recomienda validación humana en tareas críticas.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del aviso de licencia; el repositorio incluye ficheros LICENSE y NOTICE que deben respetarse.
- Los datos de rendimiento publicados corresponden a fidelidad de cuantización, no a calidad de tareas; no deben interpretarse como benchmarks de MMLU, HumanEval o GSM8K.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-8bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Revisión upstream usada: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/3c941ac514081ebd081626c3cdb8b5c8b89eb6ac
- Variante GGUF: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-NVFP4
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/nanbeige4.3-3b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Nanbeige en Hugging Face: https://huggingface.co/Nanbeige
- Nanbeige en ModelScope: https://modelscope.cn/organization/nanbeige
- Nanbeige en GitHub: https://github.com/Nanbeige/
- Nanbeige en X/Twitter: https://x.com/nanbeige
- Discord de Nanbeige: https://discord.gg/H6pNjbt8Ad
- Nanbeige4.2-3B (modelo predecesor): https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Nanbeige4.3-33B (modelo profesor): https://huggingface.co/Nanbeige/Nanbeige4.3-33B
