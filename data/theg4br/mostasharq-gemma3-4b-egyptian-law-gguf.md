# theg4br/MostasharQ-Gemma3-4B-Egyptian-Law-GGUF

## Resumen

MostasharQ (مستشارَك) es un ajuste fino de Gemma 3 4B Instruct, desarrollado por el usuario theg4br, orientado a derecho egipcio y distribuido en formato GGUF y como adaptador LoRA. Resuelve un nicho concreto: responder consultas legales en arabe estandar moderno (MSA) y en arabe egipcio coloquial, un registro poco cubierto por los modelos generalistas. El modelo base es `unsloth/gemma-3-4b-it` y el ajuste se realizo sobre un conjunto de 2.562 ejemplos repartidos en 12 categorias.

Segun la model card, sustituye y supera al baseline anterior MostasharQ-Qwen2.5-3B-Egyptian-Law-GGUF, con puntuaciones declaradas de 10/10 en extraccion de penas, rechazo de premisas falsas y honestidad ante evidencia parcial. El repositorio ofrece cuantizaciones Q4_K_M (2,49 GB) y Q8_0 (4,13 GB), pensadas para inferencia en CPU con llama.cpp u Ollama, lo que lo hace accesible sin GPU dedicada. La publicacion es reciente (diciembre de 2026) y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), ajustado con LoRA |
| Parametros totales | 4B (modelo base Gemma 3 4B; el recuento de parametros del repositorio no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de llama-server usa `-c 4096` |
| Tipos de cuantizacion | Q4_K_M (2,49 GB) y Q8_0 (4,13 GB); adaptador LoRA en ~159 MB y pesos merged en 16 bits (~8,6 GB) |
| Idiomas soportados | Arabe (`ar`) y arabe egipcio (`arz`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, safetensors (modelo merged de 16 bits) y adaptador LoRA |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gemma-3-4b-it`, un transformer decoder-only de la familia Gemma 3 con 4.000 millones de parametros, y se ajusta mediante LoRA sobre un dataset propio de chat en formato ChatML con 2.562 ejemplos y 12 categorias (dataset `theg4br/mostasharq-egyptian-law-chatml`). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del corpus ni si se aplicaron etapas de RLHF o DPO adicionales. La model card indica que el ajuste cubre tanto MSA formal como arabe egipcio coloquial.

Un detalle operativo relevante que documenta el autor: el prompt de sistema debe plegarse en el primer turno de usuario para respetar el formato exacto de ajuste de Gemma 3 (`messages = [{"role": "user", "content": f"{system_prompt}\n\n{user_prompt}"}]`). El autor tambien menciona el uso de etiquetas think en la plantilla de chat de Gemma 3.

## Capacidades

- Generacion de texto conversacional en arabe estandar y arabe egipcio para consultas legales.
- Extraccion de penas y articulos de la legislacion egipcia, segun las metricas declaradas por el autor.
- Rechazo de premisas falsas: el modelo esta entrenado para no aceptar preguntas con supuestos incorrectos.
- Honestidad ante evidencia parcial: declara cuando la informacion aportada no basta para responder.
- Soporte de integracion en pipelines RAG (etiqueta `rag`) para recuperacion de normativa.
- Compatible con endpoints (`endpoints_compatible`) y despliegue en llama.cpp, llama-server y Ollama.
- Capacidad multilingue limitada a arabe (`ar`) y arabe egipcio (`arz`); no se documentan capacidades de vision, audio o tool calling.

## Casos de uso

- Asistencia en consultas legales en arabe egipcio: el modelo responde en dialecto coloquial claro, lo que reduce la barrera linguistica respecto a modelos que solo usan MSA.
- Extraccion de penas y sanciones: util para clasificar articulos y penas asociadas a un delito descrito por el usuario, tarea en la que el autor reporta 10/10.
- Deteccion de premisas falsas en formularios legales: el modelo puede señalar supuestos erroneos antes de responder, reduciendo respuestas inventadas en consultas mal formuladas.
- Sistemas RAG sobre legislacion egipcia: recuperar articulos relevantes de un indice y pasarlos al modelo como contexto para obtener respuestas ancladas en la norma.
- Clasificacion y primera revision de documentacion legal: resumir o categorizar escritos legales en arabe dentro de un flujo de trabajo de un despacho pequeno.
- Despliegue en entornos con recursos limitados: con Q4_K_M (2,49 GB) el modelo corre en CPU con llama-server u Ollama, lo que permite prototipos sin GPU.
- Atencion al ciudadano en portales legales: respuestas en dialogo multi-turno con el formato de prompt plegado en el primer turno, documentado por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son las metricas internas declaradas por el autor: 10/10 en extraccion de penas, rechazo de premisas falsas y honestidad ante evidencia parcial frente al baseline MostasharQ-Qwen2.5-3B-Egyptian-Law-GGUF. Esas metricas no corresponden a un benchmark publico y no son comparables con resultados de terceros.

## Requisitos de hardware

- Q4_K_M: 2,49 GB de pesos; inferencia en CPU recomendada por el autor con `llama-server` (ejemplo con `-c 4096`, `-fa on`, cache KV en `q8_0` y 8 hilos).
- Q8_0: 4,13 GB de pesos; recomendado por el autor para GPU, Apple Silicon o CPU con mucha RAM.
- Versiones merged de 16 bits: ~8,6 GB, para vLLM o Transformers en GPU.
- Adaptador LoRA: ~159 MB, para continuar el ajuste o fusionarlo sobre `unsloth/gemma-3-4b-it`.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabida en GPU de consumo: no hay datos especificos; el peso de Q4_K_M (2,49 GB) y Q8_0 (4,13 GB) entra en el rango de GPUs de consumo, pero el autor no publica requisitos de VRAM.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, Transformers vLLM (con el modelo merged de 16 bits), y endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MostasharQ-Gemma3-4B-Egyptian-Law-GGUF | 4B | No disponible en la model card | Metricas internas declarativas: 10/10 en extraccion de penas y rechazo de premisas falsas | Apache 2.0 | GGUF, LoRA y safetensors en Hugging Face |
| MostasharQ-Qwen2.5-3B-Egyptian-Law-GGUF | 3B | No disponible | Baseline que el autor declara superado | No disponible | GGUF en Hugging Face |
| Gemma 3 4B Instruct (base) | 4B | No disponible en la informacion | No disponible | Apache 2.0 | Modelo base de uso general |

No se han identificado modelos comparables de la misma categoria con datos de benchmark publicos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un asistente de investigacion legal con IA, no un abogado titulado ni un sustituto de asesoramiento legal formal, segun la advertencia del propio autor.
- Las citas de articulos legales deben verificarse siempre contra publicaciones oficiales del derecho egipcio; riesgo de alucinacion de articulos y numeracion de leyes.
- No esta documentado el numero de tokens de entrenamiento ni la procedencia del corpus, lo que dificulta evaluar sesgos del dataset.
- Capacidad multilingue restringida a arabe y arabe egipcio; el rendimiento en otros idiomas no esta documentado.
- Licencia Apache 2.0 permisiva para uso comercial, pero el uso en un contexto legal conlleva responsabilidad adicional; no se especifican clausulas de exencion de responsabilidad en la model card.
- El formato de prompt requiere plegar el prompt de sistema en el primer turno de usuario; saltarse esta convencion degrada la calidad de respuesta.
- Los datos de rendimiento declarados no son reproducibles contra benchmarks publicos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/theg4br/MostasharQ-Gemma3-4B-Egyptian-Law-GGUF
- Modelo merged de 16 bits: https://huggingface.co/theg4br/MostasharQ-Gemma3-4B-Egyptian-Law
- Dataset v2 (2.562 ejemplos): https://huggingface.co/datasets/theg4br/mostasharq-egyptian-law-chatml
- Baseline anterior: https://huggingface.co/theg4br/MostasharQ-Qwen2.5-3B-Egyptian-Law-GGUF
- Modelo base: https://huggingface.co/unsloth/gemma-3-4b-it
