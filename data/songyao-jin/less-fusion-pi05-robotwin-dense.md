# Songyao-Jin/less-fusion-pi05-robotwin-dense

## Resumen

less-fusion-pi05-robotwin-dense es un checkpoint de política robótica vision-language-action (VLA) desarrollado por Songyao-Jin y colaboradores, correspondiente al modelo π0.5 afinado sobre el conjunto de datos RoboTwin 2.0 con su conectividad de expertos nativa (patrón denso). El modelo parte de la arquitectura π0.5 de Physical Intelligence, una arquitectura de mezcla de transformadores (mixture-of-transformers, MoE) orientada a la generación de acciones robóticas a partir de observaciones visuales e instrucciones en lenguaje natural.

El checkpoint se publica como artefacto de reproducibilidad del artículo *Less Fusion, Same Action: Revisiting Redundant Connectivity in Mixture-of-Transformer based Robot Policy Models* (arXiv:2611.37247). Su propósito es servir tanto para evaluar la política densa de referencia sobre RoboTwin 2.0 como para inicializar experimentos de ajuste fino bajo distintos patrones de fusión (early-layer fusion y random). No es un modelo de propósito general: es un checkpoint de investigación para manipulación robótica en simulación.

El modelo cuenta con 3.616.757.520 parámetros (aproximadamente 3,6 mil millones) en pesos fp32 y un tamaño de repositorio de 14,5 GB. Está implementado en PyTorch para la ruta de openpi; la ruta JAX del framework no puede cargarlo. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-transformers (MoE) vision-language-action, basada en π0.5 |
| Parametros totales | 3.616.757.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; la ruta de servicio convierte el transformer a bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, fp32) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura π0.5, un sistema vision-language-action construido sobre una mezcla de transformadores (mixture-of-transformers) con conectividad entre expertos. El checkpoint corresponde específicamente a la variante de conectividad densa nativa, es decir, sin las modificaciones de fusión temprana ni de enrutamiento aleatorio que explora el artículo. El modelo predice secuencias de acciones robóticas a partir de observaciones visuales e instrucciones, con un horizonte de acción de 50 pasos del cual el cliente de RoboTwin 2.0 ejecuta 15 por inferencia.

El entrenamiento parte de los pesos liberados de `pi05_base` (convertidos a PyTorch) y se afina sobre el conjunto de datos LeRobot de RoboTwin 2.0 correspondiente a la configuración `pi05_robotwin_cotrain`, con 27.500 episodios. Se realizaron 200.000 pasos con un batch global de 128, tasa de aprendizaje máxima de 5e-5 con calentamiento de 2.000 pasos y decaimiento coseno hasta 5e-6, optimizador AdamW (betas 0,9 y 0,95), weight decay de 1e-10 y recorte de gradiente de 1,0. La precisión de entrenamiento fue fp32 para los pesos maestros con autocast en bf16 y sin EMA. El lanzador utilizado es `scripts/less_fusion/train_robotwin.sh dense` con `DECAY_LR=5e-6`.

## Capacidades

- Generación de acciones robóticas de manipulación a partir de observaciones visuales e instrucciones en lenguaje natural (política vision-language-action).
- Control de brazo robótico en tareas de manipulación simuladas sobre el benchmark RoboTwin 2.0 (50 tareas).
- Ejecución de secuencias de acción con horizonte de 50 pasos, de los cuales se ejecutan 15 por inferencia.
- Punto de partida para ajuste fino bajo patrones de fusión alternativos (early-layer fusion y random) mediante los scripts del repositorio.
- Integración con el servidor de políticas de openpi (`scripts/serve_policy.py`) y el cliente de RoboTwin 2.0.
- No se documentan capacidades de tool calling, razonamiento multi-paso genérico, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación de referencia en RoboTwin 2.0: servir este checkpoint con `serve_policy.py` y el cliente de RoboTwin 2.0 permite reproducir la fila Dense de la tabla 2 del artículo (80,35 % de éxito medio), sirviendo como línea base para comparar variantes de conectividad.
- Ajuste fino con fusión temprana: inicializar desde este directorio con `scripts/less_fusion/train_robotwin.sh early` y `INIT` apuntando al checkpoint permite reproducir el brazo de early-layer fusion (N = 9) del artículo.
- Ajuste fino con enrutamiento aleatorio: el mismo flujo con el brazo `random` (ρ = 0,5) parte de estos pesos, útil para estudiar el efecto del enrutamiento en políticas MoE.
- Investigación sobre conectividad en MoE: comparar el rendimiento de la conectividad densa frente a patrones dispersos sobre las mismas 50 tareas y los mismos episodios (100 por tarea) en entornos limpio y aleatorizado.
- Desarrollo de pipelines de manipulación simulada: integrar la política en entornos de simulación compatibles con RoboTwin 2.0 para probar estrategias de control antes de transferir a hardware.
- Reproducibilidad de resultados académicos: el `train_config.json` exportado y el `fusion.json` permiten auditar la configuración exacta del entrenamiento y verificar la coherencia del patrón de fusión.

