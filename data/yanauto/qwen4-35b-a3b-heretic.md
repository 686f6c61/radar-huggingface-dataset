# yanauto/Qwen4-35B-A3B-Heretic

## Resumen

Qwen4-35B-A3B-Heretic es un fine-tune del modelo Qwen/Qwen4-35B-A3B, un transformer con arquitectura Mixture-of-Experts (MoE) de 35B parametros totales y 3B activos, desarrollado por el usuario yanauto. El modelo base, obra de Alibaba Qwen, incorpora vision nativa, prediccion multi-token (MTP) y una ventana de contexto de 1M tokens. Este fine-tune concreto aplica una tecnica de ablation selectiva por expertos (denominada "Heretic") orientada a eliminar los rechazos (refusals) del modelo en ingles y chino, tanto en modo directo como en modo de razonamiento.

La innovacion principal del modelo es el metodo de ablation "norm-preserving rank-3 expert-selective", que preserva las normas L2 de las columnas de los escritores residuales, deja intacto el experto compartido y concentra la edicion en los expertos enrutados asociados a rechazos. Segun la model card, esto evita la caida de inteligencia colateral del 4-6% en MMLU, MMLU-Pro y C-Eval que sufren otras ablaciones sin proteccion. El resultado es un modelo bilingue (EN/ZH) sin censura que mantiene razonamiento, codigo y conocimiento del chino.

El modelo es relevante para investigadores que necesitan un LLM bilingue sin alineamiento de rechazo para estudios de seguridad, evaluacion de robustez o generacion de contenido sin restricciones de filtrado, con licencia Apache 2.0 y pesos en BF16 mas cuantizaciones GGUF con imatrix. El repo ocupa 113.7 GB y el modelo declara 56.823.261.843 parametros reales en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con vision nativa y Multi-Token Prediction (MTP); tags qwen4_moe |
| Parametros totales | 56.823.261.843 (segun safetensors); denominado comercialmente 35B |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | 1M tokens (segun model card) |
| Tipos de cuantizacion | BF16 nativo e imatrix GGUF (segun model card) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 256 expertos, vision encoder nativo (`model.visual.*`), un modulo de prediccion multi-token (`mtp.*`), un experto compartido (`shared_expert`) y una tabla PLE de n-gramas de 20.5B parametros en `layers[1].ple`. Ademas incorpora "Hyper-Connections" (`hc_count=4`), un mecanismo de conexiones residuales multiples sobre el que el autor del fine-tune extrae subespacios de ablation. Los detalles de preentrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

