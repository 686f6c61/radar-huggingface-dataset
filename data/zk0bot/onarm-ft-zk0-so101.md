# zk0bot/onarm-ft-zk0-so101

## Resumen

`zk0bot/onarm-ft-zk0-so101` es un checkpoint de política robótica (vision-language-action, VLA) derivado de `ivelin/zk0-smolvla-fl`, que a su vez parte de `lerobot/smolvla_base`. Lo publica el usuario `zk0bot` como artefacto de estudio, no como modelo de producción: se trata de una copia de seguridad de un fine-tune concreto dentro de un diseño experimental preregistrado denominado "on-arm 2x2". El modelo está pensado para controlar un brazo robótico SO-101 en tareas de pick-and-place (coger y colocar objetos).

El checkpoint se obtuvo afinando el modelo federado de zk0 sobre el dataset `lerobot/svla_so101_pickplace` (50 episodios reales) durante 10.000 pasos, con finalización el 19 de noviembre de 2026. Su pareja experimental es `zk0bot/onarm-ft-base-so101`, el mismo fine-tune aplicado al modelo base sin preentrenamiento federado, de modo que la comparación entre ambos mide el efecto de dicho preentrenamiento al enfrentarse a un brazo real.

Con 450.046.176 parámetros (unos 450 M) y un peso de 1,2 GB en safetensors, es un modelo pequeño orientado a inferencia en el borde (el propio autor menciona una DGX Spark como máquina de entrenamiento). No es un modelo de lenguaje general: no genera texto libre ni responde preguntas, sino que produce acciones motoras a partir de observaciones visuales y de instrucciones. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action, familia LeRobot); detalles internos de capas y atención no disponibles |
| Parámetros totales | 450.046.176 |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors sin cuantizar; 1.197.789.256 bytes) |
| Idiomas soportados | no disponible (modelo de acción robótica, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), más `config.json`, `train_config.json`, `tokenizer/` y ficheros de procesador de LeRobot |
| Librería | lerobot |
| Dataset de fine-tune | `lerobot/svla_so101_pickplace` (50 episodios) |
| Pasos de entrenamiento | 10.000 |
| SHA-256 de los pesos | `80d020776d1166ae3e40e5a98faec80d9d581f0bee94e44f1b505b015577bea4` |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SmolVLA, una arquitectura vision-language-action integrada en el ecosistema LeRobot de Hugging Face: recibe observaciones visuales (y presumiblemente instrucciones en lenguaje natural) y emite acciones de control para un robot. La información disponible no detalla el número de capas, la dimensión oculta, el mecanismo de atención ni el codificador visual empleado; solo se confirma la etiqueta `smolvla` y el empaquetado de política de LeRobot.

El entrenamiento consiste en un fine-tune del modelo federado `ivelin/zk0-smolvla-fl` (linaje de la revisión `f062ded`) sobre 50 episodios reales de pick-and-place con un brazo SO-101, durante 10.000 pasos, completado el 19 de noviembre de 2026 y respaldado el 22 de noviembre. No se documenta en la información disponible si hubo RLHF, DPO ni qué proporción del entrenamiento fue supervisado frente a otras fases. El interés técnico del checkpoint es experimental: forma parte de un diseño 2x2 preregistrado que compara el efecto del preentrenamiento federado frente al fine-tune directo sobre el modelo base.

## Capacidades

- Control robótico de tipo vision-language-action para tareas de pick-and-place sobre un brazo SO-101.
- Generación de acciones motoras a partir de observaciones visuales del entorno.
- Ejecución de políticas entrenadas específicamente para el dataset `svla_so101_pickplace`.
- Integración con el ecosistema LeRobot (carga mediante la librería `lerobot`).
- No se documentan capacidades de generación de texto, razonamiento simbólico, código, matemáticas, tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles; el modelo no es un modelo de lenguaje.

## Casos de uso

