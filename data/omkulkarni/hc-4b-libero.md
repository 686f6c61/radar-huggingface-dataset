# OmKulkarni/hc-4b-libero

## Resumen

HC-4B-LIBERO es un modelo de visión-lenguaje-acción (VLA) para robótica, desarrollado por OmKulkarni como envío a la competición White Circle Halo (pista `ft-hf`). Se construye sobre el backbone congelado Qwen/Qwen3-VL-4B-Instruct (36 capas), al que se acopla un experto de acción entrenable de aproximadamente 360 millones de parámetros con atención conjunta por capa de estilo pi0. El objetivo es traducir instrucciones en lenguaje natural e imágenes de escena en secuencias de acciones de manipulación robótica.

El modelo resuelve el problema de control robótico de propósito general a partir de demostraciones: se entrena únicamente con demostraciones limpias del conjunto LIBERO y se evalúa en zero-shot sobre LIBERO-Plus, un benchmark más exigente con variaciones de dominio. Su relevancia radica en que demuestra que un backbone VLA de 4B parámetros congelado, combinado con un experto de acción ligero, puede alcanzar un 61,9% de éxito zero-shot en 252 episodios sin datos de LIBERO-Plus.

La arquitectura combina un transformer de visión-lenguaje de 4.800 millones de parámetros totales con un cabezal de flujo rectificado para generar acciones, manteniendo el backbone intacto durante el ajuste supervisado. El repositorio ocupa 10,3 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA híbrido: backbone transformer Qwen3-VL-4B congelado + experto de acción pi0-style con atención conjunta por capa |
| Parámetros totales | 4.801.615.375 |
| Parámetros activos | No aplica (no es MoE); experto de acción entrenable de ~360M |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un diseño de dos componentes. El backbone es Qwen/Qwen3-VL-4B-Instruct, un transformer de 36 capas que permanece completamente congelado durante el ajuste supervisado. Sobre él se entrena un experto de acción de aproximadamente 360 millones de parámetros con arquitectura `expert_arch="shared"`, que aplica atención conjunta por capa al estilo de pi0. El cabezal de acción (`action_head="flow"`) emplea flujo rectificado con 10 pasos de Euler, con chunk de 10 acciones y ejecución de 5, y guarda los pesos EMA en el mismo lugar.

El entrenamiento se realizó con el conjunto `OmKulkarni/hc-data` (split `libero/`, derivado de `lerobot/libero`), usando únicamente demostraciones limpias y sin ningún dato de LIBERO-Plus. La receta de entrenamiento y el código están disponibles en el repositorio `Om-Kulkarni/halo` (rama `work`, configuración `hc/configs/hc_libero_4b_main.yaml`). No se especifica el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

## Capacidades

- Control robótico de manipulación a partir de instrucciones en lenguaje natural e imágenes de escena.
- Generación de secuencias de acciones mediante flujo rectificado con chunk de 10 y ejecución de 5.
- Percepción visual integrada gracias al backbone Qwen3-VL-4B.
- Comprensión de instrucciones en lenguaje natural para guiar la política de acción.
- Evaluación zero-shot en variaciones de dominio (LIBERO-Plus) sin datos específicos de ese benchmark.
- No se documentan capacidades de tool calling, agentes multi-paso, audio ni modo thinking en la información disponible.

## Casos de uso

- Manipulación robótica en entornos de laboratorio: el modelo traduce instrucciones como "coge la taza" en secuencias de acciones ejecutables, adecuado para tareas de pick-and-place en configuraciones tipo LIBERO.
- Investigación en VLA: sirve como base para estudiar el acoplamiento de un backbone VLM congelado con un experto de acción ligero, reduciendo el coste de entrenamiento al no ajustar los 4.800 millones de parámetros del backbone.
- Evaluación de robustez zero-shot: útil para medir la generalización a variaciones de dominio (LIBERO-Plus) sin contaminación de datos, con un resultado reportado del 61,9%.
- Prototipado rápido de políticas robóticas: al mantener el backbone congelado y entrenar solo ~360M parámetros, el ciclo de iteración es más barato que el ajuste completo.
- Benchmarking reproducible: la receta y los datos publicados permiten replicar el entrenamiento y comparar variantes del experto de acción.
- Integración en pipelines de investigación con Qwen3-VL: reutiliza las capacidades visuales y lingüísticas del backbone para tareas que requieran grounding visual y control motor.

## Benchmarks y rendimiento

| Benchmark | Resultado | Episodios | Notas |
|---|---|---|---|
| LIBERO-Plus (zero-shot) | 61,9% [55,8; 67,7] | 252 (3 extracciones disjuntas) | 60,6% ponderado por celda |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio pesa 10,3 GB en safetensors, lo que orienta sobre el orden de magnitud en precisión nativa.
- GPU recomendadas: no disponibles de forma explícita; por tamaño (4,8B parámetros) cabe previsiblemente en GPUs de 24 GB en cuantización de 8 bits o inferior, aunque no se confirma.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: no documentadas; el pipeline declarado es `robotics`, por lo que requiere el código de inferencia del repositorio `Om-Kulkarni/halo`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HC-4B-LIBERO | 4,8B (360M entrenables) | No disponible | LIBERO-Plus zero-shot 61,9% | Apache 2.0 | Hugging Face |
| Qwen3-VL-4B-Instruct (base) | ~4B | No disponible | No aplica (no es VLA) | No disponible | Hugging Face |
| Alternativas VLA comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos VLA comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo se entrena solo con demostraciones limpias de LIBERO y se evalúa en LIBERO-Plus; su generalización fuera de esos dominios no está documentada.
- El backbone está congelado, lo que limita la adaptación de las representaciones visuales y lingüísticas a dominios muy distintos.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones idiomáticas en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-VL-4B-Instruct tiene sus propias condiciones que deben verificarse.
- El pipeline es `robotics` y requiere código específico de inferencia; no es un modelo de texto estándar.
- Resultado zero-shot reportado con intervalo de confianza amplio [55,8; 67,7], lo que indica variabilidad entre extracciones.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmKulkarni/hc-4b-libero
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/OmKulkarni/hc-data
- Código y receta: https://github.com/Om-Kulkarni/halo (rama `work`, configuración `hc/configs/hc_libero_4b_main.yaml`)
- Dataset original LIBERO: https://huggingface.co/datasets/lerobot/libero
