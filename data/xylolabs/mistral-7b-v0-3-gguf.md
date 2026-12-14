# Xylolabs/Mistral-7B-v0.3-GGUF

## Resumen

Xylolabs/Mistral-7B-v0.3-GGUF es una colección de pesos cuantizados en formato GGUF del modelo base Mistral 7B v0.3 de Mistral AI, publicada por Xylolabs. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión y cuantización del checkpoint original de 7.248.023.552 parámetros, orientada a su ejecución con llama.cpp y otros motores compatibles con GGUF. El modelo base es un transformer decoder-only de 7B parámetros con una ventana de contexto de 32K tokens, y esta distribución permite ejecutarlo en hardware de consumo con requisitos de memoria muy reducidos.

La relevancia de esta ficha radica en el catálogo de cuantizaciones: ofrece 18 variantes que van desde IQ1_S (1.615 GB, 1.783 bits por peso) hasta Q8_0 (7.703 GB, 8.502 bpw), pasando por esquemas K-quant e I-quant. El autor publica métricas de fidelidad frente a BF16 (divergencia KL y top-1) para el archivo Q4_K_M, que es el recomendado en su tabla de asignación por hardware. La licencia Apache 2.0 del modelo original se mantiene en esta redistribución.

Es importante señalar que Mistral 7B v0.3 es un modelo base, no ajustado por instrucciones ni por preferencias humanas, por lo que está pensado para continuación de texto y fine-tuning, no para diálogo directo sin un post-entrenamiento adicional. La model card declara únicamente inglés y coreano como idiomas soportados, y el autor indica que los archivos marcados como "pending" no han sido validados con las mismas métricas que el Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Mistral 7B v0.3) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q2_K, Q3_K_M, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors solo en el modelo base original) |

## Arquitectura y entrenamiento

Esta distribución no aporta información nueva sobre el entrenamiento: hereda íntegramente la arquitectura y los datos del checkpoint mistralai/Mistral-7B-v0.3. Se trata de un transformer decoder-only de 7.248.023.552 parámetros con atención causal y ventana de contexto de 32K tokens. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden a la documentación del modelo original de Mistral AI, no a esta conversión.

La innovación técnica de esta publicación está en el proceso de cuantización. El autor indica que el archivo Q4_K_M fue regenerado el 2026-12-06 aplicando OBS/GPTQ, y que los tipos de tensor del Q5_K_M se ajustaron al tamaño de un Q5_K_M público. También se menciona el uso de imatrix (según los tags del repositorio), técnica habitual para calibrar cuantizaciones de baja precisión. Para el Q4_K_M se publican métricas de fidelidad frente a BF16: divergencia KL de 0.008046 en WikiText-2 con top-1 del 95.789%, y KL de 0.008078 en un conjunto held-out con top-1 del 95.265%. El resto de archivos aparecen marcados como "pending", lo que implica que no han sido validados con esas mismas métricas.

## Capacidades

