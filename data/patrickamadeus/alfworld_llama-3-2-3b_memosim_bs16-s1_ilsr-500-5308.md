# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.500.5308

## Resumen

`alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.500.5308` es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` orientado a la resolucion de tareas de agente en entornos de texto, concretamente el benchmark ALFWorld (tareas domesticas de TextWorld). Lo publica el usuario de Hugging Face `patrickamadeus` como parte de una linea de experimentos que combina datos expertos con datos de reflexion generados por un modelo mayor (Qwen3.8-27B-FP8) y filtrados por el propio modelo base. El checkpoint liberado corresponde al paso 500 de un schedule de 5.308 pasos, es decir, un 0,19 de epoca sobre 42.461 filas: es una instantanea intermedia, no un modelo terminado.

La relevancia del artefacto es metodologica mas que de producto: documenta de forma muy explicita en el nombre del repositorio la receta de entrenamiento (benchmark, modelo base, variante de memoria/simulacion, tamano de batch, etapas y pasos), lo que facilita la reproducibilidad de experimentos de ajuste fino para agentes. No es un modelo de proposito general ni un asistente conversacional; es un modelo de investigacion para evaluar politicas de agente en ALFWorld.

Arquitectonicamente hereda integramente Llama 3.2 3B Instruct (transformer decoder-only denso, 3.606.752.256 parametros, contexto nativo de 131.072 tokens en la familia Llama 3.2), aunque el entrenamiento se realizo con longitud maxima de 4.096 tokens. La licencia es la Llama 3.2 Community License, con las restricciones habituales de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens en la familia base; entrenado con max length 4.096 |
| Tipos de cuantizacion | no disponible en el repo (pesos en safetensors, probablemente bf16); compatible con cuantizacion posterior a 8 y 4 bits via herramientas estandar |
| Idiomas soportados | no disponible (el modelo base Llama 3.2 soporta oficialmente ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes; el ajuste fino se realiza sobre tareas en ingles) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repo | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Etapa de entrenamiento | ILSR, paso 500 de 5.308 (0,19 epocas) |
| Batch efectivo | 16 filas por paso |
| Datos de la etapa 1 | 21.335 filas expertas (osunlp/early-experience alfworld/expert_sft.jsonl) + 21.126 filas de reflexion generadas por Qwen3.8-27B-FP8 y filtradas con el modelo base |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (no LoRA) de Llama-3.2-3B-Instruct mediante LlamaFactory SFT, con learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precision bf16, optimizador paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 0. Un paso equivale a una actualizacion del optimizador sobre 16 filas efectivas. El checkpoint publicado corresponde al paso 500 de un schedule de 5.308 pasos; el nombre indica explicitamente que los pesos son una instantanea a mitad de schedule, no el resultado final.

La innovacion metodologica esta en la composicion del dataset de la etapa 1 (ILSR): se mezclan y barajan 21.335 filas expertas procedentes del conjunto `osunlp/early-experience` (archivo `alfworld/expert_sft.jsonl`) con 21.126 filas de reflexion escritas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y de sus resultados simulados con MemoSim (r2), posteriormente filtradas con el modelo base. El objetivo es inyectar trazas de razonamiento y correccion de errores propias del modelo que se entrena, en lugar de depender solo de demostraciones expertas externas. No se documenta uso de RLHF ni DPO; el entrenamiento es SFT supervisado puro.

## Capacidades

- Generacion de texto y razonamiento en formato instruct heredado de Llama-3.2-3B-Instruct.
- Resolucion de tareas de agente en entornos de texto tipo ALFWorld: navegacion por habitaciones, manipulacion de objetos, cadenas de acciones con comandos discretos.
- Razonamiento multi-paso con planificacion implicita a partir de observaciones del entorno.
- Reflexion y autocorreccion: el dataset incluye filas de reflexion, por lo que el modelo ha visto ejemplos de replanteamiento tras acciones fallidas.
- Soporte de tool calling y function calling: heredado del modelo base, aunque no se valida en la model card para este checkpoint.
- Capacidades multilingues: las del modelo base, sin garantia de calidad tras el ajuste fino, que se realiza sobre tareas en ingles.
- Capacidades especiales: no se documenta modo thinking explicito ni vision ni audio; el modelo base Llama 3.2 3B es solo texto.

## Casos de uso

- Investigacion en agentes de texto: usar el checkpoint como politica de referencia en ALFWorld para comparar variantes de entrenamiento (MemoSim frente a otras tecnicas) con el mismo protocolo de evaluacion de 128 episodios y semillas 1000+.
- Reproduccion de experimentos de ajuste fino: el nombre del repositorio codifica benchmark, modelo, ARM, batch, etapas y pasos, lo que permite reconstruir la receta y comparar instantaneas intermedias del mismo schedule.
- Generacion de datos sinteticos de reflexion: el modelo puede emplearse para producir alternativas y trayectorias que luego se filtren y se reutilicen en entrenamientos posteriores, replicando el pipeline descrito en la model card.
- Evaluacion de tecnicas de memoria y simulacion: al estar etiquetado como MemoSim, sirve para medir el impacto de la simulacion de resultados en la tasa de exito de tareas domesticas.
- Prototipado de asistentes de instrucciones paso a paso en dominios acotados: con contexto de 4.096 tokens de entrenamiento, encaja en flujos donde el estado del entorno cabe en una ventana corta y las acciones son discretas.
- Baseline ligero para comparativas de agentes: con 3,6 mil millones de parametros se puede desplegar en una sola GPU consumer para iterar rapido antes de escalar a modelos mayores.
- Analisis de robustez ante fallos: utiles las filas de reflexion para estudiar como el modelo recupera tras acciones invalidas en entornos TextWorld.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| ALFWorld (split seen) | Tasa de exito | 83,6 | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4, pesos en la actualizacion 500 de 5.308 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de proposito general para este checkpoint. El unico dato de rendimiento es la tasa de exito en ALFWorld citada arriba.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; con 8.192 tokens de contexto conviene reservar 10-12 GB.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 4 GB de pesos; en 4 bits, alrededor de 2,2 GB.
- GPU recomendadas: A100 40 GB u H100 para evaluaciones por lotes con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia comoda en bf16.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB y superiores, especialmente con cuantizacion a 8 o 4 bits.
- Opciones de despliegue: vLLM y TGI para serving con batching; llama.cpp y Ollama para cuantizaciones GGUF; transformers con `AutoModelForCausalLM` para scripts de evaluacion; el formato nativo es safetensors, por lo que requiere conversion para llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim (este) | 3,6 B | 4.096 en entrenamiento (131.072 nativo) | 83,6 % exito (128 episodios, seen) | Llama 3.2 | Hugging Face, 37 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 131.072 | no disponible para ALFWorld en esta ficha | Llama 3.2 | Hugging Face, ampliamente usado |
| Modelos de agente ALFWorld de la linea osunlp/early-experience | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos comparativos de otros checkpoints de la misma familia (otras variantes MemoSim, otros pasos del mismo schedule) ni de alternativas publicas con evaluacion ALFWorld en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 500 de 5.308, es decir, 0,19 epocas; no es un modelo convergido y su comportamiento puede degradarse fuera del dominio de ALFWorld.
- Especializacion estrecha: entrenado exclusivamente con tareas domesticas de ALFWorld en ingles; el rendimiento en conversacion general, codigo o matematicas no esta validado y probablemente sea inferior al del modelo base.
- Riesgo de alucinacion: como todo modelo de 3 B, puede inventar comandos, objetos o estados del entorno; en tareas de agente un comando invalido rompe la trayectoria.
- Sesgos: no se documenta ninguna evaluacion de sesgos; hereda los del corpus de Llama 3.2 y los del dataset de reflexion generado por Qwen3.8-27B-FP8.
- Limitacion de contexto practica: aunque la arquitectura soporta 131.072 tokens, el entrenamiento se hizo con 4.096; no se garantiza calidad mas alla de esa longitud.
- Restricciones de licencia: Llama 3.2 Community License, con obligaciones de atribucion ("Built with Llama"), limite de 700 millones de usuarios mensuales para uso comercial sin licencia adicional y restricciones de uso aceptable de Meta.
- Filtrado de datos dependiente del modelo base: las filas de reflexion se filtraron con el propio modelo, lo que puede introducir sesgo de confirmacion en el dataset.
- Reproducibilidad: la model card no incluye el hash del dataset final ni los scripts de filtrado, solo la descripcion del pipeline.
- Sin pipeline declarado en Hugging Face ni datos de idiomas; conviene validar el tokenizer y el chat template antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de filas expertas: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Repositorio de LlamaFactory (herramienta de entrenamiento citada): https://github.com/hiyouga/LLaMA-Factory
- Entorno ALFWorld: https://github.com/alfworld/alfworld
- No se han encontrado en la busqueda web papers, blogs ni demos adicionales asociados a este checkpoint concreto.
