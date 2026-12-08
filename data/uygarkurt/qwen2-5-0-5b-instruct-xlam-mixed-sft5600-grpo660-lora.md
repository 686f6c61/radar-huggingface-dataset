# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-grpo660-lora

## Resumen

El modelo `uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-grpo660-lora` es un adaptador LoRA entrenado sobre el modelo base Qwen2.5-0.5B-Instruct de Alibaba Qwen. Lo desarrolla Uygar Kurt como parte de su proyecto Post-Training Lab, y su objetivo concreto es especializar un modelo pequeno (0,5 mil millones de parametros) en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes para la consulta del usuario.

El entrenamiento combina dos fases: primero un ajuste supervisado (SFT) de 5.600 actualizaciones sobre el dataset `uygarkurt/xlam-tool-calling-mixed`, y despues 660 actualizaciones de Group Relative Policy Optimization (GRPO) que parten del adaptador SFT resultante. Este segundo paso busca mejorar el comportamiento en llamadas a funciones y, muy especialmente, la tasa de irrelevancia correcta (es decir, que el modelo no invente tool calls cuando no procede).

La relevancia del modelo es metodologica mas que de rendimiento bruto: demuestra que es posible especializar un modelo de 0,5B en una tarea concreta de agentes en apenas 1,3 horas de entrenamiento en una GPU de consumo, con ganancias medibles en BFCL single-turn function calling (de 53,04 % a 55,38 %) y en la tasa de irrelevancia correcta (de 49,46 % a 55,26 %). Es un adaptador ligero (repo de 0,0 GB, pesos LoRA en safetensors) que debe cargarse sobre el Qwen2.5-0.5B-Instruct original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5 mil millones (modelo base); adaptador LoRA de rango no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite cuantizacion estandar de Qwen2.5) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 0,5B parametros. El entrenamiento se realizo en dos etapas encadenadas: 5.600 actualizaciones de SFT (0,9 horas) seguidas de 660 actualizaciones de GRPO (0,4 horas) que continuan desde el adaptador SFT, sumando 1,3 horas de bucle de entrenamiento en total (sin contar carga de modelo, preparacion de datos ni evaluacion externa). El dataset utilizado en ambas fases es `uygarkurt/xlam-tool-calling-mixed`, orientado a tool calling estructurado y a la abstenccion ante herramientas irrelevantes.

La innovacion tecnica principal es el uso de GRPO como refinamiento posterior al SFT para mejorar el comportamiento de abstenccion: mientras el SFT inicial obtiene un 49,46 % en la metrica de irrelevancia, el adaptador tras GRPO sube al 55,26 %, manteniendo practicamente intactas las capacidades generales (MMLU pasa de 39,42 % a 39,34 %, MATH-500 de 18,00 % a 18,80 %, IFEval de 31,24 % a 32,16 %). El autor documenta la metodologia en el paper "Post-Training on the Clock: Specializing a Small Language Model on a Consumer GPU".

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: emision de llamadas a funciones en formato estructurado (exact tool-call accuracy del 77,87 % en el holdout xLAM ETC).
- Abstenccion ante herramientas irrelevantes: capacidad reforzada via GRPO para no emitir llamadas cuando las herramientas ofrecidas no aplican (55,26 % en la metrica de irrelevancia).
- Precisión en nombres de funcion: 97,11 % en xLAM FNA (function-name accuracy).
- Razonamiento basico y matematicas elementales: MMLU 39,34 %, MATH-500 18,80 %.
- Seguimiento de instrucciones: IFEval prompt-level strict 32,16 %.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio, thinking mode ni agentes multi-paso mas alla del tool calling de un turno.

## Casos de uso

- Prototipado de agentes con tool calling en entornos con GPU de consumo: el adaptador permite experimentar con llamadas a funciones estructuradas en una RTX 4090 o similar, cargando el base Qwen2.5-0.5B-Instruct en cuantizacion de 4 bits y el adaptador LoRA encima, con un coste de VRAM muy bajo.
- Investigacion sobre abstenccion en agentes: util para estudiar como un modelo pequeno aprende a no invocar herramientas cuando la consulta no es relevante, gracias a la mejora medida con GRPO (49,46 % a 55,26 % en irrelevancia).
- Enrutamiento ligero de intenciones en pipelines: el modelo puede clasificar si una consulta requiere una herramienta y emitir la llamada correspondiente, actuando como primera capa antes de un modelo mayor, con latencia muy baja por su tamano de 0,5B.
- Educacion y docencia sobre post-entrenamiento: sirve como ejemplo reproducible de pipeline SFT + GRPO documentado en Post-Training Lab, con tiempos de entrenamiento de 1,3 horas en una GPU de consumo.
- Pruebas de integracion de PEFT y transformers: el adaptador es un caso de prueba realista para validar flujos de carga de LoRA sobre modelos base Qwen2.5 en entornos de CI.
- Baseline para comparativas de tool calling en modelos pequenos: sus metricas xLAM ETC/FNA y BFCL single-turn FC permiten comparar tecnicas de post-entrenamiento en el rango de 0,5B.
- Generacion de texto conversacional en ingles de bajo coste: para tareas simples donde no se requiere razonamiento avanzado y se prioriza el despliegue en CPU o GPU modesta.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes; la primera fila es el adaptador SFT inicial y la segunda el adaptador final SFT + GRPO):

