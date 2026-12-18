# yqhoo/open-pi-zero-bridge-lora-widowx

## Resumen

`yqhoo/open-pi-zero-bridge-lora-widowx` es un delta de ajuste fino (LoRA más cabezal de accion completo) sobre el modelo de vision-lenguaje-accion `allenzren/open-pi-zero`, una reimplementacion comunitaria de π0 entrenada sobre BridgeData V2 para el brazo WidowX. No es un modelo autonomo: el repositorio contiene un unico fichero `E1B_step2000.pt` de 1,4 GB con los pesos entrenados, que debe cargarse sobre el checkpoint base `bridge_beta_step19296_2024-12-26_22-30_42.pt`.

El proyecto es un trabajo de curso (tipo B: ajustar un VLA publico y evaluarlo en bucle cerrado en SimplerEnv). Se entrenaron 2000 pasos con LoRA de rango 32 sobre el VLM (torre SigLIP, proyector y capas Gemma) y entrenamiento completo del experto de accion (0,315B parametros), usando 300 trayectorias autogeneradas por el modelo base en dos tareas de SimplerEnv.

Su relevancia es metodologica y de reproducibilidad, no de rendimiento: el checkpoint final obtiene 14/20 en los estados de test reservados frente a 19/20 del modelo base, es decir, empeora la politica original. Se publica para reproducir el informe del curso, no como politica mejorada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) derivada de π0: VLM PaliGemma (SigLIP + Gemma) con experto de accion acoplado por flow matching |
| Parametros totales | No disponible para el delta; el delta contiene 0,055B en LoRA y 0,315B en el experto de accion |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos del delta estan en bf16 |
| Idiomas soportados | No disponible (modelo de robotica; la parte VLM deriva de PaliGemma) |
| Licencia | Gemma Terms of Use (derivado de PaliGemma); el codigo de open-pi-zero es MIT |
| Formato de pesos | `torch.save` dict con claves `delta`, `step`, `args` y `base`; tensores bf16 |

## Arquitectura y entrenamiento

El modelo base es una reimplementacion de π0: un VLM PaliGemma (torre de vision SigLIP, proyector y capas Gemma) combinado con un experto de accion que modela la distribucion de acciones mediante flow matching, con mezclas de accion y propriocepcion que comparten pesos. El delta de este repositorio aplica LoRA (r = 32, scaling 1.0, sin dropout) sobre la torre SigLIP, el proyector y las capas Gemma, y entrena de forma completa el experto de accion (codificador y decodificador de accion, codificador de propriocepcion).

Los datos de entrenamiento son 300 trayectorias exitosas recolectadas por el propio modelo base en SimplerEnv sobre 10 estados iniciales de entrenamiento por tarea (`widowx_spoon_on_towel` y `widowx_put_eggplant_in_basket`), 15 por estado, truncadas en "primera apertura del gripper tras el primer exito + 5 pasos" y con la etiqueta del gripper binarizada. El reparto es de 280 trayectorias (10.579 muestras) para entrenamiento y 20 (749 muestras) para validacion, separadas por trayectoria. Se entrenaron 2000 pasos con batch 32 (8 x 4 de acumulacion), AdamW8bit, lr 1e-5 con 100 pasos de warmup, bf16 y semilla 42, en una RTX 4090 durante unos 65 minutos. La perdida de flow matching en validacion bajo de 0,152 a 0,118.

Un detalle tecnico importante: el LoRA debe mantenerse sin fusionar. Como los pesos base estan en bf16, fusionar `W + B@A` en bf16 redondea la mayor parte de la actualizacion (error de fusion medido de 1,6e-3 a 4,3e-3 por capa, del mismo orden que la propia actualizacion), por lo que no debe usarse la ruta estandar de fusion de `LoRALinear.eval()`.

## Capacidades

- Control de brazo robotico WidowX en simulacion (SimplerEnv, modo Visual Matching) para tareas de manipulacion como colocar una cuchara sobre una toalla o un berenjena en una cesta.
- Generacion de acciones por flow matching con chunk de accion de 4 pasos ejecutado completo.
- Entrada multimodal: imagen de camara mas estado de propriocepcion del robot.
- No dispone de tool calling, modo de razonamiento ni capacidades de agente en el sentido de los LLM; es una politica de robotica.
- Capacidades multilingues: no disponible (no es una funcion relevante para el uso previsto).
- Requiere configuracion de evaluacion especifica: `time_max_period=10000` y `action_expert_rope_theta=10000` (segun `config/eval/bridge.yaml` de open-pi-zero), bf16.

## Casos de uso

