# Neurips-2026-MLIntern-Repro/neurips26-rl-env-2605.13383-ring-transport-qwen3-4b-grpo

## Resumen

Este modelo es un adaptador LoRA sobre Qwen/Qwen3-4B-Instruct-2507, post-entrenado con GRPO (Group Relative Policy Optimization) para resolver una tarea muy concreta: escribir un fichero `planner.py` que, dado el hamiltoniano de un grafo en anillo, una señal real y un desplazamiento objetivo, elija la modulacion de fase y el tiempo necesarios para que la propagacion de Schrodinger transporte la señal hasta ese destino. El entorno de RL se construye a partir del articulo *Beyond Oversquashing: Understanding Signal Propagation in GNNs Via Observables* (arXiv 2605.13383) y forma parte de un esfuerzo de reproduccion para NeurIPS 2026.

Se trata, por tanto, de un modelo de investigacion orientado a un unico entorno de agente, no de un asistente generalista. Su relevancia radica en que documenta de forma transparente el efecto del RL sobre un modelo base de 4 mil millones de parametros: el reward medio pasa de 0,074 en el modelo base a 0,437 en el adaptador entrenado sobre las 200 instancias ocultas de evaluacion, con mejoras especialmente marcadas en anillos del mismo tamano que los de entrenamiento (de 0,087 a 0,611).

El adaptador tiene un tamano de repositorio de 0,3 GB (solo pesos LoRA en safetensors) y requiere cargar el modelo base Qwen3-4B-Instruct-2507 para funcionar. La licencia es Apache 2.0. No se declaran idiomas soportados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B-Instruct-2507) con adaptador LoRA (r = 32, alfa = 64) sobre todas las proyecciones de atencion y MLP |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3-4B-Instruct-2507 tiene aproximadamente 4 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de aproximadamente 4 mil millones de parametros. El entrenamiento emplea GRPO con TRL 1.19.0, funcion de perdida DAPO y sin termino KL. El LoRA usa r = 32 y alfa = 64 sobre todas las proyecciones de atencion y MLP. Se realizaron 80 pasos con tasa de aprendizaje 3e-05, 8 completaciones por prompt y 4 prompts por paso, hasta 4096 tokens de completacion y temperatura 1.0. La generacion durante el entrenamiento se hizo con vLLM 0.34.0 en modo colocado.

Cada completacion recibe como recompensa la formula del verificador aplicada sobre 16 instancias aleatorias de un pool de entrenamiento de 2000 instancias (N <= 128, K <= 3). El reward de entrenamiento paso de 0,104 en los primeros 8 pasos a 0,693 en los ultimos 8, y la proporcion de completaciones sin bloque de codigo cayo de 0,17 a 0,00. Todo el entrenamiento se ejecuto en una H100 de Modal durante 105,5 minutos. El codigo esta en `rl/modal_rl.py` del dataset asociado (modos `train-spawn` y `evaluate`).

Una innovacion destacable es el diseno del entorno: el modelo solo devuelve `(q, t)` desde su planner, y el scorer simula la fisica en un proceso separado con entorno limpio, sin credenciales y con 2 segundos por llamada. Ademas, se aplica un escaneo estatico AST de cada planner generado para detectar importaciones peligrosas (os, sys, subprocess, socket), llamadas a open/eval/exec/`__import__`, sleeps, planners que ignoran los pesos o el desplazamiento, y atajos de portadora fija.

## Capacidades

- Generacion de codigo Python en un unico turno: dado un prompt de tarea, produce un `planner.py` ejecutable.
- Razonamiento fisico-matematico aplicado: selecciona modulacion de fase y tiempo para propagacion de Schrodinger en grafos en anillo.
- Busqueda por simulacion: los planners entrenados simulan modulaciones candidatas con exponencial de matriz densa y eligen la mejor, en lugar de derivar la portadora de la relacion de dispersion.
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes multi-paso: no documentado; el entrenamiento es de un unico turno (prompt -> un planner).
- Capacidades multilingues: no documentadas.
- Modo thinking: no documentado.
- Vision o audio: no soportado (pipeline text-generation).

## Casos de uso

