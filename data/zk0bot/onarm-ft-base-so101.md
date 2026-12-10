# zk0bot/onarm-ft-base-so101

## Resumen

`zk0bot/onarm-ft-base-so101` es un checkpoint de robótica basado en SmolVLA, un modelo vision-language-action (VLA) de la familia LeRobot orientado al control de brazos robóticos. Lo publica el usuario zk0bot como artefacto de estudio: es la celda "base" de un experimento 2x2 en el que se compara el ajuste fino directo del SmolVLA original frente al mismo ajuste aplicado sobre un modelo federado de zk0. No es el modelo que zk0 distribuye en producción, sino una copia de seguridad de checkpoint para reproducibilidad.

El modelo parte de `lerobot/smolvla_base` y se ha ajustado sobre 50 episodios reales de pick-and-place del dataset `lerobot/svla_so101_pickplace`, durante 10.000 pasos, con finalización el 19 de noviembre de 2026. El resultado es un checkpoint de aproximadamente 450 millones de parámetros (906,7 MB en safetensors) empaquetado con la librería LeRobot, incluyendo tokenizador y procesadores propios de la política.

Su relevancia es acotada y experimental: sirve como referencia de calibración ("antes" del entrenamiento federado) para quien quiera reproducir o auditar el estudio BENCH-003 REAL-1/REAL-2. No está pensado para despliegue general, sino como material de investigación en robótica de manipulación con SO-101.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action, familia LeRobot); detalles internos no disponibles |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a acciones robóticas, no a texto general) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 906.712.552 bytes) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `lerobot/smolvla_base`, un VLA de la familia SmolVLA empaquetado con LeRobot. La model card no detalla la arquitectura interna (composición del encoder visual, del componente lingüístico ni del cabezal de acciones), por lo que esos datos no están disponibles. El repositorio incluye `model.safetensors`, `config.json`, `train_config.json`, el directorio `tokenizer/` y los ficheros de procesador necesarios para cargar la política en LeRobot.

El entrenamiento consistió en 10.000 pasos de ajuste fino sobre 50 episodios de pick-and-place reales del dataset `lerobot/svla_so101_pickplace`, ejecutado en una DGX Spark (ruta local `/home/<spark-user>/muse-work/zk0-onarm-20261117/ft/outputs/ft_base/checkpoints/010000/pretrained_model`). No se documentan en la información disponible el número de tokens, la composición del dataset, ni si hubo RLHF o DPO; en el contexto de un VLA de manipulación, el "entrenamiento" se refiere a imitación sobre trayectorias, no a texto. El checkpoint se respaldó el 22 de noviembre de 2026 con el hash sha256 `aa520f20b488f6e927187022bbe17cef92201a42318235396bfcddb40fc6a7c4`. Forma parte de la preregistro "on-arm 2x2" (calibración BENCH-003 REAL-1/REAL-2), cuya celda comparativa es `zk0bot/onarm-ft-zk0-so101`.

## Capacidades

- Control de manipulación robótica: ejecuta políticas de pick-and-place sobre el brazo SO-101, condicionadas por observaciones visuales y una instrucción en lenguaje natural.
- Aprendizaje por imitación: reproduce trayectorias aprendidas de 50 episodios reales.
- Entrada vision-language-action: combina percepción visual y consigna textual para producir acciones (detalles de modalidades no disponibles).
- Integración con LeRobot: cargable mediante la librería `lerobot` con su tokenizador y procesadores incluidos.
- No se documentan capacidades de tool calling, agentes multi-paso, generación de texto general ni modo thinking.

## Casos de uso

- Reproducción de experimentos de investigación: sirve como celda de referencia "base" en el estudio 2x2 de zk0, permitiendo comparar el ajuste directo frente al ajuste sobre modelo federado.
- Auditoría de calibración BENCH-003: útil para verificar los resultados REAL-1/REAL-2 con el mismo dataset y número de pasos.
- Baseline para fine-tuning en SO-101: punto de partida para quien quiera ajustar SmolVLA sobre sus propios episodios de pick-and-place.
- Docencia y prototipado en robótica: ejemplo reproducible de pipeline LeRobot con dataset público de 50 episodios.
- Evaluación de robustez de políticas VLA: al ser un checkpoint fijo con hash verificable, permite medir degradación o variabilidad en despliegue.
- Estudio de eficiencia de entrenamiento: con 10.000 pasos sobre 50 episodios, sirve para analizar qué rendimiento se obtiene con recursos limitados en una DGX Spark.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia, un checkpoint de ~450 M parámetros en fp32 ocupa ~1,8 GB y en fp16 ~0,9 GB, pero no se confirma el dtype de despliegue.
- GPU recomendadas: no disponibles; el entrenamiento se realizó en una DGX Spark, lo que sugiere que la inferencia cabe en hardware de gama similar o inferior.
- Compatibilidad con GPU de consumo: probable por el tamaño del checkpoint, pero no confirmada en la información disponible.
- Opciones de despliegue: librería `lerobot` (formato nativo). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un VLA de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zk0bot/onarm-ft-base-so101 | 450.046.176 | no disponible | Pick-and-place SO-101 (VLA) | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | VLA base SmolVLA | no disponible en esta ficha | Hugging Face |
| zk0bot/onarm-ft-zk0-so101 | no disponible | no disponible | Pick-and-place SO-101 sobre modelo federado zk0 | no disponible en esta ficha | Hugging Face |
| ivelin/zk0-smolvla-fl | no disponible | no disponible | Modelo federado zk0 distribuido | no disponible en esta ficha | Hugging Face |

Los datos de los modelos comparables no aparecen en la información proporcionada; se listan por su relación directa con este checkpoint, no por especificaciones verificadas.

## Limitaciones y advertencias

- Es un artefacto de estudio y copia de seguridad de checkpoint; el autor indica explícitamente que no es el modelo zk0 distribuido.
- Entrenado solo con 50 episodios de pick-and-place: la generalización a otras tareas, objetos o entornos es muy limitada.
- No hay información sobre sesgos, alucinación (concepto poco aplicable a un VLA, pero sí a su componente lingüístico) ni robustez fuera de distribución.
- No se documentan idiomas soportados ni longitud de contexto; no debe asumirse comportamiento multilingüe.
- Licencia apache-2.0 permite uso comercial, pero la ausencia de evaluación de seguridad en robótica real exige validación previa antes de cualquier despliegue físico.
- No se especifican requisitos de hardware ni latencias, lo que complica planificar producción.
- El hash sha256 corresponde a la copia local previa a la subida; conviene verificarlo tras la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/zk0bot/onarm-ft-base-so101
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/lerobot/svla_so101_pickplace
- Dataset preservado: https://huggingface.co/datasets/zk0bot/preserved-lerobot-svla-so101-pickplace
- Celda comparativa: https://huggingface.co/zk0bot/onarm-ft-zk0-so101
- Modelo distribuido zk0: https://huggingface.co/ivelin/zk0-smolvla-fl
