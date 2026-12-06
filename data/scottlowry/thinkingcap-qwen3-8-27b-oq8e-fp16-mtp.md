# scottlowry/ThinkingCap-Qwen3.8-27B-oQ8e-fp16-mtp

## Resumen

ThinkingCap-Qwen3.8-27B-oQ8e-fp16-mtp es una cuantizacion mixta de 8 bits del modelo bottlecapai/ThinkingCap-Qwen3.8-27B, publicada por el usuario scottlowry. El checkpoint original es un modelo de 27.781 millones de parametros (27,78B) construido sobre la familia Qwen3.5, con torre de vision y cabeza MTP (multi-token prediction) para decodificacion especulativa. Esta version emplea la herramienta oQ de oMLX (v0.7.4.dev1) para aplicar cuantizacion affine de 8 bits con grupo de 64 a la mayor parte de los pesos, manteniendo en FP16 y FP32 las capas mas sensibles.

El resultado es un checkpoint de 30,9 GB de almacenamiento (28,8 GiB) con una media efectiva de 8,905 bits por peso, pensado para ejecutarse en Apple Silicon mediante la libreria MLX. La distribucion es muy asimetrica: el 98,14% de los pesos (27,27B) van en 8 bits, mientras que un 1,66% (0,46B) permanece en FP32 y un 0,2% (0,055B) en FP16, presumiblemente para preservar la calidad de capas criticas como embeddings, normas o cabezas de atencion.

