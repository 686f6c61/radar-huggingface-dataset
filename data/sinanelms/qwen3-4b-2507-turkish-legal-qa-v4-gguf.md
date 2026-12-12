# sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v4-GGUF

## Resumen

Qwen3-4B-2507-Turkish-Legal-QA-v4 es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3-4B-Instruct-2507 especializado en preguntas y respuestas sobre derecho turco. Lo desarrolla el usuario sinanelms y se distribuye exclusivamente en formato GGUF para su uso con llama.cpp y Ollama. El modelo parte de una arquitectura transformer densa de 4.022 millones de parametros y se ha entrenado con LoRA (r=64, alpha=128) sobre un conjunto de 24.000 registros juridicos en turco.

El problema que aborda es la necesidad de un asistente juridico local, ligero y desplegable en hardware de consumo para el contexto legal turco, un dominio con terminologia muy especifica y referencias a articulos de ley que los modelos generalistas no dominan con precision. La model card reporta mejoras sustanciales frente al modelo base en tareas de recuperacion de articulos y cobertura de elementos juridicos.

Es relevante ahora porque demuestra que un ajuste fino pequeno y bien curado sobre un modelo de 4B puede superar al base en un dominio vertical concreto, manteniendo la licencia Apache 2.0 y un tamano que cabe en GPUs de consumo (4-6 GB de VRAM en cuantizacion Q5_K_M).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (4,28 GB) y Q5_K_M (2,89 GB) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa del Qwen3-4B-Instruct-2507 y se ha especializado mediante LoRA con rango 64 y alpha 128. El entrenamiento se realizo sobre NVIDIA A100 durante 750 pasos (2.424,75 segundos), con un pico de VRAM de 38,32 GB. El conjunto de datos, sinanelms/hukukisorularV2, se construyo a partir de 10 leyes turcas fundamentales con un muestreo estratificado y sin fugas (leaks = 0): 21.500 registros de repeticion, 1.570 registros de QA juridico limpio y 930 registros sinteticos de razonamiento, hasta un total de 24.000.

La evaluacion de la etapa 2 muestra una reduccion de la perdida de validacion de 2,4821 a 1,2426, con perplexity bajando de 11,97 a 3,46 y BPB de 1,2008 a 0,6012. El proceso combina datos reales y sinteticos de razonamiento juridico, lo que busca mejorar la capacidad de citar articulos concretos y cubrir los elementos exigidos en cada respuesta. No se documenta en la informacion disponible el uso de RLHF o DPO en esta version (las variantes v5 y v6 si mencionan DPO en la tabla comparativa).

## Capacidades

- Generacion de texto y respuesta a preguntas abiertas sobre derecho turco.
- Razonamiento juridico con citacion de articulos de ley (exactitud de articulo reportada).
- Respuesta a preguntas de opcion multiple (MCQ) y de tipo si/no en contexto legal.
- Capacidad de razonamiento sintetico incorporada mediante los 930 registros sinteticos del dataset.
- Integracion con pipelines de RAG (retrieval-augmented generation), con resultados reportados en modo hybrid-rag y no-rag.
- Soporte de conversacion multi-turno (tag conversational en Hugging Face).
- Compatibilidad con endpoints y con llama.cpp / Ollama.
- Capacidades multilingues limitadas: el modelo esta especializado y etiquetado unicamente para turco.

## Casos de uso

- Asistencia juridica local para abogados y estudiantes de derecho en Turquia: el modelo responde consultas sobre articulos de leyes turcas concretas y cita la norma aplicable, con un Law F1 de 0,800 en la evaluacion de la etapa 2.
- Sistemas de RAG juridico en produccion: combinado con un recuperador (la model card usa BGE-M3 con similitud coseno de 0,8319), alcanza un 81,89 % de puntuacion en el benchmark de 200 preguntas held-out, lo que lo hace adecuado como generador final en un pipeline de atencion legal.
- Despliegue en hardware de consumo: con la cuantizacion Q5_K_M (2,89 GB) cabe en GPUs de 4-6 GB de VRAM, permitiendo prototipos y demos offline en portatiles sin depender de la nube.
- Clasificacion y triaje de consultas juridicas: las pruebas de Legal-NLI (58,67 %) y MCQ (84,62 % en la arena de la etapa 2) sugieren utilidad para categorizar consultas entrantes antes de derivarlas a un especialista.
- Generacion de respuestas en modo si/no y opcion multiple para herramientas de autoevaluacion o preparacion de examenes juridicos, con un 70,83 % de acierto en preguntas de si/no.
- Evaluacion comparativa de modelos juridicos: sirve como referencia base para medir el impacto de ajustes finos posteriores (v5, v6) en el mismo dominio, dado que la model card publica tablas comparativas detalladas entre versiones.

## Benchmarks y rendimiento

Resultados reportados en la model card (no verificados de forma independiente):