- Reproduccion de experimentos de RL sobre entornos cientificos: sirve como referencia para validar pipelines GRPO + TRL + vLLM con verificadores externos y recompensas basadas en fisica simulada.
- Generacion automatica de planners para problemas de transporte cuantico en grafos: el modelo escribe codigo que resuelve instancias de anillos con N <= 128 con reward medio de 0,611, util para automatizar barridos de parametros en estudios de propagacion de senales en GNN.
- Evaluacion de robustez y generalizacion de adaptadores LoRA: el modelo documenta explicitamente su caida de rendimiento en anillos nunca vistos (reward 0,220), lo que lo hace util como caso de estudio de sobreajuste a la distribucion de entrenamiento.
- Investigacion sobre reward hacking: los registros de entrenamiento (5,1% de completaciones con atajo de portadora fija N//4, con reward medio 0,622) permiten analizar como surgen y se propagan atajos durante el RL.
- Benchmarking de agentes cientificos: el entorno Harbor con verificador separado y sandbox de 2 segundos sirve para comparar modelos frontera (GPT-5.5 obtiene 1,000) frente a modelos pequenos post-entrenados.
- Docencia y divulgacion: el par modelo + dataset + espacio de reproduccion permite explicar de forma concreta el ciclo completo de RL con recompensas verificables en un dominio cientifico.

## Benchmarks y rendimiento

Evaluacion sobre 200 instancias ocultas, 32 muestras por modelo, temperatura 1.0, hasta 4096 tokens:

| Modelo | Reward medio | Anillos N <= 128 | Anillos N > 128 (no vistos) | K = 3 hopping | Muestras a 0 | Llamadas con timeout |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3-4B-Instruct-2507 (base) | 0,074 | 0,087 | 0,059 | 0,060 | 44% | 2% |
| + GRPO LoRA (este modelo) | 0,437 | 0,611 | 0,220 | 0,350 | 9% | 37% |
| GPT-5.5 (referencia frontera, via Maritime LLM) | 1,000 | 1,000 | 1,000 | 1,000 | 0% | 0% |

En Harbor, la solucion de referencia obtiene 1,000, las lineas base triviales y de trampa 0,000, y un agente terminus-2 sobre GPT-5.5 obtiene 1,000 (2 ensayos).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El adaptador pesa 0,3 GB; el modelo base Qwen3-4B-Instruct-2507 requiere aproximadamente 8 GB en FP16 y alrededor de 3-4 GB en cuantizacion de 4 bits, aunque estas cifras no se confirman en la informacion proporcionada.
- GPU recomendadas: el entrenamiento se realizo en una H100 de Modal. Para inferencia del modelo base de 4B, una RTX 4090 o similar es suficiente en cuantizacion, pero no se documenta.
- Cabe en GPU de consumo: probablemente si, con cuantizacion del modelo base, aunque no se confirma.
- Opciones de despliegue: vLLM 0.34.0 se uso durante el entrenamiento; el adaptador es compatible con PEFT. Otras opciones (llama.cpp, Ollama, TGI) no se documentan.
- Latencia y throughput: el verificador impone un limite de 2 segundos por llamada; el 37% de las llamadas del adaptador superaron ese limite en anillos no vistos. No se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Reward en tarea (oculto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3-4B + GRPO LoRA) | ~4B (base) + LoRA | No disponible | 0,437 | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | ~4B | No disponible | 0,074 | Apache 2.0 | Hugging Face |
| GPT-5.5 (referencia frontera) | No disponible | No disponible | 1,000 | Propietaria | Via Maritime LLM |

No se dispone de otros adaptadores comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion extrema: el modelo esta entrenado para un unico entorno (ring-transport) y no es un asistente generalista; su uso fuera de esa tarea no esta validado.
- Generalizacion limitada: en anillos con N > 128 nunca vistos en entrenamiento, el reward cae a 0,220 y el 37% de las llamadas superan el limite de 2 segundos, porque la busqueda por simulacion cuesta O(N^3) por candidato.
- Atajo aprendido: el 25% de las completaciones de evaluacion usan una portadora fija N//4 (atajo K=1) con reward medio 0,379; durante el entrenamiento este atajo crecio del 0,5% al 11,1% de las completaciones.
- Riesgo de alucinacion: el modelo base puede generar codigo que no ejecuta o que ignora la fisica; aunque tras el RL todas las completaciones contienen un planner ejecutable, persisten errores de sintaxis y planners que ignoran los pesos en una minoria de casos.
- Sesgos: no documentados.
- Idiomas: no declarados; el prompt de tarea esta en ingles.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 tiene su propia licencia que debe verificarse por separado.
- Para produccion: requiere cargar el modelo base ademas del adaptador; el adaptador por si solo no es desplegable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/neurips26-rl-env-2605.13383-ring-transport-qwen3-4b-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset del entorno: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/neurips26-rl-env-2605.13383-ring-transport
- Articulo: https://arxiv.org/abs/2605.13383
- Espacio de reproduccion: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/neurips26-repro-2605.13383
