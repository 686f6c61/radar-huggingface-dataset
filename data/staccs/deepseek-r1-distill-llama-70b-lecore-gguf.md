# staccs/DeepSeek-R1-Distill-Llama-70B-lecore-GGUF

## Resumen
DeepSeek-R1-Distill-Llama-70B-lecore-GGUF es una cuantización GGUF del modelo deepseek-ai/DeepSeek-R1-Distill-Llama-70B, publicada por el usuario staccs dentro de su flota "QwenCoin" y generada con su motor TensorFold. El modelo base es un destilado de razonamiento de DeepSeek (R1) sobre Llama-3.3-70B-Instruct, con 70.553.706.560 parámetros y una ventana de contexto heredada de Llama 3.3. Esta publicación no entrena ni modifica los pesos: solo aplica cuantización K-quant de llama.cpp con una asignación de bits por tensor medida (denominada lecore-mix), además de una build Q4_K_M estándar.

El interés práctico está en el archivo lecore-mix de 27,19 GB, que según la model card mantiene MMLU 5-shot en 69,8% y GSM8K estricto en 83,0% sobre subconjuntos de evaluación, mientras que una cuantización afín de 3 bits simulada colapsa a 25,3% en MMLU y 0% en GSM8K. Eso lo convierte en una opción para ejecutar un modelo de razonamiento de 70B en equipos con 36 GB de memoria unificada o GPUs de 48 GB, donde un Q4_K_M de 42,52 GB no entra.

La ficha describe únicamente lo que la model card y los metadatos del repositorio permiten afirmar. No hay datos publicados de throughput, de contexto efectivo tras la cuantización ni de evaluación completa (solo subconjuntos con ruido de muestreo declarado de ±2-4 puntos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.3, destilado de razonamiento DeepSeek-R1); arquitectura llama en llama.cpp |
| Parametros totales | 70.553.706.560 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el calculo de KV de la model card asume 8.192 tokens) |
| Tipos de cuantizacion | lecore-mix (mezcla por tensor de Q2_K, Q3_K, Q4_K y Q8_0), Q4_K_M |
| Idiomas soportados | en (ingles, segun metadatos y model card) |
| Licencia | MIT (modelo base) con aplicacion adicional de Llama 3.3 Community License Agreement |
| Formato de pesos | GGUF (safetensors solo como referencia del modelo base) |

## Arquitectura y entrenamiento
El modelo base es un transformer decoder-only de la familia Llama 3.3, fine-tuneado por DeepSeek a partir de Llama-3.3-70B-Instruct mediante destilación de las trayectorias de razonamiento de DeepSeek-R1. Esta publicación no incluye entrenamiento: la model card indica explícitamente "only quantization was done here: no retraining". Por tanto, no hay datos nuevos de tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO atribuibles a este repositorio.

La innovación técnica de esta build es la asignación de precisión por tensor. El archivo lecore-mix cuantiza desde los pesos bf16 originales con K-quants de llama.cpp, eligiendo para cada capa lineal el tipo GGUF que corresponde al ancho de bits medido por leCore según el daño KL (2 bits a Q2_K, 3 a Q3_K, 4 a Q4_K, 8 a Q8_0); embeddings y salida siguen el export MLX del mismo autor. La model card advierte que algunos anchos de tensor no son múltiplos de 256, por lo que llama.cpp puede recurrir a un tipo compatible para esos tensores. El repositorio incluye además un archivo `model-qwencoin-circuits.safetensors` que ninguna manifest cubre, y el modo "circuits" figura como pendiente de bake.

