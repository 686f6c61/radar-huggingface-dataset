# Thox-ai/ThoxEdge-0.8B

## Resumen
ThoxEdge-0.8B es un modelo de generacion de texto de 752 millones de parametros desarrollado por Thox-ai, construido a partir de Qwen/Qwen3.5-0.8B mediante un ajuste fino supervisado (SFT) propio sobre el dataset Thox-ai/thox-factory-sft-v5. Se distribuye como pesos fusionados (merged) en bf16, acompanado de conversiones GGUF en Q4_K_M y Q8_0 y un Modelfile para Ollama. Su proposito declarado es responder a partir de "hechos canonicos" de THOX y rechazar aquello que la empresa no ha publicado, es decir, un modelo orientado a respuestas factuales controladas y despliegue en dispositivo.

El modelo pertenece a la familia ThoxEdge, que el autor describe como su linea para edge y on-device, y esta pensado para ejecutarse en hardware de consumo con un consumo de memoria estimado de alrededor de 0,9 GB en Q4_K_M a 4k de contexto. La licencia es Apache-2.0 tanto en el modelo base como en el resultado, y el repositorio es publico y sin gating. La model card indica que supero su "publish bar" con una puntuacion de 46/49 en el conjunto de desarrollo GATE49, metrica interna del autor sin validacion externa.

La relevancia actual del modelo reside en su enfoque local-first: pesos abiertos, cuantizaciones listas para llama.cpp y Ollama, y una API compatible con OpenAI mediante `llama serve`. No obstante, la informacion disponible es limitada en cuanto a arquitectura detallada, composicion del dataset y evaluaciones independientes, por lo que debe evaluarse con cautela para usos en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B; tag `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | 752.393.024 (segun safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; la model card ofrece estimaciones de memoria a 4k y 8k |
| Tipos de cuantizacion | bf16 (pesos fusionados), GGUF Q4_K_M, GGUF Q8_0 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento
ThoxEdge-0.8B es un modelo transformer derivado de Qwen/Qwen3.5-0.8B. El proceso de construccion consistio en entrenar un adaptador LoRA sobre el modelo base con datos SFT propios (Thox-ai/thox-factory-sft-v5) y posteriormente fusionar el adaptador en los pesos base en bf16. La model card menciona un corpus de 982 filas y una fase denominada "Wave C", que corresponde a la iteracion de entrenamiento que produjo este build. No se especifican el numero total de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion declarada no es arquitectonica sino de comportamiento: el modelo esta ajustado para responder a partir de hechos canonicos de THOX y declinar preguntas sobre informacion no publicada por la empresa. La model card tambien menciona una configuracion "gated" en el Modelfile de Ollama, sin detallar su contenido. No hay informacion disponible sobre decodificacion especulativa, atencion lineal ni otras optimizaciones de inferencia.

## Capacidades
- Generacion de texto conversacional en ingles, con enfasis en respuestas factuales y rechazo explicito de informacion no verificada.
- Ajuste SFT orientado a un dominio concreto (hechos de THOX), lo que puede mejorar la consistencia en ese ambito.
- Despliegue local en dispositivo mediante GGUF y Ollama, con API compatible con OpenAI a traves de `llama serve`.
- Soporte de conversaciones multi-turno mediante plantilla de chat (`chat_template.jinja`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles segun el campo `language` de la model card.

## Casos de uso
- Asistente de documentacion interna: el modelo puede responder preguntas sobre hechos canonicos de THOX y declinar las que caen fuera de lo publicado, lo que encaja en bases de conocimiento acotadas.
- Chatbot de atencion al cliente en ingles: su ventana de contexto y su plantilla de chat permiten gestionar conversaciones multi-turno, con la ventaja de ejecutarse en un host de 8 GB.
- Prototipado rapido en local: gracias a los GGUF Q4_K_M (0,529 GB) y Q8_0 (0,812 GB), sirve para experimentar con pipelines de generacion de texto sin GPU dedicada.
- Despliegue en dispositivos edge: su huella de memoria estimada (~0,9 GB a 4k de contexto en Q4_K_M) lo hace adecuado para equipos con 8 GB de RAM.
- Filtrado y clasificacion de consultas: puede usarse como primera capa para determinar si una pregunta esta dentro del alcance documentado y derivar el resto a un sistema mayor.
- Evaluacion de tecnicas de ajuste SFT: al publicarse pesos fusionados, GGUF y Modelfile, es util como referencia para reproducir pipelines de LoRA merge y cuantizacion.
- Integracion en entornos con requisitos de privacidad: al ejecutarse localmente y con licencia Apache-2.0, permite mantener los datos fuera de servicios externos.

## Benchmarks y rendimiento
La unica metrica publicada es interna: GATE49 46/49 en el conjunto de desarrollo, definida por el propio autor y sin validacion independiente. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

| Benchmark | Resultado | Notas |
|---|---|---|
| GATE49 (desarrollo) | 46/49 | Metrica interna del autor; no comparable con benchmarks publicos |
| MMLU | No disponible | — |
| HumanEval | No disponible | — |
| GSM8K | No disponible | — |

## Requisitos de hardware
- VRAM/RAM estimada: Q4_K_M ~0,9 GB a 4k de contexto y ~1,0 GB a 8k; Q8_0 ~1,2 GB a 4k y ~1,3 GB a 8k (estimaciones del autor, no medidas en runtime).
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer con 2 GB o mas de VRAM es suficiente para Q4_K_M.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna; tambien en CPU.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxedge-0.8b`), llama.cpp (`llama serve -hf Thox-ai/ThoxEdge-0.8B:Q4_K_M --port 9931`), transformers con safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ThoxEdge-0.8B | 752 M | No disponible | Apache-2.0 | SFT sobre Qwen3.5-0.8B; GGUF y Ollama; solo ingles |
| Qwen3.5-0.8B (base) | ~0,8 B | No disponible | Apache-2.0 | Modelo base; capacidades generales sin el ajuste de dominio de THOX |
| ThoxEdge-0.8B-WaveC | ~0,8 B | No disponible | Apache-2.0 | Adaptador LoRA previo a la fusion; misma base y dataset |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias
- El ajuste SFT esta orientado a hechos canonicos de THOX; fuera de ese dominio el comportamiento puede degradarse y el modelo puede declinar preguntas legitimas.
- Riesgo de alucinacion inherente a un modelo de 0,8 B; la estrategia de rechazo declarada no garantiza correccion factual.
- Solo soporta ingles segun la model card; no hay evidencia de capacidades multilingues.
- La puntuacion GATE49 (46/49) es una metrica interna del autor, sin validacion externa ni comparacion con benchmarks estandar.
- No se documentan tool calling, agentes ni vision; no debe asumirse su disponibilidad.
- Las cifras de memoria son estimaciones calculadas por el autor (tamano del GGUF mas buffers y KV cache), no mediciones en runtime.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse los terminos del modelo base Qwen.
- El modelo base Qwen3.5-0.8B y sus caracteristicas (contexto, sesgos) no estan detallados en la informacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/Thox-ai/ThoxEdge-0.8B
- Adaptador LoRA Wave C: https://huggingface.co/Thox-ai/ThoxEdge-0.8B-WaveC
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset SFT: https://huggingface.co/datasets/Thox-ai/thox-factory-sft-v5
