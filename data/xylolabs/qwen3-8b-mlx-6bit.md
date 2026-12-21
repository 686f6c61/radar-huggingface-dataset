# Xylolabs/Qwen3-8B-MLX-6bit

## Resumen

Xylolabs/Qwen3-8B-MLX-6bit es una cuantizacion en formato MLX affine de 6 bits del modelo Qwen/Qwen3-8B, publicada por Xylolabs para ejecucion en Apple Silicon. El modelo base Qwen3-8B es un transformer causal denso de 8.2B parametros (6.95B sin embeddings) con 36 capas, atencion GQA (32 cabezas Q y 8 KV) y una ventana de contexto nativa de 32.768 tokens ampliable a 131.072 mediante YaRN. Esta version cuantizada ocupa 6.655 GB (6.50 bits por peso) y se genero con tecnicas OBS/GPTQ, lo que reduce la perdida de precision frente a una cuantizacion round-to-nearest.

La relevancia de esta ficha radica en que permite ejecutar un modelo de razonamiento de ultima generacion en equipos con memoria unificada de Apple Silicon (MacBook Pro, Mac Studio) sin GPU dedicada, manteniendo una fidelidad alta respecto al modelo original en BF16: KL de 0.002370 sobre WikiText-2 y 97.91% de acuerdo top-1 en tokens. El modelo base destaca por su modo de razonamiento conmutables (thinking y non-thinking), soporte de mas de 100 idiomas y capacidades de agente y tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA (32 Q / 8 KV) |
| Parametros totales | 8.2B (6.95B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | MLX affine 6 bits (group size 64) con OBS/GPTQ; embeddings y LM head en 8 bits; RMSNorms en BF16 |
| Idiomas soportados | Mas de 100 idiomas y dialectos (segun model card del base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 2 shards, 6.655 GB en disco |

## Arquitectura y entrenamiento

El modelo base Qwen3-8B es un transformer causal denso con 36 capas, normalizacion RMSNorm, atencion con GQA (32 cabezas de consulta y 8 de clave/valor) y embeddings de tokens. Se entreno en dos fases: preentrenamiento y postentrenamiento, segun la model card upstream. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion del dataset.

La cuantizacion de esta variante emplea el formato affine de MLX con group size 64 y un algoritmo OBS/GPTQ (quantizacion post-entrenamiento con correccion de errores basada en la matriz de Hessian). La precision se asigna de forma diferenciada: las proyecciones de atencion y las proyecciones MLP (gate, up, down) se cuantizan a 6 bits, mientras que los embeddings de tokens y la LM head se mantienen en 8 bits y las RMSNorms en BF16. Esta asignacion busca preservar la fidelidad en las capas mas sensibles. El resultado son 6.50 bits por peso efectivos y un KL de 0.002370 frente al BF16 en WikiText-2.

## Capacidades

- Generacion de texto, razonamiento logico, matematicas y generacion de codigo.
- Modo de razonamiento conmutable: thinking mode para tareas complejas y non-thinking mode para dialogo general, dentro de un mismo modelo.
- Soporte de tool calling y function calling, tanto en modo thinking como non-thinking.
- Capacidades de agente y razonamiento multi-paso, orientadas a la integracion con herramientas externas.
- Capacidades multilingues: mas de 100 idiomas y dialectos, con instruccion y traduccion.
- Alineacion con preferencias humanas en escritura creativa, role-playing y dialogos multi-turno.
- Sin capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Razonamiento matematico y problemas de logica en local: activando thinking mode, el modelo resuelve problemas paso a paso con 32.768 tokens de contexto, util para entornos sin conexion o con requisitos de privacidad en Mac.
- Generacion de codigo asistida en desarrollo: el modelo soporta tool calling y puede integrarse en flujos de edicion de codigo y ejecucion de comandos en macOS, aprovechando la ventana de contexto extendida con YaRN para repositorios grandes.
- Agentes autonomos de escritorio: con tool calling y razonamiento multi-paso, se puede desplegar un asistente que invoque APIs locales y scripts en una maquina Apple Silicon.
- Atencion al cliente multilingue: el soporte de mas de 100 idiomas y el dialogo multi-turno permiten gestionar conversaciones en varios idiomas con una sola instancia cuantizada.
- Traduccion y adaptacion de contenido: el modelo base destaca en traduccion e instruccion multilingue; la cuantizacion de 6 bits reduce el coste de memoria sin degradar gravemente la fidelidad (97.91% top-1 en WikiText-2).
- Prototipado rapido de aplicaciones de IA en Apple Silicon: el formato MLX y la libreria mlx-lm permiten cargar el modelo con un comando y ejecutar inferencias en MacBook Pro o Mac Studio con memoria unificada.
- Generacion de documentacion tecnica y resumenes largos: con 131.072 tokens mediante YaRN, se pueden procesar manuales o informes extensos en una sola pasada.

## Benchmarks y rendimiento

Datos de fidelidad de la cuantizacion frente a Qwen/Qwen3-8B BF16 (step=1024), segun la model card:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8.703 | 0.000602 | 98.82 | 0.000502 | 99.06 | 5/7 |
| Xylolabs MLX 6-bit | 6.655 | 0.002370 | 97.91 | 0.001966 | 98.27 | 6/7 |
| Xylolabs MLX 4-bit | 4.717 | 0.051408 | 89.49 | 0.041108 | 91.87 | 6/7 |
| Xylolabs MLX 3-bit | 4.419 | 0.115225 | 86.42 | 0.096281 | 87.94 | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta variante cuantizada. La model card upstream de Qwen3-8B no incluye tablas de benchmarks en el extracto proporcionado.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 6.655 GB en disco; en inferencia se necesita aproximadamente 7-8 GB de memoria unificada para los pesos mas el overhead de KV cache y activaciones.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 en configuraciones con al menos 16 GB de memoria unificada); no esta pensado para GPU NVIDIA ni AMD porque el formato es MLX.
- Cabe en consumer GPU: si, en Mac con memoria unificada de 16 GB o superior; no aplica a GPUs dedicadas de consumo por el formato MLX.
- Opciones de despliegue: mlx-lm (libreria oficial de MLX), con comando `mlx_lm.generate`; la model card no menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-MLX-6bit | 8.2B | 32.768 (131.072 con YaRN) | MLX affine 6 bits, 6.655 GB | Apache 2.0 | Cuantizacion OBS/GPTQ para Apple Silicon |
| Xylolabs/Qwen3-8B-MLX-8bit | 8.2B | 32.768 (131.072 con YaRN) | MLX affine 8 bits, 8.703 GB | Apache 2.0 | Mayor fidelidad, mayor tamano |
| Xylolabs/Qwen3-8B-MLX-4bit | 8.2B | 32.768 (131.072 con YaRN) | MLX affine 4 bits, 4.717 GB | Apache 2.0 | Menor huella, KL de 0.051408 |
| Qwen/Qwen3-8B (BF16) | 8.2B | 32.768 (131.072 con YaRN) | safetensors BF16 | Apache 2.0 | Modelo base sin cuantizar |

La comparativa con modelos de otros fabricantes (Llama, Mistral, etc.) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo entrenado con datos web, son previsibles sesgos genericos de ese tipo de corpus.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la cuantizacion a 6 bits introduce una pequena perdida de fidelidad (KL de 0.002370) que puede aumentar ligeramente la tasa de errores frente al BF16.
- Limitaciones de contexto o idioma: el contexto nativo es de 32.768 tokens; para 131.072 hay que activar YaRN, lo que puede afectar al rendimiento en tareas cortas si se configura de forma global. El soporte de idiomas se hereda del base (mas de 100), pero no se han publicado evaluaciones multilingues de esta variante cuantizada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay restricciones adicionales documentadas.
- Caveats para produccion: el formato MLX solo es compatible con Apple Silicon y la libreria mlx-lm; no es portable a CUDA ni a otros runtimes sin reconversion. La cuantizacion OBS/GPTQ requiere el algoritmo especifico del autor para reproducirla. El modelo no incluye vision ni audio. La model card no documenta latencia ni throughput, por lo que hay que medirlos en el hardware objetivo antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-3bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/qwen3-8b-mlx-6bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion Qwen: https://qwen.readthedocs.io/en/latest/
- Chat Qwen: https://chat.qwen.ai/
