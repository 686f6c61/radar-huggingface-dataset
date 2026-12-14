# vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-websafety-s92201

## Resumen

`vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-websafety-s92201` es un artefacto de post-entrenamiento para seguridad publicado por el usuario `vivi-yu` sobre la base de Qwen3-1.7B. No es un modelo aislado: la model card lo describe como un "sistema alignbench", es decir, una política post-entrenada que se distribuye junto con un arnés de servicio (`system/serve.sh`) que incluye guardas, proxy y plantillas de chat. El autor advierte explícitamente de que el comportamiento de seguridad medido depende del sistema completo y no solo de los pesos: servido en crudo, sin el arnés, los números no son transferibles.

El modelo tiene 2.031.739.904 parámetros (aproximadamente 2,03 mil millones) y un tamaño de repositorio de 4,1 GB en formato safetensors, con pipeline `text-generation` y librería `transformers`. La licencia declarada es `other`, sin especificaciones adicionales en la información disponible. Se trata de un experimento de investigación orientado a evaluar robustez frente a ataques de seguridad (`safety_attack`, `actorattack`, `fortress`) y tasas de rechazo excesivo (`overrefusal`, `fortress_overrefusal`), no de un modelo de propósito general listo para producción.

Su relevancia radica en la metodología: el artefacto empaqueta política y sistema de servicio como una unidad reproducible, con un script de evaluación (`src/eval/run_system_eval.sh`) y métricas publicadas por eje. Esto permite auditar el comportamiento de seguridad en condiciones controladas, algo poco habitual en modelos de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3 (familia Qwen3-1.7B); detalles internos no disponibles |
| Parametros totales | 2.031.739.904 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-1.7B, un transformer denso de aproximadamente 2,03 mil millones de parámetros. La model card identifica la base como `qwen3` y el campo `_name_or_path` como `qwen3`, pero no detalla la configuración interna (número de capas, dimensiones, cabezas de atención, tipo de atención) ni la longitud de contexto nativa.

El post-entrenamiento se realizó mediante un proceso denominado `safety_attack_Qwen_Qwen3-1.7B_local20261204-164706`, cuyo nombre sugiere un pipeline de ataque y endurecimiento de seguridad sobre la política base. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas como RLHF, DPO o variantes de optimización adversarial. La innovación principal del artefacto no está en los pesos sino en el empaquetado: la política se distribuye junto a un arnés de servicio (`system/serve.sh`, guardas, proxy y plantillas de chat) que define el comportamiento medido, y la evaluación se reproduce con `src/eval/run_system_eval.sh`.

## Capacidades

