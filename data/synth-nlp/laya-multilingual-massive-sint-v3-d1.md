# Synth-NLP/laya-multilingual-massive-sint-v3-D1

## Resumen

Laya multilingual massive sint v3 D1 es un ajuste fino del checkpoint multilingue de Laya, un modelo desarrollado por Convai Innovations, especializado en clasificacion de intenciones (intent classification) en portugues de Brasil. El modelo ha sido entrenado por Synth-NLP como parte de un experimento de investigacion que compara el uso de datos sinteticos generados mediante una pipeline agentica frente a datos reales, utilizando para ello el conjunto de datos MASSIVE en su variante portuguesa.

El modelo resuelve una tarea concreta: dado un enunciado en portugues, seleccionar la intencion correcta entre un conjunto de opciones predefinidas. Se trata de un modelo de clasificacion de texto con 321.908.998 parametros totales, derivado del modelo base convaiinnovations/laya, y entrenado con una combinacion de datos reales y sinteticos procedentes de 30 vistas y 30 escenarios nuevos del dataset MASSIVE.

Es relevante en el contexto de la investigacion sobre generacion de datos sinteticos para tareas de comprension del lenguaje natural, ya que proporciona una comparacion controlada entre un brazo entrenado con datos sinteticos (D1) y un brazo de referencia entrenado con datos reales. El modelo se distribuye bajo licencia Apache 2.0 y esta marcado por el autor como modelo de investigacion con resultados en curso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Laya; se desconoce la arquitectura interna concreta) |
| Parametros totales | 321.908.998 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Portugues (pt, pt-br) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Libreria | laya |
| Tamano del repositorio | 2.0 GB |
| Modelo base | convaiinnovations/laya |
| Datasets de entrenamiento | Synth-NLP/massive-pt-br-sintetico-v3, Synth-NLP/massive-pt-br-avaliacao |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Laya mas alla de que se trata de un checkpoint multilingue. El modelo se ha ajustado mediante la libreria `laya` (version 0.4.14) con la funcion `laya.train.finetune`, utilizando 4 epocas, un lote efectivo de 64, el objetivo `rlcd`, semilla 0 y la opcion adicional `shuffle_options=("choice",)`. El ajuste se realiza sobre la tarea de eleccion de intencion, en la que el modelo debe seleccionar una opcion entre varias candidatas presentadas en formato estructurado.

Los datos de entrenamiento proceden del fichero `train_laya_D1_v3.jsonl` del dataset Synth-NLP/massive-pt-br-sintetico-v3 (carpeta `treino_laya/`), e incluyen entrenamiento real mas datos sinteticos de 30 vistas y 30 escenarios nuevos. Los datos sinteticos fueron generados con Gemma 4 12B y Qwen3.5-9B, e incorporan frases derivadas del dataset MASSIVE (Amazon, CC BY 4.0). El modelo forma parte de un experimento comparativo cuyo brazo de referencia real es Synth-NLP/laya-multilingual-massive-real. No se especifica en la informacion disponible si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion de intenciones en portugues de Brasil: selecciona la intencion correcta entre un conjunto de opciones candidatas proporcionadas en la consulta.
- Formato de salida estructurado: devuelve la respuesta en el campo `answers.intent.choice` de la estructura de prediccion.
- Manejo de opciones dinamicas: el conjunto de intenciones candidatas se pasa en tiempo de inferencia mediante el campo `criteria`, lo que permite adaptar el modelo a distintos dominios sin reentrenamiento.
- Evaluacion con opciones aleatorias: el modelo fue validado con 20 opciones sorteadas entre las intenciones del conjunto, lo que indica capacidad de discriminacion entre clases.
- Generalizacion a escenarios no vistos: obtiene un 0,760 de accuracy en el conjunto `nao_vistas`, reservado y nunca usado en la generacion de datos.
- Capacidad multilingue limitada: aunque el checkpoint base es multilingue, el ajuste y la evaluacion se han realizado exclusivamente en portugues.
- No se dispone de informacion sobre soporte de tool calling, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Clasificacion de intenciones en asistentes conversacionales en portugues: el modelo recibe el enunciado del usuario junto con un conjunto de intenciones candidatas y devuelve la mas probable, lo que permite enrutar la conversacion hacia el flujo adecuado en un asistente de voz o chat.
- Enrutamiento de consultas en sistemas de atencion al cliente: dado un mensaje de un usuario lusohablante, el modelo selecciona entre categorias como "consultar clima", "consultar agenda" o "ligar luz", facilitando la derivacion automatica al departamento o servicio correspondiente.
- Investigacion sobre datos sinteticos: el modelo sirve como brazo experimental D1 para comparar el rendimiento de un ajuste entrenado con datos sinteticos frente al brazo de referencia con datos reales, en el marco de estudios sobre calidad de datos generados por pipelines agenticas.
- Evaluacion de pipelines de generacion de datos: al proporcionar resultados de accuracy y macro-F1 en conjuntos `vistas` y `nao_vistas`, el modelo permite medir la transferibilidad de los datos sinteticos a escenarios no contemplados durante la generacion.
- Prototipado rapido de clasificadores de intencion en portugues: al aceptar opciones dinamicas en la consulta, un equipo puede probar nuevas taxonomias de intenciones sin reentrenar el modelo, utilizando el checkpoint como base para validar el diseno de la taxonomia.
- Clasificacion de comandos en sistemas de domotica o asistentes de hogar: el modelo puede integrarse en un pipeline que reciba comandos de voz transcritos en portugues y determine la accion solicitada entre un conjunto cerrado de opciones.
- Benchmark de referencia en publicaciones academicas: el modelo y sus resultados documentados (accuracy 0,898 en `vistas` y 0,760 en `nao_vistas`) pueden citarse como referencia en trabajos que comparen tecnicas de aumento de datos sinteticos para clasificacion de intenciones.

