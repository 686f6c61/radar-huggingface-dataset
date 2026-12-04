# SEE7/Astheral-Developer-1-35B

## Resumen

Astheral Developer 1-35B es un adaptador LoRA (PEFT) publicado por el usuario SEE7 sobre el modelo base Qwen/Qwen3.5-35B-A3B-Base, en su revision `0f0813072d2358973511097385626f21fcb6d422`. No se trata de un modelo completo, sino de un conjunto de pesos de adaptacion de bajo rango que se cargan sobre el modelo base mediante la libreria `peft`. Su orientacion declarada es el desarrollo de sistemas operativos ("osdev"), con ejemplos de entrenamiento basados en trazas del simulador OSTEP y ejercicios de sistemas generados.

El modelo base, Qwen3.5-35B-A3B-Base, es un transformer de tipo Mixture of Experts con 35B parametros totales y aproximadamente 3B parametros activos por token (la nomenclatura "A3B" del identificador asi lo indica), aunque el autor del adaptador no documenta estos datos de forma explicita en la model card. El adaptador se distribuye con licencia Apache 2.0 y el repositorio ocupa 0,1 GB, coherente con un conjunto de pesos LoRA y no con un modelo completo.

La relevancia de esta ficha es acotada: se trata de un adaptador con 14 descargas y 0 likes en el momento de la consulta, con documentacion minima centrada en una evaluacion especifica sobre 120 preguntas de OSTEP. Su interes practico reside en el dominio vertical (sistemas operativos) y en el hecho de que el autor publica un manifiesto de particiones y resultados por item, lo que permite auditar la evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen3.5-35B-A3B-Base |
| Parametros totales | no disponible para el adaptador; el base se denomina 35B-A3B (35B totales, ~3B activos segun nomenclatura, no confirmado en la model card) |
| Parametros activos | no disponible (el base es MoE, pero el autor no lo documenta) |
| Longitud de contexto | no disponible (heredada del base, no especificada) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | no disponible (la evaluacion se realiza en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA via PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA entrenado sobre Qwen/Qwen3.5-35B-A3B-Base. La model card indica que la ultima ejecucion de entrenamiento completo 409 pasos de optimizador, un numero muy bajo que sugiere un ajuste fino ligero y de dominio especifico mas que un entrenamiento extensivo. Se incluyen el tokenizer y la plantilla de chat de Qwen, y el autor remite a un fichero `training.json` para consultar la mezcla de entrenamiento y el total de tokens, datos que no se reproducen en la model card.

Los ejemplos de sistemas utilizados se basan en trazas del simulador OSTEP (Operating Systems: Three Easy Pieces) y en ejercicios de sistemas generados. El autor publica ademas un manifiesto de particiones (`benchmarks/split-manifest.json`) que registra el rango de semillas del conjunto de test y una comprobacion de solapamiento exacto de prompts, lo que aporta trazabilidad sobre la separacion entre entrenamiento y evaluacion. No se documentan innovaciones arquitectonicas propias del adaptador, ni fases de RLHF o DPO, ni detalles sobre decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y respuesta conversacional en el dominio de sistemas operativos y desarrollo de sistemas.
- Razonamiento tecnico sobre trazas de simulacion, ejercicios de OSTEP y problemas de sistemas.
- Respuesta a preguntas de opcion multiple sobre sistemas operativos (evaluado en el subconjunto en ingles de CS-Bench).
- Uso de la plantilla de chat de Qwen, incluida la plantilla de razonamiento ("thinking template") empleada en la evaluacion.
- Soporte de tool calling y function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponible (la evaluacion es exclusivamente en ingles).
- Capacidades especiales (vision, audio): no disponible (el base es de texto segun la informacion disponible).

## Casos de uso

- Asistencia en docencia de sistemas operativos: el adaptador puede resolver y explicar ejercicios de OSTEP, con respuestas numericas verificables, lo que encaja con el formato de evaluacion estricta usado por el autor (respuesta entera exacta).
- Generacion de ejercicios y trazas de simulacion: dado su entrenamiento con trazas de OSTEP y ejercicios generados, puede emplearse para producir variantes de problemas de planificacion de procesos, memoria o concurrencia.
- Soporte a estudiantes en tutoria tecnica: responde preguntas de opcion multiple y de desarrollo sobre sistemas, con la ventaja de que el autor ha medido el rendimiento en ese formato concreto (193/262 en CS-Bench).
- Prototipado de asistentes de desarrollo de bajo nivel: integrado sobre el base Qwen3.5, puede servir para consultas sobre conceptos de kernel, llamadas al sistema y gestion de recursos, siempre con validacion humana.
- Evaluacion comparativa de adaptadores de dominio: el repositorio incluye manifiesto de particiones y resultados por item, lo que lo hace util como referencia metodologica para medir adaptadores LoRA en dominios tecnicos.
- Experimentacion en investigacion sobre ajuste fino ligero: con solo 409 pasos de optimizador documentados, sirve como caso de estudio de cuanto puede aportar un LoRA pequeno en un dominio acotado.
- Despliegue en entornos con recursos limitados: al ser un adaptador de 0,1 GB, el coste de almacenamiento es minimo; el coste computacional real lo determina el modelo base, que debe servirse aparte.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia comparativa |
|---|---|---|
| OSTEP, 120 prompts (semillas 30881-30900), respuesta entera estricta | 107/120 | Kimi K3.1 Pro: 106/120 |
| OSTEP, respuesta semantica auditada | 107/120 | Kimi K3.1 Pro: 106/120 |
| OSTEP, respuestas ausentes | 0 | Kimi K3.1 Pro: 0 |
| OSTEP, respuestas no parseadas | 0 | Kimi K3.1 Pro: 0 |
| CS-Bench, subconjunto de opcion multiple de sistemas operativos en ingles, modo directo | 193/262 | no disponible |

En el desglose por pares, Astheral acerto 14 preguntas que Kimi fallo, y Kimi acerto 13 que Astheral fallo. La evaluacion se realizo con decodificacion greedy y plantilla de razonamiento de Qwen para Astheral, y con temperatura 1 y esfuerzo de razonamiento bajo en el endpoint publico de Runpod para Kimi, por lo que la comparacion no es estrictamente equivalente en configuracion de decodificacion. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende enteramente del modelo base Qwen3.5-35B-A3B. Como referencia orientativa, un MoE de 35B totales y ~3B activos requiere cargar todos los parametros en memoria, por lo que en FP16 necesitaria del orden de 70 GB y en cuantizacion de 4 bits del orden de 20-25 GB, aunque estos valores no estan confirmados en la informacion proporcionada.
- GPU recomendadas: no disponible en la documentacion del autor. Por tamano del base, serian necesarias GPU de centro de datos (A100 80 GB, H100) para precision completa, o configuraciones multi-GPU.
- Cabe en GPU de consumo: no disponible de forma confirmada; previsiblemente solo con cuantizaciones agresivas del base, no documentadas por el autor.
- Opciones de despliegue: carga via `transformers` + `peft` segun el ejemplo de la model card (`AutoModelForCausalLM.from_pretrained` con `device_map="auto"` y `PeftModel.from_pretrained`). Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OSTEP (120 prompts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Astheral Developer 1-35B | Adaptador LoRA sobre base 35B-A3B | no disponible | 107/120 | Apache 2.0 | Hugging Face (14 descargas) |
| Kimi K3.1 Pro | no disponible | no disponible | 106/120 | no disponible | Endpoint publico de Runpod |
| Qwen3.5-35B-A3B-Base | 35B totales, ~3B activos (segun nomenclatura) | no disponible | no evaluado en la model card | no disponible en esta ficha | Hugging Face (Qwen) |

La unica comparacion publicada por el autor es frente a Kimi K3.1 Pro en el conjunto OSTEP, con una diferencia de una sola pregunta a favor de Astheral y configuraciones de decodificacion distintas. No se aportan comparaciones frente al modelo base sin adaptador, lo que impide cuantificar la ganancia real atribuible al LoRA.

## Limitaciones y advertencias

- El adaptador no es un modelo autonomo: requiere descargar y servir Qwen/Qwen3.5-35B-A3B-Base en la revision exacta indicada, lo que implica un coste de infraestructura muy superior al tamano del repositorio (0,1 GB).
- La evaluacion se limita a 120 prompts de OSTEP y a un subconjunto de CS-Bench; no hay datos de MMLU, HumanEval, GSM8K ni de capacidades generales.
- La comparacion con Kimi K3.1 Pro usa configuraciones de decodificacion distintas (greedy frente a temperatura 1 y esfuerzo bajo), por lo que la diferencia de 107 frente a 106 no debe interpretarse como una ventaja robusta.
- Entrenamiento muy corto (409 pasos de optimizador): riesgo de sobreajuste al formato de los ejercicios de OSTEP y de degradacion de capacidades generales del base.
- Idiomas: la evaluacion es solo en ingles; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinacion en respuestas tecnicas y numericas fuera del dominio de entrenamiento; el propio autor audita semanticamente las respuestas, lo que sugiere que el formato de salida no siempre es trivial de parsear.
- Sesgos conocidos: no documentados por el autor.
- Licencia Apache 2.0 en el adaptador, pero el uso comercial del conjunto (adaptador mas base) queda sujeto tambien a la licencia del modelo base Qwen, que no se detalla en la informacion disponible.
- Repositorio con very baja adopcion (14 descargas, 0 likes) y creado y actualizado el mismo dia (29 de noviembre de 2026), sin historial de mantenimiento.
- No hay informacion sobre cuantizaciones oficiales del adaptador ni sobre compatibilidad con motores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SEE7/Astheral-Developer-1-35B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B-Base
- Ejercicios y trazas de OSTEP: https://pages.cs.wisc.edu/~remzi/OSTEP/Homework/homework.html
- CS-Bench: https://github.com/csbench/csbench
- Manifiesto de particiones: https://huggingface.co/SEE7/Astheral-Developer-1-35B/blob/main/benchmarks/split-manifest.json
- Mezcla de entrenamiento: https://huggingface.co/SEE7/Astheral-Developer-1-35B/blob/main/training.json
