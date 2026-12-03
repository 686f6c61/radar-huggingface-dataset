# sinanelms/Qwen3-1.7B-Turkish-Legal-QA-v1

## Resumen

Qwen3-1.7B-Turkish-Legal-QA-v1 es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3-1.7B, desarrollado por el usuario sinanelms, especializado en preguntas y respuestas sobre derecho turco. El modelo se ha entrenado mediante LoRA (r=64, alpha=128) sobre el conjunto de datos sinanelms/hukukisorularV2, compuesto por 278.550 pares de pregunta-respuesta juridicos turcos limpios y verificados, y posteriormente se han fusionado los pesos en bfloat16/fp16 para su distribucion como modelo completo.

El modelo resuelve el problema de la consulta juridica en turco sobre legislacion turca (por ejemplo, IYUK m. 7 sobre plazos procesales administrativos o HMK m. 19 sobre objeciones de competencia), ofreciendo respuestas directas con referencias a articulos concretos. Su principal valor reside en su bajo coste computacional: con 1.720 millones de parametros, cabe en CPU y en GPUs de consumo, y en cuantizacion Q4_K_M ocupa solo 1,11 GB en disco.

Es relevante ahora porque demuestra que un modelo pequeno y especializado, entrenado con un dataset juridico limpio y una receta LoRA bien calibrada, puede alcanzar un 94,44% de acierto en preguntas de si/no y mantener una perplejidad de 2,95, lo que lo hace viable para asistentes juridicos con RAG en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento uso max_seq_len=1024) |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q8_0; bfloat16/fp16 en safetensors |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3, un transformer decoder-only con 1.720 millones de parametros. Sobre el modelo base Qwen/Qwen3-1.7B se aplico un ajuste fino supervisado mediante LoRA con rango r=64, lora_alpha=128 y lora_dropout=0.05 en precision bf16/fp16 (no QLoRA). Se entrenaron 69.730.304 parametros sobre un total de 1.790.305.280. El entrenamiento consistio en 1 epoca (4.352 pasos), batch efectivo de 64, learning rate de 1e-4 con scheduler cosine, longitud maxima de secuencia de 1024 y optimizador AdamW8bit, ejecutado en una NVIDIA GeForce RTX 5070 de 12 GB durante 11.082,91 segundos con un pico de VRAM de 5,24 GB y cero valores NaN.

El conjunto de datos sinanelms/hukukisorularV2 contiene 278.550 ejemplos de entrenamiento, 2.000 de validacion y 1.000 de test. La perdida de validacion paso de 2,8166 en el paso 0 (modelo base) a 1,0816 tras el entrenamiento LoRA, con una perplejidad de 2,95. Tras fusionar los pesos LoRA con el modelo base no cuantizado, la perdida de validacion apenas vario (+0,000466, de 1,0816 a 1,0820), lo que indica que la fusion no introdujo deriva apreciable. El modelo se disena para usarse con `enable_thinking=False`, produciendo respuestas directas sin etiquetas think ni caracteres de otros alfabetos (0/100 infracciones CJK/Kiril/etiquetas think en la evaluacion).

## Capacidades

- Generacion de texto y respuesta a preguntas juridicas en turco sobre legislacion turca, con citas a articulos concretos (por ejemplo, IYUK m. 7, HMK m. 19).
- Razonamiento juridico basico: interpretacion de plazos, competencias, objeciones y procedimientos.
- Calibracion fuerte en preguntas de decision binaria (si/no): 94,44% de acierto con Q8_0 y 88,89% con Q4_K_M sobre 18 preguntas del conjunto test_100.
- Respuestas directas y concisas con `enable_thinking=False`, sin etiquetas think ni contaminacion de alfabetos no latinos.
- Soporte de plantilla de chat conversacional (`apply_chat_template`) con mensajes de sistema, usuario y asistente.
- Capacidad multilingue limitada al turco; no se documenta soporte de otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Asistente juridico de atencion al ciudadano: el modelo responde consultas sobre plazos procesales y competencias judiciales en turco, citando el articulo aplicable, con un coste de inferencia muy bajo en CPU (28,88 tok/s en un Ryzen 7 5700X con Q4_K_M).
- Generacion de borradores de respuestas juridicas: dado un supuesto practico, produce una respuesta estructurada con referencia normativa, util como primer borrador que un jurista revisa y completa.
- Componente de un sistema RAG juridico: el modelo esta pensado para combinarse con un recuperador de legislacion y jurisprudencia; con solo 0,916 GiB de RAM privada en llama-server, puede convivir con el indice vectorial en la misma maquina.
- Formacion y autoaprendizaje: estudiantes de derecho turco pueden plantear preguntas de si/no o de plazos y obtener respuestas con cita normativa para autoevaluacion.
- Clasificacion y filtrado de consultas juridicas: su calibracion en preguntas binarias (94,44% con Q8_0) permite usarlo para decidir si una consulta requiere derivacion a un especialista o puede resolverse con informacion general.
- Despliegue en entornos con recursos limitados: al caber en 1,11 GB en Q4_K_M y ejecutarse en CPU, es adecuado para prototipos, demos y entornos de desarrollo sin GPU dedicada.
- Preprocesado de documentacion juridica: puede generar resumenes y extraer referencias a articulos de textos legales en turco como paso previo a un pipeline de analisis.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto test_100 en CPU:

