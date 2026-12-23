# zhtstar/MedAD-R1

## Resumen

MedAD-R1 es un modelo multimodal compacto de tipo image-text-to-text especializado en deteccion interpretable de anomalias en imagenes medicas. Lo desarrolla el autor zhtstar (Zhang Haitao y colaboradores, segun la cita del paper) y se presenta como aceptado en AAAI 2027. Su propuesta central es responder preguntas sobre imagenes medicas generando un razonamiento estructurado que permanece anclado en la imagen y coherente con la respuesta final.

El modelo parte de la base Qwen3.5-0.8B (unos 853 millones de parametros segun los metadatos del Hub) y se entrena en dos fases: una inyeccion cognitiva supervisada (SFT) y un ajuste con refuerzo denominado Consistency Group Relative Policy Optimization (Con-GRPO), que penaliza las inconsistencias entre el razonamiento emitido y la respuesta final. El dataset de entrenamiento, MedAD-38K, contiene 38.422 imagenes medicas y 130.146 instancias de VQA.

Es relevante porque demuestra que un modelo de menos de mil millones de parametros puede alcanzar precision competitiva en tareas de anomalia medica cuando se alinea explicitamente la cadena de razonamiento con la decision final, lo que facilita la trazabilidad clinica y reduce el coste de despliegue frente a modelos multimodales de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text basada en Qwen3.5-0.8B |
| Parametros totales | 852.985.920 (aproximadamente 0,85 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (los pesos se distribuyen en safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | other (licencia personalizada; consultar el repositorio) |
| Formato de pesos | safetensors |
| Biblioteca | transformers |
| Tamano del repositorio | 1,7 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

MedAD-R1 es un modelo multimodal de vision-lenguaje que combina un codificador de imagen con un decoder de lenguaje basado en Qwen3.5-0.8B. La model card no detalla la arquitectura interna del codificador visual ni la longitud de contexto, por lo que estos datos figuran como no disponibles. El entrenamiento se realiza en dos etapas sobre MedAD-38K (38.422 imagenes medicas y 130.146 instancias VQA): primero una fase de inyeccion cognitiva supervisada (SFT) que ensena al modelo a producir razonamientos estructurados, y despues una fase de optimizacion por refuerzo con Con-GRPO (Consistency Group Relative Policy Optimization).

La innovacion tecnica destacable es Con-GRPO, una variante de GRPO que incorpora una senal de consistencia entre el razonamiento generado y la respuesta final, de modo que el modelo no solo acierta la etiqueta de anomalia sino que su explicacion es coherente con ella. La model card no especifica el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas adicionales como DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagenes medicas.
- Deteccion interpretable de anomalias: emite un razonamiento estructurado junto con la respuesta final.
- Visual question answering (VQA) medico: responde preguntas sobre imagenes clinicas.
- Coherencia razonamiento-respuesta reforzada durante el entrenamiento (97,26 de consistencia reportada).
- Capacidad conversacional segun los tags del modelo.
- Soporte de tool calling / function calling: no disponible (no se menciona en la informacion).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se menciona explicitamente).
- Capacidades multilingues: limitadas al ingles.
- Modo thinking: la model card menciona razonamiento estructurado, pero no se detalla el uso de etiquetas think.

## Casos de uso

- Triaje asistido de imagenes medicas: el modelo puede analizar una radiografia o imagen de diagnostico y devolver una etiqueta de anomalia acompanada de una justificacion textual, lo que permite a un profesional revisar el razonamiento antes de aceptar la conclusion.
- Investigacion en interpretabilidad medica: al estar entrenado con Con-GRPO para alinear razonamiento y respuesta, sirve como banco de pruebas para estudiar la fidelidad de las explicaciones generadas por modelos multimedicos.
- Generacion de datos sinteticos de VQA medico: puede utilizarse para anotar o ampliar conjuntos de imagenes medicas con preguntas y respuestas razonadas, partiendo de MedAD-38K como referencia.
- Prototipado de asistentes clinicos de bajo coste: con menos de mil millones de parametros, es viable desplegarlo en entornos con GPU de gama media para demos y validacion interna.
- Educacion y formacion medica: puede generar explicaciones paso a paso sobre hallazgos en imagenes para apoyar material docente, siempre con supervision humana.
- Evaluacion comparativa de modelos multimedicos: su tamano reducido y su licencia abierta lo convierten en una linea base ligera para comparar tecnicas de RL aplicadas a dominios medicos.
- Integracion en pipelines de investigacion sobre anomalias: al aceptar entradas image-text, puede encajarse en flujos automatizados de analisis de imagenes con salida estructurada.

## Benchmarks y rendimiento

La model card reporta los siguientes resultados (precision en MedAD-38K, consistencia razonamiento-respuesta y precision externa):

| Modelo / entrenamiento | Precision MedAD-38K | Consistencia razonamiento-respuesta | Precision externa |
|---|---:|---:|---:|
| Qwen3.5-0.8B, zero-shot | 76,43 | 92,12 | 68,12 |
| Qwen3.5-0.8B, solo SFT | 90,89 | 94,35 | 88,36 |
| MedAD-R1, SFT + Con-GRPO | 95,12 | 97,26 | 90,09 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K; la evaluacion se centra en las metricas propias del paper.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 0,85 B de parametros, en fp16 rondaria los 1,7 GB de pesos mas el codificador visual y el overhead de activaciones, y en cuantizacion de 8 o 4 bits seria inferior.
- GPU recomendadas: no disponibles en la informacion; por tamano, el modelo es compatible con GPU consumer de gama media (por ejemplo, RTX 3060 o superiores) y con GPU de datacenter (A100, H100) para lotes grandes.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 4-8 GB de VRAM, aunque el dato exacto no esta publicado.
- Opciones de despliegue: transformers (biblioteca indicada en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision MedAD-38K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedAD-R1 | 0,85 B | no disponible | 95,12 | other | Hugging Face y ModelScope |
| Qwen3.5-0.8B (zero-shot) | 0,8 B | no disponible | 76,43 | no disponible | no disponible en la informacion |
| Qwen3.5-0.8B (solo SFT) | 0,8 B | no disponible | 90,89 | no disponible | no disponible en la informacion |

La comparativa se limita a las lineas base del propio paper; no se dispone de datos de otros modelos multimedicos medicos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: la model card indica explicitamente que no ha sido validado para diagnostico clinico ni para atencion a pacientes.
- Riesgo de alucinacion: como todo modelo generativo, puede producir explicaciones plausibles pero incorrectas; la consistencia razonamiento-respuesta reduce pero no elimina este riesgo.
- Sesgos conocidos: no disponibles en la informacion; el entrenamiento se limita a MedAD-38K, por lo que puede generalizar peor fuera de esa distribucion.
- Idioma: solo ingles, lo que limita su uso directo en entornos en castellano.
- Contexto: la longitud de contexto no esta publicada, por lo que no se puede garantizar el manejo de conversaciones o imagenes de alta resolucion prolongadas.
- Licencia: "other" con condiciones no detalladas en la model card; es necesario revisar el repositorio antes de cualquier uso comercial.
- Caveat de produccion: el checkpoint esta pensado para investigacion; su uso en entornos reales requiere validacion adicional y supervision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhtstar/MedAD-R1
- Dataset MedAD-38K en Hugging Face: https://huggingface.co/datasets/zhtstar/MedAD-38K
- Dataset MedAD-38K en ModelScope: https://modelscope.cn/datasets/zhtstar/MedAD-38K
- Modelo en ModelScope: https://modelscope.cn/models/zhtstar/MedAD-R1
- Paper (arXiv): https://arxiv.org/abs/2602.01081
- Codigo en GitHub: https://github.com/zhtstar/MedAD-R1
- Figura del framework: https://raw.githubusercontent.com/zhtstar/MedAD-R1/main/assets/framework.png
