# siamaky1984/smolvla_test

## Resumen

SmolVLA es un modelo compacto de vision-lenguaje-acción (VLA) desarrollado en el ecosistema LeRobot de Hugging Face, diseñado para control robótico de bajo coste computacional. El modelo combina percepción visual y comprensión del lenguaje con la generación directa de acciones motoras, lo que permite desplegarlo en hardware de consumo en lugar de requerir infraestructura de centro de datos. Con aproximadamente 450 millones de parámetros, se posiciona como una alternativa eficiente frente a VLA de mayor tamaño como OpenVLA (7B) o RT-2-X (55B).

El repositorio `siamaky1984/smolvla_test` es un ajuste fino (fine-tune) del checkpoint base `lerobot/smolvla_base` sobre el dataset `lerobot/svla_so100_pickplace`, orientado a tareas de recogida y colocación (pick-and-place) con el brazo robótico SO-100. Se trata de un artefacto de pruebas aislado (0 descargas, 0 likes) publicado bajo licencia Apache 2.0 y con formato de pesos safetensors compatible con la librería LeRobot.

Su relevancia radica en que demuestra el flujo completo de entrenamiento y evaluación de políticas VLA en hardware asequible, reduciendo la barrera de entrada para investigación en robótica y manipulación robótica desde el laboratorio hasta el entorno doméstico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) — no se detalla en la model card el backbone exacto (transformer multimodal) |
| Parámetros totales | 450.046.176 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible explícitamente en la card; el formato safetensors permite conversión posterior (GGUF, INT8/INT4) mediante herramientas externas |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SmolVLA es un modelo vision-lenguaje-acción: procesa observaciones visuales (imágenes de cámara) y comandos en lenguaje natural, y produce directamente acciones motoras para un robot. El modelo base `lerobot/smolvla_base` está publicado por Hugging Face en el marco del proyecto LeRobot y referenciado en el paper arXiv:2506.01844. El checkpoint aquí descrito es un ajuste fino supervised sobre un dataset de demostraciones teleoperadas `lerobot/svla_so100_pickplace`, que contiene episodios de recogida y colocación grabados con el brazo SO-100.

La model card no detalla el dataset de preentrenamiento original, el número de tokens, la composición del corpus ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones específicas como decodificación especulativa o atención lineal. Para detalles arquitectónicos de SmolVLA se remite al paper arXiv:2506.01844 y a la documentación de LeRobot.

## Capacidades

