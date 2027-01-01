# SLM-Records/GODELEV__Archaea-74M-V1.1

## Resumen

Archaea-74M-V1.1 es la continuacion refinada de Archaea-74M, un modelo de lenguaje autoregresivo de 74 millones de parametros entrenado desde cero por el desarrollador independiente GODELEV (publicado bajo el espacio SLM-Records). Se trata de un transformer decoder-only con atencion de consulta agrupada (GQA), tokenizador GPT-2 y una ventana de contexto de 1024 tokens, entrenado sobre el dataset GODELEV/BetterDataset-2M.

La release no introduce una arquitectura nueva ni un aumento de parametros: su objetivo declarado es conservar los puntos fuertes del modelo original y mejorar su comprension del lenguaje y su rendimiento en benchmarks de conocimiento mediante entrenamiento adicional. Segun la model card, las ganancias van de +0,71 puntos en PIQA a +10,50 puntos en SciQ.

Su relevancia es acotada pero clara: sirve como referencia reproducible de un SLM (small language model) entrenado integramente desde cero con licencia MIT, util para experimentacion educativa, investigacion de arquitecturas y despliegue en entornos con recursos minimos. No aspira a competir con modelos frontera; su interes radica en la trazabilidad del proceso y en su huella de memoria, inferior a 1 GB en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Grouped Query Attention (GQA) |
| Parametros totales | 74.016.256 (~74 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible de forma explicita; los pesos se publican en BF16 y son convertibles a GGUF (no se documenta en la model card) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | Safetensors (repo de 0,3 GB, framework PyTorch + Transformers) |

Datos adicionales de la model card: tokenizador GPT-2, precision BF16, libreria Transformers, pipeline de text-generation. El dataset de entrenamiento declarado es GODELEV/BetterDataset-2M.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con atencion de consulta agrupada (GQA), una tecnica que reduce el numero de cabezas de key/value respecto a las cabezas de query, disminuyendo la memoria del cache KV durante la inferencia sin cambiar el numero total de parametros. El tokenizador es el de GPT-2 (vocabulario BPE de aproximadamente 50.257 tokens), lo que facilita la interoperabilidad con tooling existente.

V1.1 es una continuacion del entrenamiento de Archaea-74M sobre el dataset GODELEV/BetterDataset-2M, no un entrenamiento desde cero. La model card indica que el objetivo era mejorar la comprension del lenguaje y el conocimiento sin alterar la arquitectura subyacente. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste por instrucciones. Tampoco se describen innovaciones como decodificacion especulativa o atencion lineal.

Un detalle relevante de la model card: el autor documenta que un proyecto posterior, denominado Exp-1, revelo un bug en su implementacion de Transformer que habia afectado a varios proyectos experimentales. No se especifica si Archaea-74M-V1.1 incorpora esa correccion, aunque por cronologia el modelo precede a ese hallazgo.

## Capacidades

- Generacion de texto autoregresiva y completado de prompts en ingles, con estructura gramatical coherente para su escala.
- Comprension lectora basica y respuesta a preguntas factuales de dominio cientifico y de sentido comun a nivel introductorio (segun los resultados de SciQ, OpenBookQA y PIQA).
- Evaluacion de plausibilidad de continuaciones (SWAG, HellaSwag) y juicios gramaticales (BLiMP).
- Razonamiento de sentido comun de un solo paso (COPA, WinoGrande) con rendimiento cercano o ligeramente superior al azar.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de modo agente, razonamiento multi-paso estructurado ni etiquetas think.
- No se documentan capacidades de vision, audio ni multimodalidad.
- Capacidades multilingues: solo ingles declarado.
- Licencia MIT, que permite uso comercial, modificacion y redistribucion con atribucion.

## Casos de uso

- Experimentacion educativa con transformers: el modelo permite estudiar el ciclo completo de entrenamiento (tokenizacion, GQA, evaluacion con LM Evaluation Harness) en una unica GPU consumer, algo inviable con modelos de miles de millones de parametros.
- Prototipado de pipelines de generacion de texto: sirve como sustituto ligero en pruebas unitarias y de integracion de codigo que luego se ejecutara contra modelos mayores, con coste de inferencia minimo.
- Completado de texto en aplicaciones de baja latencia: con 74 M de parametros y contexto de 1024 tokens, la generacion es viable en CPU, adecuado para autocompletado sencillo o generacion de plantillas en ingles.
- Evaluacion comparativa de cuantizacion: su tamano permite convertir pesos a distintos formatos y medir el impacto de la cuantizacion sobre perplejidad y benchmarks con equipos modestos.
- Investigacion sobre escalado de datos: el dataset BetterDataset-2M y la comparacion V1.0 frente a V1.1 ofrecen una referencia para estudiar como el entrenamiento adicional afecta a tareas de conocimiento (SciQ +10,50 puntos) frente a tareas de sentido comun (PIQA +0,71).
- Base para ajuste fino de tareas acotadas: dado su licencia MIT y su formato estandar en Transformers, es un punto de partida para fine-tuning en clasificacion o generacion de dominio restringido en ingles.
- Docencia e informes tecnicos: como ejemplo documentado de un SLM entrenado desde cero, con model card que detalla el proceso y sus errores, es material util para ensenar metodologia de evaluacion.

## Benchmarks y rendimiento

Evaluado con EleutherAI LM Evaluation Harness en configuracion 0-shot, segun la model card.

| Benchmark | Metrica | Archaea-74M | Archaea-74M-V1.1 | Ganancia |
|---|---|---|---|---|
| BLiMP | acc | 74,91% | 76,45% | +1,54 |
| SciQ | acc_norm | 57,70% | 68,20% | +10,50 |
| PIQA | acc_norm | 58,54% | 59,25% | +0,71 |
| SWAG | acc_norm | 41,98% | 43,32% | +1,34 |
| ARC-Easy | acc_norm | 39,06% | 41,71% | +2,65 |
| OpenBookQA | acc_norm | 26,00% | 30,60% | +4,60 |
| ARC-Challenge | acc_norm | 22,70% | 24,23% | +1,53 |

Resultados V1.1 sin comparativa con version anterior:

| Benchmark | Metrica | Score |
|---|---|---|
| BLiMP | acc | 76,45% |
| SciQ | acc_norm | 68,20% |
| PIQA | acc_norm | 59,25% |
| COPA | acc | 55,00% |
| WinoGrande | acc | 51,78% |
| BoolQ | acc | 47,74% |
| TruthfulQA MC2 | acc | 46,14% |
| SWAG | acc_norm | 43,32% |
| ARC-Easy | acc_norm | 41,71% |
| OpenBookQA | acc_norm | 30,60% |
| HellaSwag | acc_norm | 27,05% |
| RACE | acc | 25,36% |
| ARC-Challenge | acc_norm | 24,23% |
| MMLU | acc | 23,31% |
| CommonsenseQA | acc | 19,4% (dato truncado en la ficha original) |

Interpretacion tecnica: los valores de MMLU (23,31%), HellaSwag (27,05%) y CommonsenseQA (~19,4%) estan proximos o por debajo del azar en tareas de opcion multiple, lo que indica que el modelo retiene conocimiento superficial y no ha desarrollado razonamiento complejo. BLiMP (76,45%) es el unico resultado claramente por encima de la linea base esperable, coherente con un modelo que ha aprendido sintaxis pero no semantica profunda. No se han publicado resultados de benchmarks en la informacion disponible para compara con otros modelos de su categoria.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,30 GB en BF16 (2 bytes por parametro x 74 M), mas el cache KV y el overhead del runtime; en la practica, alrededor de 0,5-1 GB por instancia.
- En FP16/BF16 cabe en cualquier GPU consumer con 4 GB o mas; no requiere GPU dedicada.
- Inferencia en CPU viable: con 74 M de parametros, un procesador moderno puede generar texto a velocidad interactiva para secuencias cortas, aunque no se publican cifras de latencia ni throughput.
- GPUs recomendadas: ninguna en particular; funcionaria en RTX 3090/4090, A100 u H100 sin aprovechar mas que una fraccion minima de su capacidad, por lo que no son necesarias. GPUs de entrada (GTX 1650, RTX 3050) o incluso aceleradores integrados son suficientes.
- Opciones de despliegue: PyTorch + Transformers (framework declarado); vLLM, llama.cpp, Ollama y TGI son tecnicamente compatibles con pesos de tipo Llama/transformer decoder-only, pero no se documenta su uso ni la disponibilidad de conversiones GGUF en la informacion proporcionada.
- Latencia y throughput estimados: no disponible (no se publican mediciones).
- La ventana de 1024 tokens limita el tamano del cache KV, por lo que el margen de memoria adicional es despreciable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Archaea-74M-V1.1 | ~74 M | 1024 | MMLU 23,31%; HellaSwag 27,05%; SciQ 68,20% | MIT | Hugging Face, 0 descargas |
| GPT-2 small | 124 M | 1024 | MMLU ~23-24% en evaluaciones 0-shot de terceros (no figura en la informacion proporcionada) | MIT | Ampliamente disponible |
| SmolLM-135M | 135 M | 8192 | No disponible en la informacion proporcionada | Apache 2.0 | Ampliamente disponible |
| Qwen2.5-0.5B | ~500 M | 32768 | No disponible en la informacion proporcionada | Apache 2.0 (variantes) | Ampliamente disponible |

Nota: los datos de los modelos comparativos no provienen de la informacion proporcionada en esta busqueda y se listan solo como referencia de categoria; la unica comparativa con datos verificados es Archaea-74M frente a Archaea-74M-V1.1.

## Limitaciones y advertencias

- Escala muy reducida: con 74 M de parametros, los resultados en MMLU (23,31%), HellaSwag (27,05%) y CommonsenseQA (~19,4%) indican rendimiento cercano al azar en tareas de conocimiento y sentido comun; no es apto para tareas factuales que requieran precision.
- Riesgo alto de alucinacion: no se documenta ajuste por instrucciones ni alineacion (RLHF/DPO no mencionados), y TruthfulQA MC2 se sitúa en 46,14%, lo que descarta su uso en aplicaciones donde la veracidad sea critica sin verificacion posterior.
- Contexto limitado a 1024 tokens: impide tareas de resumen largo, RAG con muchos fragmentos o conversaciones extensas.
- Solo ingles: no hay soporte multilingue declarado; cualquier uso en castellano producira resultados degradados.
- Entrenamiento mayormente indocumentado: no se publican el numero de tokens, la composicion del dataset BetterDataset-2M ni los detalles del regimen de entrenamiento, lo que dificulta evaluar sesgos por procedencia de datos.
- Sesgos conocidos: no se documentan evaluaciones de sesgo ni de toxicidad en la model card; no disponible.
- Licencia MIT: permite uso comercial sin restricciones, con la obligacion de incluir el aviso de copyright y la licencia.
- Estado de adopcion: 0 descargas y 0 likes en el Hub, sin comunidad de usuarios ni garantia de mantenimiento.
- Caveat de calidad de documentacion: la model card es informal y contiene afirmaciones no verificables; se recomienda tratar los benchmarks como resultados autoinformados.
- No se especifica si V1.1 incorpora la correccion del bug de implementacion del transformer detectado en un proyecto posterior del mismo autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/GODELEV__Archaea-74M-V1.1
- Model ID citado en la model card: GODELEV/Archaea-74M-V1.1
- Dataset: GODELEV/BetterDataset-2M (referenciado en tags y model card; no se aporta URL directa en la informacion disponible)
- EleutherAI LM Evaluation Harness: herramienta de evaluacion citada en la model card
- No se han encontrado en la busqueda otros enlaces a papers, blogs, repositorios o demos.