- Generación de texto por continuación: al ser un modelo base, la interfaz natural es completar un prefijo de texto, no seguir instrucciones.
- Razonamiento y conocimiento general heredados del checkpoint Mistral 7B v0.3.
- Capacidad de código y matemáticas propia del modelo base, sin ajuste específico declarado en esta distribución.
- Multilingüismo limitado a inglés y coreano según los metadatos de la model card.
- Punto de partida para fine-tuning: al conservar la licencia Apache 2.0, puede reentrenarse o adaptarse con LoRA/QLoRA sobre los pesos GGUF o sobre el checkpoint original.
- Compatibilidad con llama.cpp mediante `llama-completion` en modo no conversacional (`-no-cnv`), tal como indica el autor.
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Continuación de texto en local: usar `llama-completion` con un prefijo en `prompt.txt` para generar texto coherente en inglés o coreano, aprovechando que el Q4_K_M ocupa 4.4 GB y cabe en una RTX 4090 con contexto completo de 32K.
- Base para fine-tuning supervisado: partir del checkpoint original o de los GGUF para adaptar el modelo a un dominio concreto (legal, médico, técnico) y luego volver a cuantizar con el mismo pipeline.
- Generación aumentada por recuperación (RAG) en inglés: indexar documentación y usar el modelo para redactar respuestas a partir de fragmentos recuperados, con la ventana de 32K tokens para incluir varios pasajes en el contexto.
- Experimentación académica con cuantización: comparar la fidelidad de las 18 variantes (KL y top-1 frente a BF16) para estudiar el impacto de la precisión en tareas downstream.
- Despliegue en hardware de gama alta con mucha memoria: la model card lista configuraciones con B200 (192 GB), B300 (288 GB), DGX Spark y Mac Studio con memoria unificada, todas ejecutando el Q4_K_M con contexto de 32K.
- Prototipado de asistentes de código en inglés: usar el modelo como generador de completados en un IDE o pipeline de CI, sabiendo que al no estar ajustado por instrucciones requiere prompts de continuación bien diseñados.
- Evaluación de infraestructura llama.cpp: servir el modelo con llama.cpp u otro runtime GGUF para medir latencia y throughput en un hardware concreto antes de invertir en un modelo mayor.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de fidelidad de cuantización del archivo Q4_K_M frente a BF16, no benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Q4_K_M (4.373 GB) |
|---|---|
| WikiText-2 KL | 0.008046 |
| WikiText-2 top-1 | 95.789% |
| Held-out KL | 0.008078 |
| Held-out top-1 | 95.265% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información disponible para esta distribución. El autor remite a BENCHMARKS.md del repositorio para comparaciones ampliadas, pero su contenido no está incluido en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1.6 GB (IQ1_S) y 7.7 GB (Q8_0) solo para los pesos; hay que sumar la memoria de la caché KV, que con 32K de contexto es significativa.
- GPU recomendadas según la model card: RTX 4090 o RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), B200 (192 GB) y B300 (288 GB), todas con el Q4_K_M y contexto de 32K.
- Cabe en GPU de consumo: sí, el Q4_K_M de 4.4 GB entra en cualquier GPU con 8 GB o más; las variantes IQ2 e IQ1 permiten incluso GPUs de 4 GB, aunque el autor las marca como "for memory-limited use".
- Memoria unificada: la model card cita DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y Mac Studio M5 Ultra (256/512 GB) como opciones válidas.
- Opciones de despliegue: llama.cpp (build concreto enlazado en la model card), y por extensión cualquier runtime compatible con GGUF como Ollama o servidores basados en llama.cpp. No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-v0.3-GGUF | 7.248.023.552 | 32K | GGUF (18 cuantizaciones) | apache-2.0 | Métricas de fidelidad publicadas solo para Q4_K_M |
| mistralai/Mistral-7B-v0.3 (original) | 7.248.023.552 | 32K | safetensors | apache-2.0 | Modelo base de referencia; sin cuantizar |
| Otras cuantizaciones GGUF de Mistral 7B v0.3 | 7.248.023.552 | 32K | GGUF | apache-2.0 | El autor menciona "rivals" en BENCHMARKS.md, pero no se detallan en la información disponible |

No se dispone de datos suficientes en la información proporcionada para comparar rendimiento con alternativas de otros tamaños o familias. La comparación se limita al modelo original y a otras distribuciones GGUF del mismo checkpoint.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni está alineado con preferencias humanas; usarlo como asistente conversacional sin fine-tuning produce resultados pobres.
- Riesgo de alucinación inherente a un modelo de 7B de 2024 sin ajuste por RLHF; la model card no documenta mitigaciones.
- Idiomas declarados solo inglés y coreano; el rendimiento en castellano no está garantizado ni documentado.
- Sesgos: no se documentan sesgos conocidos en la información disponible, pero el modelo hereda los del dataset de entrenamiento original, no detallado aquí.
- Los archivos marcados como "pending" no han sido validados con las métricas de KL y top-1 publicadas para el Q4_K_M; su fidelidad es desconocida.
- Las cuantizaciones por debajo de 4.5 bpw (IQ3_S e inferiores) están pensadas para entornos con memoria muy limitada y degradan la calidad de forma notable.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre los pesos convertidos; conviene citar el release original de Mistral 7B v0.3.
- El repositorio ocupa 63.3 GB por incluir las 18 variantes; descargar solo el archivo necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-GGUF
- Modelo base original: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Build de llama.cpp referenciado: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Organización Xylolabs en GitHub (assets y herramienta tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks ampliados (referenciados, no incluidos): BENCHMARKS.md dentro del repositorio de Hugging Face
