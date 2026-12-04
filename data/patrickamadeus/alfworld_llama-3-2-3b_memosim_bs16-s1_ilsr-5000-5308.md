# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.5000.5308

## Resumen

alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.5000.5308 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus, orientado a la resolucion de tareas de agente en entornos de texto. El modelo esta especializado en ALFWorld, un benchmark de tareas domesticas de TextWorld en el que el agente debe interpretar instrucciones en lenguaje natural y ejecutar secuencias de acciones sobre objetos y receptaculos. Se trata, por tanto, de un modelo de investigacion para agentes embodied simulados, no de un modelo de proposito general.

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso de 3.606.752.256 parametros (segun los pesos safetensors publicados), con la licencia Llama 3.2 heredada. El ajuste se realizo con LlamaFactory en modalidad SFT de ajuste completo, learning rate 1e-5, schedule coseno con 3% de warmup, bf16, AdamW 8-bit paginado y longitud maxima de 4.096 tokens. El nombre del repositorio codifica la receta: benchmark alfworld, brazo MemoSim, batch efectivo de 16 filas por paso y una unica etapa ILSR con snapshot en el paso 5.000 de un schedule de 5.308.

Su relevancia es acotada pero clara para quien investiga agentes: el autor reporta un 89,1% de exito en 128 episodios del split seen de ALFWorld, una cifra alta para un modelo de 3B, obtenida combinando filas expertas con filas de reflexion generadas por un modelo mayor (Qwen3.8-27B-FP8) y filtradas con el modelo base. El checkpoint publicado es un snapshot intermedio (5.000 de 5.308 pasos), no el final del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento); contexto nativo de Llama 3.2 3B: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en bf16/fp32; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (heredados de Llama 3.2 3B Instruct; el ajuste es en ingles sobre ALFWorld) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Etapa de entrenamiento | ILSR, paso 5.000 de 5.308 (1,88 epocas sobre 42.461 filas) |
| Tamano del repositorio | 7,2 GB |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only denso con atencion causal estandar, y se somete a un ajuste fino completo (no LoRA) con LlamaFactory SFT. La receta concreta es learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precision bf16, optimizador paged AdamW 8-bit, longitud maxima de 4.096 tokens y semilla 0, con un batch efectivo de 16 filas por paso (una actualizacion del optimizador por paso).

El dataset de la unica etapa ILSR combina 42.461 filas: 21.335 filas expertas liberadas de ALFWorld (osunlp/early-experience, alfworld/expert_sft.jsonl) y 21.126 filas de reflexion generadas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y sus resultados simulados con MemoSim (r2), filtradas posteriormente con el modelo base. Las dos fuentes se mezclan y se barajan conjuntamente. El entrenamiento cubre 1,88 epocas sobre ese total; el checkpoint publicado corresponde al paso 5.000 de un schedule de 5.308, es decir, un snapshot a mitad de schedule y no el modelo final. La innovacion metodologica destacable es el uso de reflexiones sinteticas simuladas (MemoSim) para aumentar la senal de aprendizaje en tareas de agente, en lugar de depender unicamente de trayectorias expertas.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados de Llama-3.2-3B-Instruct.
- Ejecucion de tareas de agente en entornos de texto tipo ALFWorld: interpretacion de instrucciones, planificacion de acciones y manipulacion de objetos y receptaculos.
- Razonamiento multi-paso con memoria de acciones previas dentro de un episodio, reforzado por el entrenamiento con reflexiones simuladas.
- Seguimiento de formato de accion propio de ALFWorld (comandos de navegacion, toma, colocacion y examinacion de objetos).
- Soporte de conversacion multi-turno limitado por la ventana de 4.096 tokens usada en entrenamiento.
- Capacidades multilingues: no verificadas; el ajuste se realiza sobre datos en ingles.
- Tool calling y function calling: no documentados de forma especifica para este checkpoint.
- Modo thinking explicito: no disponible; no se mencionan etiquetas think en la model card.
- Vision y audio: no soportados (modelo exclusivamente de texto).

## Casos de uso

