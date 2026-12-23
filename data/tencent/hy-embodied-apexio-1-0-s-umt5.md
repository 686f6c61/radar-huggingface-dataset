# tencent/Hy-Embodied-Apexio-1.0-s-umt5

## Resumen

Hy-Embodied-Apexio-1.0-s-umt5 es un checkpoint preentrenado del núcleo PerAction de Hy-Embodied-Apexio-1.0 (Hy-Apexio), un sistema de IA encarnada desarrollado por Tencent Robotics X, Futian Laboratory y Tencent Hy Team. Se trata del tier `s` con UMT5-small-trim32k como módulo Cognition-Sys1 entrenado, y está entrenado desde cero sobre el espacio de estado-acción `pose100` de 100 dimensiones de cuerpo completo compartido por todos los preentrenamientos de embodiment. Su propósito es servir como punto de partida para postentrenamiento en un robot objetivo.

El modelo combina un núcleo PerAction basado en Mixture-of-Transformers (1,46B parámetros) con un codificador de texto UMT5-small recortado a un vocabulario de 32k tokens (35M parámetros). El núcleo se organiza en expertos de Percepción, Acción y Predicción con multiplicadores FFN de 4/6/2, y produce tokens de objetivo que se cachean fuera del bucle de control, lo que permite una latencia de acción de 17,5 ms.

Es relevante porque propone una interfaz común (`pose100`) para múltiples morfologías de robot, de modo que el postentrenamiento solo requiere recortar las proyecciones al cuerpo del robot destino y ajustar sobre demostraciones LeRobot v3, en lugar de entrenar un modelo específico desde cero.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (PerAction core) + UMT5-small encoder (Cognition-Sys1) |
| Parámetros totales | 1.216.584.925 (metadatos del Hub); 1,46B PerAction + 35M Cognition-Sys1 según la model card |
| Parámetros activos | No disponible (MoE con expertos Percepción/Acción/Predicción, multiplicadores FFN 4/6/2; no se detalla el número activo por token) |
| Longitud de contexto | No disponible (vocabulario UMT5 recortado a 32k tokens; no se especifica ventana de contexto) |
| Tipos de cuantización | No disponible (pesos publicados en bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, format_version 4) + YAML de configuración + tokenizer UMT5 |

## Arquitectura y entrenamiento

El núcleo PerAction es un Mixture-of-Transformers de anchura 1024 y profundidad 28 (16 cabezas), con tres expertos especializados (Percepción, Acción y Predicción) cuyos FFN tienen multiplicadores 4, 6 y 2 respectivamente, sumando 1,46B parámetros. La entrada de instrucción en lenguaje natural se procesa mediante Cognition-Sys1, un codificador UMT5-small con vocabulario recortado a 32k tokens (35M parámetros), leído por un Perceiver pool de profundidad 2 sobre la instrucción desnuda. El embedding del vocabulario permanece congelado y se entrena a una tasa de aprendizaje de 0,1x; sus tokens de objetivo se cachean fuera del bucle de control, lo que reduce la latencia del lazo de acción.

El modelo se entrena desde cero sobre el espacio de estado-acción `pose100` de 100 dimensiones, compartido por todos los embodiments de preentrenamiento. La model card menciona flow-matching como técnica asociada al pipeline, aunque no se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El checkpoint se distribuye con las cabezas de lectura inicializadas desde cero, tal como las inicia el postentrenamiento, y requiere recortar las proyecciones de 100 dimensiones al cuerpo del robot destino mediante `apexio-peraction checkpoint init`.

## Capacidades

- Generación de acciones motoras de cuerpo completo en el espacio `pose100` de 100 dimensiones, compartido entre morfologías.
- Codificación de instrucciones en lenguaje natural mediante Cognition-Sys1 (UMT5-small recortado).
- Predicción de estado futuro mediante el experto de Predicción del Mixture-of-Transformers.
- Percepción visual mediada por un codificador DINOv3 externo (repositorio con acceso restringido).
- Soporte de postentrenamiento sobre demostraciones LeRobot v3 y recorte a embodiments específicos (por ejemplo, `robotwin_joint14`).
- Inferencia de baja latencia: 17,5 ms de latencia de acción en el tier `s`.
- No es un modelo de chat ni de generación de texto general; es un modelo de robótica y IA encarnada.

## Casos de uso

