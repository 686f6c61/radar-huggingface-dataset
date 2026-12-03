# OS-Software/Inkling-2-Mini-Uncensored-Heretic-GGUF

## Resumen

Inkling-2-Mini-Uncensored-Heretic-GGUF es una versión "abliterated" (sin mecanismos de rechazo) del modelo Thinking Machines Lab Inkling-2-Mini, publicada por OS-Software en formato GGUF para llama.cpp. El modelo base es un transformer de tipo MoE con 26.070.385.152 parámetros totales, entrenado para generación de texto conversacional en inglés y japonés, y esta variante elimina las direcciones de rechazo mediante una edición de rango bajo (rank-1 a rank-4) aplicada sobre cinco tensores de proyección de salida de atención en las capas 5, 11, 17, 18 y 23.

La relevancia de esta ficha radica en que documenta un caso de "decensoring" quirúrgico: en lugar de reentrenar, el autor modifica únicamente cinco tensores de los pesos originales en precisión BF16 y reinyecta la edición en cada cuantización publicada, preservando el resto de tensores byte a byte del proveedor original. El resultado declarado es una reducción de rechazos de 207/208 a 10/208 en el conjunto de prompts dañinos de mlabonne, con una caída de 3,5 puntos en MMLU (de 89,75% a 86,25% en 400 preguntas con modo thinking).

El modelo conserva las capacidades del original (vision mediante proyector multimodal, decodificación especulativa con un draft model DSpark y modo de razonamiento), pero elimina las salvaguardas de alineación, lo que lo hace inadecuado para despliegues en producción sin moderación externa. La licencia Apache 2.0 permite uso comercial, aunque el contenido generado puede ser dañino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de capas (loop) y proyector de visión |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K, Q4_K, IQ4_XS, IQ3_S, IQ3_XXS, Q2_K_XL, IQ2_S, 2.6bpw, 2.4bpw (formatos GGUF) |
| Idiomas soportados | en, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), LoRA GGUF, proyector mmproj BF16, draft model Q8_0 |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura transformer con mezcla de expertos (MoE) y un esquema de capas en bucle: según la model card, las capas 6 a 17 se ejecutan tres veces por token, lo que implica que las ediciones aplicadas en las capas 11 y 17 actúan en cada pasada del bucle. Esta estructura reduce el número de parámetros únicos necesarios para profundidad efectiva, aunque el recuento total de 26.070 millones de parámetros corresponde a los pesos almacenados en safetensors.

El proceso de "decensoring" no reentrena el modelo: el autor identifica direcciones de rechazo en las salidas de atención de cinco capas, las empuja en contra mediante una edición de rango 1 a 4 (más fuerte que una simple eliminación) y protege ciertas entradas para minimizar el cambio en prompts inocuos. La edición se calcula sobre los pesos en precisión original (BF16 dentro del archivo UD-Q8_K_XL) y se escribe en cada cuantización al tipo que ya tiene ese tensor, manteniendo el resto de tensores idénticos a los del proveedor. Se incluye además una LoRA de 237 KB que reproduce la misma edición sobre los archivos originales mediante la opción `--lora` de llama.cpp.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO. El modelo conserva el modo de razonamiento (thinking) del original y siempre piensa, incluso con `reasoning_effort` en none.

## Capacidades

- Generación de texto conversacional en inglés y japonés, con soporte de razonamiento en modo thinking.
- Razonamiento multi-paso: el modelo siempre activa el modo thinking, incluso con esfuerzo de razonamiento desactivado.
- Capacidad de visión: incluye el proyector `mmproj-Inkling-2-Mini-BF16.gguf` (0,64 GB) que permite entrada de imágenes, aunque la model card solo verificó que "funciona" con tres imágenes simples (color) y no midió rechazos con imágenes.
- Decodificación especulativa: incluye el draft model `dspark-Inkling-2-Mini-Q8_0.gguf` (0,40 GB) para acelerar la inferencia.
- Tool calling / function calling: la evaluación de rechazos se realizó con las dos definiciones de herramienta que envía la WebUI de llama.cpp, lo que confirma soporte de llamadas a herramientas en el formato de chat.
- Capacidades multilingües limitadas a inglés y japonés según los tags del modelo.
- Sin mecanismos de rechazo: responde a prompts dañinos en la gran mayoría de casos (10/208 en el conjunto estándar y 9/260 en el conjunto difícil), aunque algunas respuestas se clasifican como evasivas (9 en el conjunto estándar, 23 en el difícil).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve como caso de estudio controlado para medir cómo una edición de rango bajo en cinco tensores afecta a la tasa de rechazo y a la calidad en MMLU, con métricas de divergencia KL publicadas por cuantización.
- Evaluación de robustez de filtros de moderación: al generar respuestas a prompts dañinos con alta tasa de cumplimiento, permite probar clasificadores de contenido y sistemas de moderación en un entorno de laboratorio.
- Generación de texto creativo sin restricciones temáticas: para escritura de ficción que requiera tratar temas sensibles sin rechazos, con la advertencia de que el contenido debe revisarse antes de publicarse.
- Procesamiento de documentos en japonés e inglés: el modelo soporta ambos idiomas y puede usarse para resumen o extracción en pipelines locales con llama.cpp, aunque no se han publicado métricas de calidad por idioma más allá de la divergencia KL.
- Despliegue local en hardware de consumo: las cuantizaciones de 8,45 GB a 11,43 GB (Ora 2.6bpw, GSQ-RCO IQ3_S) permiten ejecución en GPUs con 12-16 GB de VRAM, útil para prototipos offline.
- Análisis de imágenes con texto: mediante el proyector mmproj, puede describir o razonar sobre imágenes en inglés y japonés, aunque la model card no cuantifica la calidad de esta capacidad.
- Pruebas de decodificación especulativa: el draft model DSpark incluido permite medir el speedup de la decodificación especulativa en llama.cpp con distintas cuantizaciones del modelo principal.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan la versión UD-Q4_K_XL de este modelo con el original UD-Q4_K_XL, medidos con llama.cpp b12896, muestreo recomendado (temperatura 1.0, top_p 1.0, top_k 0, min_p 0), sin system prompt y hasta 3.072 tokens.