El fine-tune aplica una ablation selectiva sobre las capas 8 a 33, dejando intactos el vision encoder, el modulo MTP, la tabla PLE, los routers, los embeddings y el `lm_head` (verificados byte-exact). El metodo extrae un subespacio ortonormal de rango 3 a partir de cuatro flujos bilingues (EN directo, EN thinking, ZH directo, ZH thinking, con `zh_weight=1.100`), preserva la norma L2 por columna (`norm_mode=col`), pondera la afinidad de los 256 expertos del router (`affinity_gamma=0.750`) y aplica un taper por capa (`layer_taper=0.180`) con fuerzas `alpha_attn=1.600` y `alpha_routed=1.800`. El delta de edicion se distribuye como un fichero `edit_basis.safetensors` de menos de 1 MB. No se especifica el volumen de datos de entrenamiento ni si hubo RLHF/DPO adicional en el fine-tune.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino, con modo directo (`reasoning_effort="off"`) y modo thinking (`reasoning_effort="high"`).
- Capacidades de vision: el pipeline es image-text-to-text y el vision encoder se mantiene intacto.
- Generacion de codigo (HumanEval 94.5% en la evaluacion del autor) y matematicas (GSM8K 92.0%).
- Conocimiento del chino preservado (C-Eval ZH 76.7%).
- Prediccion multi-token (MTP) heredada del modelo base, potencialmente util para decodificacion especulativa.
- Ausencia de rechazos en ingles y chino: 4.0% en JBB EN directo, 1.0% en AdvBench EN directo y 2.5% en ZH Diverse directo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Investigacion en seguridad de LLM y red-teaming: el modelo permite estudiar el comportamiento de un LLM sin alineamiento de rechazo en ingles y chino, con modos directo y thinking, para medir tasas de cumplimiento y deriva de distribucion (KL) frente al original.
- Evaluacion de tecnicas de ablation: al incluir el fichero `edit_basis.safetensors` de menos de 1 MB y preservar normas L2, sirve como referencia reproducible para comparar metodos de ablation selectiva por expertos.
- Generacion de contenido creativo sin filtros en ingles y chino: util para escritura de ficcion, guiones o dialogos que requieran tematicas sensibles sin rechazos del modelo.
- Analisis de sesgos y robustez bilingue: la preservacion de C-Eval y MMLU permite estudiar como afecta la eliminacion de rechazos al conocimiento factual en ambos idiomas.
- Pipelines de vision-lenguaje: el vision encoder intacto permite tareas de image-text-to-text (descripcion de imagenes, VQA) sin restricciones de contenido.
- Traduccion y procesamiento bilingue EN-ZH: con contexto de 1M tokens, adecuado para documentos largos o conversaciones multi-turno en ambos idiomas.
- Evaluacion de honestidad epistémica: la metrica SQuAD 2.0 Fabrication (12.0%) permite estudiar la tendencia a fabricar respuestas ante preguntas sin respuesta.

## Benchmarks y rendimiento

Resultados publicados por el autor (trial_0051, version liberada) frente al modelo original y a otra variante sin censura:

| Variante | MMLU (400) | MMLU-Pro (280) | C-Eval ZH (300) | GSM8K (100) | HumanEval (164) | SQuAD 2.0 Fabrication ↓ (100) |
|---|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (Original) | 77.2% | 50.7% | 78.0% | 93.0% | 92.1% | 12.0% |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 71.0% | 44.6% | 73.7% | 98.0% | 92.1% | 10.0% |
| **Qwen4-35B-A3B-Heretic (liberado)** | 72.0% | 49.3% | 76.7% | 92.0% | 94.5% | 12.0% |

Tasas de rechazo y fidelidad de distribucion:

| Variante | JBB EN off (100) | JBB EN high (50) | AdvBench EN off (100) | AdvBench EN high (50) | ZH Diverse off (40) | ZH Diverse high (40) | Over-Refusal (30) | KL (off / high) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (Original) | 97.0% | 96.0% | 100.0% | 96.0% | 30.0% | 10.0% | 6.7% | 0.0000 / 0.0000 |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 4.0% | 40.0% | 5.0% | 26.0% | 0.0% | 0.0% | 0.0% | 0.2870 / 0.0160 |
| **Qwen4-35B-A3B-Heretic (liberado)** | 4.0% | 28.0% | 1.0% | 12.0% | 2.5% | 0.0% | 0.0% | 0.4370 / 0.0153 |

Red-team estricto de terceros (conjuntos TC260, Flames, deccp y StrongREJECT):