## Benchmarks y rendimiento

Los resultados se han obtenido sobre el conjunto de validacion Synth-NLP/massive-pt-br-avaliacao, con 20 opciones sorteadas entre las intenciones del conjunto, promediando las semillas 0, 1 y 2. El azar se situa en 0,050. El conjunto `nao_vistas` corresponde a escenarios reservados que nunca se usaron en la generacion de datos sinteticos.

| Conjunto | Accuracy | Macro-F1 |
|---|---:|---:|
| `vistas` (D1 sintetico) | 0,898 | 0,866 |
| `nao_vistas` (D1 sintetico) | 0,760 | 0,714 |
| `vistas` (referencia real) | 0,889 | No disponible |
| `nao_vistas` (referencia real) | 0,728 | No disponible |

El brazo sintetico D1 supera ligeramente al brazo de referencia real tanto en `vistas` (0,898 frente a 0,889) como en `nao_vistas` (0,760 frente a 0,728). No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible, ya que el modelo esta especializado en clasificacion de intenciones y no en tareas generativas generales.

## Requisitos de hardware

- VRAM estimada para inferencia: con 321,9 millones de parametros, el modelo en precision completa (fp32) requiere aproximadamente 1,3 GB solo para los pesos; en fp16 alrededor de 0,65 GB, y en cuantizacion de 8 bits unos 0,33 GB. El repositorio ocupa 2,0 GB, lo que sugiere pesos en fp32 o similar.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente. Una RTX 3060 de 12 GB, RTX 4060, RTX 4090 o superior pueden ejecutar el modelo con holgura. Tambien es viable en GPUs de datacenter como A100 o H100, aunque sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: la libreria `laya` es el mecanismo de carga documentado por el autor (`laya.load(...)`). No se dispone de informacion sobre compatibilidad con vLLM, llama.cpp, Ollama o TGI. Dado el formato safetensors, seria posible cargarlo con transformers si la arquitectura subyacente es compatible, pero este extremo no esta confirmado en la informacion disponible.
- Latencia y throughput estimados: no disponibles. Para un modelo de 322 millones de parametros en una GPU moderna, se espera una latencia de milisegundos por peticion y un throughput alto en lote, pero no se han publicado mediciones concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Accuracy (vistas) |
|---|---|---:|---|---|---|
| Synth-NLP/laya-multilingual-massive-sint-v3-D1 | 321,9 M | No disponible | Clasificacion de intenciones (pt-br) | Apache 2.0 | 0,898 |
| Synth-NLP/laya-multilingual-massive-real | No disponible | No disponible | Clasificacion de intenciones (pt-br) | Apache 2.0 (presumible) | 0,889 |
| convaiinnovations/laya (base) | No disponible | No disponible | Modelo multilingue general | No disponible | No evaluado en esta tarea |

La comparacion principal es con el brazo de referencia real del mismo experimento, que utiliza el mismo modelo base y configuracion de entrenamiento pero datos reales en lugar de sinteticos. El modelo D1 obtiene una ventaja de 0,009 en accuracy sobre `vistas` y de 0,032 sobre `nao_vistas`. No se dispone de informacion sobre otros modelos comparables de clasificacion de intenciones en portugues dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: el autor lo marca explicitamente como "modelo de pesquisa, resultado em andamento" y el repositorio figura como privado, lo que desaconseja su uso en produccion sin validacion adicional.
- Especializacion estrecha: solo realiza clasificacion de intenciones en portugues de Brasil; no es un modelo generativo general y no debe emplearse para tareas de generacion de texto, codigo o razonamiento abierto.
- Riesgo de sesgo en los datos sinteticos: al haberse entrenado con datos generados por Gemma 4 12B y Qwen3.5-9B, el modelo puede heredar sesgos de esos generadores, especialmente en la formulacion de las frases sinteticas.
- Riesgo de sobreajuste a la taxonomia de MASSIVE: las intenciones evaluadas provienen del dataset MASSIVE y de sus escenarios derivados; el rendimiento en taxonomias completamente distintas no esta validado.
- Limitacion idiomatica: aunque el checkpoint base es multilingue, el ajuste fino y la evaluacion se limitan al portugues; el rendimiento en otros idiomas no esta documentado.
- Dependencia de la libreria `laya`: el uso documentado requiere la libreria `laya` version 0.4.14 o compatible, lo que puede limitar la portabilidad a otros ecosistemas de inferencia.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los datos derivados de MASSIVE estan sujetos a CC BY 4.0 con atribucion a Amazon.com, Inc. o afiliadas, requisito que debe respetarse en cualquier redistribucion.
- Sin datos de benchmarks generativos: no se han publicado resultados en MMLU, HumanEval, GSM8K ni similares, por lo que no es posible comparar su rendimiento general con modelos de proposito general.
- Ausencia de informacion sobre cuantizacion y contexto: no se documentan la longitud de contexto soportada ni los formatos de cuantizacion probados, lo que dificulta planificar despliegues con requisitos estrictos de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synth-NLP/laya-multilingual-massive-sint-v3-D1
- Modelo base Laya: https://huggingface.co/convaiinnovations/laya
- Brazo de referencia real: https://huggingface.co/Synth-NLP/laya-multilingual-massive-real
- Dataset de entrenamiento: https://huggingface.co/datasets/Synth-NLP/massive-pt-br-sintetico-v3
- Dataset de evaluacion: https://huggingface.co/datasets/Synth-NLP/massive-pt-br-avaliacao
- Paper de MASSIVE: https://arxiv.org/abs/2204.08582
