# Xylolabs/Qwen3-8B-MLX-6bit

## Resumen

Xylolabs/Qwen3-8B-MLX-6bit es una cuantizacion de 6 bits en formato MLX affine del modelo Qwen3-8B de Alibaba Qwen, publicada por Xylolabs para su ejecucion eficiente en Apple Silicon. El modelo base es un transformer causal denso de 8.190.735.360 parametros (6,95B no pertenecientes a embeddings) con 36 capas y atencion GQA (32 cabezas de consulta, 8 de clave-valor), disenado para generacion de texto conversacional y razonamiento.

La relevancia de esta version radica en su metodo de cuantizacion: Full-Hessian 2-pass OBS con reconstruccion por bloques, que segun la model card mantiene una divergencia KL de 0,002370 y un 97,91% de acuerdo top-1 frente al BF16 en WikiText-2, con un peso de 6,50 bits por parametro y un tamano de 6,655 GB. Esto permite ejecutar un modelo de 8B en equipos con memoria unificada limitada sin la degradacion tipica de las cuantizaciones de 4 bits (KL de 0,051408 en la variante 4-bit del mismo autor).

El modelo hereda las capacidades del Qwen3-8B original: conmutacion entre modo thinking y no-thinking, soporte de mas de 100 idiomas, tool calling y contexto nativo de 32.768 tokens ampliable a 131.072 con YaRN. La licencia Apache 2.0 facilita su uso comercial y su integracion en flujos de trabajo sobre macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), atencion GQA |
| Parametros totales | 8.190.735.360 (6,95B sin embeddings) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativo; 131.072 con YaRN |
| Tipos de cuantizacion | 6-bit MLX affine, group size 64; embeddings y LM head en 8-bit; RMSNorms en BF16 |
| Idiomas soportados | mas de 100 idiomas y dialectos (segun model card upstream); no se detalla lista concreta |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors MLX (2 shards: model-00001-of-00002, model-00002-of-00002) |
| Capas | 36 |
| Cabezas de atencion | 32 Q / 8 KV (GQA) |
| Tamano del repo | 6,7 GB (pesos 6,655 GB, 6,50 bpw) |
| Libreria | mlx-lm |
| Commit base | b968826d9c46 (Qwen/Qwen3-8B) |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer causal denso de Qwen3, con 36 capas, normalizacion RMSNorm y atencion con query-key normalization y GQA. El modelo base fue entrenado por Alibaba Qwen en dos fases (pretraining y post-training) sobre un corpus multilingue no detallado en la informacion disponible, con alineacion posterior orientada a preferencias humanas. La model card upstream menciona mejoras en razonamiento, seguimiento de instrucciones, capacidades de agente y multilingueismo respecto a generaciones anteriores.

La innovacion de esta ficha concreta es el proceso de cuantizacion: Full-Hessian 2-pass OBS (Optimal Brain Surgeon) con reconstruccion por bloques, aplicado capa a capa. Las proyecciones de atencion y de MLP se cuantizan a 6 bits affine con group size 64, mientras que los embeddings y el LM head se mantienen en 8 bits y las RMSNorms en BF16, siguiendo un mapa de precision por grupo de capas. El resultado son 6,50 bits por peso y una divergencia KL muy contenida frente al modelo BF16, segun las metricas publicadas por el autor.

## Capacidades

- Generacion de texto conversacional multi-turno con alineacion a preferencias humanas.
- Razonamiento logico, matematico y de sentido comun en modo thinking.
- Generacion y comprension de codigo en modo thinking y no-thinking.
- Conmutacion seamless entre modo thinking y no-thinking dentro del mismo modelo.
- Tool calling y function calling para integracion con herramientas externas.
- Capacidades de agente y razonamiento multi-paso en tareas complejas.
- Soporte multilingue de mas de 100 idiomas y dialectos, con traduccion e instrucciones multilingues.
- Escritura creativa, role-playing y seguimiento de instrucciones.
- Contexto largo de hasta 131.072 tokens mediante YaRN (32.768 nativo).

## Casos de uso

- Asistente conversacional local en macOS: el modelo se ejecuta con mlx-lm sobre Apple Silicon y gestiona dialogos multi-turno con contexto de hasta 32.768 tokens, adecuado para prototipos y uso personal sin depender de la nube.
- Generacion de codigo en el editor: con tool calling y modo thinking, puede integrarse en asistentes de programacion locales que resuelven tareas de refactorizacion, explicacion y generacion de tests sobre un Mac con memoria unificada suficiente.
- Razonamiento matematico asistido: el modo thinking permite abordar problemas de varios pasos con mayor profundidad, util en herramientas educativas o de analisis tecnico que priorizan precision sobre latencia.
- Agentes autonomos de automatizacion: la combinacion de function calling y razonamiento multi-paso permite orquestar llamadas a APIs y tareas encadenadas en entornos de desarrollo sobre Apple Silicon.
- Traduccion y atencion multilingue: con soporte de mas de 100 idiomas, sirve para pipelines de traduccion o clasificacion de textos en varios idiomas en despliegues locales.
- Procesamiento de documentos largos: con YaRN hasta 131.072 tokens, puede resumir o extraer informacion de contratos, informes o transcripciones extensas en una sola pasada.
- Evaluacion y benchmarking en local: al mantener una KL baja frente al BF16, es util para comparar resultados de cuantizacion o validar pipelines de inferencia en hardware Apple sin acceso a GPUs dedicadas.

