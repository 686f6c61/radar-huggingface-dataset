# zk0bot/study001-specialist-exp-eye-drops

## Resumen

study001-specialist-exp-eye-drops es un checkpoint de investigación publicado por el usuario zk0bot dentro del proyecto zk0 (Study 001). Se trata de un modelo de política robótica (vision-language-action) derivado de `lerobot/smolvla_base`, afinado específicamente para una única tarea manipulativa: mover un frasco de colirio hasta su cesta objetivo (`eye_drops_to_basket`). No es un modelo de lenguaje general, sino un artefacto de estudio que sirve como referencia de techo ("fair specialist baseline") en una comparativa entre entrenamiento centralizado y federado.

La variante "expert-only" implica que solo se entrenan las capas de experto de acción (un ámbito de 155 tensores), manteniendo congelado el resto del modelo base durante 3.000 pasos sobre 50 demostraciones de ArmnetBench. El checkpoint final registra una pérdida de entrenamiento de 0,088. Cuenta con 450.046.176 parámetros y un repositorio de 0,9 GB en formato safetensors.

Es relevante en el contexto de la investigación en robótica y aprendizaje federado: proporciona un punto de comparación reproducible con el que medir si las variantes federadas del mismo modelo (como `ivelin/zk0-smolvla-fl`) alcanzan el rendimiento de un especialista entrenado de forma centralizada bajo el mismo ámbito de entrenamiento. No está pensado para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en SmolVLA (`lerobot/smolvla_base`); detalles internos no disponibles |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), con `config.json`, `train_config.json`, `tokenizer/` y ficheros de procesador (empaquetado de política LeRobot) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/smolvla_base`, un modelo de política vision-language-action del ecosistema LeRobot. La ficha del autor no detalla la arquitectura interna (número de capas, dimensión de atención, mecanismo de fusión visión-lenguaje-acción), por lo que esos datos no están disponibles. Lo que sí se especifica es el régimen de entrenamiento: solo se actualizan las capas de experto de acción, un ámbito de 155 tensores, mientras el resto de los pesos permanece congelado.

El ajuste se realizó durante 3.000 pasos sobre 50 demostraciones de la tarea `eye_drops_to_basket` procedentes de ArmnetBench, alcanzando una pérdida final de entrenamiento de 0,088. No se menciona el uso de RLHF, DPO ni ninguna técnica de alineación adicional; tampoco se documentan innovaciones técnicas específicas más allá del entrenamiento restringido al experto de acción.

## Capacidades

- Ejecución de una única tarea de manipulación robótica: trasladar un frasco de colirio a su cesta objetivo.
- Control de política visuomotora a partir de observaciones visuales, en el marco de LeRobot.
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas ni visión descriptiva.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, audio, etc.): no disponibles.

## Casos de uso

- Referencia de techo en estudios de aprendizaje federado: se usa como baseline centralizado contra el que se compara el rendimiento de variantes federadas del mismo modelo en la tarea de colirio, garantizando que ambos brazos se entrenaron bajo el mismo ámbito de 155 tensores.
- Reproducibilidad de experimentos: al publicar pesos, configuración de modelo y configuración de entrenamiento, permite a otros investigadores repetir el ajuste de 3.000 pasos sobre las 50 demostraciones de ArmnetBench.
- Evaluación de entrenamiento restringido al experto: sirve para medir cuánto rendimiento se conserva cuando solo se ajustan las capas de acción frente a un fine-tune completo (`zk0bot/study001-specialist-eye-drops`).
- Docencia y divulgación sobre VLA: como ejemplo compacto (450 M de parámetros, 0,9 GB) de cómo se empaqueta una política LeRobot con tokenizer y procesador.
- Punto de partida para nuevas tareas de manipulación: el checkpoint puede reutilizarse como inicialización para ajustar el experto de acción en tareas análogas de recogida y colocación.
- Auditoría de pipelines de entrenamiento: la pérdida final de 0,088 y el ámbito de tensores documentado permiten verificar la integridad de un pipeline de entrenamiento antes de escalar a otros brazos del estudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento documentado es la pérdida final de entrenamiento de 0,088 tras 3.000 pasos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 450 M de parámetros, los pesos en precisión nativa ocuparían aproximadamente 0,9 GB en fp16, pero no se documenta el consumo real de memoria durante la inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamaño de pesos sugiere que cabría en GPU de consumo, pero no hay confirmación del autor.
- Opciones de despliegue: empaquetado como política LeRobot (tokenizer y ficheros de procesador incluidos); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que además no son adecuados para un modelo de acción.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| study001-specialist-exp-eye-drops | 450.046.176 | no disponible | eye_drops_to_basket (experto de acción) | Apache 2.0 | Hugging Face (zk0bot) |
| zk0bot/study001-specialist-eye-drops | no disponible | no disponible | eye_drops_to_basket (fine-tune completo) | no disponible | Hugging Face (zk0bot) |
| ivelin/zk0-smolvla-fl | no disponible | no disponible | modelo federado del proyecto zk0 | no disponible | Hugging Face (ivelin) |
| lerobot/smolvla_base | no disponible | no disponible | base VLA de LeRobot | no disponible | Hugging Face (lerobot) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de estudio y una copia de seguridad de checkpoint; el autor indica explícitamente que no es el modelo distribuido del proyecto zk0.
- Especializado en una única tarea (`eye_drops_to_basket`); no generaliza a otras tareas sin un nuevo ajuste.
- Entrenado solo sobre 50 demostraciones, lo que limita la cobertura de variaciones visuales y de posiciones de los objetos.
- No se documentan sesgos, riesgos de alucinación ni comportamiento fuera de distribución; al ser un modelo de acción, el riesgo relevante es la ejecución de movimientos incorrectos en el robot.
- Idiomas soportados no disponibles; no se puede asumir soporte multilingüe.
- Licencia Apache 2.0, que permite uso comercial, pero el autor no valida el modelo para producción.
- No se documentan requisitos de seguridad para el despliegue físico en un robot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zk0bot/study001-specialist-exp-eye-drops
- Variante de fine-tune completo: https://huggingface.co/zk0bot/study001-specialist-eye-drops
- Modelo distribuido del proyecto zk0: https://huggingface.co/ivelin/zk0-smolvla-fl
- Modelo base: https://huggingface.co/lerobot/smolvla_base
