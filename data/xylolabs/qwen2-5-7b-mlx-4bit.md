# Xylolabs/Qwen2.5-7B-MLX-4bit

## Resumen

Qwen2.5-7B-MLX-4bit es una cuantizacion en 4 bits del modelo Qwen2.5-7B de Alibaba Qwen, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion nativa en Apple Silicon. El modelo base Qwen2.5-7B es un transformer decoder-only denso de 7.615.616.512 parametros, entrenado por el equipo Qwen, y esta cuantizacion preserva la licencia Apache 2.0 original. Su relevancia radica en que permite ejecutar un modelo de 7B con 32K tokens de contexto en equipos Mac con 16 GB de memoria unificada, algo imposible con los pesos en BF16.

La cuantizacion no es una simple cuantizacion affine uniforme: el autor aplica calibracion OBS (Optimal Brain Surgeon) basada en la matriz Hessiana con precision mixta de 4, 6 y 8 bits, manteniendo normas, escalas y sesgos en BF16. El resultado son 4,39 GB de pesos que, segun la model card, alcanzan una divergencia KL media de 0,032929 frente a la referencia BF16 en WikiText-2 y un 91,15% de acuerdo top-1, con un 93,55% en texto held-out.

El modelo se distribuye exclusivamente para la libreria MLX (Apple), no para llama.cpp, vLLM ni TGI, y esta pensado para desarrolladores que quieran inferencia local en macOS con un equilibrio razonable entre fidelidad y huella de memoria. El repo tiene 3 descargas y 0 likes en el momento de la consulta, lo que indica una publicacion reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 4 bits con mezcla 4/6/8 bits (OBS, affine g=64); normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible en la model card (el modelo base Qwen2.5 soporta multilingue, pero no se detalla aqui) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-7B original: un transformer decoder-only denso con atencion por multi-head con RoPE, normalizacion RMSNorm y capas MLP con activacion SwiGLU. No hay innovaciones arquitectonicas propias de esta publicacion; el aporte de Xylolabs es exclusivamente el proceso de cuantizacion.

El proceso de cuantizacion combina cuantizacion affine con grupo de 64 y calibracion OBS (Optimal Brain Surgeon) guiada por la matriz Hessiana, asignando precision mixta de 4, 6 y 8 bits por capa o bloque segun su sensibilidad. Las normas, escalas y sesgos se mantienen en BF16 para reducir la degradacion. La evaluacion se hizo midiendo divergencia KL y acuerdo top-1 contra la referencia BF16 sobre WikiText-2 y un corpus de prosa held-out. No se detallan en la model card los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO), por lo que esa informacion debe consultarse en la model card de Qwen/Qwen2.5-7B.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen2.5-7B.
- Razonamiento y matematicas de nivel medio, propias de un modelo denso de 7B.
- Generacion de codigo, con soporte del modelo base para lenguajes habituales.
- Soporte de tool calling / function calling heredado de Qwen2.5 (no verificado en esta cuantizacion concreta).
- Capacidades multilingues del modelo base (no detalladas en esta model card).
- Contexto largo de hasta 32K tokens segun la tabla de hardware del autor.
- Inferencia nativa en Apple Silicon mediante MLX.

## Casos de uso

- Asistente local en MacBook Air o Mac mini de 16 GB: el modelo cabe en memoria unificada con contexto de 32K, lo que permite mantener conversaciones largas sin salir del equipo y sin conexion a la nube.
- Prototipado rapido en macOS: con `mlx_lm.generate` se puede lanzar el modelo en una linea de comandos, ideal para validar prompts y flujos antes de pasar a produccion.
- Generacion de codigo en editor local: integrable en plugins de VS Code o similares que consuman MLX, con latencia aceptable en Apple Silicon y sin coste de API.
- Procesamiento de documentos largos en local: los 32K de contexto permiten resumir contratos, articulos o informes de decenas de paginas en un portatil.
- Educacion e investigacion: permite estudiar el comportamiento de un 7B cuantizado frente a su referencia BF16 midiendo KL y top-1, util para trabajos sobre cuantizacion.
- Automatizacion de tareas de texto en escritorio: clasificacion, extraccion de entidades y reescritura en pipelines locales con MLX, sin depender de servicios externos.
- Evaluacion comparativa de cuantizaciones: el par 4-bit/8-bit del mismo autor facilita estudiar el compromiso entre tamano y fidelidad en un mismo hardware.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (affine g=64, BF16 normas/escalas/sesgos) | 8,09 GB | 0,001196 | 97,73% | 0,000872 | 97,99% |
| MLX 4-bit OBS (mixto 4/6/8 bits, g=64, BF16 normas/escalas/sesgos) | 4,39 GB | 0,032929 | 91,15% | 0,015313 | 93,55% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada estimada: 4,39 GB de pesos en 4 bits; con overhead de contexto y cache, la model card indica que cabe en 16 GB de memoria unificada con contexto de 32K.
- Equipos recomendados segun el autor: MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra, desde 16 GB hasta 256 GB de memoria unificada.
- GPU consumer: no aplica; el formato MLX esta pensado para Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra). No es compatible con CUDA.
- Despliegue: `mlx_lm.generate` (CLI) y la libreria `mlx_lm` en Python. No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---:|---|---|---|
| Xylolabs/Qwen2.5-7B-MLX-4bit | 7,6B | 32K | 4 bits OBS mixto | Apache 2.0 | MLX (Apple Silicon) |
| Xylolabs/Qwen2.5-7B-MLX-8bit | 7,6B | 32K | 8 bits affine | Apache 2.0 | MLX (Apple Silicon) |
| Qwen/Qwen2.5-7B (BF16) | 7,6B | 32K | sin cuantizar | Apache 2.0 | Multiples (transformers) |

La comparativa se limita al ecosistema del propio autor porque no se dispone de datos de otras cuantizaciones MLX comparables en la informacion proporcionada. Frente al 8-bit del mismo autor, el 4-bit reduce el tamano de 8,09 GB a 4,39 GB a costa de subir la KL de 0,001196 a 0,032929 en WikiText-2.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con MLX; no es utilizable en GPUs NVIDIA ni en entornos CUDA.
- La cuantizacion en 4 bits introduce degradacion medible: 91,15% de acuerdo top-1 en WikiText-2 frente a la referencia BF16, lo que puede afectar a tareas sensibles a la precision.
- No se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta cuantizacion, por lo que el rendimiento real en tareas complejas no esta verificado.
- La model card no detalla los idiomas soportados; debe consultarse la del modelo base.
- Riesgo de alucinacion inherente a los modelos de 7B, no mitigado por la cuantizacion.
- Sesgos del modelo base Qwen2.5-7B no documentados en esta model card.
- Repo con muy pocas descargas (3) y 0 likes: no hay validacion comunitaria de la calidad de la cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen2.5-7B.
- El contexto de 32K declarado depende de la memoria disponible; en equipos de 16 GB puede reducirse en la practica.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Cuantizacion 8-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen2.5-7B-MLX-8bit
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Libreria MLX: no disponible en la informacion proporcionada
