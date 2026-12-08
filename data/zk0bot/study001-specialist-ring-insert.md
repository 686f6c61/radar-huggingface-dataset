# zk0bot/study001-specialist-ring-insert

## Resumen

`zk0bot/study001-specialist-ring-insert` es una política robótica especialista de tarea única construida sobre SmolVLA y afinada con LeRobot. El modelo parte de `lerobot/smolvla_base` y se ha entrenado durante 3.000 pasos exclusivamente para la tarea `ring_insert` (insertar un anillo), utilizando 50 demostraciones humanas del conjunto ArmnetBench. Con 450.046.176 parámetros (aproximadamente 450 millones), es un modelo de visión-lenguaje-acción (VLA) orientado a control robótico, no a generación de texto general.

El modelo forma parte del Estudio 001 (2026-11) del proyecto zk0, cuyo objetivo es comparar distintas estrategias de entrenamiento: especialistas de tarea única, modelos multi-tarea centralizados y modelos federados. En este contexto, el especialista actúa como "techo de referencia" (reference ceiling): representa el mejor rendimiento alcanzable cuando el modelo solo debe aprender una tarea, y sirve de vara de medir para las demás variantes del estudio.

Es importante subrayar que se trata de un artefacto de estudio y una copia de seguridad de checkpoint, no del modelo zk0 distribuido oficialmente (que es `ivelin/zk0-smolvla-fl`). El repositorio contiene los pesos en `model.safetensors`, junto con `config.json`, `train_config.json` y los ficheros de empaquetado de política de LeRobot (tokenizer y procesadores). Su relevancia es fundamentalmente metodológica y de reproducibilidad para investigación en robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action, base `lerobot/smolvla_base`) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 906.712.552 bytes) |

## Arquitectura y entrenamiento

El modelo es un SmolVLA, es decir, una política de visión-lenguaje-acción de la familia SmolVLA empaquetada mediante LeRobot. Partiendo de los pesos base `lerobot/smolvla_base`, se ha realizado un ajuste fino completo (full fine-tune) sobre una única tarea, `ring_insert`, durante 3.000 pasos de entrenamiento. El conjunto de datos empleado son 50 demostraciones humanas de la tarea, procedentes de ArmnetBench.

No se especifican en la información disponible detalles sobre la composición exacta del dataset más allá de las 50 demostraciones, ni sobre el uso de RLHF, DPO u otras técnicas de alineación. Tampoco se detallan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). El checkpoint corresponde al paso 003000 del entrenamiento, con un hash SHA-256 documentado del fichero de pesos (`2e7dc0357cf264d5acccbb01d94c49b9cfca14b08c43628600d8a20abc0e861f`, calculado localmente antes de la subida). El entrenamiento se realizó en una DGX Spark, según la ruta local indicada en la model card.

## Capacidades

- Control robótico de tarea única: ejecución de la política de inserción de anillo (`ring_insert`) a partir de observaciones visuales y del estado del robot.
- Política de visión-lenguaje-acción: procesa entradas visuales y produce acciones motrices, propio de la familia SmolVLA.
- Ajuste especializado: rendimiento optimizado exclusivamente para una tarea, sin generalización multi-tarea.
- Empaquetado LeRobot: incluye tokenizer y ficheros de procesador compatibles con el ecosistema LeRobot.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo ni modos de pensamiento en la información disponible.
- No se documentan capacidades de generación de texto, código, matemáticas, visión general o audio.

## Casos de uso

- Referencia de techo para evaluación: utilizar este especialista como línea base superior contra la que medir modelos multi-tarea y federados del Estudio 001, cuantificando la brecha de rendimiento al generalizar.
- Reproducción de experimentos de investigación: permite replicar el brazo especialista del Estudio 001 con los mismos pesos y configuración, garantizando comparaciones controladas.
- Desarrollo de pipelines de manipulación fina: sirve como punto de partida para tareas de inserción de precisión en entornos de laboratorio, dado su ajuste específico a `ring_insert`.
- Validación de infraestructura LeRobot: al estar empaquetado con LeRobot, permite probar cargas, tokenizers y procesadores en pipelines de entrenamiento e inferencia robótica.
- Estudio de eficiencia de ajuste fino: con 3.000 pasos y 50 demostraciones, es un caso útil para analizar cuánto rendimiento se obtiene con pocos datos en tareas especializadas.
- Copia de seguridad y auditoría de checkpoints: su presencia como backup remoto con hash documentado facilita la trazabilidad y la verificación de integridad en flujos de investigación.
- Base para destilación o transferencia: puede emplearse como profesor especialista para transferir conocimiento a modelos multi-tarea más pequeños o federados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 millones de parámetros, los pesos en precisión completa (fp32) ocuparían aproximadamente 1,8 GB, y en fp16/bf16 alrededor de 0,9 GB, antes de overhead de activaciones y procesadores.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una DGX Spark según la model card.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el tamaño de pesos (menos de 1 GB en bf16) sugiere que podría caber en GPU de consumo, pero no se documenta.
- Opciones de despliegue: LeRobot (librería declarada). No se documentan vLLM, llama.cpp, Ollama ni TGI, que además no son el entorno natural para una política VLA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zk0bot/study001-specialist-ring-insert` | 450.046.176 | no disponible | Especialista `ring_insert` (ArmnetBench) | Apache 2.0 | Hugging Face |
| `zk0bot/study001-centralized-cexp` | no disponible | no disponible | Multi-tarea centralizado (Estudio 001) | no disponible | Hugging Face |
| `zk0bot/study001-fl-round30` | no disponible | no disponible | Federado, ronda 30 (Estudio 001) | no disponible | Hugging Face |
| `ivelin/zk0-smolvla-fl` | no disponible | no disponible | Modelo zk0 distribuido oficial | no disponible | Hugging Face |

Los tres primeros pertenecen al mismo Estudio 001 y son los comparadores naturales del especialista. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de estudio y una copia de seguridad de checkpoint, no un modelo listo para producción ni el modelo zk0 distribuido oficial.
- Especialista de tarea única: no generaliza a otras tareas de manipulación fuera de `ring_insert`.
- Entrenado con solo 50 demostraciones y 3.000 pasos, lo que limita la robustez ante variaciones de entorno no representadas en los datos.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas, aunque al no ser un modelo de lenguaje general estos conceptos no aplican del mismo modo.
- Licencia Apache 2.0 permite uso comercial, pero la idoneidad para producción no está avalada por el autor, que lo declara explícitamente como artefacto de estudio.
- No se documentan requisitos de hardware, latencia ni protocolos de seguridad física para su despliegue en robots reales.
- La información sobre contexto, cuantización e idiomas no está disponible, lo que dificulta evaluar su integración en pipelines existentes.

## Enlaces

- Hugging Face: https://huggingface.co/zk0bot/study001-specialist-ring-insert
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Modelo zk0 distribuido oficial: https://huggingface.co/ivelin/zk0-smolvla-fl
- Brazo centralizado del Estudio 001: https://huggingface.co/zk0bot/study001-centralized-cexp
- Brazo federado del Estudio 001: https://huggingface.co/zk0bot/study001-fl-round30