## Capacidades
- Generación de texto conversacional en inglés, heredada de Llama-3.3-70B-Instruct.
- Razonamiento multi-paso y cadenas de pensamiento destiladas de DeepSeek-R1; la model card no documenta el formato exacto de plantilla de chat para esta build.
- Resolución de problemas matemáticos y de aritmética de varios pasos (evaluado en GSM8K).
- Conocimiento general y respuesta a preguntas de opción múltiple (evaluado en MMLU).
- Ejecución local en llama.cpp con backends HIP, Vulkan y Metal, y en Ollama y LM Studio.
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`).
- No se documentan tool calling, function calling, capacidades de agente, visión, audio ni modo thinking explícito para esta cuantización; deben asumirse las del modelo base, no verificadas aquí.

## Casos de uso
- Razonamiento matemático en local: el archivo lecore-mix permite ejecutar un 70B con 83,0% en GSM8K estricto sobre un equipo de 36 GB de memoria unificada (Mac) o una GPU de 48 GB, donde el Q4_K_M de 42,52 GB no cabe.
- Asistente de análisis técnico con contexto medio: con un presupuesto de KV fp16 de 2,50 GiB para 8.192 tokens, encaja en flujos de revisión de documentos largos sin salir de la máquina del desarrollador.
- Servicio de inferencia autoalojado en un solo nodo: al ser un GGUF estándar de llama.cpp, se puede servir con llama-server o a través de Ollama usando el comando `ollama run hf.co/staccs/DeepSeek-R1-Distill-Llama-70B-lecore-GGUF:Q4_K_M`.
- Prototipado y evaluación de cuantizaciones: sirve como referencia práctica para comparar una mezcla por tensor frente a un Q4_K_M homogéneo en la misma tarea, con los números de MMLU y GSM8K publicados.
- Educación e investigación en entornos con hardware limitado: permite estudiar el comportamiento de razonamiento de un destilado de R1 sin acceso a clústeres de A100/H100.
- Integración en LM Studio para pruebas de escritorio: el autor indica que en un Mac de 36 GB el archivo que cabe es precisamente lecore-mix, lo que facilita evaluaciones rápidas sin infraestructura dedicada.

## Benchmarks y rendimiento
Datos publicados en la model card (lm-eval-harness 0.4.9, pesos desquantizados a bf16 en GPU; MMLU 5-shot sobre las 10 primeras preguntas de cada una de las 57 materias y GSM8K 5-shot sobre los 100 primeros problemas de test, greedy, 320 tokens nuevos, sin plantilla de chat). Son subconjuntos, con ruido declarado de ±2-4 puntos.

| Modelo | MMLU (5-shot) | GSM8K estricto | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 69,8% | 83,0% | 86,0% |
| 3-bit affine estándar, grupo 64 (simulado) | 25,3% | 0,0% | 0,0% |

No se publican cifras de throughput ni de latencia para este checkpoint. Tampoco hay comparación con el modelo base sin cuantizar en la información disponible.

## Requisitos de hardware
- Pesos: 25,33 GiB para lecore-mix y 39,60 GiB para Q4_K_M (27,19 GB y 42,52 GB en disco respectivamente).
- Presupuesto total con KV fp16 a 8.192 tokens: 27,83 GiB (lecore-mix) y 42,10 GiB (Q4_K_M); el estado de atención lineal no se contabiliza.
- GPU de 24 GB: no cabe ninguna de las dos variantes según la tabla de la model card.
- GPU de 36 GB (por ejemplo, Mac con memoria unificada de 36 GB): cabe lecore-mix, no Q4_K_M.
- 128 GB Strix Halo: caben ambas variantes; el autor usa un pool HIP medido de 107,87 GiB.
- GPU dedicadas recomendadas: no especificadas en la información; por tamaño, A100 80 GB o H100 encajan con holgura, y una RTX 4090 de 24 GB no es suficiente para ninguna de las dos builds.
- Despliegue: llama.cpp (builds HIP, Vulkan y Metal), Ollama y LM Studio. TensorFold para ROCm, MLX y MPS está anunciado pero los loaders siguen en PRs abiertos y, según la model card, aún no se ha generado ningún token desde esos checkpoints.
- Latencia y throughput: no publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | MMLU | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Este repo (lecore-mix) | 70,55B | no disponible | GGUF mixto 2-8 bits | 69,8% | 83,0% estricto | MIT + Llama 3.3 | Hugging Face, 5.874 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Llama-70B (base bf16) | 70,55B | no disponible | bf16 | no disponible en esta informacion | no disponible en esta informacion | MIT + Llama 3.3 | Hugging Face (oficial) |
| Este repo (Q4_K_M) | 70,55B | no disponible | Q4_K_M | no disponible en esta informacion | no disponible en esta informacion | MIT + Llama 3.3 | Hugging Face |

No se dispone de datos de benchmarks de terceros (por ejemplo, Llama-3.3-70B-Instruct sin destilar u otros destilados de R1 de 70B) en la información proporcionada, por lo que la comparativa se limita a las variantes del propio repositorio y su modelo base.

## Limitaciones y advertencias
- Solo se publican evaluaciones sobre subconjuntos (10 preguntas por materia en MMLU, 100 problemas en GSM8K), con ruido reconocido de ±2-4 puntos; no sustituyen a una evaluación completa.
- El modelo está etiquetado únicamente en inglés; el rendimiento en castellano no está documentado y no debe asumirse.
- La ventana de contexto efectiva tras la cuantización no se ha verificado; el cálculo de KV asume 8.192 tokens.
- Algunos tensores tienen anchos no múltiplos de 256, por lo que llama.cpp puede sustituir el tipo previsto por uno compatible, alterando la mezcla declarada.
- El archivo `model-qwencoin-circuits.safetensors` no está cubierto por ninguna manifest y el modo circuits figura como pendiente; no debe tratarse como funcionalidad operativa.
- Los loaders de TensorFold para ROCm, MLX y MPS están en PRs abiertos y no han generado tokens; el soporte es anunciado, no verificado.
- Licencia: además de MIT del modelo base, aplica el Llama 3.3 Community License Agreement con su Acceptable Use Policy, lo que impone condiciones adicionales al uso comercial y obliga a mantener la atribución "Built with Llama".
- Riesgo de alucinación y sesgos: no evaluados en esta publicación; son los heredados del destilado de R1 sobre Llama 3.3 y no se han medido aquí.
- No hay métricas de latencia ni throughput, lo que impide estimar costes de producción sin medir previamente.
- El repositorio tiene 0 likes y 5.874 descargas, y está vinculado a un ecosistema (QwenCoin, aichat.fyi, pago por inferencia vía x402) que conviene evaluar por separado del artefacto técnico.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/staccs/DeepSeek-R1-Distill-Llama-70B-lecore-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-70B
- Export MLX del mismo autor: https://huggingface.co/staccs/DeepSeek-R1-Distill-Llama-70B-lecore-mlx
- Build gated-HRR: https://huggingface.co/staccs/DeepSeek-R1-Distill-Llama-70B-lecore-hrr
- TensorFold (repositorio): https://github.com/staccDOTsol/TensorFold
- PR de TensorFold para ROCm: https://github.com/staccDOTsol/TensorFold/pull/4
- PR de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/5
- PR de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/6
- QwenCoin (repositorio): https://github.com/staccDOTsol/qwencoin
- Perfil del autor en Hugging Face: https://huggingface.co/staccs
- Perfil del autor en GitHub: https://github.com/staccDOTsol
- Servicio de pago por inferencia: https://aichat.fyi
- Licencia Llama 3.3: https://www.llama.com/llama3_3/license/
