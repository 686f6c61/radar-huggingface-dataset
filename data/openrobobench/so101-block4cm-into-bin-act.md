# openrobobench/so101-block4cm-into-bin-act

## Resumen

`so101-block4cm-into-bin-act` es una política robótica de imitación publicada por OpenRoboBench como baseline de referencia para la misión pública `so101_back_sim.block4cm_into_bin_v2` (M01) dentro de su banco de evaluación. No es un modelo de lenguaje: es un controlador visuomotor entrenado con el algoritmo ACT (Action Chunking with Transformers) de LeRobot, que a partir de imágenes de dos cámaras (frontal y de muñeca) y las 6 posiciones articulares del brazo SO-101 predice 6 objetivos articulares en bloques de hasta 100 acciones.

El modelo se entrenó con 50 demostraciones teleoperadas en simulación (11.329 fotogramas a 30 fps) durante 20.000 pasos con batch 16, optimizador AdamW y tasa de aprendizaje 1e-5. Su propósito explícito es servir de comprobación de infraestructura: verificar que el servidor de políticas, la conexión y el flujo de evaluación funcionan antes de sustituirlo por una política propia. Con 51,7 millones de parámetros y 0,2 GB de pesos, es un modelo pequeño y desplegable en hardware modesto.

Su relevancia radica en que estandariza el formato de entrega (LeRobot v0.7.0, safetensors, preprocesadores y postprocesadores versionados con hashes) y en que fija una línea base reproducible con licencia permisiva CC BY 4.0 para comparar políticas en tareas de manipulación pick-and-place.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers); backbone de visión ResNet-18 |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación por chunk de 100 acciones) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión nativa; no se documenta cuantización) |
| Idiomas soportados | no disponible (modelo robótico; sin capacidades lingüísticas) |
| Licencia | CC BY 4.0 (crédito requerido: "OpenRoboBench baseline (so101_m01_act)") |
| Formato de pesos | safetensors (model.safetensors) + config.json y pre/postprocesadores en JSON y safetensors |

## Arquitectura y entrenamiento

ACT es una política de imitación basada en transformer que predice secuencias de acciones (chunks) en lugar de una acción aislada, lo que reduce el error acumulado de composición y suaviza la ejecución. En esta instancia la entrada visual se procesa con un ResNet-18 preentrenado en ImageNet (pesos originales de torchvision, BSD-3-Clause) que se ha entrenado dentro de `model.safetensors`; la model card indica que `pretrained_backbone_weights` está vacío y que no se descarga nada adicional al cargar. Las entradas son las imágenes de las cámaras frontal y de muñeca junto con las 6 posiciones articulares, y la salida son 6 objetivos articulares por paso, en chunks de 100 acciones.

El entrenamiento se realizó sobre 50 demostraciones de la misión en simulación (11.329 fotogramas a 30 fps), con 20.000 pasos, batch de 16, AdamW y lr 1e-5. No se documenta en la información disponible el uso de RLHF, DPO ni refuerzo; es entrenamiento supervisado por imitación. Tampoco se detalla la composición exacta del dataset ni si hubo aumento de datos.

## Capacidades

- Control visuomotor de manipulación pick-and-place en el brazo SO-101 dentro del simulador de OpenRoboBench.
- Política de imitación con predicción por chunks de 100 acciones (action chunking).
- Fusión de dos vistas de cámara (frontal y de muñeca) con el estado articular de 6 grados de libertad.
- Salida de 6 objetivos articulares por paso, compatible con el servidor de políticas de LeRobot v0.7.0.
- Carga mediante `lerobot-policy-server --model.repo_or_path=<carpeta>`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Verificación de infraestructura de evaluación: cargar el modelo con `lerobot-policy-server` y ejecutar la misión M01 para comprobar que el servidor, la conexión y el flujo de envío a OpenRoboBench funcionan antes de entrenar una política propia.
- Línea base reproducible en experimentos de manipulación: usar sus resultados en la misión `so101_back_sim.block4cm_into_bin_v2` como referencia cuantitativa para medir la mejora de políticas propias con el mismo protocolo.
- Desarrollo de pipelines de entrenamiento con LeRobot: el repositorio incluye preprocesadores y postprocesadores versionados con hashes, útiles para validar el formato de datos y la normalización de observaciones y acciones.
- Pruebas de integración de simulación a robot: al estar entrenado en simulación sobre el SO-101, sirve para ensayar el bucle observación-acción y el formateo de comandos articulares antes de pasar a hardware real.
- Docencia y formación en imitación robótica: es un ejemplo compacto (51,7 M de parámetros, 0,2 GB) de ACT con dataset, configuración y pesos completos, adecuado para explicar action chunking y entrenamiento por demostraciones.
- Comparación de algoritmos de imitación: al ser un baseline público con licencia CC BY 4.0, permite sustituir ACT por otras políticas manteniendo el mismo dataset y la misma métrica de misión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros y pesos en safetensors de 0,2 GB, la huella en memoria es del orden de cientos de megabytes, muy por debajo de cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM es suficiente, incluida una GPU integrada o CPU para inferencia.
- Cabe en GPU consumer: sí, con margen amplio; también es viable en CPU, aunque la latencia dependerá del backbone ResNet-18 y del bucle de control.
- Opciones de despliegue: `lerobot-policy-server` de LeRobot v0.7.0 (comando documentado en la model card); no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia estructural, este modelo se sitúa en la categoría de políticas ACT de LeRobot para brazos SO-101, pero no se han facilitado parámetros, contexto ni resultados de otras políticas de la misma misión.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| so101-block4cm-into-bin-act | 51.668.614 | no disponible | no disponible | CC BY 4.0 | Hugging Face (openrobobench) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un baseline de referencia y no está ajustado para ganar: la propia model card indica que su función es comprobar la infraestructura, no maximizar el rendimiento en la misión.
- Entrenado únicamente en simulación con 50 demostraciones de una sola misión; no hay evidencia de transferencia a robot real ni de generalización a otras tareas u objetos.
- No es un modelo de lenguaje: carece de comprensión de instrucciones en lenguaje natural, razonamiento y capacidades multilingües.
- Riesgo de sobreajuste al dataset reducido (11.329 fotogramas): el comportamiento fuera de la distribución de las demostraciones no está caracterizado.
- La licencia CC BY 4.0 exige atribución ("OpenRoboBench baseline (so101_m01_act)"); LeRobot (Apache-2.0) no está incluido en el repositorio y el backbone parte de pesos ResNet-18 de torchvision (BSD-3-Clause).
- Dependencia de versión: la carga está documentada para LeRobot v0.7.0; versiones distintas pueden requerir ajustes en la configuración o en los preprocesadores.
- No se documentan sesgos, tasas de alucinación ni límites de contexto aplicables, al no tratarse de un modelo generativo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/openrobobench/so101-block4cm-into-bin-act
- OpenRoboBench: https://openrobobench.org
- Guía de OpenRoboBench: https://openrobobench.org/guide
- Página de envío (para obtener `server.yaml`): https://openrobobench.org/submit
- Dataset: openrobobench/so101-block4cm-into-bin (referenciado en los tags y en la model card)
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
