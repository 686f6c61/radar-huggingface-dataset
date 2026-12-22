# OraSim/ora_libero

## Resumen

OraSim/ora_libero es una política de visión-lenguaje-acción (VLA) para robótica manipulativa, publicada por OraSim como un checkpoint estándar de LeRobot. Se obtiene mediante fine-tuning completo de los 9.466 millones de parámetros del modelo base `lerobot/ora` (Ora, de Amazon FAR, construido sobre Qwen3.5-9B) sobre el dataset `lerobot/libero`, que reúne 1.693 demostraciones de las cuatro suites del benchmark LIBERO.

El modelo resuelve el problema de control robótico en tareas de manipulación a partir de dos cámaras de 256x256 y un vector de estado de 8 dimensiones, generando como salida una acción de 7 dimensiones (delta del efector final y pinza) en forma de chunks de 10 acciones. Su relevancia radica en que es un checkpoint abierto (Apache-2.0) que alcanza un 96,5 % de tasa de éxito medio en LIBERO con inferencia por ensamblado de 8 chunks, un resultado competitivo para políticas VLA de escala 9B.

La ficha se apoya únicamente en la información publicada en el Hub y en la model card; los datos no disponibles se indican explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action sobre Qwen3.5-9B (transformer multimodal con codec de acciones) |
| Parametros totales | 9.466.647.836 (9B, todos entrenados en el fine-tuning) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (configurado con `n_history_steps: 1`, un paso por conversación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint LeRobot `ora` con pesos, config, processors y tokenizer) |
| Tamano del repo | 19,0 GB |
| Pipeline | robotics (librería `lerobot`) |
| Modelo base | lerobot/ora |
| Dataset de entrenamiento | lerobot/libero |

## Arquitectura y entrenamiento

La arquitectura es una política VLA basada en el modelo Ora de Amazon FAR, construido sobre Qwen3.5-9B, con un codec de acciones específico de LeRobot (`ora_fsq`, publicado como `OraSim/ora_libero_codec`). Este codec tokeniza 10 acciones LIBERO en 10 tokens; el codec original de Ora estaba diseñado para su robot bimanual y resultaba demasiado grueso para LIBERO. Las entradas son las dos cámaras de LIBERO (`observation.images.image`, `observation.images.image2`, 256x256) más el estado de 8 dimensiones, y la salida es la acción de 7 dimensiones (delta del efector final y pinza), en chunks de 10 acciones.

El entrenamiento parte de `lerobot/ora` y ajusta los 9B parámetros completos sobre las cuatro suites de `lerobot/libero` (1.693 demostraciones). Se entrenó con un paso por conversación (`n_history_steps: 1`), aumento de datos de imágenes de openpi, batch global de 448 sobre 7 GPUs de 80 GB con FSDP2, 6.000 pasos, learning rate 2,5e-5 con decaimiento coseno hasta 2,5e-6, y promedio de los pesos de los pasos 5.000, 5.500 y 6.000. La configuración está en `benchmarks/libero/configs/full_delta7_c10_h1_aug.yaml` del repositorio OraSim.

## Capacidades

- Control robótico de manipulación en tareas LIBERO (Spatial, Object, Goal y LIBERO-10).
- Procesamiento de entrada multimodal: dos cámaras RGB de 256x256 y estado propioceptivo de 8 dimensiones.
- Generación de chunks de 10 acciones de 7 dimensiones (delta del efector final y pinza).
- Inferencia con ensamblado de chunks: se muestrean 8 chunks a temperatura 1,0, se promedian y se ejecuta la primera acción.
- Integración nativa con LeRobot mediante `OraPolicy.from_pretrained("OraSim/ora_libero")`.
- Soporte de evaluación mediante los evaluadores de OraSim (`ora_ft.eval_libero`).
- Capacidades de lenguaje general heredadas de Qwen3.5-9B: no documentadas en la model card, no disponibles.
- Tool calling, agentes, modo de razonamiento, visión general o audio: no disponibles en la documentación.

## Casos de uso