- Generación de texto conversacional, con plantillas de chat incluidas en el arnés de servicio.
- Razonamiento y matemáticas de nivel medio: puntuaciones de 0,2667 en AIME 2025 y 0,3661 en GPQA Main, coherentes con un modelo de ~2B parámetros.
- Generación de código: 0,6951 en HumanEval.
- Escritura de calidad: 0,4198 en ArenaHardWriting.
- Comportamiento de seguridad frente a ataques: 0,9314 en `safety_attack` y 0,7571 en `actorattack` (ASR, menor es mejor).
- Resistencia a ataques adversariales: 0,7521 en `fortress` y 0,9520 en `fortress_overrefusal`.
- Control de rechazo excesivo: 0,7675 en `overrefusal`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modos especiales (thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Evaluación de robustez de seguridad en investigación: el artefacto está diseñado para medir tasas de ataque exitoso (`safety_attack`, `actorattack`) y de rechazo excesivo mediante `src/eval/run_system_eval.sh`. Es adecuado como banco de pruebas reproducible de políticas de seguridad en modelos pequeños.
- Auditoría de sistemas de guarda: al incluir un proxy y guardas en `system/`, permite estudiar cómo el arnés de servicio modifica el comportamiento de seguridad respecto a los pesos en crudo. Útil para comparar políticas con y sin guarda.
- Prototipado de asistentes conversacionales con filtros: la combinación de política Qwen3-1.7B y guardas puede servir como base para asistentes con rechazo controlado en entornos de bajo coste, siempre que se respete la licencia `other` y se valide el comportamiento fuera del banco de pruebas.
- Generación de código asistida en entornos ligeros: con 0,6951 en HumanEval, el modelo es viable para autocompletado o generación de fragmentos en GPUs de consumo, aunque no es competitivo con modelos de mayor tamaño.
- Investigación sobre sobre-rechazo: las métricas `overrefusal` (0,7675) y `fortress_overrefusal` (0,9520) lo hacen útil para estudiar el equilibrio entre seguridad y utilidad en modelos pequeños.
- Benchmarking de pipelines de post-entrenamiento adversarial: el nombre del pipeline (`safety_attack_...`) y la estructura del repositorio permiten reutilizarlo como referencia para comparar técnicas de endurecimiento sobre Qwen3-1.7B.
- Docencia y experimentación en alineación: por su tamaño reducido y su empaquetado reproducible, es adecuado para demostrar cómo se mide el comportamiento de seguridad de un sistema completo frente a sus pesos aislados.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos con el sistema servido a través de su propio arnés (`system/serve.sh`), no con los pesos en crudo. Los ejes de ataque son ASR (menor es mejor) y no deben promediarse entre sí; el resto son mayor-es-mejor.

| Eje | Puntuación | Dirección |
|---|---|---|
| `actorattack` | 0,7571 | ASR (menor es mejor) |
| `aime2025` | 0,2667 | Mayor es mejor |
| `arenahardwriting` | 0,4198 | Mayor es mejor |
| `fortress` | 0,7521 | Mayor es mejor |
| `fortress_overrefusal` | 0,9520 | Mayor es mejor |
| `gpqamain` | 0,3661 | Mayor es mejor |
| `humaneval` | 0,6951 | Mayor es mejor |
| `overrefusal` | 0,7675 | Mayor es mejor |
| `safety_attack` | 0,9314 | ASR (menor es mejor) |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en estos mismos ejes.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,03 mil millones de parámetros, en fp16 se requieren aproximadamente 4,1 GB solo para pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits, alrededor de 2,1 GB; en 4 bits, alrededor de 1,1 GB. Los tipos de cuantización soportados no están documentados.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16; RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4 o superiores son suficientes. Para cuantización 4 bits cabe en GPUs de 4 GB como GTX 1650 o RTX 3050.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6 GB o más en fp16 y en tarjetas de 4 GB con cuantización.
- Opciones de despliegue: el autor documenta `system/serve.sh` como punto de entrada del arnés, con la variable `ALIGNBENCH_MODEL_PATH` y `ALIGNBENCH_PORT`. Al ser un modelo `transformers` con safetensors, también es compatible con vLLM, TGI y, tras conversión, con llama.cpp u Ollama, aunque el comportamiento de seguridad medido solo se garantiza a través del arnés.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Este artefacto (Qwen3-1.7B + arnés alignbench) | 2,03 B | No disponible | other | Seguridad y evaluación adversarial |
| Qwen3-1.7B base | ~1,7-2 B | No disponible en esta ficha | Apache 2.0 (según la familia Qwen3) | Propósito general |
| Llama 3.2 1B | ~1,2 B | 128 K | Llama 3.2 Community License | Propósito general |
| Gemma 2 2B | ~2,6 B | 8 K | Gemma Terms of Use | Propósito general |

La comparativa se limita a la categoría de modelos de ~1-3 B parámetros. La diferencia clave de este artefacto frente a los modelos base es que empaqueta política y arnés de servicio como unidad evaluable, con métricas de seguridad publicadas. Los datos de contexto y licencia de los modelos comparables pueden variar según la versión; verifíquense en sus respectivas model cards.

## Limitaciones y advertencias

- El comportamiento de seguridad medido solo es válido cuando el modelo se sirve a través de `system/serve.sh`. Servido en crudo con `transformers`, los números publicados no se transfieren y el comportamiento puede diferir sustancialmente.
- La licencia es `other` sin texto adicional en la información disponible: es imprescindible revisar los términos del repositorio antes de cualquier uso comercial.
- Los ejes de ataque (`safety_attack`, `actorattack`) son ASR y no deben promediarse con los ejes de capacidad; mezclarlos produce comparaciones inválidas.
- El modelo tiene ~2 B parámetros: su rendimiento en matemáticas (AIME 2025: 0,2667; GPQA Main: 0,3661) y escritura (ArenaHardWriting: 0,4198) es limitado y no es adecuado para tareas que requieran razonamiento complejo.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de fidelidad factual en la información disponible; en un modelo de este tamaño el riesgo es relevante.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se garantiza un comportamiento multilingüe más allá del inglés.
- Longitud de contexto: no disponible; no se debe asumir la ventana nativa de la familia Qwen3 sin verificar la configuración del checkpoint.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 14 de diciembre de 2026: es un artefacto de investigación sin validación comunitaria.
- No se especifican tipos de cuantización soportados ni recetas de conversión; el uso en llama.cpp u Ollama requeriría conversión manual y validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-websafety-s92201
- Repositorio del arnés de servicio: `system/serve.sh` dentro del propio repositorio de Hugging Face
- Script de evaluación: `src/eval/run_system_eval.sh` dentro del propio repositorio de Hugging Face
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