- Postentrenamiento para un robot manipulador concreto: recortar las proyecciones `pose100` al cuerpo del robot con `apexio-peraction checkpoint init --embodiment` y ajustar sobre demostraciones LeRobot v3, aprovechando que el núcleo ya está preentrenado sobre estado-acción de cuerpo completo.
- Control de brazos robóticos en tareas de pick-and-place: el experto de Acción produce comandos articulares a 17,5 ms de latencia, adecuado para lazos de control en tiempo real.
- Investigación en world models robóticos: el experto de Predicción permite evaluar la dinámica del entorno antes de ejecutar una acción, útil para planificación basada en modelo.
- Benchmarking en simulación RoboTwin 2.0: la receta de postentrenamiento incluida en el repo (`robotwin_joint14`, `data=robotwin`) permite reproducir resultados en entornos simulados antes de transferir a hardware.
- Desarrollo de agentes encarnados multi-paso: la combinación de instrucción en lenguaje natural (Cognition-Sys1) y acciones continuas permite encadenar subtareas descritas textualmente.
- Prototipado de nuevos embodiments: al compartir el espacio `pose100`, un equipo puede validar un robot nuevo con postentrenamiento ligero en lugar de entrenar desde cero.
- Integración en pipelines de datos LeRobot v3: el formato de demostraciones estándar facilita reutilizar datasets existentes para ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta latencias de acción por tier: 7,8 ms para `nano`, 17,5 ms para `s` y 28,1 ms para `m`. No se incluyen métricas de éxito en tareas, MMLU, HumanEval ni comparativas numéricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 2,5 GB para 1,22B parámetros (1,216.584.925 pesos), más overhead de activaciones; el tamaño del repo es de 2,6 GB.
- GPU recomendadas: no se especifican en la model card; por tamaño, cabe en GPUs consumer como RTX 4090 (24 GB) y en GPUs de datacenter como A100 (40/80 GB) o H100 (80 GB).
- Cabe en GPU consumer: sí, con margen amplio en cualquier GPU con 6 GB o más en bf16.
- Opciones de despliegue: el paquete oficial `apexio-peraction` (instalable con `pip install -e "packages/apexio-peraction[train]"`), con carga vía `PerActionCore.from_pretrained(..., dtype=torch.bfloat16)`. No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI; el modelo no es un LLM de texto estándar.
- Latencia y throughput estimados: latencia de acción de 17,5 ms en el tier `s` según la model card. El throughput no se detalla.
- Requisito adicional: el codificador DINOv3 es un repositorio con acceso restringido y requiere autenticación con una cuenta autorizada por Meta.

## Comparativa con modelos similares

| Modelo | Tier | Parámetros PerAction | Cognition-Sys1 | Latencia de acción | Licencia |
|---|---|---|---|---|---|
| Hy-Embodied-Apexio-1.0-nano-umt5 | nano | 0,47B | UMT5-small-trim32k (congelado) | 7,8 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-s-hy05 | s | 1,46B | HY-Embodied-0.5 (entrenado) | 17,5 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-s-rynn1.1 | s | 1,46B | RynnBrain1.1-2B (entrenado) | 17,5 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-m-umt5 | m | 3,26B | UMT5-small-trim32k (congelado) | 28,1 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-s-umt5 (este) | s | 1,46B | UMT5-small-trim32k (entrenado) | 17,5 ms | Apache-2.0 |

Todos los checkpoints de la familia comparten el espacio `pose100`, la licencia Apache-2.0 y el pipeline de postentrenamiento; difieren en el tier de tamaño, el codificador Cognition-Sys1 y si este está entrenado o congelado. No se dispone de comparativas con modelos de robótica de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint preentrenado, no un modelo listo para producción: las cabezas de lectura se inicializan desde cero y requieren postentrenamiento sobre el robot destino.
- No es un modelo de texto general: no debe evaluarse con benchmarks de LLM (MMLU, HumanEval, GSM8K) ni usarse para generación de texto conversacional.
- La longitud de contexto no está documentada, lo que impide estimar el límite de instrucciones o historiales largos.
- Los idiomas soportados no están documentados; el vocabulario UMT5 recortado a 32k tokens puede limitar la cobertura lingüística respecto al UMT5 completo.
- Dependencia de un codificador DINOv3 con acceso restringido: sin autenticación autorizada por Meta, el pipeline de percepción no funciona.
- No se publican métricas de éxito en tareas ni de robustez; el rendimiento real en hardware debe validarse tras el postentrenamiento.
- El espacio `pose100` de 100 dimensiones puede no representar morfologías muy alejadas de las usadas en preentrenamiento; el recorte de proyecciones puede degradar el rendimiento en robots atípicos.
- Riesgo de alucinación en la interpretación de instrucciones: al ser un modelo de acción, una instrucción ambigua puede traducirse en comandos motores incorrectos sin señal de incertidumbre documentada.
- La licencia Apache-2.0 permite uso comercial, pero las dependencias externas (DINOv3) tienen sus propias condiciones que deben verificarse.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-umt5
- Colección de modelos: https://huggingface.co/collections/tencent/hy-embodied-apexio-10
- Paper (arXiv): https://arxiv.org/abs/2612.13810
- Repositorio de código: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0
- Página del proyecto: https://tairos.tencent.com/openSourceModels/hy-embodied-apexio-1.0
- Documentación de postentrenamiento: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0/blob/main/docs/agent/post_train.md
- Checkpoint hermano nano-umt5: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-nano-umt5
- Checkpoint hermano s-hy05: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-hy05
- Checkpoint hermano m-umt5: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-umt5
- Checkpoint postentrenado RoboTwin: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin
