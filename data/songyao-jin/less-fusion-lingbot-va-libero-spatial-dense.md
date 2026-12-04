# Songyao-Jin/less-fusion-lingbot-va-libero-spatial-dense

## Resumen

Less-fusion-lingbot-va-libero-spatial-dense es un checkpoint de política robótica (vision-language-action, VLA) derivado del modelo base LingBot-VA, desarrollado por Songyao Jin y colaboradores en el contexto del artículo "Less Fusion, Same Action: Revisiting Redundant Connectivity in Mixture-of-Transformer based Robot Policy Models" (arXiv:2611.37247). El modelo se obtiene mediante post-entrenamiento del LingBot-VA base sobre el conjunto de demostraciones LIBERO-Spatial, y representa la variante "dense" (conectividad completa entre expertos) del patrón de fusión estudiado en el paper.

El modelo resuelve el problema de generar acciones motoras a partir de observaciones visuales e instrucciones en lenguaje natural en entornos de manipulación robótica simulada, concretamente en las tareas del benchmark LIBERO. Su relevancia radica en que sirve como punto de partida para experimentos de ablación sobre conectividad entre expertos (early-layer fusion y random fusion), y como referencia de rendimiento para la suite LIBERO-Spatial con una tasa de éxito del 98,4 %.

Arquitectónicamente emplea una mezcla de transformers (mixture-of-transformers) con un transformer de difusión como núcleo de generación de acciones, con 5.088.872.670 parámetros totales y pesos en bf16. El checkpoint se distribuye bajo licencia Apache 2.0 e incluye únicamente los pesos del transformer; el VAE, el text encoder y el tokenizer deben tomarse del checkpoint lingbot-va-posttrain-libero-long.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-transformers con transformer de difusión (vision-language-action) |
| Parametros totales | 5.088.872.670 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (diffusion_pytorch_model.safetensors, 10,2 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LingBot-VA, descrita en el paper como una mezcla de transformers (mixture-of-transformers) para políticas robóticas, con un transformer de difusión que genera las acciones. La variante aquí publicada corresponde al modo "dense", es decir, con conectividad completa entre los expertos (configuración `pruning_mode: none` en el `config.json`), que actúa como línea base frente a los patrones de fusión reducida estudiados en el artículo. El checkpoint contiene solo el subdirectorio `transformer/`; el VAE, el text encoder y el tokenizer son componentes congelados que se enlazan desde el checkpoint lingbot-va-posttrain-libero-long.

El entrenamiento parte del modelo lingbot-va-base y aplica la receta de post-entrenamiento LIBERO-Long sobre las demostraciones de LIBERO-Spatial, convertidas al formato LeRobot más latentes mediante el script `wan_va/dataset/libero_hdf5_to_lerobot.py`. Se realizaron 4.000 actualizaciones del optimizador con un batch efectivo de 120 (8 GPUs × 1 × 15 pasos de acumulación), usando AdamW (betas 0,9 y 0,95), weight decay 0,1, gradient clipping 2,0, pesos maestros en fp32 y cómputo en bf16. El lanzador es `scripts/less_fusion/train_libero.sh dense`.

## Capacidades

- Generación de acciones robóticas a partir de observaciones visuales e instrucciones de tarea en entornos LIBERO.
- Control de manipulación en tareas de la suite LIBERO-Spatial (10 tareas, 50 episodios por tarea en la evaluación reportada).
- Punto de partida para fine-tuning bajo patrones de fusión de expertos (early-layer fusion con N = 15 y random con ρ = 0,5).
- Evaluación de políticas VLA en simulación mediante el servidor de evaluación del repositorio (scripts `eval_pool_libero.sh`).
- Integración con el pipeline diffusers (tag `diffusers` en el repositorio).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): visión como entrada para la política; no se documentan otras.

## Casos de uso