- Reproduccion de resultados academicos: cargar el delta sobre el checkpoint base con `scripts/ft_ckpt.py: load_with_delta` y ejecutar `evaluate.py --split test --formal --model_name final --model_seeds 0 --delta_path E1B_step2000.pt` para replicar la tabla de exito del informe.
- Estudio de ajuste fino con datos autogenerados: analizar como 300 trayectorias generadas por el propio modelo base afectan a la politica (aqui, negativamente) y servir de linea base para experimentos de data filtering o curacion de trayectorias.
- Comparacion de estrategias de adaptacion: usar el delta (LoRA en el VLM + experto de accion completo) como referencia frente a otras configuraciones de ajuste en el mismo entorno SimplerEnv.
- Validacion de infraestructura de evaluacion: el repositorio y sus scripts permiten montar un pipeline cerrado de evaluacion de VLAs en SimplerEnv con control de semillas y estados iniciales reservados.
- Docencia y formacion: ejemplo completo de un proyecto de ajuste de un VLA publico con registro de hiperparametros, hashes SHA256 de checkpoints y reglas de seleccion fijadas antes del entrenamiento.
- Analisis de fallos en robotica: comparar las trayectorias fallidas del checkpoint ajustado (7/10 y 7/10) con las del base (10/10 y 9/10) para estudiar degradacion por sobreajuste a estados iniciales de entrenamiento.

## Benchmarks y rendimiento

Evaluacion en SimplerEnv WidowX Visual Matching (exito = `info["success"]` en el ultimo paso), 10 estados iniciales de test por tarea, semilla de entorno 0 y semilla de modelo 0, en procesos separados:

| Modelo | spoon on towel | eggplant in basket | Total |
|---|---|---|---|
| Base (open-pi-zero bridge_beta) | 10/10 | 9/10 | 19/20 |
| Este checkpoint (E1B_step2000) | 7/10 | 7/10 | 14/20 |

El checkpoint ajustado es peor que el base en los estados reservados (14/20 frente a 19/20; prueba exacta de Fisher bilateral, p = 0,091). No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento se realizo en una unica RTX 4090 (24 GB) con batch 32 y acumulacion, en bf16.
- GPU recomendadas: RTX 4090 (validada para entrenamiento); para inferencia cabe previsiblemente en GPU de consumo con 24 GB o menos, aunque no se documenta una medicion concreta.
- Cabe en GPU de consumo: si, segun la evidencia de entrenamiento en RTX 4090; no hay datos para GPUs de 8-16 GB.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, TGI, Ollama); el despliegue previsto es mediante el codigo de open-pi-zero y SimplerEnv con el script `evaluate.py` del repositorio del proyecto.
- Latencia y throughput: no disponibles. El unico dato temporal es el entrenamiento completo (2000 pasos, unos 65 minutos en una RTX 4090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en SimplerEnv WidowX | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este delta (open-pi-zero + LoRA WidowX) | Delta de 0,37B (0,055B LoRA + 0,315B experto de accion) | No disponible | 14/20 (test reservado) | Gemma Terms of Use | Hugging Face, repo de 1,4 GB |
| open-pi-zero (checkpoint base bridge_beta) | No disponible | No disponible | 19/20 (mismos estados de test) | Gemma Terms of Use (codigo MIT) | Hugging Face `allenzren/open-pi-zero` |
| π0 oficial (Physical Intelligence) | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- El checkpoint empeora al modelo base en los estados de test reservados (14/20 frente a 19/20); se publica solo para reproducibilidad del informe del curso y no debe usarse como politica mejorada.
- No es un modelo autonomo: requiere el checkpoint base `bridge_beta_step19296_2024-12-26_22-30_42.pt` y el codigo de open-pi-zero (commit `c3df7fb`) y SimplerEnv (fork de allenzren, `59ad9e1`) para funcionar.
- El LoRA no debe fusionarse en bf16: la fusion introduce errores del mismo orden que la actualizacion (1,6e-3 a 4,3e-3 por capa).
- Entrenado con solo 300 trayectorias autogeneradas sobre 10 estados iniciales por tarea, lo que favorece el sobreajuste a esos estados y explica la caida en estados reservados.
- La evaluacion se limita a dos tareas de SimplerEnv en simulacion; no hay evidencia de transferencia a robot real.
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero la politica puede ejecutar acciones incorrectas o incompletas sin senal de error.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: los pesos derivan de PaliGemma y estan sujetos a los Gemma Terms of Use; el codigo de open-pi-zero es MIT. Verificar compatibilidad con uso comercial antes de reutilizarlos.
- No hay datos sobre cuantizacion, latencia ni soporte multilingue, por lo que no se recomienda su uso en produccion sin evaluacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/yqhoo/open-pi-zero-bridge-lora-widowx
- Repositorio del proyecto (codigo, resultados por episodio y logs): https://github.com/hooyq/open-pi-zero-lora-simplerenv
- Modelo base en Hugging Face: https://huggingface.co/allenzren/open-pi-zero
- Codigo de open-pi-zero: https://github.com/allenzren/open-pi-zero
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