## Benchmarks y rendimiento

Resultados del artículo sobre RoboTwin 2.0 (tasa de éxito en %, 50 tareas × 100 episodios, ajustes Easy y Hard):

| Modelo | Easy | Hard | Avg |
|---|:-:|:-:|:-:|
| Este checkpoint (Dense) | 80,20 | 80,50 | 80,35 |
| Early-layer fusion, N = 9 (afinado desde este) | 77,66 | 79,54 | 78,60 |
| Random, ρ = 0,5 (afinado desde este; media de tres máscaras) | 79,78 | 79,83 | 80,21 |

No se han publicado en la información disponible resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos se publican en fp32 (14,5 GB); la ruta de servicio convierte el transformer a bf16, lo que reduce el requisito, aunque no se especifica la cifra exacta en la información disponible.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del modelo (3,6 mil millones de parámetros) se requiere una GPU con suficiente memoria para cargar los pesos completos y el procesamiento visual asociado.
- ¿Cabe en GPU de consumo? No disponible; dependerá de la conversión a bf16 y de la memoria adicional para activaciones y procesamiento de imágenes.
- Opciones de despliegue: servidor de políticas de openpi (`python scripts/serve_policy.py --port 8000 policy:checkpoint --policy.config=pi05_robotwin_cotrain --policy.dir=$ckpt`) con el cliente de RoboTwin 2.0. No se documentan rutas vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento RoboTwin 2.0 (Avg) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| less-fusion-pi05-robotwin-dense (este) | 3,62 B | no disponible | 80,35 % | Apache 2.0 | Hugging Face |
| Early-layer fusion, N = 9 (derivado) | no disponible | no disponible | 78,60 % | Apache 2.0 | Reproducible con el código liberado; no re-alojado |
| Random, ρ = 0,5 (derivado) | no disponible | no disponible | 80,21 % | Apache 2.0 | Reproducible con el código liberado; no re-alojado |

No se dispone en la información proporcionada de comparaciones con otras políticas VLA de la misma categoría (por ejemplo, otros checkpoints de π0.5 u otras arquitecturas de manipulación). Indíquese como no disponible.

## Limitaciones y advertencias

- El modelo está especializado en manipulación robótica simulada sobre RoboTwin 2.0; no es un modelo de lenguaje general ni un asistente conversacional.
- Solo es cargable por la ruta PyTorch de openpi; la ruta JAX no lo soporta.
- El checkpoint se publica en fp32, lo que incrementa los requisitos de almacenamiento y memoria frente a una versión bf16.
- Los resultados de éxito (80,35 % medio) se obtuvieron en simulación; no hay evidencia en la información disponible de transferencia a hardware real.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones idiomáticas específicas; el modelo no genera texto libre, por lo que estos riesgos no aplican de la misma forma que en un LLM.
- La licencia Apache 2.0 permite uso comercial, pero el uso previsto es de investigación y evaluación en robótica; verificar la compatibilidad de licencias de los datos de RoboTwin 2.0 antes de un despliegue comercial.
- El patrón de fusión se lee desde `fusion.json`; si se definen variables `PI05_FUSION*`, deben coincidir con el patrón registrado, o la carga puede fallar.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar un despliegue en producción sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/Songyao-Jin/less-fusion-pi05-robotwin-dense
- Paper: https://arxiv.org/abs/2611.37247
- Página del proyecto: https://songyao-jin.github.io/less-fusion-same-action/
- GitHub: https://github.com/Songyao-Jin/less-fusion-same-action
- Colección de checkpoints: https://huggingface.co/collections/Songyao-Jin/less-fusion-same-action-6b0e85b186dd80488c05bb77
