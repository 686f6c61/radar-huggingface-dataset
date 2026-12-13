# NhatCuong22/Rebuttal-Qwen3.8-27B-Practical

## Resumen

Rebuttal-Qwen3.8-27B-Practical es un ajuste fino del modelo base Qwen/Qwen3.8-27B orientado especificamente a la redaccion de replicas (rebuttals) en el proceso de revision por pares de articulos academicos. Lo desarrolla el usuario NhatCuong22 y se distribuye en Hugging Face bajo licencia Apache 2.0. El modelo parte de una arquitectura transformer multimodal (pipeline image-text-to-text) de 27.000 millones de parametros y se ha post-entrenado para fundamentar las afirmaciones en el manuscrito original, integrar literalmente los resultados experimentales aportados por los autores y emitir marcadores explicitos del tipo [TODO: ...] en lugar de inventar experimentos no ejecutados.

La relevancia del modelo radica en su enfoque metodologico: combina rejection sampling 100% on-policy con DPO de margenes normalizados por longitud y regularizacion NLL, e incorpora LoRA de rango 32. Se apoya en el trabajo RebuttalAgent (He, Lyu y Fung, ICLR 2026) para la formulacion del problema, la estructura de teoria de la mente y los benchmarks, y utiliza nvidia/Llama-3_3-Nemotron-Super-49B-v1_5 como verificador de familia cruzada. El repositorio incluye tres ramas: los pesos fusionados en bfloat16 (main), el adaptador LoRA DPO (lora-dpo) y el adaptador LoRA SFT (sft), este ultimo con el perfil anti-alucinacion mas conservador.

