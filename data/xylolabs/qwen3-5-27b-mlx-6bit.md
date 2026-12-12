# Xylolabs/Qwen3.5-27B-MLX-6bit

## Resumen

Qwen3.5-27B-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo Qwen3.5-27B de Alibaba Qwen, publicada por Xylolabs para ejecucion eficiente en Apple Silicon. El modelo base es un transformer causal hibrido que combina Gated DeltaNet (atencion lineal) con atencion con compuertas y capas FFN, entrenado con fusion temprana multimodal (texto e imagen) y con soporte para 201 idiomas y dialectos. La cuantizacion reduce el peso de 27B parametros a unos 22,5 GB manteniendo una divergencia KL muy baja respecto al BF16 de referencia.

El interes de esta version concreta esta en su metodologia de cuantizacion: usa Full-Hessian Block-OBS de dos pasadas con reconstruccion por bloques e Intra-Block GPTQ, y aplica una precision mixta (8 bits para embeddings, lm_head y proyecciones de atencion lineal; 6 bits para el resto de atencion y MLP; BF16/FP32 para normalizaciones y parametros de GatedDeltaNet). Segun la model card, el resultado es una perdida de fidelidad muy contenida: KL de 0,00323 en WikiText-2 con un 97,97% de acuerdo top-1 frente al BF16.

Es relevante para desarrolladores que quieran desplegar un modelo de 27B con capacidades multimodales y agente en Macs con memoria unificada, sin renunciar a buena parte de la calidad del modelo original. La licencia Apache 2.0 facilita su uso comercial, y la integracion con `mlx-lm` permite ejecutarlo con un solo comando.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + atencion con compuertas + FFN; encoder de vision para el modelo base |
| Parametros totales | 26.895.993.856 (26,9B; el modelo base declara 27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 6 bits (MLX, affine, group_size=64); precision mixta con capas en 8 bits y BF16/FP32 |
| Idiomas soportados | no disponibles en esta version; el modelo base declara 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); repositorio de 22,5 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-27B emplea una arquitectura hibrida con 64 capas organizadas en 16 bloques de la forma 3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN). La dimension oculta es 5120 y el embedding de tokens tiene 248320 entradas (con padding). Gated DeltaNet usa 48 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; la atencion con compuertas usa 24 cabezas para Q y 4 para KV con dimension de cabeza 256 y RoPE de dimension 64. El entrenamiento combina preentrenamiento y postentrenamiento con fusion temprana de tokens multimodales, RL a escala en entornos multiagente y un marco de RL asincrono para orquestacion de agentes.

