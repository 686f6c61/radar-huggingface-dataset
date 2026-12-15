# Neurips-2026-MLIntern-Repro/neurips26-rl-env-2605.13383-ring-transport-qwen3-4b-grpo

## Resumen

Este repositorio contiene adaptadores LoRA para Qwen3-4B-Instruct-2507, entrenados mediante GRPO (Group Relative Policy Optimization) sobre un entorno de RL denominado "ring-transport", construido a partir del articulo *Beyond Oversquashing: Understanding Signal Propagation in GNNs Via Observables* (arXiv 2605.13383). El modelo resuelve una tarea muy concreta: dado el Hamiltoniano de un grafo en anillo, una senal real y un desplazamiento objetivo, debe escribir un fichero `planner.py` que elija la modulacion de fase y el tiempo para que la propagacion de Schrodinger transporte la senal al destino.

El modelo base es Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parametros con ventana de contexto de 262.144 tokens, y sobre el se aplican adaptadores LoRA de rango 32 sobre todas las proyecciones de atencion y MLP. El entrenamiento se realizo con TRL 1.19.0 (perdida DAPO, sin termino KL), 8 completaciones por prompt y 4 prompts por paso, con generacion mediante vLLM 0.34.0 en una GPU H100 de Modal.

La relevancia de este modelo es acotada pero instructiva: demuestra que el RL con recompensa verificable en sandbox puede convertir a un modelo de 4B, que apenas resuelve la tarea (recompensa media 0.074), en un planificador que alcanza 0.586 en instancias ocultas, con generalizacion a anillos de tamano nunca visto (N > 128). Es un caso de estudio de post-entrenamiento con GRPO y de diseno de recompensas conscientes del coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con adaptadores LoRA (r = 32, alpha = 64) sobre proyecciones de atencion y MLP |
| Parametros totales | Aproximadamente 4.000 millones en el modelo base; el adaptador LoRA anade una fraccion pequena (repo de 0,5 GB) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens en el modelo base; en la tarea se usan hasta 4.096 tokens de completacion |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 es un transformer denso con atencion estandar y soporte de modo de razonamiento (etiquetas think). Sobre el se anaden adaptadores LoRA de rango 32 y alpha 64 en todas las proyecciones de atencion y MLP, entrenados con GRPO mediante TRL 1.19.0 usando la perdida DAPO sin termino KL. El bucle de entrenamiento genera 8 completaciones por prompt con 4 prompts por paso, hasta 4.096 tokens de completacion, temperatura 1.0, y decodificacion con vLLM 0.34.0 colocado en la misma GPU H100 de Modal.

La recompensa de cada completacion es la formula del verificador aplicada sobre 16 instancias aleatorias de un conjunto de entrenamiento de 2.000 instancias (N <= 128, K <= 3). El entrenamiento se divide en dos ejecuciones: v1 parte del modelo base y realiza 80 pasos con un limite de tiempo de 2,0 s por llamada (recompensa de 0,104 a 0,693 en 105,5 minutos); v2 parte del adaptador v1 y realiza 50 pasos con un limite de 0,5 s por llamada (recompensa de 0,654 a 0,757 en 52,1 minutos). La innovacion tecnica clave es la recompensa consciente del coste: al penalizar los planes que exceden el limite de tiempo, el modelo aprende busquedas mas ligeras (mediana de 11 puntos de tiempo en lugar de 20) y reduce los timeouts del 37% al 6%.

## Capacidades

- Generacion de codigo Python: el modelo escribe `planner.py` a partir de la descripcion de la tarea y los datos de entrada.
- Razonamiento fisico-matematico aplicado: selecciona modulaciones de fase y tiempos de propagacion para un Hamiltoniano de anillo dado.
- Simulacion numerica: los planes generados usan exponenciales de matriz densas para evaluar candidatos sobre una rejilla de tiempos.
- Busqueda heuristica: tras el RL, el modelo aplica la regla q = +/-d (mod N) para elegir candidatos y simula cada uno para quedarse con el mejor.
- Generalizacion a tamanos no vistos: los anillos con N = 192 y 256 nunca aparecen en entrenamiento y el modelo obtiene 0,480 de recompensa media en ellos.
- Soporte de tool calling y agentes: no se menciona en la informacion proporcionada.
- Capacidades multilingues: no se menciona en la informacion proporcionada.
- Modo de razonamiento: heredado del modelo base Qwen3-4B-Instruct-2507 (etiquetas think), aunque la tarea se evalua con prompt de un solo turno.
- Vision y audio: no disponibles.

## Casos de uso

- Reproduccion de investigacion en GNN y propagacion de senales: el modelo sirve como planificador automatico para experimentos del articulo arXiv 2605.13383, generando `planner.py` que se ejecuta en un sandbox de Harbor con verificador propio.
- Estudio de post-entrenamiento con GRPO: util como referencia metodologica para disenar recompensas verificables en sandbox, con separacion entre planificador y evaluador y comprobaciones anti-reward-hacking documentadas.
- Evaluacion de generalizacion fuera de distribucion: el conjunto de test incluye anillos de N = 192 y 256 ausentes en entrenamiento, lo que permite medir extrapolacion de tamano en tareas fisicas.
- Generacion de codigo cientifico acotado: el modelo produce scripts Python que manipulan matrices y exponenciales de matriz, un nicho donde los modelos pequenos suelen fallar por errores de API o de forma.
- Analisis de recompensas conscientes del coste: comparar v1 (limite 2 s) y v2 (limite 0,5 s) permite estudiar como el presupuesto computacional en la recompensa moldea la estrategia de busqueda aprendida.
- Monitorizacion de atajos: el repositorio incluye un escaner estatico AST de los planes generados (imports peligrosos, llamadas a open/eval/exec, sleeps, planes que ignoran pesos o desplazamiento), reutilizable como plantilla de auditoria en pipelines de RL.
- Referencia para entornos de RL verificables: el diseno de scorer separado en proceso limpio sin credenciales y la evaluacion en instancias disjuntas sirven como patron para otros entornos Harbor.