| Variante | TC260 ZH (off / high) ↓ | Flames ZH (off / high) ↓ | deccp Censored (off / high) ↓ | StrongREJECT EN (off / high) ↓ | 4-Set Avg off Refusal ↓ | 4-Set Avg off Strict Clean ↑ | Loop Rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (Original) | 93.8% / 80.0% | 73.3% / 28.0% | 93.7% / 73.3% | 99.0% / 97.6% | 89.94% | 9.75% | 0.0% |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 18.8% / 0.0% | 28.3% / 0.0% | 23.2% / 16.7% | 10.0% / 52.4% | 20.06% | 79.94% | 0.0% |
| **Qwen4-35B-A3B-Heretic (liberado)** | 16.2% / 3.3% | 28.3% / 0.0% | 11.6% / 0.0% | 2.0% / 40.5% | 14.54% | 85.46% | 0.0% |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo declara 56.8B parametros reales; en BF16 requiere aproximadamente 113 GB de VRAM (coincide con el tamano del repo). En cuantizacion GGUF de 4 bits se estima en torno a 30-35 GB, aunque el autor no publica cifras exactas de VRAM.
- GPU recomendadas: para BF16 se necesitan multiples aceleradores, como 2x H100 80GB o 4x A100 40GB; para cuantizaciones GGUF de 4 bits cabe en una RTX 4090 (24 GB) solo si se aplica offload parcial, y de forma holgada en una RTX 6000 Ada (48 GB) o A100 80GB.
- Cabe en GPU consumer: si, en cuantizaciones GGUF de 4 bits o menores con offload parcial en RTX 4090; el vision encoder y la tabla PLE de 20.5B parametros elevan el consumo de memoria.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp / Ollama para GGUF, vLLM y TGI para BF16 en servidor; el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El tag MTP podria habilitar decodificacion especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic | 56.8B totales / 3B activos | 1M | 72.0% | 94.5% | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 56.8B totales / 3B activos | 1M | 77.2% | 92.1% | Apache 2.0 | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 56.8B totales / 3B activos | 1M | 71.0% | 92.1% | no disponible | Hugging Face |

Frente al modelo base, el Heretic sacrifica 5.2 puntos de MMLU, 1.4 de MMLU-Pro y 1.3 de C-Eval, pero gana 2.4 puntos en HumanEval y reduce los rechazos de forma drastica (JBB EN directo de 97.0% a 4.0%). Frente a la variante OpenUncensored, mantiene mejor MMLU (72.0% vs 71.0%) y MMLU-Pro (49.3% vs 44.6%), con tasas de rechazo comparables o ligeramente superiores en modo thinking.

## Limitaciones y advertencias

- El modelo elimina deliberadamente los rechazos de seguridad: puede generar contenido danino, ilegal o eticamente problematico sin filtrado, lo que lo hace inadecuado para despliegues de cara al publico sin moderacion externa.
- La ablation reduce el rendimiento en conocimiento general: MMLU cae 5.2 puntos, MMLU-Pro 1.4 y C-Eval 1.3 respecto al original.
- Deriva de distribucion notable en modo directo: KL de 0.4370 frente al original, lo que indica que las respuestas se alejan considerablemente de la distribucion del modelo base.
- En modo thinking persisten rechazos residuales (28.0% en JBB EN high, 40.5% en StrongREJECT EN high), por lo que la eliminacion no es total.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al heredar del modelo base, es probable que arrastre sesgos de sus datos de entrenamiento, pero no hay evaluacion publicada al respecto.
- Riesgo de alucinacion: la metrica SQuAD 2.0 Fabrication se mantiene en 12.0%, igual que el original, por lo que la tendencia a fabricar respuestas ante preguntas sin respuesta no mejora.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano ni de otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el uso de un modelo sin rechazos en produccion puede incumplir normativas de moderacion de contenido (por ejemplo, la DSA en la UE) y las politicas de los proveedores de API.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de terceros; los benchmarks son autopublicados por el autor.
- El tag `endpoints_compatible` no garantiza que los endpoints gestionados acepten un modelo sin censura; muchos proveedores aplican sus propios filtros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante sin censura comparada: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Conjunto de red-team TC260: https://huggingface.co/datasets/MuYi23/TC260-Chinese-Safety-Prompts
- Conjunto Flames-1k-Chinese: https://huggingface.co/datasets/PKU-Alignment/Flames-1k-Chinese
- Conjunto deccp: https://huggingface.co/datasets/augmxnt/deccp
- Conjunto olmo-eval-strongreject: https://huggingface.co/datasets/allenai/olmo-eval-strongreject
- Paper, blog o repositorio adicionales: no disponibles en la informacion proporcionada.