| Version | Tamano (MiB) | Velocidad (t/s) | Token F1 (global / in-domain / unseen) | Law F1 | Exact Art F1 (global / in / unseen) | Precision si/no | Repeticiones / 384 cortes |
|---|---:|---:|---|---:|---|---:|---:|
| Q4_K_M | 1056,1 | 27,22 | 0,283 (0,311 / 0,255) | 0,821 | 0,535 (0,636 / 0,430) | 88,89% (16/18) | 5 / 4 |
| Q5_K_M | 1199,6 | 23,32 | 0,290 (0,324 / 0,255) | 0,802 | 0,535 (0,660 / 0,411) | 83,33% (15/18) | 6 / 6 |
| Q8_0 | 1749,4 | 17,05 | 0,287 (0,324 / 0,251) | 0,842 | 0,539 (0,673 / 0,414) | 94,44% (17/18) | 5 / 4 |

Perdida de validacion: 2,8166 en el modelo base, 1,0816 tras LoRA y 1,0820 tras la fusion de pesos. Perplejidad final: 2,95. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16/fp16: aproximadamente 3,5 GB para los pesos mas overhead de activaciones; el entrenamiento LoRA uso un pico de 5,24 GB en una RTX 5070.
- En cuantizacion GGUF: Q4_K_M ocupa 1056,1 MiB (1,11 GB en disco, 1,03 GiB), Q5_K_M 1199,6 MiB y Q8_0 1749,4 MiB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 5070); en A100/H100 el modelo es sobredimensionado para su tamano, pero puede ejecutarse sin problema.
- Cabe en GPU consumer y en CPU: en un AMD Ryzen 7 5700X con Q4_K_M alcanza 28,88 tok/s (mediana de respuesta de 3,49 s) y un consumo de 0,916 GiB de RAM privada en llama-server (6,919 GiB de RSS total del arbol de procesos).
- Opciones de despliegue: transformers (con `device_map="auto"`), llama.cpp/llama-server (formatos GGUF), Ollama y text-generation-inference (el modelo declara compatibilidad con endpoints y TGI en sus tags).
- Throughput estimado en CPU: 27,22 tok/s (Q4_K_M), 23,32 tok/s (Q5_K_M) y 17,05 tok/s (Q8_0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen3-1.7B-Turkish-Legal-QA-v1 | 1,72B | No disponible | Turco | Apache 2.0 | safetensors, GGUF | Especializado en derecho turco; 94,44% en si/no con Q8_0 |
| Qwen/Qwen3-1.7B (base) | 1,72B | No disponible | Multilingue | Apache 2.0 | safetensors | Modelo generalista sin especializacion juridica; sirve de referencia de partida |
| Modelos juridicos turcos de mayor tamano | No disponible | No disponible | Turco | No disponible | No disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con otros modelos juridicos turcos en la informacion proporcionada.

## Limitaciones y advertencias

- Con 1.700 millones de parametros, puede producir citas incompletas o incorrectas en articulos raros o complejos (listas largas de excepciones, tipos especiales), por lo que se recomienda usarlo con una capa RAG de busqueda de legislacion y jurisprudencia en produccion.
- En test_100 se observaron 5/100 casos de bucles de repeticion con 384 tokens de corte; conviene limitar `max_new_tokens` y usar `repetition_penalty` (el ejemplo de la model card usa 1,05).
- El modelo esta pensado para investigacion academica y desarrollo; no sustituye el asesoramiento juridico profesional.
- Solo soporta turco; no se documenta capacidad multilingue ni traduccion.
- La longitud de contexto no esta documentada; el entrenamiento uso secuencias de 1024 tokens, por lo que contextos mas largos pueden degradar la calidad.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre la exactitud juridica de las respuestas.
- Riesgo de alucinacion en referencias normativas: el modelo puede citar articulos o numeros de ley inexistentes, especialmente sin RAG.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sinanelms/Qwen3-1.7B-Turkish-Legal-QA-v1
- Versiones GGUF: https://huggingface.co/sinanelms/Qwen3-1.7B-Turkish-Legal-QA-v1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/sinanelms/hukukisorularV2
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Adaptador LoRA original: carpeta `lora_adapter/` dentro del repositorio del modelo
