# truezfy/termbench-verl-a6000

## Resumen

TermBench verl checkpoints es una familia de siete checkpoints de Qwen3.5-0.8B, publicados por el usuario truezfy, resultantes de un experimento de post-entrenamiento para agentes de terminal. El modelo base es Qwen/Qwen3.5-0.8B, un modelo pequeno de la familia Qwen3.5, y el objetivo del experimento es especializar ese modelo en la generacion de comandos de shell dentro de tareas de terminal. El repositorio no contiene un unico modelo, sino siete exportaciones completas (pesos fusionados tras entrenamiento con LoRA) organizadas en subdirectorios: `sft_verl_2gpu_v1`, `grpo_2gpu_v1`, `dr_grpo_2gpu_v1`, `dapo_2gpu_v1`, `opd_2gpu_v1`, `self_distill_2gpu_v1` y `opd_then_dapo_2gpu_v1`.

El interes del artefacto es metodologico: compara varias estrategias de aprendizaje por refuerzo (GRPO, Dr. GRPO, DAPO, OPD, self-distillation y combinaciones) sobre un mismo modelo base y un mismo entorno de entrenamiento con dos GPU A6000. El autor reporta que la combinacion OPD seguida de DAPO alcanza 183/192 exitos (95,31%) frente a 139/192 (72,40%) del SFT en un split de desarrollo compuesto de 48 tareas, con pass@4 de 48/48 frente a 46/48. El propio autor advierte que no se trata de un test independiente ni de evidencia de fiabilidad en produccion.

La relevancia es acotada: es un recurso de investigacion para quienes estudian RL aplicado a agentes con tool use, no un modelo listo para despliegue general. La licencia es Apache 2.0 y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-0.8B); el autor no detalla variantes internas |
| Parametros totales | 0,8B (modelo base Qwen3.5-0.8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se publican pesos completos fusionados; el autor no lista GGUF ni cuantizaciones) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carga via Transformers con `AutoModelForImageTextToText`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer de 0,8 mil millones de parametros. Sobre esa base se aplico un post-entrenamiento con LoRA orientado a agentes de terminal, y los siete checkpoints publicados son exportaciones de pesos completos fusionados (no adaptadores LoRA sueltos). El autor menciona un profesor congelado de 9B usado en el pipeline, que no se incluye en el repositorio. El entrenamiento se ejecuto en dos GPU NVIDIA A6000, con el framework verl como infraestructura de RL.

Las variantes corresponden a metodos distintos: SFT, GRPO, Dr. GRPO, DAPO, OPD (on-policy distillation, presumiblemente desde el profesor de 9B), self-distillation y la secuencia OPD seguida de DAPO. No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset ni los hiperparametros de RL (tamano de grupo, coeficiente KL, etc.). Tampoco se detalla si hubo fases de DPO o RLHF clasico; el enfasis esta en RL con recompensas de tarea.

## Capacidades

- Generacion de comandos de shell en el contexto de tareas de terminal (capacidad principal del post-entrenamiento).
- Razonamiento multi-paso orientado a agentes: el modelo esta entrenado para encadenar acciones con feedback del entorno.
- Tool use / function calling en el sentido de emitir comandos que un harness ejecuta y evalua.
- Aprendizaje por refuerzo aplicado: cada checkpoint refleja una politica distinta, lo que permite comparar comportamientos.
- Capacidades heredadas del modelo base Qwen3.5-0.8B (generacion de texto general), aunque el autor no las documenta ni las valida.
- Capacidades multilingues: solo se declara ingles; no hay evidencia de rendimiento en castellano.
- No se documentan modos de razonamiento extendido, vision ni audio especificos de estos checkpoints.

## Casos de uso

