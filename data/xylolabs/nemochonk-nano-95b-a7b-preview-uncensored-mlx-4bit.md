# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo NemoChonk-Nano-95B-A7B-Preview-Uncensored de Xylolabs, a su vez una version "abliterated" (eliminacion de mecanismos de rechazo en dos pasadas) del modelo Mistral 5 Nano Preview de Mistral AI, desarrollado junto a NVIDIA en el marco de la Nemotron Coalition. El modelo original es un transformer de tipo mixture-of-experts (MoE) con 95,2B parametros totales y 6,7B activos, ventana de contexto de 1M tokens y entrada multimodal de texto e imagen.

La relevancia de esta ficha radica en que combina tres factores poco habituales: un modelo fronterizo con solo 6,7B parametros activos (coste de inferencia bajo a alto volumen), una cuantizacion MXFP4 que mantiene los expertos enrutados en precision nativa y los pesos de vision en BF16, y una modificacion "uncensored/abliterated" que reduce los rechazos del modelo a costa de una ligera perdida de rendimiento en benchmarks (por ejemplo, -1,82 pp en MMLU y -1,21 pp en GSM8K estricto respecto al base). El repositorio incluye un cargador Metal independiente (`mlx_mistral_large5.py`) porque el soporte upstream de `mlx-lm` para la arquitectura `mistral_large5` aun no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (familia `mistral_large5`), multimodal texto+imagen |
| Parametros totales | 95,2B (modelo base Mistral 5 Nano Preview) |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 en 4 bits (expertos enrutados en MXFP4 nativo, pesos de vision en BF16, capas mixtas 8-bit); variante GGUF `MXFP4_MOE` para llama.cpp |
| Idiomas soportados | Aproximadamente 50 idiomas segun la model card del base; lista concreta no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (licencia "other" en Hugging Face) |
| Formato de pesos | Safetensors MLX (repo de 56,62 GB, 4,52 bpw), tokenizer `tekken.json` (n4-v6, ~262k vocabulario) |
| Tokenizer | n4-v6, ~262.000 tokens de vocabulario |
| Modalidades | Entrada texto e imagen, salida texto |
| Reasoning effort | Low / High / Max (por defecto High) |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer con mezcla de expertos (MoE) de la familia `mistral_large5`, con 95,2B parametros totales y 6,7B activos por token, lo que permite servir el modelo en una sola GPU H100 o H200 en FP8. La ventana de contexto alcanza 1M tokens, pensada para documentos largos y sesiones agenticas extendidas. El modelo base Mistral 5 Nano Preview es el primer modelo preentrenado conjuntamente por Mistral AI y NVIDIA dentro de la Nemotron Coalition; no se han publicado detalles sobre el numero de tokens de entrenamiento ni la composicion del dataset en la informacion disponible.

Sobre esa base, Xylolabs aplico una "abliteracion" en dos pasadas orientada a eliminar rechazos (refusal-abliterated), y posteriormente genero esta cuantizacion MLX 4-bit que mantiene los expertos enrutados en MXFP4 nativo y los pesos de vision en BF16. El proceso de cuantizacion reporta una divergencia KL media de 0,04443 frente al modelo nativo sin modificar (0,04176 en WikiText-2, 0,03956 en chat Mistral v15 y 0,05198 en texto held-out) y un 91,50% de acuerdo top-1. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo de razonamiento configurable (low, high, max) por peticion.
- Entrada multimodal: texto e imagen, con salida de texto (pipeline `image-text-to-text`).
- Generacion de codigo y matematicas (evaluado en GSM8K y MMLU).
- Seguimiento de instrucciones (evaluado en IFEval).
- Ventana de contexto de 1M tokens para documentos largos y sesiones agenticas extendidas.
- Capacidades multilingues en aproximadamente 50 idiomas.
- Modo de razonamiento con etiquetas think (mencionado en la model card como `[THINK][/THINK]`).
- Variante "uncensored/abliterated": reduce los rechazos del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a sus 1M tokens de ventana, y su coste de inferencia bajo (6,7B parametros activos) lo hace viable a alto volumen en una sola H100/H200.
- Analisis de documentos extensos: resumen y extraccion de informacion de contratos, informes o expedientes que superan la ventana de modelos convencionales, aprovechando el contexto de 1M tokens.
- Copilotos de codigo y generacion en produccion: el modelo base obtiene 92,65% en GSM8K estricto y 81,61% en MMLU, lo que lo hace adecuado para asistencia de programacion y tareas de razonamiento tecnico en pipelines de desarrollo.
- Procesamiento de imagenes con texto asociado: extraccion de informacion de capturas, formularios o diagramas combinada con generacion de texto, gracias a la entrada multimodal texto+imagen.
- Traduccion y localizacion: cobertura de aproximadamente 50 idiomas para flujos de traduccion automatica en productos multilingues.
- Flujos agenticos de varios pasos: sesiones largas con contexto de 1M tokens y esfuerzo de razonamiento ajustable para equilibrar latencia y precision por peticion.
- Investigacion y ajuste fino local: al ser un modelo fronterizo con solo 6,7B parametros activos, investigadores pueden ejecutarlo y ajustarlo en hardware Apple Silicon mediante MLX.
- Despliegue en Apple Silicon: la cuantizacion MLX 4-bit (56,62 GB) permite ejecutar el modelo en equipos con memoria unificada grande, con un cargador Metal incluido en el repositorio.