- Evaluación comparativa de conectividad entre expertos: el checkpoint sirve como referencia "dense" para medir la pérdida de rendimiento al aplicar early-layer fusion (97,6 %) o random fusion (95,8 %) sobre LIBERO-Spatial, con una línea base del 98,4 %.
- Investigación en políticas VLA: permite reproducir los resultados de la Tabla 3 del paper para la suite LIBERO-Spatial y validar variantes de arquitectura mixture-of-transformers.
- Fine-tuning controlado: partiendo de este checkpoint se pueden lanzar entrenamientos con `LINGBOT_INIT=<directorio> bash scripts/less_fusion/train_libero.sh early|random` para estudiar el efecto de la poda de conexiones.
- Benchmarking de manipulación robótica: ejecutar `eval_pool_libero.sh 50 libero_spatial` para obtener tasas de éxito sobre las 10 tareas de la suite con 50 episodios cada una.
- Desarrollo de pipelines de evaluación en simulación: integración con LIBERO y LeRobot para automatizar la conversión de demostraciones HDF5 a formato LeRobot más latentes.
- Base para extensión a otras suites: el mismo procedimiento de post-entrenamiento se aplica a LIBERO-Object y LIBERO-Goal (checkpoints separados en la colección), lo que permite comparar transferencia entre suites.
- Estudio de eficiencia computacional: al ser la variante densa, sirve para cuantificar el coste (parámetros, cómputo) frente a las variantes con fusión reducida que mantienen una tasa de éxito similar.

## Benchmarks y rendimiento

| LIBERO-Spatial | Tasa de éxito (%) |
|---|---:|
| Este checkpoint (Dense) | 98,4 |
| Early-layer fusion, N = 15 (fine-tuned desde este) | 97,6 |
| Random, ρ = 0,5 (fine-tuned desde este) | 95,8 |

Tasa de éxito en %, 10 tareas × 50 episodios por suite, según la Tabla 3 del paper. No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos del transformer ocupan 10,2 GB en bf16; se requiere al menos esa cantidad más el VAE, text encoder y tokenizer enlazados, por lo que se estima un mínimo práctico de 16-24 GB de VRAM en bf16 (estimación, no confirmada en la model card).
- GPU recomendadas: el entrenamiento se realizó con 8 GPUs (modelo no especificado) con batch efectivo de 120; para inferencia se recomiendan GPUs con 24 GB o más (RTX 4090, A100, H100).
- ¿Cabe en GPU de consumo? Probablemente en RTX 4090 (24 GB) en bf16, siempre que se añadan los componentes congelados; no confirmado.
- Opciones de despliegue: pipeline diffusers y scripts de evaluación del repositorio GitHub (eval_pool_libero.sh); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| less-fusion-lingbot-va-libero-spatial-dense | 5.088.872.670 | no disponible | 98,4 % en LIBERO-Spatial | Apache 2.0 | Hugging Face |
| lingbot-va-base (robbyant) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| lingbot-va-posttrain-libero-long | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada; la comparación se limita a la relación de derivación (base y checkpoint hermano para LIBERO-Long).

## Limitaciones y advertencias

- El checkpoint contiene únicamente el subdirectorio `transformer/`; es imprescindible enlazar el VAE, text encoder y tokenizer desde lingbot-va-posttrain-libero-long para poder ejecutarlo.
- Está especializado en LIBERO-Spatial; su rendimiento en otras suites o entornos del mundo real no está documentado en la información disponible.
- No se han publicado datos sobre sesgos, riesgo de alucinación o limitaciones idiomáticas.
- La evaluación se realizó en simulación (LIBERO) con 10 tareas × 50 episodios; la generalización a hardware físico no está validada.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación comunitaria.
- Licencia Apache 2.0, que permite uso comercial, pero sin garantías del autor sobre idoneidad para producción.
- El identificador arXiv (2611.37247) y las fechas de creación (2026) deben verificarse antes de citar el trabajo en publicaciones.

## Enlaces

- Hugging Face: https://huggingface.co/Songyao-Jin/less-fusion-lingbot-va-libero-spatial-dense
- Paper: https://arxiv.org/abs/2611.37247
- Página del proyecto: https://songyao-jin.github.io/less-fusion-same-action/
- GitHub: https://github.com/Songyao-Jin/less-fusion-same-action
- Colección de checkpoints: https://huggingface.co/collections/Songyao-Jin/less-fusion-same-action-6b0e85b186dd80488c05bb77
- Modelo base: https://huggingface.co/robbyant/lingbot-va-base