Esta version de Xylolabs es una cuantizacion text-only: incluye solo los tensores `language_model.*` (1847 tensores) y descarta la torre de vision que si incorpora la version de `mlx-community`. La cuantizacion aplica Full-Hessian Block-OBS en dos pasadas con reconstruccion por bloques e Intra-Block GPTQ. El mapa de precision reserva 8 bits (group_size=64) para `embed_tokens`, `lm_head` (no atados) y las proyecciones `in_proj_a`/`in_proj_b` de la atencion lineal; 6 bits para el resto de atencion y MLP; y BF16/FP32 para pesos de normalizacion y los parametros `A_log`, `dt_bias` y `conv1d` de GatedDeltaNet.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento, codigo y matematicas heredados del modelo base Qwen3.5-27B.
- Capacidades de agente y razonamiento multi-paso (el modelo base se entreno con RL en entornos multiagente).
- Soporte multilingue amplio en el modelo base (201 idiomas y dialectos), aunque esta version cuantizada no documenta idiomas propios.
- Tool calling / function calling: no documentado explicitamente en la informacion proporcionada.
- Vision: no disponible en esta version (cuantizacion text-only, sin torre de vision).
- Etiquetas think: no documentadas en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local: el modelo puede generar y explicar codigo en un Mac con memoria unificada suficiente, integrandose en editores o CLIs mediante `mlx-lm` sin depender de la nube.
- Prototipado de agentes en Apple Silicon: su herencia de entrenamiento con RL multiagente lo hace adecuado para experimentar con flujos de razonamiento multi-paso y orquestacion de herramientas en entornos de desarrollo locales.
- Generacion de documentacion tecnica: con 27B parametros y buen acuerdo top-1 respecto a BF16, puede redactar y resumir documentacion larga manteniendo coherencia terminologica.
- Analisis y transformacion de texto estructurado: tareas de extraccion, clasificacion y reformateo de documentos que se benefician de un modelo grande pero ejecutable en hardware de consumo alto.
- Chat de soporte interno: conversaciones multi-turno sobre bases de conocimiento corporativas, con la ventaja de que los datos no salen del equipo del desarrollador.
- Evaluacion comparativa de cuantizaciones: util como referencia para medir el impacto de 6 bits frente a 4 y 8 bits del mismo modelo en pipelines de investigacion sobre compresion de modelos.
- Desarrollo offline o en entornos con restricciones de red: al ejecutarse localmente con MLX, permite trabajar sin conexion y sin costes de API.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion medidas contra la referencia PyTorch BF16 exacta (control de auto-KL de 0,000000, `eval_dtype=bf16`) en WikiText-2 (80x512), chat de texto plano (37x512) y prosa reservada (40x512). La comprobacion de respuestas usa decodificacion greedy en `mlx-lm` (BF16 = 7/7).

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 22,498 | 0,003230 | 97,97% | 0,001296 | 98,42% | 0,001827 | 98,24% | 7/7 |
| Xylolabs MLX 8-bit | 28,580 | 0,002319 | 98,41% | 0,000775 | 98,69% | 0,000902 | 98,64% | 7/7 |
| Xylolabs MLX 4-bit | 15,495 | 0,017967 | 93,84% | 0,013345 | 95,18% | 0,019931 | 94,05% | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card menciona graficas comparativas de KL medio y acuerdo top-1 por tamano de fichero, asi como un fichero `BENCHMARKS.md` con todos los ficheros y rivales.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 22,5 GB en safetensors; se necesita al menos esa cantidad de memoria unificada mas margen para el contexto y el estado de inferencia.
- Hardware objetivo: Apple Silicon con MLX (M-series). Un Mac con 32 GB de memoria unificada es el minimo practico; 64 GB o mas da holgura para contextos largos.
- GPU NVIDIA: el formato MLX no esta pensado para CUDA; para A100, H100 o RTX 4090 habria que usar el modelo base en Transformers, vLLM o SGLang.
- Despliegue: `mlx_lm.generate --model Xylolabs/Qwen3.5-27B-MLX-6bit --prompt "Hello"`; tambien integrable en `mlx-lm` como libreria.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-27B-MLX-6bit | 26,9B | no disponible | MLX safetensors, 6 bits | Apache 2.0 | Text-only, 22,5 GB, KL WikiText-2 0,00323 |
| Xylolabs/Qwen3.5-27B-MLX-8bit | 26,9B | no disponible | MLX safetensors, 8 bits | Apache 2.0 | Text-only, 28,6 GB, KL 0,00232 |
| Xylolabs/Qwen3.5-27B-MLX-4bit | 26,9B | no disponible | MLX safetensors, 4 bits | Apache 2.0 | Text-only, 15,5 GB, KL 0,01797 |
| mlx-community/Qwen3.5-27B-6bit | 26,9B | no disponible | MLX safetensors, 6 bits | no disponible | Incluye torre de vision (333 tensores), baseline RTN de 22,498 GB |

## Limitaciones y advertencias

- Es una cuantizacion text-only: no incluye la torre de vision del modelo base, por lo que no puede procesar imagenes.
- La cuantizacion introduce perdida de fidelidad respecto a BF16 (KL de 0,00323 en WikiText-2); aceptable para la mayoria de usos, pero a considerar en tareas de alta precision.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la model card no documenta mitigaciones especificas.
- Sesgos: no documentados en la informacion proporcionada; se heredan los del modelo base.
- Idiomas: esta version no declara idiomas propios; el modelo base declara 201, pero la calidad por idioma no esta verificada en la cuantizacion.
- Longitud de contexto: no disponible en la informacion proporcionada; conviene consultar la configuracion del modelo base antes de disenar aplicaciones con contextos largos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los avisos del modelo base Qwen3.5-27B.
- Dependencia de MLX: no es portable directamente a CUDA ni a llama.cpp/Ollama; para esos entornos hay que usar otras conversiones.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Version 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-8bit
- Version 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-4bit
- Baseline comunitario con vision: https://huggingface.co/mlx-community/Qwen3.5-27B-6bit
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-6bit/blob/main/BENCHMARKS.md
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