| Checkpoint | Paso | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance | Tiempo (h) |
|---|---|---|---|---|---|---|---|---|---|---|
| SFT inicial | SFT 5.600 | 39,42 % | 18,00 % | 31,24 % | 77,61 % | 97,46 % | 53,04 % | 83,33 % | 49,46 % | 0,9 |
| SFT + GRPO (este adaptador) | GRPO 660 | 39,34 % | 18,80 % | 32,16 % | 77,87 % | 97,11 % | 55,38 % | 83,33 % | 55,26 % | 1,3 |

Notas: xLAM ETC es exact tool-call accuracy y xLAM FNA es function-name accuracy, evaluados sobre el holdout calls-only con 2.287 ejemplos evaluados y 700 omitidos. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3 single-turn function calling; Relevance e Irrelevance corresponden a los subconjuntos de relevancia seleccionados. IFEval usa prompt-level strict accuracy. Las evaluaciones xLAM usan scripts propios de Post-Training Lab.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamano de 0,5B; en fp16 el base ocupa aproximadamente 1 GB de pesos, y en cuantizacion de 4 bits alrededor de 0,3-0,5 GB, mas el overhead de activaciones y del adaptador LoRA.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien cabe en GPUs de gama baja e incluso en CPU para inferencia en lotes pequenos.
- Cabe en GPU consumer: si, con amplio margen; el entrenamiento reportado se realizo en una GPU de consumo segun el titulo del paper del autor.
- Opciones de despliegue: transformers + peft (carga del adaptador sobre el base), llama.cpp/Ollama tras fusionar el adaptador con el base, vLLM con soporte LoRA (multi-LoRA), y TGI con adaptadores PEFT.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia muy baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen2.5-0.5B-Instruct) | 0,5B | no disponible | Especializado (BFCL single-turn FC 55,38 %) | no disponible | Hugging Face, 41 descargas |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | no disponible | Generico, sin especializacion | Apache 2.0 (segun el modelo base) | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct | 1,5B | no disponible | Generico | Apache 2.0 (segun el modelo base) | Hugging Face |
| xLAM-1B (Salesforce) | 1B | no disponible | Especializado en function calling | no disponible en esta ficha | Hugging Face |

La comparativa se limita a familias conocidas de modelos pequenos orientados a tool calling; no se dispone de resultados de benchmarks cruzados en la informacion proporcionada para establecer una comparacion numerica directa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que contactar con el autor o revisar el repositorio antes de usarlo en produccion.
- Solo ingles: la model card declara unicamente `en` como idioma soportado; el rendimiento en castellano no esta evaluado y probablemente sea deficiente.
- Riesgo de alucinacion: como todo modelo de 0,5B, la calidad de razonamiento es limitada (MMLU 39,34 %, MATH-500 18,80 %), lo que aumenta el riesgo de llamadas a herramientas mal formadas o de texto incorrecto en tareas complejas.
- Tasa de irrelevancia correcta del 55,26 %: aun con GRPO, el modelo falla en abstenerse en casi la mitad de los casos de herramientas irrelevantes, por lo que no es fiable como unico filtro de seguridad en agentes.
- Capacidad de agente limitada: el entrenamiento se centra en tool calling de un solo turno; no se documenta razonamiento multi-paso ni planificacion.
- Dependencia del base: el adaptador no es autonomo; requiere cargar Qwen2.5-0.5B-Instruct, y su comportamiento esta acotado por las capacidades del base.
- Metricas de evaluacion especificas del estudio: BFCL y xLAM se agregan con scripts propios del autor, por lo que no son directamente comparables con cifras publicadas de otros modelos sin revisar la metodologia.
- Repo de 0,0 GB y 41 descargas: ecosistema muy pequeno, sin validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-grpo660-lora
- Adaptador SFT previo: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Paper: https://doi.org/10.21203/rs.3.rs-11540864/v1