## Benchmarks y rendimiento

Metricas de fidelidad de cuantizacion publicadas por el autor frente a Qwen/Qwen3-8B BF16 (step=1024):

| Variante | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,703 | 0,000602 | 98,82 | 0,000502 | 99,06 | 5/7 |
| Xylolabs MLX 6-bit | 6,655 | 0,002370 | 97,91 | 0,001966 | 98,27 | 6/7 |
| Xylolabs MLX 4-bit | 4,717 | 0,051408 | 89,49 | 0,041108 | 91,87 | 6/7 |
| Xylolabs MLX 3-bit | 4,419 | 0,115225 | 86,42 | 0,096281 | 87,94 | 6/7 |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) para esta cuantizacion concreta. Las cifras anteriores miden fidelidad respecto al modelo BF16, no rendimiento absoluto en tareas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 6,7 GB para los pesos mas overhead de activaciones y cache KV; con contexto largo la cache KV crece de forma notable (36 capas, 8 cabezas KV, dimension de cabeza 128, en BF16 supone unos 128 KiB por token, es decir, varios GB a 32K tokens).
- GPU recomendadas: no aplica GPU dedicada; el formato MLX esta pensado para Apple Silicon. Funciona en chips M1, M2, M3 y M4 con memoria unificada de 16 GB o superior para contexto moderado; 32 GB o mas para contexto cercano a 32K tokens.
- Cabe en consumer GPU: no en el sentido tradicional (CUDA); si en equipos Apple consumer con memoria unificada suficiente.
- Opciones de despliegue: mlx-lm (libreria oficial), con CLI `mlx_lm.generate` y APIs de generacion; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI en su formato MLX actual.
- Latencia y throughput: no se han publicado cifras de latencia o tokens por segundo en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-MLX-6bit | 8,19B | 32K nativo / 131K YaRN | 6-bit MLX affine | Apache 2.0 | Hugging Face, formato MLX |
| Xylolabs/Qwen3-8B-MLX-4bit | 8,19B | 32K nativo / 131K YaRN | 4-bit MLX affine | Apache 2.0 | Hugging Face, formato MLX |
| Xylolabs/Qwen3-8B-MLX-8bit | 8,19B | 32K nativo / 131K YaRN | 8-bit MLX affine | Apache 2.0 | Hugging Face, formato MLX |
| Qwen/Qwen3-8B (BF16) | 8,19B | 32K nativo / 131K YaRN | BF16 | Apache 2.0 | Hugging Face, transformers |

La comparativa directa con modelos de otros fabricantes (Llama 3.1 8B, Mistral 7B, Gemma 2 9B) no esta disponible en la informacion proporcionada; las alternativas listadas son variantes de cuantizacion del mismo modelo base.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion respecto al BF16: KL de 0,002370 y 97,91% de acuerdo top-1 en WikiText-2, con perdida adicional en contextos fuera de distribucion.
- El formato MLX solo es compatible con Apple Silicon; no puede desplegarse en GPUs NVIDIA o AMD sin reconvertir los pesos.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.
- Sesgos conocidos del modelo Qwen3-8B no detallados en la informacion proporcionada; se recomienda evaluacion propia antes de uso en produccion.
- La lista concreta de idiomas soportados no esta disponible; la model card upstream solo indica "mas de 100 idiomas y dialectos".
- El contexto nativo es de 32.768 tokens; superarlo requiere configuracion YaRN, que puede alterar el comportamiento y el rendimiento.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-8B y de los datos de entrenamiento originales.
- El modelo se publico en diciembre de 2026; el ecosistema MLX evoluciona rapido y la compatibilidad con versiones futuras de mlx-lm no esta garantizada.
- No se han publicado resultados de benchmarks de tareas para esta cuantizacion, por lo que las cifras de calidad absoluta deben validarse en el caso de uso concreto.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-3bit
- Repositorio del metodo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Paper de referencia (arXiv 2309.00071): https://arxiv.org/abs/2309.00071
- Paper de referencia (arXiv 2505.09388): https://arxiv.org/abs/2505.09388
