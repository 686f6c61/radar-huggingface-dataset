# Songyao-Jin/less-fusion-lingbot-va-libero-goal-dense

## Resumen

less-fusion-lingbot-va-libero-goal-dense es un checkpoint de política robótica (vision-language-action, VLA) derivado del modelo base lingbot-va-base de robbyant, publicado por Songyao-Jin como parte del trabajo "Less Fusion, Same Action: Revisiting Redundant Connectivity in Mixture-of-Transformer based Robot Policy Models" (arXiv:2611.37247). Se trata del ajuste fino del modelo sobre el conjunto de tareas LIBERO-Goal, manteniendo la conectividad densa nativa entre expertos (patrón de fusión "dense") de la arquitectura Mixture-of-Transformers del modelo base.

El modelo resuelve el problema de generar acciones motoras a partir de observaciones visuales e instrucciones en lenguaje natural en entornos de manipulación robótica simulados. Su relevancia radica en que sirve como punto de partida de referencia para estudiar patrones alternativos de conectividad entre expertos (fusión temprana de capas y conexiones aleatorias) dentro de la línea de investigación "less fusion, same action", que cuestiona la necesidad de conectividad completa en modelos de política basados en Mixture-of-Transformers.

Con 5.088.872.670 parámetros (aproximadamente 5,09 mil millones) y un peso de 10,2 GB en bf16, el checkpoint contiene únicamente el transformer de difusión; las partes congeladas del pipeline (VAE, text encoder y tokenizer) deben tomarse del checkpoint lingbot-va-posttrain-libero-long. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (diffusion policy para visión-lenguaje-acción) |
| Parámetros totales | 5.088.872.670 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (diffusers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Transformers aplicada a una política de difusión para robótica, con conectividad densa entre expertos (patrón "dense", `pruning_mode: none` en la configuración). El checkpoint contiene exclusivamente el transformer de difusión en bf16 (10,2 GB); el VAE, el text encoder y el tokenizer son componentes congelados que no se duplican en este repositorio y deben enlazarse desde el checkpoint lingbot-va-posttrain-libero-long.

El entrenamiento parte de lingbot-va-base y aplica la receta de post-entrenamiento LIBERO-Long del proyecto upstream sobre las demostraciones de LIBERO-Goal, convertidas al formato LeRobot con disposición latente mediante el script `wan_va/dataset/libero_hdf5_to_lerobot.py`. Se realizaron 4.000 actualizaciones del optimizador con un batch efectivo de 120 (8 GPUs × 1 × 15 pasos de acumulación), usando AdamW (betas 0,9 y 0,95), weight decay 0,1, gradient clipping 2,0, pesos maestros en fp32 y cómputo en bf16. El lanzador es `scripts/less_fusion/train_libero.sh dense`.

## Capacidades

- Generación de acciones robóticas a partir de observaciones visuales e instrucciones de tarea (política vision-language-action).
- Control de manipulación en el conjunto de tareas LIBERO-Goal (10 tareas de manipulación con objetivo específico).
- Punto de partida para ajuste fino bajo patrones de conectividad alternativos entre expertos (fusión temprana de capas con N = 15, conexiones aleatorias con ρ = 0,5).
- Ejecución como política de difusión condicionada por texto e imagen dentro del pipeline LingBot-VA.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión general o audio: no disponible (la visión se emplea como entrada de la política robótica, no como capacidad de descripción general).

## Casos de uso

- Evaluación de referencia en LIBERO-Goal: ejecutar el checkpoint con `scripts/less_fusion/eval_pool_libero.sh 50 libero_goal` para obtener la tasa de éxito del patrón denso (96,4 %) y compararla con las variantes de fusión.
- Ajuste fino con fusión temprana de capas: inicializar desde este checkpoint (`LINGBOT_INIT=<directorio> bash scripts/less_fusion/train_libero.sh early`) para reproducir el brazo de fusión temprana con N = 15, que alcanza 97,6 % de éxito.
- Ajuste fino con conectividad aleatoria: inicializar el brazo aleatorio con ρ = 0,5 desde este checkpoint para estudiar la robustez del modelo a la poda de conexiones entre expertos.
- Investigación sobre redundancia de conectividad: usar el checkpoint como control denso en experimentos que comparan patrones de fusión en políticas Mixture-of-Transformers.
- Validación de pipelines de conversión de datos: servir como referencia para verificar la conversión de demostraciones LIBERO a formato LeRobot con disposición latente mediante `libero_hdf5_to_lerobot.py`.
- Reproducción de resultados del paper: replicar la Tabla 3 (entrada Dense en LIBERO-Goal) y la Tabla 12 (origen de los ajustes Early-layer-fusion y Random) del artículo arXiv:2611.37247.
- Benchmark de políticas robóticas en simulación: comparar la tasa de éxito frente a otros checkpoints de la colección "less-fusion-same-action" en las suites Spatial, Object y Goal.

## Benchmarks y rendimiento

| LIBERO | LIBERO-Goal (tasa de éxito, %) |
|---|:-:|
| Este checkpoint (Dense) | 96,4 |
| Early-layer fusion, N = 15 (ajustado desde este checkpoint) | 97,6 |
| Random, ρ = 0,5 (ajustado desde este checkpoint) | 94,0 |

Tasa de éxito en porcentaje, 10 tareas × 50 episodios por suite, según los resultados del paper. No se han publicado en la información disponible resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos del transformer en bf16 ocupan 10,2 GB; sumando el VAE, el text encoder y el tokenizer congelados del checkpoint lingbot-va-posttrain-libero-long, se requiere previsiblemente más de 16 GB de VRAM, aunque la cifra exacta no está disponible.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño de pesos, se necesitan GPUs con al menos 24 GB de VRAM para el transformer solo en bf16 (por ejemplo, RTX 3090/4090, A100, H100).
- ¿Cabe en GPU de consumo? El transformer en bf16 (10,2 GB) sí cabe en GPUs de consumo con 16 GB o más, pero el pipeline completo con los componentes congelados requiere verificación empírica; no disponible.
- Opciones de despliegue: el modelo se ejecuta mediante el repositorio GitHub del proyecto (scripts `eval_pool_libero.sh` y `train_libero.sh`) con la librería diffusers; no se documentan opciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento LIBERO-Goal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| less-fusion-lingbot-va-libero-goal-dense (este) | 5,09 B | no disponible | 96,4 % | Apache 2.0 | Hugging Face |
| Variante Early-layer fusion, N = 15 | no disponible | no disponible | 97,6 % | Apache 2.0 | Colección less-fusion-same-action |
| Variante Random, ρ = 0,5 | no disponible | no disponible | 94,0 % | Apache 2.0 | Colección less-fusion-same-action |
| lingbot-va-posttrain-libero-long | no disponible | no disponible | no disponible (suite LIBERO-Long) | Apache 2.0 | Hugging Face |

Las variantes de fusión se ajustaron desde este mismo checkpoint, por lo que comparten inicialización y receta; la comparación con modelos de otras familias de políticas VLA no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint contiene únicamente el transformer; sin el VAE, el text encoder y el tokenizer del checkpoint lingbot-va-posttrain-libero-long no es funcional de forma autónoma.
- Está especializado en LIBERO-Goal; su rendimiento en otras suites (Spatial, Object, Long) no está documentado y probablemente sea inferior.
- Los resultados proceden de simulación (LIBERO); no hay evidencia publicada de transferencia a robots reales.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible en el contexto de políticas robóticas; el modelo genera acciones, no texto libre.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe conservarse la atribución y las condiciones de la licencia del modelo base y del código upstream.
- Para producción: la receta de evaluación depende de variables de entorno (`LINGBOT_EVAL_CKPT`, `LIBERO_ROOT`) y de la estructura de directorios del repositorio GitHub; cualquier despliegue requiere reproducir ese pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Songyao-Jin/less-fusion-lingbot-va-libero-goal-dense
- Paper: https://arxiv.org/abs/2611.37247
- Página del proyecto: https://songyao-jin.github.io/less-fusion-same-action/
- Repositorio GitHub: https://github.com/Songyao-Jin/less-fusion-same-action
- Colección de checkpoints: https://huggingface.co/collections/Songyao-Jin/less-fusion-same-action-6b0e85b186dd80488c05bb77
- Modelo base: https://huggingface.co/robbyant/lingbot-va-base
- Checkpoint con componentes congelados: https://huggingface.co/robbyant/lingbot-va-posttrain-libero-long