| Benchmark | Metrica | Resultado |
|---|---|---|
| Arena etapa 2 (val) | Val loss / PPL / BPB | 2,4821 → 1,2426 / 11,97 → 3,46 / 1,2008 → 0,6012 |
| Arena etapa 2 | MCQ | 22/26 (84,62 %) |
| Arena etapa 2 | Si/No | 17/24 (70,83 %) |
| Arena etapa 2 | QA abierto: Token F1 / Law F1 / Exact Art F1 | 0,268 / 0,800 / 0,512 |
| Arena etapa 2 | RAFT: Token F1 / Exact Art F1 | 0,305 / 0,613 |
| RAG local (217 abiertas + 26 MCQ, Q8_0) | MCQ / Recall articulo / Token F1 / Cobertura / Si-No | 25/26 / 0,741 / 0,411 / 0,711 / 25/41 |
| turkish-legal-tum-hukuk-bench (200 held-out) | Puntuacion global Hybrid RAG v2 | 81,89 % |
| turkish-legal-tum-hukuk-bench (200 held-out) | Puntuacion global No-RAG | 69,39 % |
| Master-1000 (1.000 preguntas) | Puntuacion global Hybrid RAG | 77,76 % (1.º de 6) |
| Master-1000 (1.000 preguntas) | Puntuacion global No-RAG | 70,99 % (4.º de 6) |
| non-osym-bench-649 | Puntuacion global No-RAG | 60,82 % |
| non-osym-bench-649 | LawChatAI / Enes Bilgi / Enes Vaka / Legal-NLI / MMLU | 6,48 % / 80,00 % / 92,00 % / 58,67 % / 66,96 % |
| Master-1000 | Velocidad (tok/s) | 70,6 (hybrid-rag) / 79,1 (no-rag) |

## Requisitos de hardware

- VRAM estimada: 4-6 GB para Q5_K_M (2,89 GB en disco) y aproximadamente 5-7 GB para Q8_0 (4,28 GB en disco), segun la propia model card.
- GPU recomendadas: NVIDIA A100 (usada en el entrenamiento), y en inferencia cualquier GPU con 6 GB o mas de VRAM.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070 y superiores; en Q5_K_M incluso en modelos con 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; la model card indica compatibilidad con endpoints.
- Throughput reportado: 70,6 tok/s en modo hybrid-rag y 79,1 tok/s en modo no-rag (Master-1000), medido en el entorno del autor (hardware no especificado).
- Verificacion de integridad: disponible mediante SHA256SUMS.txt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuacion Master-1000 (hybrid-rag) | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-4B-2507-Turkish-Legal-QA-v4 (este) | 4,02B | no disponible | 77,76 % | Apache 2.0 | GGUF |
| Qwen3-4B-2507-Turkish-Legal-QA-v6 | 4,02B | no disponible | 74,79 % | Apache 2.0 | GGUF |
| Domyn-Edge-4B-Turkish-Legal-QA-v1 | 4B (aprox.) | no disponible | 71,04 % (no-rag) | no disponible | GGUF |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,02B | no disponible | no evaluado en Master-1000 | Apache 2.0 | safetensors/GGUF |

En el benchmark non-osym-649, este modelo (60,82 %) supera al base Qwen3-4B-Instruct-2507 (54,20 %), a Domyn-Edge-4B v1 (54,06 %) y a Qwen2.5-7B-DoRA (49,85 %).

## Limitaciones y advertencias

- Especializado exclusivamente en turco; su rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera deficiente.
- Riesgo de alucinacion juridica: aunque la exactitud de articulo es alta en los benchmarks del autor, un 27,17 % de fallo en la captura del articulo esperado (Master-1000) implica que no debe usarse como fuente de verdad legal sin supervision humana.
- Los resultados de benchmarks son autoinformados por el autor y no han sido verificados de forma independiente; deben interpretarse con cautela.
- El rendimiento cae notablemente sin RAG (69,39 % frente a 81,89 % en el benchmark de 200 preguntas), por lo que en produccion conviene combinarlo con recuperacion.
- Bajo rendimiento en la subtarea LawChatAI (6,48 %), lo que indica debilidades en ciertos formatos conversacionales.
- La longitud de contexto no se especifica en la informacion disponible; no debe asumirse la del modelo base sin confirmacion.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el uso juridico recae en el integrador; no sustituye el asesoramiento legal profesional.
- El repositorio tiene 0 likes y 1.173 descargas, con fecha de creacion en diciembre de 2026; es un proyecto de autor individual sin respaldo institucional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v4-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/sinanelms/hukukisorularV2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Benchmark turkish-legal-tum-hukuk-bench: https://huggingface.co/datasets/sinanelms/turkish-legal-tum-hukuk-bench
- Benchmark Master-1000: https://huggingface.co/datasets/sinanelms/turkish-legal-eval-master-1000
- Benchmark non-osym-649: https://huggingface.co/datasets/sinanelms/turkish-legal-non-osym-bench-649
- Version v5: https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v5-GGUF
- Version v6: https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v6-GGUF
- Modelo Domyn-Edge-4B v1: https://huggingface.co/sinanelms/Domyn-Edge-4B-Turkish-Legal-QA-v1-GGUF
- Modelo Qwen2.5-7B-DoRA: https://huggingface.co/sinanelms/Qwen2.5-7B-Instruct-Turkish-Legal-DoRA-GGUF
- Modelo Gemma4-E2B v4: https://huggingface.co/sinanelms/Gemma4-E2B-Turkish-Legal-QA-v4-GGUF