## Benchmarks y rendimiento

Calidad de la cuantizacion MLX-4bit frente al modelo nativo `mistralai/NemoChonk-Nano-95B-A7B-Preview` (160x512 tokens):

| Variante | Tamano | bpw | Mean KL | Wiki KL | Chat KL | Held KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-4bit (MXFP4 + 8-bit) | 56,62 GB | 4,52 | 0,04443 | 0,04176 | 0,03956 | 0,05198 | 91,50% | 7/7 |

Capacidad frente al modelo base (evaluado en GGUF `MXFP4_MOE` con llama.cpp, decodificacion greedy, `reasoning_effort="low"`, thinking cerrado, `max_length=8192`):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 83,43% | 81,61% | -1,82 pp |
| GSM8K (5-shot) | Strict / Flex | 93,86% / 91,51% | 92,65% / 81,73% | -1,21 / -9,78 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,78% | 72,10% | -0,68 pp |
| HellaSwag (10-shot) | Acc (norm) | 83,92% | 83,78% | -0,14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 72,64% / 79,26% | 71,72% / 79,38% | -0,92 / +0,12 pp |

## Requisitos de hardware

- Tamano del repositorio: 56,62 GB (4,52 bpw), lo que condiciona la memoria necesaria para cargar los pesos en inferencia.
- Hardware de referencia del modelo base: 1x H100 o 1x H200 en FP8 segun la model card de Mistral.
- Esta variante concreta esta orientada a Apple Silicon mediante MLX y Metal, con un cargador independiente `mlx_mistral_large5.py` incluido en el repositorio.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada; el tamano de 56,62 GB excede la VRAM de GPUs de consumo habituales.
- Opciones de despliegue: MLX (Apple Silicon) para esta variante; llama.cpp con el formato GGUF `MXFP4_MOE` del modelo base; vLLM y TGI no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit (esta ficha) | 95,2B totales / 6,7B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face, MLX |
| Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored (base sin cuantizar) | 95,2B totales / 6,7B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (referencia nativa) | 95,2B totales / 6,7B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables externos en la informacion proporcionada.

## Limitaciones y advertencias

- La modificacion "abliterated/uncensored" reduce los rechazos del modelo base, lo que implica una perdida medible de rendimiento: -1,82 pp en MMLU, -1,21 pp en GSM8K estricto y -9,78 pp en GSM8K flex, entre otros.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El modelo base no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana, segun la model card de Mistral.
- Restricciones de licencia: Mistral 5 Ecosystem Open-Weight License; deben revisarse las condiciones de uso comercial en el archivo LICENSE.md del repositorio.
- El soporte upstream de `mlx-lm` para `mistral_large5` aun no esta disponible, por lo que es necesario usar el cargador Metal incluido en el repositorio.
- El recuento de parametros no esta verificado por Hugging Face; no deben inferirse tamanos de pesos ni VRAM a partir de el.
- Idiomas concretos soportados: no disponibles en la informacion proporcionada (la model card del base menciona aproximadamente 50 idiomas).
- El modelo esta en estado "Preview", lo que puede implicar cambios en versiones posteriores.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (en el repositorio de Hugging Face): https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
