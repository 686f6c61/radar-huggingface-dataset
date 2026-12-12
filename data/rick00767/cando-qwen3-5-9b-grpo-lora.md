# rick00767/cando-qwen3.5-9b-grpo-lora

## Resumen

CANDO-Qwen3.5-9B-GRPO-LoRA es un conjunto de adaptadores LoRA publicados por el usuario rick00767 sobre el modelo base Qwen/Qwen3.5-9B. El modelo no es un modelo fundacional nuevo, sino un post-entrenamiento orientado a una tarea muy concreta: resolver problemas de disposicion espacial (layout) de elementos moviles dentro de un sitio delimitado, de modo que la solucion cumpla restricciones duras (elementos dentro del perimetro, sin solapamientos, rutas de vehiculos abiertas) y obtenga buena puntuacion en las restricciones blandas del benchmark ALPS-Bench. El entorno de entrenamiento se construye a partir de una reproduccion del trabajo CANDO (arXiv:2610.10044).

El entrenamiento combina un calentamiento supervisado (SFT) con aprendizaje por refuerzo GRPO sobre un entorno RL especifico (rick00767/cando-alps-rl-env). Se publican cuatro adaptadores: uno de SFT, tres especificos por harness de agente (Hermes, Pi y OpenCode) y un adaptador fusionado denominado super. La recompensa es la puntuacion de satisfaccion de restricciones CS, definida como SCM si todas las restricciones duras se cumplen y 0.5 x HCM x SCM en caso contrario, en el rango de 0 a 1.

La relevancia del modelo es metodologica mas que de rendimiento: demuestra que GRPO aporta una mejora medible y estadisticamente significativa sobre el modelo base en una tarea de agente con tool calling, mientras que el SFT por si solo no logra una ganancia cuyo intervalo de confianza excluya el cero. Los resultados absolutos, sin embargo, siguen siendo bajos (mejor media de 0.275 sobre 1), por lo que debe interpretarse como un experimento reproducible de RL aplicado a entornos estructurados, no como un modelo listo para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3.5-9B) con adaptadores LoRA (PEFT) |
| Parametros totales | 9B en el modelo base; adaptadores LoRA de rango 16 (rango 48 en el adaptador fusionado super) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer decoder-only de 9.000 millones de parametros, sobre el que se aplican adaptadores LoRA. El proceso tiene tres fases. Primero, un calentamiento SFT con 360 episodios exitosos (CS >= 0.70, media 0.97) seleccionados de 575 intentos sobre tareas de entrenamiento, repartidos entre los tres harness de agente; se usa rango 16, alpha 32, dropout 0.05, 2 epocas y tasa de aprendizaje 1.5e-4. Segundo, un entrenamiento GRPO multi-harness que parte del adaptador SFT y entrena simultaneamente un adaptador por harness (Hermes, Pi y OpenCode): 75 pasos, 2 grupos de tareas por paso, 6 intentos por grupo, tasa de aprendizaje 1.5e-5, coeficiente KL 0.02 y temperatura 0.85, con unas 3.4 horas de tiempo de reloj. Tercero, una fusion de los tres adaptadores GRPO con pesos iguales, dando un adaptador de rango 48.

La innovacion tecnica principal es el diseno del entorno RL y del sistema de recompensa sin referencia (reference-free), con verificacion de integridad: el perimetro del sitio, entradas y salidas se toman siempre de la tarea y nunca del envio del agente; los recuentos de elementos por clase deben coincidir; la geometria malformada o no finita puntua 0. El verificador se ejecuta como `python3 -I` en un sandbox cerrado y con usuario no root. El agente opera mediante llamadas a herramientas, con un maximo de 10 turnos de modelo y 28 llamadas a herramientas por episodio. Se aplico descontaminacion eliminando una tarea de entrenamiento que compartia sitio con una de validacion, junto con sus 8 copias rotadas y reflejadas.

## Capacidades

- Generacion de texto y razonamiento sobre tareas de disposicion espacial estructurada.
- Uso de herramientas (tool calling / function calling) para manipular elementos de un layout dentro de un entorno de agente.
- Razonamiento multi-paso dentro de un bucle de agente, con limite de turnos y de llamadas a herramientas por episodio.
- Cumplimiento de restricciones geometricas duras: contenimiento en el perimetro, ausencia de solapamientos y mantenimiento de rutas de vehiculos abiertas.
- Optimizacion de restricciones blandas mediante la puntuacion CS.
- Compatibilidad con tres harness de agente distintos: Hermes, Pi y OpenCode.
- Capacidades multilingues: no disponible.
- Modo thinking: la model card no lo menciona; no disponible.

## Casos de uso