- Investigación en aprendizaje federado para robótica: sirve como celda experimental para medir cuánto aporta el preentrenamiento federado frente al fine-tune directo sobre el modelo base, comparándolo con `zk0bot/onarm-ft-base-so101`.
- Reproducción de experimentos de VLA: al estar el dataset preservado en `zk0bot/preserved-lerobot-svla-so101-pickplace`, permite reentrenar o auditar el fine-tune con las mismas condiciones.
- Benchmark de políticas en brazos de bajo coste: útil para evaluar el rendimiento de SmolVLA en un SO-101 real en tareas de manipulación simple.
- Punto de partida para fine-tunes propios: al ser Apache 2.0 y pesar solo 1,2 GB, se puede adaptar a otras tareas de pick-and-place con datasets propios.
- Docencia y divulgación: ejemplo compacto de pipeline completo LeRobot (dataset, entrenamiento, checkpoint, empaquetado de política) para cursos de robótica con aprendizaje.
- Validación de infraestructura de entrenamiento en el borde: el autor lo generó en una DGX Spark, por lo que sirve como referencia de que un fine-tune de VLA de 450 M es viable en hardware compacto.
- Archivado y trazabilidad de experimentos: como copia de seguridad con hash SHA-256 verificado, sirve para auditorías de reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 M de parámetros en precisión completa los pesos ocupan aproximadamente 1,2 GB, por lo que en fp16 rondaría 0,9 GB y en cuantizaciones de 8 bits o 4 bits bajaría aún más (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponibles; el autor menciona una DGX Spark como máquina de entrenamiento.
- Compatibilidad con GPU de consumo: muy probable por el tamaño del modelo (450 M), aunque no hay confirmación oficial ni lista de GPUs probadas.
- Opciones de despliegue: la vía documentada es la librería `lerobot`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de acción).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zk0bot/onarm-ft-zk0-so101` (este) | 450 M | no disponible | VLA pick-and-place SO-101 | Apache 2.0 | Hugging Face |
| `zk0bot/onarm-ft-base-so101` | no disponible | no disponible | VLA pick-and-place SO-101 (fine-tune sobre base) | no disponible | Hugging Face |
| `ivelin/zk0-smolvla-fl` | no disponible | no disponible | VLA federado (modelo publicado de zk0) | no disponible | Hugging Face |
| `lerobot/smolvla_base` | no disponible | no disponible | VLA base de LeRobot | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de estudio y copia de seguridad de checkpoint, no el modelo publicado de zk0; no debe tratarse como versión de producción.
- Entrenado exclusivamente sobre 50 episodios de pick-and-place con SO-101: su generalización a otras tareas, objetos, entornos o brazos es muy limitada.
- No se documentan sesgos, pero al ser un modelo de acción entrenado con datos reales de un único montaje, puede heredar sesgos de ese entorno concreto (iluminación, posiciones, objetos).
- Riesgo de fallo en ejecución física: un VLA mal calibrado puede provocar colisiones o daños; requiere supervisión y límites de seguridad en el brazo.
- No hay información sobre idiomas, contexto ni cuantizaciones, lo que dificulta planificar el despliegue.
- La licencia Apache 2.0 permite uso comercial, pero la falta de benchmarks y de documentación técnica limita la confianza para entornos productivos.
- El modelo no genera texto: cualquier uso esperado como LLM es inválido.

## Enlaces

- Hugging Face: https://huggingface.co/zk0bot/onarm-ft-zk0-so101
- Modelo publicado de zk0: https://huggingface.co/ivelin/zk0-smolvla-fl
- Contraparte experimental: https://huggingface.co/zk0bot/onarm-ft-base-so101
- Dataset preservado: https://huggingface.co/zk0bot/preserved-lerobot-svla-so101-pickplace
- Dataset de fine-tune: https://huggingface.co/datasets/lerobot/svla_so101_pickplace
- Modelo base: https://huggingface.co/lerobot/smolvla_base