- Generación de acciones motoras a partir de observaciones visuales y comandos en lenguaje natural.
- Percepción visual y comprensión del lenguaje combinadas en un único modelo (multimodal visión+lenguaje+acción).
- Ejecución de políticas de manipulación robótica de tipo pick-and-place aprendidas por imitación.
- Compatibilidad con el robot SO-100 (follower) mediante la librería LeRobot.
- Integración nativa con el pipeline de LeRobot (`lerobot-train`, `lerobot-record`) para entrenamiento y rollout.
- Inferencia en hardware de consumo, según declara la model card.
- Soporte multilingüe: no disponible.
- Tool calling / function calling: no disponible.
- Modo thinking o razonamiento extendido: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- **Investigación en manipulación robótica con presupuesto reducido**: usar el checkpoint como punto de partida para reproducir experimentos de imitación con SO-100 en laboratorios con GPU consumer, sin necesidad de clústeres.
- **Prototipado rápido de tareas pick-and-place**: ajustar `siamaky1984/smolvla_test` sobre nuevos datasets LeRobot para validar en horas, no días, si un pipeline de manipulación funciona antes de escalar la recolección de datos.
- **Demostraciones educativas de VLA**: emplear el modelo en asignaturas de robótica y aprendizaje por refuerzo por su tamaño manejable (≈450 M) y su integración con LeRobot.
- **Benchmarking local de políticas robóticas**: ejecutar `lerobot-record` con el robot SO-100 para comparar tasas de éxito frente a otras políticas (ACT, Diffusion Policy) en el mismo dataset.
- **Evaluación de transferencia del base al dominio**: este checkpoint es un estudio de caso de fine-tuning de `lerobot/smolvla_base` y puede usarse para analizar cuánto mejora el ajuste fino en una tarea concreta respecto al modelo base.
- **Automatización de tareas repetitivas de laboratorio o taller con SO-100**: alimentar el modelo con cámaras cenitales y comandos en lenguaje natural para que ejecute secuencias de recogida y colocación repetidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, comparativas numéricas ni métricas de evaluación del checkpoint. Para resultados del modelo SmolVLA de referencia se remite al paper arXiv:2506.01844.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16 con 450 M de parámetros: aproximadamente 1 GB de pesos más activaciones y búferes de imagen; estimación razonable de 2–4 GB totales en placa.
- Cuantización INT8/INT4 (no documentada oficialmente, pero factible por formato safetensors) permitiría bajar por debajo de 1 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente según la propia card, que afirma despliegue en hardware de consumo. GPU de centro de datos (A100, H100) no son necesarias, aunque pueden usarse para entrenamiento acelerado.
- Compatibilidad con GPU consumer: sí, incluida gama RTX y previsiblemente Apple Silicon vía MPS en LeRobot.
- Opciones de despliegue: LeRobot (librería oficial y formato nativo), PyTorch sobre CUDA/MPS. vLLM, llama.cpp, Ollama y TGI no son compatibles de forma nativa con el formato de política robótica de LeRobot.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del robot, de la tasa de cámaras y del subsistema de control.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `siamaky1984/smolvla_test` (fine-tune) | ≈450 M | no disponible | VLA (LeRobot) | Apache 2.0 | Hugging Face |
| `lerobot/smolvla_base` | ≈450 M | no disponible | VLA (LeRobot) | Apache 2.0 | Hugging Face (oficial) |
| ACT (LeRobot) | ≈80 M | no disponible | Imitación supervised | Apache 2.0 | LeRobot / HF |
| Diffusion Policy (LeRobot) | no disponible | no disponible | Imitación generativa | Apache 2.0 | LeRobot / HF |
| OpenVLA | ≈7 B | no disponible | VLA | Apache 2.0 (según versión) | Hugging Face |

La diferencia clave del checkpoint evaluado frente al `smolvla_base` es el ajuste fino sobre `lerobot/svla_so100_pickplace`; frente a ACT y Diffusion Policy, SmolVLA añade condicionamiento por lenguaje. No se dispone de números de rendimiento comparativos en la información facilitada.

## Limitaciones y advertencias

- **Repositorio de pruebas**: 0 descargas y 0 likes, creado y actualizado el mismo día (2026-12-29); no debe tratarse como un checkpoint validado para producción.
- **Dataset restringido**: entrenado sobre un único dataset (`svla_so100_pickplace`), por lo que la política está especializada en pick-and-place con SO-100 y no generaliza fuera de ese dominio sin reajuste.
- **Sesgos y alucinación**: al ser un modelo de acción, el fallo típico es la ejecución de trayectorias incorrectas o inseguras; no debe operarse sobre el robot sin mecanismos de parada de emergencia y verificación de seguridad externa.
- **Carencia de documentación**: no se especifican idiomas soportados, contexto, datos de entrenamiento ni benchmarks, lo que impide estimar fiabilidad fuera de la tarea objetivo. La model card menciona además `--policy.type=act` en el ejemplo de entrenamiento, lo que induce a confusión sobre si el checkpoint es realmente SmolVLA o ACT; conviene verificar antes de usarlo.
- **Licencia**: Apache 2.0 permite uso comercial, pero el checkpoint conserva la licencia del modelo base `lerobot/smolvla_base`, que debe respetarse.
- **Sin soporte de inferencia estándar**: no puede servirse con vLLM/Ollama/TGI; requiere el runtime de LeRobot y un robot físico o simulado.
- **Caveat de producción**: para uso real sería preferible partir del `lerobot/smolvla_base` oficial y entrenar con datasets propios más amplios, no reutilizar este artefacto de prueba.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/siamaky1984/smolvla_test
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Dataset de entrenamiento: https://huggingface.co/datasets/lerobot/svla_so100_pickplace