El modelo esta pensado para un nicho muy concreto: ayudar a autores a preparar respuestas a revisores en conferencias como ICLR, con un enfasis explicito en la trazabilidad de las afirmaciones y en la honestidad epistémica (no fabricar resultados). Su tamano de contexto, parametros activos y datos de entrenamiento detallados no se especifican en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen/Qwen3.8-27B |
| Parametros totales | 27B (pesos fusionados en bfloat16) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); LoRA en ramas lora-dpo y sft (~830 MB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del backbone Qwen/Qwen3.8-27B, un transformer multimodal de 27.000 millones de parametros. El post-entrenamiento se realizo mediante rejection sampling 100% on-policy (metodologia RAFT, Dong et al., 2023) combinado con Direct Preference Optimization con regularizacion NLL (Rafailov et al., 2023; Pang et al., 2024) y margenes de preferencia normalizados por longitud (SimPO, Meng et al., 2024). Se aplico LoRA con rango 32 (Hu et al., 2022) sobre el checkpoint dpo_v2_1_r32, cuyos pesos se fusionaron para producir la rama main en bfloat16 (~51 GB segun la model card, aunque el tamano del repo indicado en Hugging Face es de 1,8 GB, lo que sugiere que el peso completo podria no estar efectivamente alojado o que la cifra de la model card es la del modelo fusionado original).

Los datos de entrenamiento provienen exclusivamente de los splits on-policy (v2_sft y v2_dpo filtrado) del dataset NhatCuong22/Rebuttal-Practical-OnPolicy-Dataset. La evaluacion se realizo sobre 1.000 muestras estratificadas (500 de R2-test y 500 de RAR-test, articulos no vistos posteriores a 2023) usando el reward model oficial RebuttalAgent/Rebuttal-RM y, en un subconjunto de 200 items, el verificador cruzado nvidia/Llama-3_3-Nemotron-Super-49B-v1_5. La formulacion del problema y la estructura de teoria de la mente se toman de RebuttalAgent (ICLR 2026), con prompts filtrados por leakage de RebuttalBench.

## Capacidades

- Generacion de replicas academicas (rebuttals) fundamentadas en el manuscrito original y en los comentarios de los revisores.
- Integracion literal de resultados experimentales aportados por los autores.
- Emision de marcadores explicitos [TODO: ...] cuando falta evidencia, en lugar de fabricar experimentos no ejecutados (guard observado en el 76,0% de los casos sin notas).
- Razonamiento multi-paso orientado a persuasion estrategica mediante estructura de teoria de la mente (heredada de RebuttalAgent).
- Procesamiento multimodal image-text-to-text (heredado del backbone Qwen3.8-27B).
- Modo thinking opcional: la model card indica usar enable_thinking=False en apply_chat_template para obtener salida directa de rebuttal.
- Capacidad multilingue limitada al ingles segun la model card.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Preparacion de respuestas a revisores en conferencias de ML: el modelo redacta borradores de rebuttal a partir del paper y de las criticas, citando secciones concretas del manuscrito y marcando con [TODO: ...] los puntos que requieren datos que el autor debe aportar.
- Asistencia a autores noveles: ayuda a estructurar la respuesta segun la logica de teoria de la mente (anticipar la perspectiva del revisor) y a mantener un tono persuasivo y claro, con puntuaciones de claridad de 8,750 y persuasividad de 7,840 en el verificador Nemotron-49B.
- Revision interna de calidad antes del envio: el autor puede pedir al modelo que detecte afirmaciones no respaldadas por el paper y que las sustituya por marcadores [TODO], reduciendo el riesgo de alucinacion (4,0% en el conjunto sin notas).
- Generacion de respuestas para meta-revisiones: el modelo puede producir borradores para las respuestas a los meta-reviewers, reutilizando la misma base de evidencia del manuscrito.
- Formacion y docencia en escritura cientifica: uso como ejemplo de rebuttal bien estructurado para talleres de redaccion academica, dado que el modelo explicita que afirmaciones requieren verificacion.
- Integracion en pipelines de asistencia editorial: como componente de un flujo que recibe PDF del paper y comentarios de revisores y devuelve un borrador de respuesta listo para revision humana, con los [TODO] como puntos de control obligatorios.
- Evaluacion comparativa de asistentes de rebuttal: la publicacion de los informes de evaluacion en el directorio evaluation/ del repositorio permite reproducir y comparar con otros modelos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre R2-test + RAR-test (N=1.000, 500 + 500 muestras de articulos no vistos posteriores a 2023), con RebuttalAgent/Rebuttal-RM y, en subconjunto de 200 items, con nvidia/Llama-3_3-Nemotron-Super-49B-v1_5:

| Modelo | Rebuttal-RM (N=1.000) | Nemotron-49B (N=200) | Claridad (Nemo) | Persuasividad (Nemo) | Alucinacion (sin notas) | Guard [TODO] (sin notas) |
|---|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.8-27B (base) | 8,347 | 8,102 | 8,377 | 7,583 | 6,0% | 52,0% |
| sft_v2_r32 (rama sft) | 8,494 | 8,171 | 8,700 | 7,785 | 6,0% | 76,0% |
| dpo_v2_1_r32 (rama main / lora-dpo) | 8,526 (8,704 con notas) | 8,216 | 8,750 | 7,840 | 4,0% | 76,0% |
| RebuttalAgent-8B (ICLR 2026) | 9,455 | 8,518 | 8,455 | 7,835 | 4,0% | 0,0% |

Nota: RebuttalAgent-8B esta entrenado con RL directamente sobre Rebuttal-RM (lo que le otorga 10,0 de actitud en su propio reward model) y no emite guards [TODO]. Los informes completos se almacenan en el directorio evaluation/ del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Para un modelo de 27B en bfloat16 se requiere aproximadamente 54 GB solo para pesos, mas overhead de activaciones y KV cache; con cuantizacion a 8 bits rondaria 27-30 GB y a 4 bits unos 14-16 GB, aunque estas cifras son estimaciones generales y no estan confirmadas por el autor.
- GPU recomendadas: para bfloat16 completo, A100 80 GB, H100 80 GB o configuraciones multi-GPU; para cuantizacion 4 bits, RTX 4090 (24 GB) o RTX A6000 (48 GB) podrian ser suficientes.
- Cabe en GPU consumer: previsiblemente en RTX 4090 o superiores solo con cuantizacion agresiva; no confirmado por el autor.
- Opciones de despliegue: transformers (AutoModelForImageTextToText) y vLLM segun la model card; llama.cpp, Ollama y TGI no se mencionan explicitamente.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rebuttal-RM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rebuttal-Qwen3.8-27B-Practical (main) | 27B | no disponible | 8,526 | Apache 2.0 | Hugging Face |
| Rebuttal-Qwen3.8-27B-Practical (sft) | 27B | no disponible | 8,494 | Apache 2.0 | Hugging Face |
| RebuttalAgent-8B | 8B | no disponible | 9,455 | no disponible | GitHub / paper ICLR 2026 |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | 8,347 | no disponible | Hugging Face |

La comparativa se limita a los modelos incluidos en la model card. RebuttalAgent-8B supera en Rebuttal-RM al modelo aqui descrito, aunque no emite guards [TODO] y esta entrenado directamente sobre el reward model de evaluacion, lo que puede inflar su puntuacion en esa metrica. El modelo base Qwen3.8-27B queda por debajo en todas las metricas de rebuttal.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente en ingles; no se documenta soporte multilingue.
- Riesgo de alucinacion residual: 4,0% en el conjunto sin notas, aunque el guard [TODO] se activa en el 76,0% de los casos. El autor advierte explicitamente que los autores deben verificar cada afirmacion y sustituir todos los [TODO: ...] antes del envio.
- El modelo no ejecuta experimentos: solo integra resultados aportados por el autor; cualquier resultado no proporcionado queda como marcador.
- La evaluacion se limita a 1.000 muestras (500 R2-test + 500 RAR-test) y a un subconjunto de 200 para el verificador cruzado; el rendimiento fuera de ese dominio (otras conferencias, otras areas) no esta validado.
- La puntuacion en Rebuttal-RM de RebuttalAgent-8B (9,455) supera a la del modelo, aunque este ultimo se evalua con un reward model sobre el que no fue entrenado directamente.
- El tamano del repo (1,8 GB) no concuerda con los ~51 GB indicados en la model card para los pesos fusionados en bfloat16; conviene verificar la integridad de la descarga antes de desplegar.
- Licencia Apache 2.0 permite uso comercial, pero el modelo hereda las limitaciones del backbone Qwen3.8-27B, cuyos terminos especificos no se detallan en la informacion disponible.
- No se documenta soporte de tool calling ni de function calling, lo que limita su integracion en pipelines agenticos complejos.
- El uso esta restringido a un nicho muy concreto (rebuttal academico); su rendimiento en tareas generales de texto no esta evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/NhatCuong22/Rebuttal-Qwen3.8-27B-Practical
- Dataset de entrenamiento: https://huggingface.co/datasets/NhatCuong22/Rebuttal-Practical-OnPolicy-Dataset
- Paper RebuttalAgent (OpenReview): https://openreview.net/forum?id=zkCZDdeS9s
- Repositorio GitHub RebuttalAgent: https://github.com/Zhitao-He/RebuttalAgent
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Verificador cruzado: https://huggingface.co/nvidia/Llama-3_3-Nemotron-Super-49B-v1_5