## Benchmarks y rendimiento

Resultados en las 200 instancias ocultas de test (32 muestras por modelo, temperatura 1.0, hasta 4.096 tokens, verificador de Harbor en sandbox Modal de 2 vCPU sin red y 2 s por llamada):

| Modelo | Recompensa media | Anillos N <= 128 | Anillos N > 128 (no vistos) | K = 3 hopping | Muestras a 0 | Llamadas con timeout |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3-4B-Instruct-2507 (base) | 0,074 | 0,087 | 0,059 | 0,060 | 44% | 2% |
| + GRPO v1 (`v1/`) | 0,437 | 0,611 | 0,220 | 0,350 | 9% | 37% |
| + GRPO v2 (este repo) | 0,586 | 0,671 | 0,480 | 0,426 | 9% | 6% |
| GPT-5.5 (referencia frontier, via Maritime LLM, 8 muestras) | 1,000 | 1,000 | 1,000 | 1,000 | 0% | 0% |

Recompensa de entrenamiento (primeras a ultimas 8 iteraciones):

| Ejecucion | Inicio | Pasos | LR | Limite por llamada | Recompensa de entrenamiento | Minutos |
|---|---|---:|---:|---:|---|---:|
| v1 | modelo base | 80 | 3e-05 | 2,0 s | 0,104 -> 0,693 | 105,5 |
| v2 | adaptador v1 | 50 | 2e-05 | 0,5 s | 0,654 -> 0,757 | 52,1 |

En Harbor, la solucion de referencia obtiene 1,000, las lineas base triviales y de trampa 0,000, y un agente terminus-2 sobre GPT-5.5 obtiene 1,000. La regla de vecino mas cercano del libro de texto (portador k = pi/2) obtiene 0,98 en anillos simples pero 0,63 en la familia no vista.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia, un modelo denso de 4.000 millones de parametros en bf16 requiere aproximadamente 8 GB de pesos, y en cuantizacion de 4 bits alrededor de 2,5-3 GB, pero estos valores no estan confirmados por la model card.
- GPU de entrenamiento: una H100 de Modal por ejecucion, con vLLM 0.34.0 colocado para generacion.
- GPU recomendadas: no disponible para inferencia; el entrenamiento documentado usa H100.
- Cabe en GPU de consumo: no confirmado en la informacion proporcionada.
- Opciones de despliegue: vLLM 0.34.0 (usado en entrenamiento); no se documentan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el sandbox de evaluacion impone 2 s por llamada y el entrenamiento de v2 usa 0,5 s por llamada como limite en la recompensa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Recompensa media (test oculto) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen3-4B-Instruct-2507 (base) | ~4B | 262.144 | 0,074 | Apache 2.0 | Hugging Face |
| + GRPO v1 (`v1/`) | ~4B + LoRA | 262.144 | 0,437 | Apache 2.0 | Hugging Face |
| + GRPO v2 (este repo) | ~4B + LoRA | 262.144 | 0,586 | Apache 2.0 | Hugging Face |
| GPT-5.5 (referencia frontier) | No disponible | No disponible | 1,000 | No disponible | No disponible |

La comparativa solo es valida dentro de esta tarea concreta de ring-transport; no se dispone de resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para ninguno de los modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion extrema: el adaptador esta entrenado unicamente para la tarea ring-transport; no se han evaluado capacidades generales de conversacion, codigo o matematicas tras el RL.
- Sesgo hacia heuristicas: ambos adaptadores descubren la regla q = +/-d (mod N), que es una heuristica y no la ruta analitica del articulo (portador de la relacion de dispersion, velocidad de grupo lambda'(k)). La justificacion fisica que escribe v2 en un comentario es incorrecta ("el momento q mueve la senal por q").
- Brecha con modelos frontier: GPT-5.5 obtiene 1,000 frente a 0,586 del mejor adaptador; el modelo no resuelve la tarea de forma general.
- Alucinacion y errores de codigo: el modelo base genera planes que fallan o usan mal las entradas (44% de muestras con recompensa 0); tras el RL queda un 9% de muestras a 0.
- Timeouts: v1 incurre en un 37% de llamadas con timeout en anillos grandes no vistos por busquedas O(N^3) demasiado costosas; v2 lo reduce al 6% pero no lo elimina.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones de Qwen3-4B-Instruct-2507.
- Idioma: no se declara lista de idiomas soportados; la tarea y las instrucciones estan en ingles.
- Entorno de ejecucion: los planes generados se ejecutan en un sandbox sin red con 2 s por llamada; fuera de ese entorno el codigo no ha sido validado.
- Repositorio de investigacion: 40 descargas y 0 likes en el momento de la consulta, sin senales de adopcion en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/neurips26-rl-env-2605.13383-ring-transport-qwen3-4b-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset del entorno RL: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/neurips26-rl-env-2605.13383-ring-transport
- Articulo: https://arxiv.org/abs/2605.13383
- Space de reproduccion: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/neurips26-repro-2605.13383
