# Xylolabs/Qwen3.5-4B-Base-GGUF

## Resumen

Xylolabs/Qwen3.5-4B-Base-GGUF es la version cuantizada a GGUF del modelo base Qwen/Qwen3.5-4B-Base, publicada por Xylolabs para su uso con llama.cpp y ecosistemas compatibles (Ollama, LM Studio y otros derivados de ggml). El modelo original, desarrollado por el equipo Qwen (Alibaba), es un modelo causal de 4B parametros con arquitectura hibrida que combina Gated DeltaNet (atencion lineal) y atencion con compuerta, disenado para tareas de generacion de texto y con soporte multimodal mediante proyector de vision.

La relevancia de esta publicacion radica en que ofrece una cuantizacion Q4_K_M de 2,719 GB (con tecnicas de block OBS/GPTQ e imatrix) que mantiene un 94,4% de acuerdo top-1 con el modelo BF16 en WikiText-2, permitiendo ejecutar un modelo de 4B con contexto nativo de 262.144 tokens en GPUs de 8 GB. Incluye proyectores de vision en Q8_0 y BF16 para entrada de imagen mediante llama-mtmd-cli.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet (atencion lineal) + Gated Attention, con FFN; capas 8 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)), 32 capas en total |
| Parametros totales | 4.326.350.848 (4B) |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (2,719 GB); proyectores multimodales Q8_0 y BF16 |
| Idiomas soportados | Ingles (en) y coreano (ko) listados en el Hub; la model card del modelo base menciona soporte ampliado a 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, b12343 o superior) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B-Base emplea una arquitectura hibrida eficiente: Gated Delta Networks combinadas con atencion con compuerta (16 cabezas de consulta y 4 de valor, dimension de cabeza 256, RoPE de dimension 64). Las Gated DeltaNet usan 32 cabezas lineales para V y 16 para QK con dimension de cabeza 128. La dimension oculta es 2560, el FFN tiene dimension intermedia 9216 y el vocabulario (padded) es de 248.320 tokens, con LM Output atado a los embeddings. El modelo fue entrenado con multi-steps MTP (multi-token prediction).

Qwen3.5 incorpora fusion temprana multimodal (vision-lenguaje unificada) y escalado de RL en entornos de millones de agentes. Esta version concreta es una cuantizacion: Xylolabs reconstruyo el Q4_K_M de 2,72 GB el 2026-12-06 con block OBS/GPTQ y usa imatrix para preservar la fidelidad al BF16.

## Capacidades

- Generacion de texto autoregresiva con contexto largo (hasta 262K tokens nativos).
- Razonamiento, codigo y matematicas heredados del modelo base (su evaluacion completa no esta publicada en esta ficha).
- Entrada multimodal de imagen mediante proyector (`mmproj-Qwen3.5-4B-Base-Q8_0.gguf` o BF16) usando `llama-mtmd-cli --mmproj`.
- Soporte de control tokens (`<|im_start|>`, `<|im_end|>`) para PEFT/LoRA con plantilla de chat oficial.
- Capacidad de aprendizaje en contexto y ajuste fino (modelo base, no instruct).
- Uso compatible con endpoints (tag `endpoints_compatible`) y pipeline text-generation.

## Casos de uso

- Prototipado rapido de inferencia local: ejecutar `llama-completion -m Qwen3.5-4B-Base-Q4_K_M.gguf -f prompt.txt -no-cnv` permite pruebas en maquinas sin GPU dedicada o con GPU de 8 GB.
- Ajuste fino de bajo coste: al ser un base model con tokens de control entrenados, es adecuado como punto de partida para LoRA/PEFT sin reentrenar embeddings.
- Experimentos de contexto largo: con 262.144 tokens nativos cabe razonamiento sobre documentos extensos (informes, libros) en una GPU de 8 GB con Q4_K_M.
- Pipelines de generacion en llama.cpp/Ollama integrados en aplicaciones de escritorio.
- Investigacion academica sobre modelos hibridos atencion lineal/atencion con compuerta, replicando resultados del paper de Qwen3.5.
- Analisis multimodal ligero con el proyector Q8_0 (entrada de imagen y texto), con 6 GB de VRAM estimados para 32K de contexto.

## Benchmarks y rendimiento

| Metrica | Q4_K_M (2,719 GB) |
|---|---|
| WikiText-2 KL | 0,0132 |
| WikiText-2 Top-1 | 94,4% |
| Held-out KL | 0,0147 |
| Held-out Top-1 | 93,9% |

Estos datos miden la fidelidad de la cuantizacion frente al BF16 en WikiText-2 y en texto held-out. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; el repositorio remite a `BENCHMARKS.md` para metodos y comparativas con otros publishers.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3 GB para Q4_K_M en contexto corto; el autor indica hasta 6 GB de GPU para 32K de contexto con proyector Q8_0.
- El autor indica que Q4_K_M cabe en una GPU de 8 GB con 64K de contexto.
- Distribucion CPU-friendly: GGUF esta pensado para ejecucion mixta CPU/GPU; tambien cabe en GPUs consumer como RTX 3060 8 GB o superiores.
- Opciones de despliegue: llama.cpp b12343+, llama-completion, llama-mtmd-cli (multimodal), Ollama (formato compatible GGUF) y cualquier runtime que consuma GGUF con imatrix.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Base-GGUF | 4,3B | 262K nativos (extensible a ~1M) | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3.5-4B-Base (original) | 4B | 262K nativos | Apache 2.0 | Pesos BF16 en HF |
| Otros modelos 4B GGUF (Qwen2.5-3B, Llama 3.2 3B) | 3-4B | 32K-128K | Licencias variadas (Llama Community License en Llama) | GGUF en HF |

Nota: la comparativa de rendimiento entre modelos no esta disponible con datos publicados en esta informacion; solo se dispone de la tabla de fidelidad de la cuantizacion frente al BF16.

## Limitaciones y advertencias

- Es un modelo BASE (preentrenado, no instruct); no esta orientado a conversacion directa, sino a fine-tuning, in-context learning e investigacion.
- Riesgo de alucinacion inherente a modelos causales sin RLHF visible en esta distribucion.
- Idiomas listados en el Hub: en y ko; el modelo base reclama 201 idiomas pero no se detalla cobertura empirical.
- Restricciones de licencia: Apache 2.0 permite uso comercial; hay que respetar las obligaciones de atribucion.
- La cuantizacion Q4_K_M degrada ligeramente la fidelidad respecto a BF16 (~5,6% de discrepancias top-1 en WikiText-2).
- La multimodalidad depende del proyector (`mmproj`), no del archivo principal; sin el proyector, solo admite texto.
- Requiere llama.cpp b12343 o superior; versiones anteriores pueden tener incompatibilidades.
- No se han publicado benchmarks de tareas en la informacion disponible; no hay evidencia directa de rendimiento en MMLU, HumanEval, etc.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/qwen3.5-4b-base-gguf/
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Release de llama.cpp: https://github.com/ggml-org/llama.cpp/releases/tag/b12343
- Chat Qwen: https://chat.qwen.ai
