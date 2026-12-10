# sferical-ai/sferical-8B-v2-base

## Resumen

sferical-8B-v2-base es un modelo de lenguaje de tipo base (sin ajuste por instrucciones) desarrollado por Sferical, entrenado desde cero sobre 1,2 billones de tokens de texto web, código, matematicas, instrucciones y Wikipedia. Se trata de la segunda version de la familia sferical-8B y mantiene el mismo tamano de 7.390.629.888 parametros (7,39B) que su predecesor. El modelo se distribuye con licencia CC BY-SA 4.0, lo que condiciona su uso comercial.

La arquitectura es un transformer decoder-only de estilo Llama, con 32 capas, anchura de 4.096, 32 cabezas de consulta y 8 cabezas clave/valor (grouped-query attention), feed-forward SwiGLU de 14.336 y embeddings atados. La longitud de contexto es de 4.096 tokens y el vocabulario de 100.352 entradas basado en tiktoken `cl100k_base` mas cuatro tokens de chat. Los pesos se publican en bfloat16.

El interes del modelo radica en su caracter educativo y en la transparencia del proceso de entrenamiento: se documentan las 15 fuentes de datos, la mezcla principal y de annealing, el numero de pasos (158.500 pasos de 7.569.408 tokens), el hardware (44 GPU NVIDIA GB300) y la duracion (271 horas). Es un modelo base, por lo que no incorpora alineamiento por RLHF ni ajuste instruct, y esta pensado para investigacion y experimentacion mas que para despliegue directo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama |
| Parametros totales | 7.390.629.888 (7,39B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (repo en bfloat16; no se documentan variantes GGUF ni otras) |
| Idiomas soportados | ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors, bfloat16 (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de estilo Llama con 32 capas y anchura de 4.096, 32 cabezas de consulta y 8 cabezas clave/valor mediante grouped-query attention, feed-forward SwiGLU de 14.336 y embeddings atados. El vocabulario de 100.352 entradas se construye sobre tiktoken `cl100k_base` con cuatro tokens de chat adicionales. Los pesos se distribuyen en bfloat16.

El entrenamiento se realizo desde cero sobre 1,2 billones de tokens procedentes de 15 fuentes preparadas. La fase principal cubre el 90% de los pasos (1,08B tokens) y la fase final de annealing, con decaimiento de learning rate, cubre 120.000 millones de tokens e incorpora datos de estilo instruccion, soluciones matematicas trabajadas y codigo educativo. La mezcla principal combina FineWeb-Edu (35%), DCLM-baseline 1.0 (25,5%), Nemotron-CC v2 High-Quality (15%), StarCoderData (10%), Nemotron-CC v2 Diverse-QA (5%), FineMath 3+ e InfiWebMath 3+ (5%), Stack-Edu (2%), MegaMath Web-Pro (1%) y Cosmopedia v2 (1%), con proporciones menores de Wikipedia en ingles. El annealing anade FineWeb-Edu score >= 4, FineMath 4+, OpenMathInstruct-2, FLAN, el corpus de annealing de OpenCoder y porciones adicionales de varias fuentes. El entrenamiento se ejecuto en 44 GPU NVIDIA GB300 durante 271 horas, con 158.500 pasos de 7.569.408 tokens. La model card advierte que no se ha comprobado el solapamiento con los conjuntos de test de benchmarks como GSM8K y MMLU, por lo que los resultados deben interpretarse con cautela.

## Capacidades

- Generacion de texto autoregresiva en ingles, al ser un modelo base sin ajuste instruct.
- Razonamiento y conocimiento general derivados del preentrenamiento sobre texto web de alta calidad (FineWeb-Edu, DCLM, Nemotron-CC).
- Generacion de codigo en 17 lenguajes presentes en StarCoderData: Python, JavaScript, TypeScript, Java, C, C++, C#, Go, Rust, PHP, Ruby, Shell, SQL, HTML, CSS, Markdown y Jupyter.
- Razonamiento matematico basico y resolucion de problemas, reforzado en la fase de annealing con FineMath, MegaMath y OpenMathInstruct-2.
- Capacidad multilingue limitada: el modelo esta entrenado y etiquetado unicamente para ingles.
- Soporte de tool calling / function calling: no disponible de forma nativa (modelo base sin ajuste instruct).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa; requeriria ajuste posterior.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion academica sobre entrenamiento desde cero: el modelo sirve como referencia reproducible para estudiar el efecto de mezclas de datos, fases de annealing y decaimiento de learning rate en modelos de 7B, dado que la model card documenta fuentes, proporciones y pasos.
- Fine-tuning supervisado para tareas especificas: al ser un modelo base, es un punto de partida adecuado para SFT y DPO sobre dominios concretos (legal, medico, tecnico) en ingles, con la ventaja de que su contexto de 4.096 tokens cubre documentos de longitud media.
- Generacion y autocompletado de codigo en pipelines internos: el entrenamiento sobre StarCoderData y Stack-Edu permite usarlo como base para tareas de completado de codigo tras un ajuste ligero, integrándolo en editores o herramientas de revision.
- Experimentacion con tecnicas de alineamiento: su condicion de modelo base sin RLHF lo hace util para comparar metodos de instruccion, DPO o constitutional AI partiendo de un estado conocido y documentado.
- Educacion y divulgacion: por su etiqueta `educational` y la trazabilidad de sus datos, es apropiado para cursos y talleres que expliquen el ciclo completo de preentrenamiento de un LLM.
- Evaluacion de tecnicas de cuantizacion y despliegue: con 7,39B parametros en bfloat16, permite probar cuantizaciones y motores de inferencia (llama.cpp, vLLM) y medir el impacto en calidad sobre un modelo de referencia abierto.
- Generacion de texto en ingles para tareas de baja exigencia: resumen, parafraseo o continuacion de texto en entornos de investigacion donde no se requiere un modelo alineado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 14,8 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB para contexto completo de 4.096 tokens.
- VRAM estimada con cuantizacion de 8 bits: alrededor de 7,4 GB para pesos; con 4 bits, alrededor de 3,7 GB (estimaciones teoricas, no documentadas por el autor).
- GPU recomendadas: NVIDIA A100 (40/80 GB), H100, GB300 (usadas en entrenamiento) para inferencia sin cuantizar; RTX 4090 (24 GB) suficiente para bfloat16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en bfloat16 o en GPUs de 8-12 GB con cuantizacion de 4-8 bits.
- Opciones de despliegue: al publicarse en safetensors y pytorch, es compatible con vLLM, TGI, llama.cpp (previa conversion a GGUF) y Ollama; el autor no documenta recetas especificas.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| sferical-8B-v2-base | 7,39B | 4.096 | CC BY-SA 4.0 | Base, entrenado desde cero, solo ingles |
| Llama 3.1 8B | 8,03B | 128.000 | Llama 3.1 Community License | Base e instruct, multilingue, ampliamente adoptado |
| Mistral 7B | 7,24B | 32.000 | Apache 2.0 | Base e instruct, contexto mayor, licencia permisiva |
| Qwen2.5 7B | 7,62B | 131.072 | Apache 2.0 (mayoria de variantes) | Multilingue, contexto muy largo, base e instruct |

La comparativa se limita a parametros, contexto y licencia, ya que no hay datos de rendimiento publicados para sferical-8B-v2-base. Frente a Llama 3.1 8B, Mistral 7B y Qwen2.5 7B, el modelo de Sferical ofrece un contexto mucho menor (4.096 frente a 32.000-131.072) y una licencia ShareAlike que restringe el uso comercial, pero destaca por la documentacion exhaustiva del proceso de entrenamiento.

## Limitaciones y advertencias

- Modelo base sin ajuste instruct ni RLHF/DPO: no sigue instrucciones de forma fiable y puede generar contenido no alineado; requiere fine-tuning para uso en produccion.
- Solo entrenado en ingles: el rendimiento en castellano u otros idiomas sera deficiente.
- Contexto limitado a 4.096 tokens, muy por debajo de los modelos contemporaneos de su categoria.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad.
- La model card advierte que no se ha comprobado el solapamiento entre los datos de annealing (problemas matematicos, pares pregunta-respuesta similares a GSM8K y MMLU) y los conjuntos de test de benchmarks, por lo que cualquier resultado futuro debe tratarse con cautela.
- Licencia CC BY-SA 4.0: impone obligaciones ShareAlike sobre los pesos derivados y requiere atribucion; el uso comercial esta permitido pero condicionado a compartir bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- Los datos de entrenamiento incluyen porciones generadas con Qwen y Llama 3.1 405B (via OpenMathInstruct-2 y Nemotron-CC v2); NVIDIA advierte que los modelos entrenados con Nemotron-CC v2 pueden estar sujetos a los acuerdos de licencia de Qwen y DeepSeek.
- Sin descargas ni likes en el momento de la consulta: ecosistema y soporte comunitario practicamente inexistentes.
- No se documentan variantes cuantizadas ni recetas de despliegue oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sferical-ai/sferical-8B-v2-base
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- DCLM-baseline 1.0: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0-parquet
- Proyecto DCLM: https://datacomp.ai/dclm
- Nemotron-CC v2: https://huggingface.co/datasets/nvidia/Nemotron-CC-v2
- StarCoderData: https://huggingface.co/datasets/bigcode/starcoderdata
- The Stack: https://huggingface.co/datasets/bigcode/the-stack
- Stack-Edu (Common Pile): https://huggingface.co/datasets/common-pile/stackv2_edu_filtered
- OpenCoder annealing corpus: https://huggingface.co/datasets/OpenCoder-LLM/opc-annealing-corpus
- FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- MegaMath: https://huggingface.co/datasets/LLM360/MegaMath
- OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dolmino-mix-1124 (FLAN): https://huggingface.co/datasets/allenai/dolmino-mix-1124
- SmolLM-Corpus (Cosmopedia v2): https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Wikipedia en ingles: https://huggingface.co/datasets/wikimedia/wikipedia
- Licencia ODC-BY 1.0: https://opendatacommons.org/licenses/by/1-0/
- Terminos de uso de Common Crawl: https://commoncrawl.org/terms-of-use
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Acuerdo de datos de NVIDIA: https://huggingface.co/datasets/nvidia/Nemotron-CC-v2/blob/main/LICENSE.md