- Evaluación de referencia en LIBERO: el checkpoint sirve como baseline reproducible para comparar políticas VLA en las cuatro suites (Spatial 97,6 %, Object 99,6 %, Goal 96,4 %, LIBERO-10 92,4 %), usando los evaluadores de OraSim con `--samples 8 --temperature 1.0 --adaptive 0 --execute 1 --ensemble 0`.
- Investigación en fine-tuning de VLA: al ser un fine-tuning completo de `lerobot/ora` sobre `lerobot/libero`, es un punto de partida para estudiar el efecto del codec de acciones (`ora_fsq`) o del historial (`n_history_steps: 1` frente a episodios completos).
- Integración en pipelines LeRobot: `OraPolicy.from_pretrained` permite cargar la política en el ecosistema LeRobot para experimentos de control en simulación o en brazos compatibles con la interfaz de acciones delta de 7 dimensiones.
- Generación de datos sintéticos de demostración: el modelo puede ejecutar rollouts en LIBERO para ampliar datasets de entrenamiento o validar recompensas de otros agentes.
- Estudio de robustez y generalización: la model card reporta resultados en LIBERO-MAX Lite (base 60,4, dynamic 46,9) y anuncia evaluaciones en LIBERO-PRO, LIBERO-Plus y LIBERO-MAX completo, útiles para analizar la degradación fuera de distribución.
- Benchmarking de hardware de inferencia: con 9B parámetros y chunks de 10 acciones, sirve para medir latencia y throughput de políticas VLA en GPUs de 80 GB o en configuraciones con cuantización (no documentada).
- Reproducción de entrenamiento: la configuración publicada (batch 448, 6.000 pasos, 7 GPUs de 80 GB con FSDP2) permite replicar el ajuste sobre LIBERO.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| LIBERO Spatial | 97,6 % |
| LIBERO Object | 99,6 % |
| LIBERO Goal | 96,4 % |
| LIBERO-10 | 92,4 % |
| LIBERO promedio | 96,5 % |
| LIBERO-MAX Lite (800 casos) | Base 60,4; Dynamic 46,9 |
| LIBERO-PRO, LIBERO-Plus, LIBERO-MAX (completo) | en evaluación |

Las cifras de LIBERO corresponden a 50 episodios por cada una de las 40 tareas (2.000 episodios), con inferencia de 8 chunks muestreados a temperatura 1,0, promediados, ejecutando la primera acción. No se han publicado resultados de benchmarks de lenguaje general (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con pesos de 9,47B en safetensors (repo de 19,0 GB), la inferencia en precisión de entrenamiento requiere del orden de 19 GB o más solo para pesos, más activaciones y buffers de los dos streams de cámara.
- GPU recomendadas: el entrenamiento se realizó en 7 GPUs de 80 GB (A100/H100) con FSDP2; para inferencia se recomienda al menos una GPU de 80 GB o una GPU de 24-48 GB con cuantización (no documentada).
- Cabe en GPU de consumo: no disponible; no se publican configuraciones cuantizadas ni requisitos mínimos.
- Opciones de despliegue: LeRobot (`OraPolicy`), evaluadores de OraSim (`ora_ft.eval_libero`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OraSim/ora_libero | 9,47B | no disponible | 96,5 % promedio (50 eps/tarea) | Apache-2.0 | Hugging Face (5 descargas, 0 likes) |
| lerobot/ora (base) | 9B | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Otras políticas VLA de LIBERO | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de resultados comparables de otros modelos VLA sobre LIBERO, por lo que la comparativa se limita al modelo base y a la ausencia de datos de alternativas.

## Limitaciones y advertencias

- El checkpoint se entrenó con un paso por conversación (`n_history_steps: 1`); cada paso debe iniciar una conversación nueva. `OraPolicy` de LeRobot mantiene una conversación por episodio y muestrea un único chunk, por lo que su uso directo no reproduce las cifras publicadas.
- Los resultados de LIBERO dependen de una inferencia concreta (8 chunks, temperatura 1,0, promedio, ejecutar la primera acción); otras configuraciones pueden dar tasas de éxito distintas.
- El codec de acciones está especializado en LIBERO (10 acciones en 10 tokens); no se garantiza su transferencia a otros robots o espacios de acción.
- El modelo está ajustado a las cuatro suites de LIBERO (1.693 demostraciones); la generalización fuera de distribución se degrada según LIBERO-MAX Lite (base 60,4, dynamic 46,9).
- No hay información sobre sesgos, alucinación, idiomas soportados ni cuantización; al ser una política de control, el riesgo principal es de ejecución física incorrecta, no de texto.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones de los modelos base (Ora, Qwen3.5-9B) y del dataset `lerobot/libero`.
- El repositorio tiene un tamaño de 19,0 GB y muy poca adopción (5 descargas, 0 likes), lo que limita la validación comunitaria.
- No se documentan requisitos de hardware ni latencias, por lo que el despliegue en producción requiere medición propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OraSim/ora_libero
- Modelo base: https://huggingface.co/lerobot/ora
- Dataset: https://huggingface.co/datasets/lerobot/libero
- Codec de acciones: https://huggingface.co/OraSim/ora_libero_codec
- Repositorio OraSim: https://github.com/yunbeiz/OraSim
- Configuración de entrenamiento: https://github.com/yunbeiz/OraSim/blob/main/benchmarks/libero/configs/full_delta7_c10_h1_aug.yaml
- Repositorio Ora (Amazon FAR): https://github.com/amazon-far/Ora
- Curvas de entrenamiento: https://wandb.ai/yunbei-zhang/OraSim