- Investigacion en RL para agentes: comparar en un mismo modelo base el efecto de GRPO, Dr. GRPO, DAPO, OPD y self-distillation sobre la tasa de exito en tareas de terminal, usando el split de desarrollo del autor como referencia.
- Estudio de destilacion on-policy: el checkpoint `opd_2gpu_v1` y la secuencia `opd_then_dapo_2gpu_v1` permiten analizar como un profesor de 9B transfiere comportamiento a un alumno de 0,8B en un dominio acotado.
- Evaluacion de pipelines de post-entrenamiento en hardware modesto: el experimento cabe en dos A6000, lo que sirve de plantilla para laboratorios con presupuesto limitado que quieran reproducir recetas de RL.
- Generacion de comandos en entornos aislados: con un harness de evaluacion y sandboxing adecuado, el modelo puede probarse como generador de comandos de shell en tareas controladas.
- Baseline para agentes de terminal: usar `sft_verl_2gpu_v1` como referencia SFT frente a los checkpoints RL en experimentos propios.
- Analisis de robustez y seguridad de agentes: dado que el modelo emite comandos ejecutables, es util para estudiar fallos, comandos destructivos y necesidad de aislamiento antes de cualquier uso real.

## Benchmarks y rendimiento

Los unicos datos publicados son del split de desarrollo compuesto de 48 tareas, con cuatro intentos muestreados por tarea (192 intentos totales). El autor advierte explicitamente que no es un test independiente.

| Metodo | Exitos (de 192) | Tasa | Pass@4 |
|---|---|---|---|
| SFT (`sft_verl_2gpu_v1`) | 139 | 72,40% | 46/48 |
| OPD + DAPO (`opd_then_dapo_2gpu_v1`) | 183 | 95,31% | 48/48 |
| GRPO, Dr. GRPO, DAPO, OPD, self-distillation (individuales) | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 0,8B en fp16 ocupa aproximadamente 1,6 GB de pesos; en bf16 similar. Con overhead de activaciones y cache KV, cabe holgadamente en GPUs de consumo con 8 GB o mas. El autor no publica cifras medidas.
- GPU recomendadas: cualquier GPU moderna con al menos 8 GB (RTX 3060/4060/4090, A6000, A100, H100). El entrenamiento original uso dos A6000.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU con 8 GB o mas; incluso en CPU via llama.cpp si se convirtieran los pesos, aunque no se ofrecen GGUF.
- Opciones de despliegue: Transformers (metodo indicado por el autor, con `AutoModelForImageTextToText` y el subfolder correspondiente). vLLM, llama.cpp, Ollama y TGI no estan documentados para estos checkpoints; requeririan conversion o verificacion previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TermBench verl checkpoints (este) | 0,8B | no disponible | Agente de terminal via RL | Apache 2.0 | Hugging Face (7 subdirectorios) |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | Modelo general | Apache 2.0 (segun el autor) | Hugging Face |
| Modelos de agentes de terminal de mayor tamano | no disponible | no disponible | Agente de terminal | variable | variable |

No se dispone de datos de benchmarks comparables con alternativas de la misma categoria en la informacion proporcionada; la comparativa se limita al modelo base y a la ausencia de resultados publicados de terceros.

## Limitaciones y advertencias

- Los resultados reportados provienen de un split de desarrollo, no de un test independiente: las categorias de desarrollo guiaron el muestreo de datos, 37 instrucciones de entrenamiento y desarrollo se solapan en texto, los presupuestos de computo difieren entre metodos y cada metodo tiene una sola ejecucion.
- El conjunto de desarrollo es pequeno (48 tareas) y generado a partir de plantillas, por lo que la generalizacion es limitada.
- El autor declara explicitamente que los resultados no son evidencia de seguridad ni de fiabilidad en entornos reales de agentes de terminal.
- El modelo emite comandos de shell ejecutables: debe evaluarse unicamente en entornos aislados y con sandboxing; existe riesgo de comandos destructivos.
- Solo se declara soporte de ingles; no hay validacion en castellano ni en otros idiomas.
- Riesgo de alucinacion y de comandos incorrectos o inseguros inherente a un modelo de 0,8B especializado en un dominio acotado.
- No se documentan sesgos conocidos, pero al ser un fine-tuning sobre Qwen3.5-0.8B hereda los sesgos del modelo base.
- Licencia Apache 2.0 para los pesos, pero se aplican los terminos del modelo base original; el codigo de investigacion y el harness del benchmark tienen licencias propias o sujetas a sus terminos upstream.
- No se ofrecen cuantizaciones ni formatos GGUF, lo que limita el despliegue fuera de Transformers sin trabajo adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/truezfy/termbench-verl-a6000
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Framework verl: no se proporciona enlace en la informacion disponible
- Paper o blog del experimento: no disponible