- Investigacion en agentes de texto: reproduccion y extension de resultados en ALFWorld con un modelo de 3B, util para comparar tecnicas de SFT y de generacion de datos sinteticos sin depender de modelos de 70B.
- Evaluacion de metodos de destilacion y reflexion sintetica: el checkpoint sirve como referencia para medir el efecto de las filas de reflexion generadas por un modelo mayor y filtradas por el modelo base.
- Baseline ligero para entornos simulados de hogar: permite ejecutar episodios completos de ALFWorld en una sola GPU consumer, lo que facilita barridos de hiperparametros y de semillas.
- Generacion de trayectorias de entrenamiento: el modelo puede producir rollouts de agente que se filtren y reutilicen para iteraciones posteriores del pipeline (estilo rejection sampling).
- Estudio de estabilidad de checkpoints intermedios: al ser un snapshot en el paso 5.000 de 5.308, es adecuado para analizar como evoluciona el rendimiento a lo largo del schedule y si el punto final aporta mejoras.
- Prototipado de asistentes de tareas domesticas en simulacion: util para validar pipelines de percepcion textual, planificacion y ejecucion antes de trasladarlos a entornos reales o a modelos mayores.
- Docencia y experimentacion con ajuste completo: su tamano y su receta documentada lo hacen apropiado para cursos practicos de fine-tuning de agentes.

## Benchmarks y rendimiento

| Benchmark | Split / configuracion | Metrica | Resultado |
|---|---|---|---|
| ALFWorld | seen, 128 episodios (validacion de verl-agent, semillas 1000+), 50 pasos, temperatura 0,4 | Tasa de exito | 89,1 (pesos en la actualizacion 5.000 de 5.308) |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de proposito general para este checkpoint.

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; con 4.096 tokens de contexto conviene prever al menos 10-12 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, alrededor de 2,5 GB, aunque no se publican artefactos GGUF y habria que generarlos a partir de los safetensors.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento o evaluacion a gran escala; RTX 4090, RTX 3090, L40S y A10G son suficientes para inferencia.
- Cabe en GPU consumer: si, en tarjetas con 12 GB o mas en bf16 (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090); en 8 bits cabria en 8 GB.
- Opciones de despliegue: vLLM y TGI para servido con throughput alto; llama.cpp u Ollama tras convertir los pesos a GGUF; transformers con accelerate para scripts de evaluacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld (seen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.5000.5308 | 3,6B | 4.096 (entrenamiento) | 89,1 (128 episodios, 50 pasos) | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct (base sin ajustar) | 3,2B | 128K (nativo) | no disponible | llama3.2 | Hugging Face |
| Modelos de agente ALFWorld de mayor tamano (p. ej. variantes de 7B-70B) | 7B-70B | variable | no disponible | variable | variable |

La comparacion cuantitativa con alternativas especificas de ALFWorld no esta disponible en la informacion proporcionada; solo se dispone del resultado del propio checkpoint y de la referencia al modelo base.

## Limitaciones y advertencias

- El checkpoint es un snapshot intermedio (paso 5.000 de 5.308), no el modelo final del schedule; el rendimiento puede diferir del que se obtendria con los pesos completos.
- El resultado de 89,1 se mide sobre 128 episodios del split seen con una configuracion concreta (50 pasos, temperatura 0,4); no hay datos del split unseen ni de otras configuraciones, por lo que la generalizacion a entornos no vistos no esta verificada.
- Especializacion estrecha: el ajuste esta orientado a ALFWorld y puede degradar capacidades generales de conversacion o de codigo respecto al modelo base.
- Riesgo de alucinacion en la seleccion de acciones: el modelo puede emitir comandos validos sintacticamente pero incorrectos para el estado del entorno, especialmente fuera de la distribucion de entrenamiento.
- Ventana de contexto efectiva de 4.096 tokens en entrenamiento; episodios largos con historial extenso pueden truncarse.
- Idiomas: el ajuste se realiza sobre datos en ingles; el comportamiento en castellano no esta documentado.
- Licencia llama3.2: uso comercial permitido bajo los terminos de la Llama 3.2 Community License, con obligaciones de atribucion y restricciones de uso (por ejemplo, prohibicion de usos ilicitos y requisito de nombrar el modelo como "Built with Llama").
- Sin descargas ni likes en el momento de la consulta: no hay validacion externa de la comunidad ni informes independientes de reproducibilidad.
- No se publican cuantizaciones ni artefactos GGUF; el despliegue en entornos con poca VRAM requiere conversion manual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.5000.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de filas expertas: https://huggingface.co/datasets/osunlp/early-experience
- ALFWorld (benchmark): no disponible en la informacion proporcionada
- LlamaFactory (framework de entrenamiento): no disponible en la informacion proporcionada
- verl-agent (referencia de validacion): no disponible en la informacion proporcionada
- Paper, blog o demo del autor: no disponibles en la informacion proporcionada
