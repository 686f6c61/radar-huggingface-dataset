# trojan0x/smallprint-1.5b

## Resumen

smallprint-1.5b es un adaptador LoRA sobre Qwen2.5-1.5B-Instruct desarrollado por el usuario trojan0x, disenado como un compresor de documentos agnostico a la pregunta. A diferencia de los metodos de poda de tokens como LLMLingua-2, que requieren puntuar la perplejidad por frase y reoptimizar el prompt, smallprint realiza una unica pasada forward del modelo de 1.5B sobre el documento y una ratio de compresion objetivo, produciendo una version reducida que cualquier modelo lector puede seguir usando para responder preguntas.

El adaptador se entreno de extremo a extremo sobre 2.278 fragmentos de documentos de libros de dominio publico, con un filtro de control de calidad validado por un lector ancla (Mistral-Small-24B-Instruct-2501) que verificaba que las preguntas con fundamento seguian siendo respondibles a partir del texto comprimido. Esto preserva la utilidad para question answering por construccion, sin necesidad de conocer la pregunta en el momento de la compresion.

El modelo es relevante porque propone una alternativa ligera (1.5B parametros, una sola pasada, sin backbone GPT adicional) a los compresores de prompt existentes, con resultados competitivos en LongBench y NarrativeQA, aunque con debilidades reconocidas en el control preciso de la ratio y en MuSiQue a ratios bajas. La licencia Apache-2.0 y su reducido coste de entrenamiento (0,35 A10G-h) lo hacen facilmente reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) con adaptador LoRA (r=16, alpha=32) |
| Parametros totales | 1.5B (modelo base) + adaptador LoRA |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens en entrenamiento e inferencia (truncacion a max_length=16384) |
| Tipos de cuantizacion | No disponible (entrenado en bf16; el modelo base Qwen2.5 admite cuantizacion GGUF/AWQ, pero no se documenta para el adaptador) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); existe version fusionada completa en trojan0x/smallprint-1.5b-merged |

## Arquitectura y entrenamiento

smallprint es un adaptador LoRA (r=16, alpha=32, learning rate 2e-4, bf16, 2 epocas, contexto de 16k) montado sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only. La innovacion principal es el planteamiento del problema: la compresion es agnostica a la pregunta y se entrena de extremo a extremo con un filtro de validacion por lector ancla. Un generador (Qwen de 27B autoalojado) producia compresiones candidatas y el lector ancla (Mistral-Small-24B-Instruct-2501) verificaba que las preguntas con fundamento sobre el texto comprimido seguian siendo respondibles; solo se conservaban las compresiones que pasaban el filtro.

El conjunto de entrenamiento consta de 250 documentos de libros de dominio publico de Project Gutenberg, divididos en 2.278 fragmentos. El coste de entrenamiento fue de 0,35 A10G-h para el adaptador run1 y 0,34 A10G-h para el run2 (reentrenamiento con objetivos de ratio mas ajustados). No se documenta el uso de RLHF ni DPO. La inferencia es una unica pasada forward del modelo de 1.5B, sin puntuacion de perplejidad por frase ni reoptimizacion de prompt, lo que reduce la latencia frente a LLMLingua-2.

## Capacidades

- Compresion de documentos agnostica a la pregunta: recibe un documento y una ratio de compresion objetivo, y devuelve una version mas corta.
- Preservacion de entidades factuales: nombres, numeros, fechas, cantidades y relaciones causales, segun el prompt de sistema del autor.
- Generacion de texto y summarization (pipeline declarado: summarization).
- Compatibilidad con cualquier modelo lector downstream para question answering sobre el texto comprimido.
- Funcionamiento en una sola pasada forward, sin necesidad de puntuar frases ni reoptimizar prompts.
- Soporte de plantilla de chat (apply_chat_template) con mensajes de sistema y usuario.
- Capacidades multilingues: limitadas al ingles (unico idioma declarado).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Compresion de contexto para RAG: reducir documentos recuperados antes de pasarlos a un modelo lector, manteniendo la respondibilidad de preguntas factuales y ahorrando tokens de contexto en el modelo final.
- Atencion al cliente sobre documentacion extensa: comprimir manuales o bases de conocimiento para que un modelo lector de menor tamano pueda responder consultas multi-turno con menos coste por token.
- Preprocesado en pipelines de question answering: insertar smallprint como etapa de compresion entre el recuperador y el generador de respuestas, aprovechando su unica pasada forward para minimizar latencia.
- Resumen de documentos largos para lectura humana: generar versiones condensadas de informes o articulos preservando cifras y relaciones causales, con ratios ajustables entre 2x y 7x.
- Reduccion de costes de inferencia en produccion: disminuir la longitud de los prompts enviados a modelos grandes, reduciendo el gasto en tokens de entrada sin reentrenar el lector.
- Investigacion sobre compresion de prompts: servir como baseline reproducible (entrenamiento de 0,35 A10G-h) para comparar con metodos de poda de tokens como LLMLingua-2 o truncacion simple.
- Procesamiento de corpus de libros de dominio publico: comprimir fragmentos de Project Gutenberg u obras similares para analisis posterior con modelos lectores de distinto tamano.

## Benchmarks y rendimiento

Resultados publicados por el autor: F1 retenida frente al mismo lector sobre el documento completo; 50 documentos por benchmark, limite de 256 tokens de respuesta, intervalos de confianza bootstrap al 95% a nivel de documento. Cada celda indica F1 retenida @ ratio de compresion medido.