La relevancia de esta ficha es doble: por un lado, documenta una receta concreta de cuantizacion mixta para modelos de ~28B en hardware de consumo (Mac con memoria unificada de 32 GB o superior); por otro, sirve de referencia sobre el ecosistema oQ/oMLX, una alternativa a GGUF y a las cuantizaciones de llama.cpp orientada especificamente al runtime MLX de Apple. No se dispone de informacion sobre la licencia del checkpoint original ni sobre los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5) con torre de vision y cabeza MTP; pesos cuantizados en formato oQ (affine 8-bit, grupo 64) |
| Parametros totales | 27.781.427.952 (27,78B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ mixta: affine 8-bit grupo 64 (98,143% de pesos, 8,50 bits/peso), FP16 (0,198%), FP32 (1,658%); media efectiva 8,905 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |
| Tamano del repo | 30,9 GB (28,799 GiB) |
| Desglose por componente | LLM: 26,896B / 26,617 GiB; vision: 0,461B / 1,716 GiB; cabeza MTP: 0,425B / 0,466 GiB |
| Modelo base | bottlecapai/ThinkingCap-Qwen3.8-27B |
| Fecha de creacion | 2026-10-07 (re-cuantizado el 2026-11-11) |
| Descargas / likes | 84 / 0 |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion, no un entrenamiento nuevo. La arquitectura subyacente corresponde a un transformer de la familia Qwen3.5 de aproximadamente 27,8B parametros, con tres componentes diferenciados segun el desglose de almacenamiento del autor: un modelo de lenguaje de 26,896B, una torre de vision de 0,461B y una cabeza MTP de 0,425B. La presencia de vision y de MTP indica que el modelo base es multimodal y que incorpora decodificacion especulativa mediante prediccion multi-token, una tecnica que acelera la generacion al proponer varios tokens por paso y verificarlos en paralelo.

El proceso de cuantizacion aplicado por oQ (oMLX v0.7.4.dev1) es de precision mixta: la mayor parte de las matrices lineales se almacenan en affine de 8 bits con grupo de 64 (8,50 bits/peso efectivos), mientras que un subconjunto pequeno de tensores se mantiene en FP32 (1,658% de los pesos, 1,716 GiB) y en FP16 (0,198%, 0,103 GiB). Esta estrategia busca minimizar la perdida de calidad en capas sensibles sin renunciar al ahorro de memoria del resto. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si hubo RLHF, DPO u otras fases de alineamiento en el modelo base.

## Capacidades

- Generacion de texto y razonamiento: el modelo base es de la familia Qwen3.5, orientada a tareas de razonamiento y conversacion; la presencia de "ThinkingCap" en el nombre sugiere un enfasis en modos de razonamiento explicito, aunque la model card no lo detalla.
- Vision: incluye una torre de vision de 0,461B parametros, por lo que puede procesar imagenes ademas de texto.
- Decodificacion especulativa: la cabeza MTP de 0,425B permite prediccion multi-token, lo que acelera la inferencia en runtime MLX.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (audio, thinking mode explicito): no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta empaquetado para MLX y ocupa 28,8 GiB, por lo que encaja en Macs con 32 GB o 64 GB de memoria unificada. Es adecuado para desarrolladores que quieren ejecutar un modelo de ~28B con vision y MTP sin GPU dedicada.
- Prototipado de asistentes multimodales: al incluir torre de vision, puede usarse para describir imagenes, responder preguntas sobre capturas o extraer informacion de documentos escaneados en un flujo local.
- Aceleracion de generacion con MTP: en aplicaciones interactivas (chat, autocompletado, agentes) la cabeza MTP permite reducir la latencia por token, lo que mejora la experiencia en entornos MLX.
- Evaluacion de cuantizacion mixta: util como referencia para comparar la calidad de oQ 8-bit frente a GGUF Q8_0 o Q6_K en el mismo modelo base, midiendo perplejidad y calidad de generacion.
- Despliegue en estaciones de trabajo Mac para equipos pequenos: con 28,8 GiB de pesos, un Mac Studio con 64 GB puede servir varias sesiones concurrentes mediante MLX.
- Investigacion sobre decodificacion especulativa: la separacion explicita de la cabeza MTP en el checkpoint facilita experimentos sobre acceptance rate y speedup en distintos prompts.
- Fine-tuning ligero o adaptadores: al estar en safetensors y MLX, puede servir de base para LoRA o adaptadores sobre el modelo cuantizado, aunque la cuantizacion limita el entrenamiento completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada estimada: 28,8 GiB solo para pesos; con overhead de runtime MLX y cache KV, se recomienda un minimo de 32 GB de memoria unificada y preferiblemente 64 GB para contextos largos o vision.
- GPU recomendadas: Apple Silicon (series M1/M2/M3/M4, especialmente Max y Ultra) por el uso de MLX. No esta pensado para CUDA.
- Cabe en GPU de consumo: si, en Macs con 32 GB o mas de memoria unificada. En GPUs NVIDIA consumer no es el formato nativo (habria que reconvertir a GGUF u otro runtime).
- Opciones de despliegue: MLX (libreria nativa), oMLX. No se indica soporte para vLLM, llama.cpp, Ollama o TGI en el formato actual.
- Latencia y throughput: no disponible. La presencia de MTP sugiere mejoras de velocidad frente a decodificacion autoregresiva estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | MTP | Licencia | Runtime |
|---|---|---|---|---|---|---|
| ThinkingCap-Qwen3.8-27B-oQ8e-fp16-mtp (esta ficha) | 27,78B | no disponible | si (0,461B) | si (0,425B) | no disponible | MLX |
| bottlecapai/ThinkingCap-Qwen3.8-27B (base) | ~27,8B | no disponible | si | si | no disponible | safetensors |
| Qwen3.5 27B (familia) | ~27B | no disponible | segun variante | no disponible | no disponible | multiple |
| Cuantizaciones GGUF Q8_0 de modelos ~28B | ~28B | segun modelo | segun modelo | no | segun modelo | llama.cpp |

La comparativa se limita a lo que se puede inferir de la informacion disponible; no se aportan datos de rendimiento ni de contexto para ninguno de los modelos citados.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del checkpoint ni la del modelo base, por lo que no se puede confirmar el uso comercial. Verificar antes de desplegar en produccion.
- Cuantizacion con perdida: aunque la media es 8,905 bits/peso, la cuantizacion affine 8-bit grupo 64 introduce degradacion frente al modelo en FP16/BF16, especialmente en tareas de razonamiento y matematicas.
- Solo MLX: el formato esta pensado para Apple Silicon; no es directamente compatible con CUDA, vLLM o llama.cpp sin conversion.
- Idiomas no declarados: no se puede confirmar el soporte multilingue ni la calidad en castellano.
- Contexto desconocido: no se indica la longitud de contexto, lo que impide planificar casos de uso con documentos largos.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay datos especificos de mitigacion en la model card.
- Sesgos: no se documentan sesgos conocidos del modelo base ni del proceso de cuantizacion.
- Repo pequeno y reciente: 84 descargas y 0 likes; el autor indica una re-cuantizacion el 2026-11-11, por lo que versiones anteriores pueden estar defectuosas.
- Sin benchmarks: no hay evaluacion publicada que permita comparar la calidad frente al modelo base o a otras cuantizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/scottlowry/ThinkingCap-Qwen3.8-27B-oQ8e-fp16-mtp
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-27B
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
