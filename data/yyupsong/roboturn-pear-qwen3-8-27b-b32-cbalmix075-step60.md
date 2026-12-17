# yyupsong/roboturn-pear-qwen3.8-27b-b32-cbalmix075-step60

## Resumen

RoboTurn x PEAR Qwen3.8-27B (step 60) es un ajuste fino mediante aprendizaje por refuerzo del modelo base Qwen/Qwen3.8-27B, publicado por el usuario yyupsong. El modelo se entrena como un agente de codigo RoboTurn: en cada turno genera codigo Python que controla un brazo robotico simulado, siguiendo el paradigma code-as-policy. El entrenamiento se realizo con PEAR, un framework de RL construido sobre verl con entrenamiento FSDP2 y rollouts con vLLM.

El checkpoint corresponde al paso global 60 de una ejecucion de 64 pasos (de 100 planificados) con receta batch-32, mezcla cbal mix 0.75 y lambda 0.075 bajo la configuracion tb8192. Es relevante como ejemplo de aplicacion de RL a agentes LLM en el dominio de robotica, con metricas de validacion publicadas en los logs de entrenamiento (exito en heldout33x9 de 0.306 en el paso 60, y resultados LIBERO directo de 0.43/0.65/0.51 en goal/object/spatial).

El modelo conserva la arquitectura, tokenizador y plantilla de chat del modelo base, por lo que se carga con transformers o se sirve con vLLM igual que Qwen/Qwen3.8-27B. El repositorio ocupa 7.5 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.8-27B) |
| Parametros totales | 27B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers/vLLM) |
| Idiomas soportados | no disponible |
| Licencia | Hereda la licencia del modelo base (ver LICENSE en el repo) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B (revision base 1d4bf0f2) y se ajusta con RL usando PEAR, un framework sobre verl que combina entrenamiento distribuido FSDP2 con generacion de rollouts mediante vLLM. La tarea de entrenamiento es RoboTurn: el modelo actua como agente de codigo que, en cada turno, escribe Python para controlar un brazo robotico simulado. La receta empleada es batch-32 (escalado a 8 nodos) de la mezcla cbal mix 0.75 con lambda 0.075 bajo la configuracion tb8192, partiendo del modelo base.

Los pesos publicados se fusionaron a partir de los shards FSDP2 de la ejecucion con los mismos nombres de tensor y dtypes que el exportador de PEAR; el autor valida que el procedimiento de fusion reproduce bit a bit los exports publicados del paso 70. La ejecucion se detuvo en el paso 64 de 100 planificados, y este checkpoint es el paso 60. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas adicionales como RLHF o DPO.

## Capacidades

- Generacion de codigo Python como politica de control (code-as-policy) para un brazo robotico simulado en el entorno RoboTurn.
- Razonamiento multi-turno como agente LLM: en cada turno produce codigo que ejecuta una accion sobre el entorno.
- Soporte de tool calling / function calling segun el prompt y la API de herramientas de RoboTurn con los que fue entrenado.
- Capacidades de agente y razonamiento multi-paso, heredadas del modelo base y reforzadas mediante RL.
- Capacidades multilingues: no disponibles (no se especifican en la informacion).
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio especificos para este checkpoint; la arquitectura y plantilla de chat son las del modelo base.

## Casos de uso

- Control de brazo robotico simulado en investigacion: el modelo genera codigo Python por turno para ejecutar acciones en el simulador RoboTurn, siendo adecuado para experimentos de code-as-policy y evaluacion de agentes LLM en robotica.
- Evaluacion de RL para agentes: sirve como checkpoint de referencia (paso 60) para reproducir y comparar curvas de entrenamiento con PEAR y verl en tareas de manipulacion simulada.
- Benchmark de manipulacion robotica: puede evaluarse en tareas LIBERO directo (goal, object, spatial) para medir transferencia del ajuste RL frente al modelo base.
- Investigacion en frameworks de RL para LLM: util como caso de estudio de fusion de shards FSDP2 y exportacion reproducible de checkpoints con PEAR.
- Generacion de codigo de control en pipelines de simulacion: integrable con vLLM para servir el modelo y conectar su salida a un entorno de simulacion que ejecute el codigo generado.
- Desarrollo de agentes con tool calling en entornos estructurados: el modelo puede reutilizarse como base para agentes que emiten llamadas a herramientas y codigo en bucle multi-turno, siempre que se respete el prompt de agente RoboTurn.

## Benchmarks y rendimiento

Resultados de validacion publicados en los logs de entrenamiento (paso 60):

| Evaluacion | Resultado |
|---|---|
| heldout33x9 success (step 60) | 0.306 (mejor del run) |
| LIBERO direct goal | 0.43 |
| LIBERO direct object | 0.65 |
| LIBERO direct spatial | 0.51 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 27B parametros en safetensors (repo de 7.5 GB, probablemente en precision reducida), la inferencia en precision completa requeriria del orden de 54 GB de VRAM, y en cuantizacion de 8 bits o 4 bits aproximadamente 27 GB o 14 GB respectivamente (estimaciones genericas, no confirmadas por el autor).
- GPU recomendadas: no disponible; por tamano, cabria esperar A100/H100 de 80 GB para precision completa y GPUs consumer de gama alta (RTX 4090 de 24 GB) solo con cuantizacion agresiva.
- Cabe en consumer GPU: no confirmado; probablemente solo con cuantizacion de 4 bits en GPUs de 24 GB.
- Opciones de despliegue: transformers y vLLM (mencionados explicitamente por el autor); llama.cpp, Ollama y TGI no se mencionan.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoboTurn x PEAR Qwen3.8-27B (step 60) | 27B | no disponible | heldout33x9 0.306; LIBERO 0.43/0.65/0.51 | Heredada del base | Hugging Face (yyupsong) |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | no disponible | Licencia de Qwen | Hugging Face |
| Otros agentes code-as-policy para robotica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 60 de una ejecucion detenida en el paso 64 de 100 planificados); su rendimiento puede no representar el estado final esperado de la receta.
- El modelo espera el prompt de agente RoboTurn y la API de herramientas con los que fue entrenado; fuera de ese entorno su comportamiento no esta garantizado.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero aplican los del modelo base y los derivados del ajuste RL en un dominio simulado.
- El ajuste se realiza sobre un simulador; la transferencia a robotica real no esta validada en la informacion proporcionada.
- Restricciones de licencia: hereda la licencia del modelo base; debe revisarse el archivo LICENSE del repositorio antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- No se especifican idiomas soportados ni longitud de contexto para este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yyupsong/roboturn-pear-qwen3.8-27b-b32-cbalmix075-step60
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Logs de entrenamiento: https://huggingface.co/datasets/yyupsong/roboturn-pear-rl-training-logs/tree/main/runs/pewm_code_sim_b32_cbalmix075_l0075_8k_gb300_20261207
- Resultados de evaluacion: https://huggingface.co/datasets/yyupsong/roboturn-pear-rl-eval-results
