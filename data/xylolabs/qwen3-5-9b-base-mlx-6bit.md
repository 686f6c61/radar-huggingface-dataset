# Xylolabs/Qwen3.5-9B-Base-MLX-6bit

## Resumen

Qwen3.5-9B-Base-MLX-6bit es una cuantizacion a 6 bits en formato MLX del modelo base Qwen/Qwen3.5-9B-Base, publicada por Xylolabs. El modelo original es un modelo causal multimodal (lenguaje con codificador de vision) de 9.000 millones de parametros, desarrollado por el equipo Qwen (Alibaba), disenado para fine-tuning, aprendizaje en contexto e investigacion mas que para interaccion directa.

La version MLX-6bit aplica cuantizacion OBS/GPTQ con mapas de precision mixta (8 bits en embeddings y proyecciones de atencion lineal, 6 bits en el resto de matrices lineales, BF16/FP32 en normas y parametros de GatedDeltaNet) para ejecutarse en Apple Silicon mediante `mlx-lm`. El repositorio ocupa 8,1 GB e incluye un drafter MTP de 8 bits de 290 MB para decodificacion especulativa en oMLX.

Su relevancia actual radica en que ofrece una via practica de ejecutar un modelo de 9B con arquitectura hibrida (Gated DeltaNet + atencion dispersa) y capacidad vision-lenguaje en portatiles y equipos Mac con memoria unificada, manteniendo una fidelidad muy alta respecto al BF16 de referencia (KL de 0,0017 en WikiText-2 y 97,87 % de acuerdo top-1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido con Gated DeltaNet y atencion dispersa; incluye codificador de vision |
| Parametros totales | 9B (modelo base; el repo no verifica el recuento) |
| Parametros activos | no disponible (el modelo base declara MoE disperso, pero no se detalla el numero de activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (OBS/GPTQ) con mapa de precision mixta; disponibles tambien variantes 4-bit y 8-bit de Xylolabs |
| Idiomas soportados | 201 idiomas y dialectos segun la model card del modelo base |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con drafter MTP adicional en `model-mtp.safetensors` |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B-Base emplea una arquitectura hibrida: 32 capas con layout `8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN))`, dimension oculta de 4096 y vocabulario de 248.320 tokens (con padding). Combina Gated Delta Networks (atencion lineal recurrente) con atencion dispersa y mezcla de expertos (MoE), segun la model card del modelo base. Incluye un codificador de vision con fusion temprana de tokens multimodales, lo que le permite procesar imagen y texto de forma conjunta.

El entrenamiento del modelo base incluye pre-entrenamiento y post-entrenamiento con RL a escala de millones de entornos de agentes, segun la documentacion de Qwen. La model card menciona tambien eficiencia cercana al 100 % en entrenamiento multimodal respecto a solo texto. La cuantizacion MLX de Xylolabs aplica GPTQ/OBS con `group_size=64`: embeddings y `lm_head` (no atados) en 8 bits, proyecciones `in_proj_a`/`in_proj_b` de atencion lineal en 8 bits, y el resto de proyecciones de atencion y MLP en 6 bits, dejando normas y parametros de GatedDeltaNet (`A_log`, `dt_bias`, `conv1d`) en BF16/FP32.

## Capacidades

- Generacion de texto y razonamiento en modo base (pre-entrenado, no ajustado para chat).
- Comprension de imagen y texto (pipeline `image-text-to-text`), con fusion temprana multimodal.
- Codigo, matematicas y tareas de agentes segun los benchmarks declarados por Qwen para la familia Qwen3.5.
- Soporte multilingue amplio: 201 idiomas y dialectos.
- Tokens de control (`<|im_start|>`, `<|im_end|>`) entrenados para permitir LoRA/PEFT eficiente con la plantilla de chat oficial.
- Decodificacion especulativa mediante drafter MTP de 8 bits en oMLX >= 0.8.6rc1.
- Capacidad de fine-tuning e in-context learning (uso previsto principal del modelo base).

## Casos de uso

- Fine-tuning especifico de dominio: el modelo base permite adaptar con LoRA/PEFT tareas como clasificacion, extraccion de entidades o generacion tecnica, aprovechando los tokens de control ya entrenados para reducir el coste de ajustar embeddings.
- Investigacion en aprendizaje en contexto: util para experimentar con prompts largos y demostraciones few-shot sin necesidad de reentrenar.
- Prototipado multimodal en Mac: ejecucion local de tareas imagen-texto (descripcion de imagenes, VQA basica) en equipos Apple Silicon gracias al formato MLX.
- Evaluacion de cuantizacion: el repo publica metricas KL y acuerdo top-1 frente a BF16, lo que permite estudiar el impacto de la cuantizacion 6-bit en tareas reales.
- Desarrollo de pipelines de agentes: el modelo base sirve como punto de partida para entrenar agentes con RL o SFT antes de desplegarlos.
- Generacion de codigo asistida en local: con 9B y cuantizacion 6-bit cabe en memoria unificada de 16 GB, adecuado para autocompletado o generacion de scripts en entornos sin GPU dedicada.
- Experimentos de decodificacion especulativa: el drafter MTP incluido permite medir ganancias de latencia en oMLX.

## Benchmarks y rendimiento

La model card de la cuantizacion publica metricas de fidelidad frente al BF16 de referencia en PyTorch (evaluado en fp16):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 8,076 | 0,001747 | 97,87 % | 0,001935 | 97,92 % | 7/7 |
| Xylolabs MLX 8-bit | 9,805 | 0,000765 | 97,94 % | 0,000736 | 98,19 % | - |
| Xylolabs MLX 4-bit | 5,328 | 0,026754 | 90,88 % | 0,032558 | 90,96 % | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 8,1 GB en disco; en inferencia se necesita aproximadamente esa cifra mas la cache KV, por lo que 12-16 GB de memoria unificada es el minimo practico.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 con 16 GB o mas); el formato MLX no esta pensado para CUDA.
- Cabe en consumer GPU: si, en Mac con memoria unificada de 16 GB o superior; no aplica a GPU NVIDIA por el formato MLX (habria que usar la version Transformers del modelo base).
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), `oMLX >= 0.8.6rc1` con MTP especulativo; para el modelo base sin cuantizar, Transformers, vLLM y SGLang.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3.5-9B-Base MLX 6-bit | 9B | no disponible | 6-bit MLX | Apache 2.0 | Hugging Face |
| Xylolabs Qwen3.5-9B-Base MLX 8-bit | 9B | no disponible | 8-bit MLX | Apache 2.0 | Hugging Face |
| Xylolabs Qwen3.5-9B-Base MLX 4-bit | 9B | no disponible | 4-bit MLX | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B-Base | 9B | no disponible | BF16 | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base; no se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base pre-entrenado: no esta ajustado para instrucciones ni chat, por lo que puede producir respuestas incoherentes en uso conversacional directo.
- Riesgo de alucinacion propio de modelos de 9B sin post-entrenamiento de alineamiento.
- La cuantizacion 6-bit introduce una degradacion medible (KL 0,0017 frente a 0,0008 en 8-bit), aceptable pero no nula.
- El formato MLX solo es ejecutable en Apple Silicon; para CUDA hay que recurrir al modelo base en Transformers/vLLM.
- La longitud de contexto no se especifica en la informacion disponible; conviene verificarla antes de disenar aplicaciones con prompts largos.
- El recuento de parametros del repo no esta verificado; no se deben inferir tamanos de pesos o VRAM a partir de el.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base es de Qwen y conviene revisar los terminos del modelo original.
- El drafter MTP solo funciona en oMLX >= 0.8.6rc1; en otras herramientas no se aprovecha la decodificacion especulativa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-4bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/qwen3.5-9b-base-mlx-6bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