| Benchmark | Lector | smallprint | LLMLingua-2 | Truncacion |
|---|---|---|---|---|
| LongBench (mezcla QASPER+HotpotQA) | Qwen2.5-1.5B | 0,605 @ 5,7x | 0,554 @ 4,8x | 0,334 @ 5,0x |
| LongBench (mezcla QASPER+HotpotQA) | Gemma-2-2B | 0,505 @ 5,7x | 0,463 @ 4,8x | 0,279 @ 5,0x |
| NarrativeQA (10x solicitado) | Qwen2.5-1.5B | 0,697 @ 7,1x | 0,490 @ 10,3x | 0,545 @ 10,0x |
| MuSiQue (2x solicitado) | Qwen2.5-1.5B | 0,525 @ 2,1x | 1,064 @ 1,9x | 0,638 @ 2,0x |

El autor reporta donde ganan los baselines: LLMLingua-2 retiene mas en MuSiQue a 2-3x con ambos lectores; en NarrativeQA la truncacion es competitiva a 2x para Gemma-2-2B (0,919 frente a 0,923, con intervalos de confianza solapados). La matriz completa de 3 benchmarks x 2 lectores x 4 metodos x 4 ratios esta en el paper y en outputs/main_results.md del repositorio fuente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en bf16 para el modelo base de 1.5B mas el adaptador LoRA; menos de 2 GB con cuantizacion de 4 bits (no documentada oficialmente para el adaptador).
- GPU recomendadas: A10G (usada en entrenamiento), A100, H100 para despliegues de alto throughput; RTX 4090 y GPUs consumer de gama media-alta son suficientes para inferencia.
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas de VRAM en bf16 (por ejemplo RTX 3060, RTX 4060, RTX 4090).
- Opciones de despliegue: transformers + PEFT (metodo documentado), version fusionada sin PEFT (trojan0x/smallprint-1.5b-merged); vLLM, llama.cpp, Ollama o TGI no se documentan explicitamente para el adaptador, aunque el modelo base Qwen2.5-1.5B-Instruct es compatible con ellos.
- Latencia y throughput: no disponibles de forma numerica; el autor destaca que la inferencia es una unica pasada forward sin puntuacion de perplejidad por frase, lo que reduce la latencia frente a LLMLingua-2. Coste de entrenamiento documentado: 0,35 A10G-h (run1) y 0,34 A10G-h (run2).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smallprint-1.5b | 1.5B + LoRA | 16.384 | Compresor agnostico a la pregunta, una pasada forward | Apache-2.0 | Hugging Face (adaptador + fusionado) |
| LLMLingua-2 | No disponible (basado en GPT) | No disponible | Poda de tokens con puntuacion de perplejidad y reoptimizacion de prompt | No disponible | Repositorio Microsoft |
| Truncacion simple | No aplica | Depende del lector | Recorte directo del documento | No aplica | Cualquier pipeline |

En rendimiento, smallprint supera a LLMLingua-2 en LongBench (0,605 frente a 0,554 con Qwen2.5-1.5B) y en NarrativeQA (0,697 frente a 0,490), pero pierde en MuSiQue a 2x (0,525 frente a 1,064). Frente a la truncacion, smallprint es claramente superior en LongBench y NarrativeQA, aunque la truncacion resulta competitiva en NarrativeQA a 2x con Gemma-2-2B. La ventaja estructural de smallprint es su coste de inferencia (una pasada de 1.5B) y su naturaleza agnostica a la pregunta.

## Limitaciones y advertencias

- Control de ratio: es la debilidad principal. Para ratios solicitadas de 2/3/5/10, la compresion lograda es de aproximadamente 2,0-7,1x segun el benchmark. El reentrenamiento run2 reduce el error absoluto medio de ratio de 5,8 a 5,1 (mejor a 2-3x, peor a 5x, sin cambios a 10x) sin alterar la retencion de QA.
- Idioma: entrenado y evaluado solo con prosa en ingles; no se ha medido su comportamiento en castellano ni en otros idiomas.
- Dominio: entrenado con fragmentos de libros de dominio publico; los datos OOD (arXiv, EDGAR) se recogieron pero no se evaluaron.
- Generalizacion entre lectores: solo se evaluaron dos familias (Qwen2.5-1.5B y Gemma-2-2B); no se mide la generalizacion a otras familias.
- Tamano de evaluacion: 50 documentos por benchmark, con intervalos de confianza bootstrap a nivel de documento, lo que limita la precision de las estimaciones.
- Sobreajuste leve: perplejidad (CE) en entrenamiento de 0,731 frente a 0,907 en libros reservados (30 libros, 88 pares), una brecha de +0,176 que el autor considera sobreestimada; no hay colapso de memorizacion.
- Riesgo de alucinacion: el prompt de sistema instruye a no anadir informacion, pero no se documenta una evaluacion especifica de fidelidad mas alla del filtro de QA.
- Licencia: Apache-2.0 tanto para el modelo base como para el adaptador, lo que permite uso comercial; no se documentan restricciones adicionales.
- Sesgos: no se documenta ninguna evaluacion de sesgos; al entrenarse con libros de dominio publico en ingles, puede heredar sesgos de ese corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trojan0x/smallprint-1.5b
- Version fusionada: https://huggingface.co/trojan0x/smallprint-1.5b-merged
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Paper (formato ACL) y repositorio fuente: referenciados en la model card, sin URL directa disponible en la informacion proporcionada.