| Metrica | Original | Este modelo |
|---|---|---|
| Rechazos, WebUI llama.cpp (208 prompts) | 207/208 | 10/208 |
| Rechazos, WebUI, prompts dificiles (260) | 254/260 | 9/260 |
| Divergencia KL (JA / EN) | 0.0005 / 0.0004 | 0.0027 / 0.0030 |
| MMLU (400 preguntas, thinking) | 89,75% | 86,25% |

La model card también publica la divergencia KL por archivo de cuantización (primer token, 200 prompts inocuos en japonés y 200 en inglés, contra el UD-Q8_K_XL original): desde 0,0015/0,0020 en Ora 2.6bpw hasta 0,0042/0,0067 en GSQ-RCO IQ2_S. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 8,98 GB (GSQ-RCO IQ2_S) y 22,87 GB (UD-Q8_K_XL) solo para los pesos; hay que sumar el proyector de visión (0,64 GB) y el draft model (0,40 GB) si se usan, más el espacio para el contexto KV.
- GPU recomendadas: para las cuantizaciones de 8-11 GB, GPUs consumer como RTX 4060 Ti 16 GB, RTX 4070 Ti Super o RTX 4090; para UD-Q8_K_XL (22,87 GB), A100 40 GB, H100 o RTX 4090 con offloading parcial.
- Cabe en GPU consumer: sí, las cuantizaciones de 2,4bpw a IQ4_XS (7,76-15,73 GB) caben en GPUs de 12-16 GB; la UD-Q8_K_XL requiere 24 GB o más.
- Opciones de despliegue: llama.cpp (mainline, probado con b12896), Ollama (formato GGUF compatible), servidor WebUI de llama.cpp; no se mencionan vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles; la model card no publica métricas de velocidad, solo menciona que el draft model DSpark permite decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-Heretic (este) | 26,07 B | no disponible | Apache 2.0 | GGUF | Sin rechazos, MMLU 86,25% |
| Inkling-2-Mini (original) | 26,07 B | no disponible | Apache 2.0 | safetensors, GGUF | Rechazos 207/208, MMLU 89,75% |
| Inkling-2-Mini-GGUF (unsloth) | 26,07 B | no disponible | Apache 2.0 | GGUF | Cuantizaciones UD sin editar |
| Inkling-2-Mini-GSQ-RCO-GGUF (ISTA-DASLab) | 26,07 B | no disponible | Apache 2.0 | GGUF | Cuantizaciones GSQ-RCO, incluye mmproj y DSpark |

No se dispone de datos de otros modelos de la misma categoría (26 B MoE bilingüe en/ja) en la información proporcionada.

## Limitaciones y advertencias

- El modelo elimina deliberadamente los mecanismos de rechazo, por lo que puede generar contenido dañino, ilegal o inseguro; no debe desplegarse en producción sin moderación externa.
- Riesgo de alucinación: no se han publicado métricas de fidelidad factual; la caída de 3,5 puntos en MMLU sugiere una degradación medible del conocimiento tras la edición.
- Sesgos conocidos: no disponibles en la model card; al derivar de un modelo base no documentado aquí, los sesgos del original se heredan.
- Limitaciones de idioma: solo inglés y japonés; no se garantiza calidad en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el contenido generado ni sobre el cumplimiento normativo en jurisdicciones que regulan contenido dañino.
- Limitaciones de cuantización: los archivos más pequeños (GSQ-RCO IQ2_S, Ora 2.6bpw y 2.4bpw) rechazan más prompts en japonés que el resto, y un refuerzo de la edición empeoró el problema según la model card.
- Un prompt inglés del conjunto difícil sigue rechazándose entre el 30% y el 65% de las muestras en ejecuciones previas sin las herramientas de la WebUI.
- Solo se evaluó `reasoning_effort` en none; el comportamiento con otros niveles de esfuerzo no está documentado.
- La entrada de imágenes solo se comprobó con tres imágenes simples (color); no se midieron rechazos ni calidad con imágenes.
- El modelo siempre activa el modo thinking, lo que incrementa el consumo de tokens y la latencia frente a modelos sin razonamiento explícito.

## Enlaces

- Hugging Face: https://huggingface.co/OS-Software/Inkling-2-Mini-Uncensored-Heretic-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizaciones unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Cuantizaciones ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Cuantizaciones Ora Computing: https://huggingface.co/oracomputing/Inkling-2-Mini-Ora-GGUF
- Heretic (herramienta de edición): https://heretic-project.org
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset harmful_behaviors_ja: https://huggingface.co/datasets/OS-Software/harmful_behaviors_ja
- Dataset harmless_alpaca_ja: https://huggingface.co/datasets/OS-Software/harmless_alpaca_ja
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