- Planificacion automatica de layouts de aparcamiento y accesos: el modelo puede proponer disposiciones de plazas, bahias y puntos de acceso dentro de un solar delimitado, respetando el contenimiento y las rutas de vehiculos, gracias a su entrenamiento especifico en el entorno ALPS-Bench.
- Investigacion en aprendizaje por refuerzo aplicado a agentes: sirve como referencia reproducible de un pipeline SFT + GRPO multi-harness con recompensa verificable, util para estudiar transferencia entre harness y hacking de recompensa.
- Evaluacion de agentes con tool calling en entornos cerrados: el adaptador encaja en pipelines de evaluacion que necesitan un agente que opere bajo limites estrictos de turnos y llamadas a herramientas.
- Generacion de candidatos de diseno urbano o de recintos comerciales: puede producir borradores iniciales de distribucion de elementos (tiendas, bahias de servicio, zonas de parking) que luego un humano refina, dado que prioriza el cumplimiento de restricciones geometricas.
- Benchmarking de tecnicas de RL: el adaptador fusionado super y los especialistas por harness permiten comparar estrategias de entrenamiento y de fusion de adaptadores en una tarea con metrica objetiva.
- Estudio de robustez y verificacion: el entorno asociado incluye comprobaciones de integridad y baselines de trampa, lo que lo hace util para probar mecanismos anti-hacking en sistemas de agentes.

## Benchmarks y rendimiento

Resultados sobre 20 tareas held-out (split `val/` del entorno), 2 intentos por tarea bajo cada uno de los 3 harness, 120 episodios por modelo, temperatura 0.7, maximo 10 turnos de modelo y 28 llamadas a herramientas por episodio.

| Modelo | CS media (IC 95%) | Strict pass | Ganancia CS pareada sobre base (IC 95%) |
|---|---|---|---|
| Qwen3.5-9B base | 0.135 ± 0.031 | 4.2% | - |
| + SFT (`adapters/sft`) | 0.183 ± 0.025 | 0.0% | +0.049 [-0.012, +0.090] |
| + GRPO, Hermes | 0.218 ± 0.030 | 3.3% | +0.084 [+0.008, +0.149] |
| + GRPO, OpenCode | 0.243 ± 0.038 | 6.7% | +0.108 [+0.020, +0.189] |
| + GRPO, Pi | 0.275 ± 0.037 | 6.7% | +0.140 [+0.056, +0.234] |
| + GRPO, fusionado (`adapters/super`) | 0.252 ± 0.041 | 9.2% | +0.118 [+0.038, +0.189] |
| Baseline trivial (layout inicial) | 0.115 ± 0.025 | 0.0% | - |

Strict pass significa que todas las restricciones duras se cumplen y CS >= 0.70. La transferencia entre harness mostro que los adaptadores no rinden mejor bajo su propio harness (0.236 de media) que bajo los otros dos (0.250), y que los tres adaptadores GRPO tienen una similitud coseno de 0.988 entre si. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; para un modelo de 9B en precision completa se requieren del orden de 18 GB o mas, y menos con cuantizacion, pero no se aportan cifras oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; depende del tipo de cuantizacion, que no se documenta.
- Opciones de despliegue: la model card solo documenta el uso con `transformers` y `peft` (PeftModel + AutoModelForCausalLM). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el entrenamiento GRPO completo supuso unas 3.4 horas de tiempo de reloj, pero no se publican metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CANDO-Qwen3.5-9B-GRPO-LoRA | 9B (+LoRA r16/r48) | no disponible | CS media 0.275 (mejor adaptador) | Apache 2.0 | Hugging Face (adaptadores PEFT) |
| Qwen3.5-9B base | 9B | no disponible | CS media 0.135 | no disponible | Hugging Face |
| Qwen3.5-4B (comparado en bakeoff) | 4B | no disponible | no disponible | no disponible | Hugging Face |

La model card menciona comparaciones de seleccion de modelo entre Qwen3.5-4B y 9B en el directorio `bakeoff/`, pero no se aportan cifras de rendimiento de esa comparacion en la informacion disponible.

## Limitaciones y advertencias

- Rendimiento absoluto bajo: el mejor adaptador promedia 0.275 sobre 1 y resuelve por completo menos de 1 de cada 10 tareas held-out.
- Muestra pequena: la evaluacion se basa en solo 20 tareas.
- El modelo base apenas supera el baseline trivial (0.135 frente a 0.115), lo que indica una capacidad muy limitada sin post-entrenamiento.
- El SFT por si solo no muestra una ganancia estadisticamente significativa (su intervalo de confianza incluye el cero).
- Los adaptadores estan disenados para el interfaz de herramientas y los prompts del entorno CANDO/ALPS-Bench; fuera de ese entorno su utilidad es dudosa.
- No hay evidencia de transferencia positiva entre harness: los adaptadores rinden igual o peor bajo su propio harness.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el entorno verifica la integridad geometrica, pero no el contenido textual.
- Idiomas soportados: no disponible; el entrenamiento se centra en una tarea estructurada, no en generacion multilingue general.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Qwen3.5-9B.
- Caveat para produccion: el modelo se publica como adaptadores LoRA sobre un modelo base y requiere el entorno y el interfaz de herramientas especificos; no es un modelo autonomo listo para desplegar.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/rick00767/cando-qwen3.5-9b-grpo-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset del entorno RL: https://huggingface.co/datasets/rick00767/cando-alps-rl-env
- Paper CANDO: https://arxiv.org/abs/2610.10044
