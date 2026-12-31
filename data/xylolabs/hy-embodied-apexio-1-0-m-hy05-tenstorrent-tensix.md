# Xylolabs/Hy-Embodied-Apexio-1.0-m-hy05-Tenstorrent-Tensix

## Resumen

`Hy-Embodied-Apexio-1.0-m-hy05-Tenstorrent-Tensix` es una exportación cuantizada en formato tile-packed para aceleradores Tenstorrent Tensix del modelo `tencent/Hy-Embodied-Apexio-1.0-m-hy05`, un modelo de visión-lenguaje-acción (VLA) orientado a robótica embodied. Lo publica Xylolabs, proyecto comunitario independiente no afiliado a Tenstorrent, y deriva del checkpoint original de Tencent Robotics X, Futian Laboratory y Tencent Hy Team (revisión `fcc2cc0beb75`).

El modelo base es un núcleo PerAction de tipo Mixture-of-Transformers (MoT) de 3,26B parámetros, acoplado a un backbone de cognición HY-Embodied-0.5 (VLM MoT de 4B totales y 2,2B activos) que se lee como 32 tokens de registro en secuencia. Está preentrenado desde cero sobre un espacio estado-acción de cuerpo completo de 100 dimensiones (`pose100`) compartido entre morfologías, y sirve como punto de partida para post-entrenamiento sobre un robot concreto.

La relevancia de esta ficha concreta es de despliegue: ofrece los pesos en `bfloat8_b` (7,88 GB) y `bfloat4_b` (4,87 GB) con empaquetado por tiles para el hardware Tensix, manteniendo en BF16 las embeddings, MLPs de AdaLN/tiempo, MLPs de visión de anchura 4304, proyecciones de E/S de acción, normas y sesgos. La licencia es Apache-2.0, igual que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (PerAction core) + VLM MoT de cognición (HY-Embodied-0.5) |
| Parametros totales | 3,26B en el núcleo PerAction; el backbone de cognición es un VLM MoT de 4B totales (2,2B activos) |
| Parametros activos | 2,2B en el VLM de cognición (el núcleo PerAction no se describe como MoE disperso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat8_b (bfp8-packed) y bfloat4_b (bfp4-packed), tile-packed para Tensix; resto de capas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors tile-packed (carpetas `bfp8-packed/` y `bfp4-packed/`), librería transformers |

## Arquitectura y entrenamiento

El núcleo PerAction es un Mixture-of-Transformers de anchura 1664 y profundidad 28 con 26 cabezas de atención, que reparte el cómputo en tres expertos: Perception, Action y Prediction, con multiplicadores de FFN de 4, 6 y 2 respectivamente. Suma 3,26B parámetros y se entrenó desde cero sobre el espacio estado-acción `pose100` de 100 dimensiones de cuerpo completo, compartido por todas las morfologías de preentrenamiento. La latencia de acción declarada para el tier `m` es de 28,1 ms.

La rama de cognición (Cognition-Sys1) es el VLM MoT HY-Embodied-0.5, de 4B parámetros totales y 2,2B activos, que se lee como 32 tokens de registro dentro de la secuencia. Durante el entrenamiento se congeló la embedding de vocabulario y se aplicó una tasa de aprendizaje de 0,1x; los tokens de objetivo se cachean fuera del bucle de control, de modo que la inferencia de acción no depende de recalcular el VLM en cada paso.

La cuantización de esta exportación afecta a 845 matrices lineales empaquetadas por tiles. `bfp8-packed/` aplica el redondeo exacto `bfloat8_b` de TT-NN; `bfp4-packed/` usa búsqueda de exponente compartido por bloque con `EXP_OFFSETS=(0, -1)`. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de acciones motoras en el espacio `pose100` de 100 dimensiones para control de cuerpo completo.
- Percepción visual y comprensión de escena mediante el backbone VLM HY-Embodied-0.5.
- Razonamiento de objetivo cacheado fuera del bucle de control, lo que permite latencias de acción bajas (28,1 ms en el tier `m`).
- Predicción de estado futuro mediante el experto Prediction del MoT.
- Punto de partida para post-entrenamiento: recorte del checkpoint al cuerpo del robot con `apexio-peraction checkpoint init` y ajuste con demostraciones en formato LeRobot v3.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el modelo es un núcleo de política embodied, no un agente conversacional.
- Capacidades multilingües: no disponible.
- Capacidades especiales: exportación tile-packed para Tensix con verificación y desempaquetado a BF16 mediante `tensix-bfp-gptq`.

## Casos de uso

- Control de robots manipuladores de cuerpo completo: el modelo produce acciones en el espacio `pose100` a 28,1 ms por paso, adecuado para bucles de control de decenas de hercios tras post-entrenamiento con demostraciones del robot objetivo.
- Post-entrenamiento específico por morfología: se recorta el checkpoint al cuerpo del robot con `apexio-peraction checkpoint init` y se ajusta sobre datos LeRobot v3, aprovechando que el preentrenamiento cubre múltiples morfologías en un espacio de acción común.
- Despliegue en aceleradores Tenstorrent Wormhole o Blackhole: los pesos `bfp8-packed/` (7,88 GB) y `bfp4-packed/` (4,87 GB) están empaquetados por tiles para el formato `bfloat8_b`/`bfloat4_b` de TT-NN, lo que evita conversiones en tiempo de carga.
- Evaluación de precisión de cuantización en robótica: la carpeta incluye `quant_report.json` y `BENCHMARKS.md` con PCC por subsistema, útil para decidir entre BFP8 (PCC mínimo 0,999961) y BFP4 (PCC mínimo 0,991417) según la tolerancia del lazo de control.
- Investigación en políticas VLA con objetivo cacheado: el diseño de tokens de objetivo fuera del bucle de control permite estudiar el compromiso entre frecuencia de replanificación y latencia de acción.
- Integración en pipelines de robótica simulada: al ser un checkpoint preentrenado y no post-entrenado, sirve como inicialización reproducible para experimentos comparativos entre morfologías antes de tocar hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (tipo MMLU, HumanEval o GSM8K) en la información disponible. Sí se publican métricas de paridad de pesos frente al checkpoint BF16, medidas en CPU con PyTorch 2.15.0 sobre las 845 matrices lineales empaquetadas:

| Carpeta | Tamano | Matrices empaquetadas | PCC minimo de pesos | PCC medio de pesos | rel-L2 medio |
|---|---:|---:|---:|---:|---:|
| Xylolabs BFP8 `bfp8-packed/` | 7,88 GB | 845 | 0,999961 | 0,999972 | 0,00754 |
| Xylolabs BFP4 `bfp4-packed/` | 4,87 GB | 845 | 0,991417 | 0,993868 | 0,11055 |

Latencia de acción declarada para el tier `m`: 28,1 ms. No hay datos de throughput ni de latencia de la rama de cognición en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: 7,88 GB para la exportación BFP8 y 4,87 GB para BFP4, más el espacio de activaciones y las capas que permanecen en BF16 (embeddings, AdaLN/time MLPs, MLPs de visión de anchura 4304, proyecciones de E/S de acción, normas y sesgos).
- GPU recomendadas: no disponible; el formato está pensado para aceleradores Tenstorrent Tensix (Wormhole, Blackhole), no para GPU convencionales.
- Cabe en GPU de consumo: no disponible como dato verificado; el tamaño de 4,87 GB en BFP4 es compatible en teoría con tarjetas de 8 GB o más, pero el formato tile-packed requiere el runtime Tensix o el desempaquetado previo a BF16.
- Opciones de despliegue: `tensix-bfp-gptq` para verificar y desempaquetar a BF16 (`python -m tensix_bfp.packed verify` y `unpack`), runtime TT-NN para ejecución nativa en Tensix, y `transformers` como librería declarada. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 28,1 ms de latencia de acción en el tier `m`; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tier | Parametros PerAction | Latencia de accion | Cognition-Sys1 | Licencia |
|---|---|---:|---:|---|---|
| Hy-Embodied-Apexio-1.0-nano-hy05 | nano | 0,47B | 7,8 ms | HY-Embodied-0.5 (entrenado) | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-s-hy05 | s | 1,46B | 17,5 ms | HY-Embodied-0.5 (entrenado) | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-m-hy05 (base de esta ficha) | m | 3,26B | 28,1 ms | HY-Embodied-0.5 (entrenado) | Apache-2.0 |
| Esta exportacion (Tenstorrent Tensix) | m | 3,26B | 28,1 ms (heredada) | HY-Embodied-0.5, pesos tile-packed | Apache-2.0 |

La diferencia entre esta exportación y el checkpoint `tencent/Hy-Embodied-Apexio-1.0-m-hy05` es exclusivamente de formato y precisión: misma arquitectura y mismo número de parámetros, con 845 matrices lineales en BFP8 o BFP4 y el resto en BF16. No se dispone de comparativas frente a otros modelos VLA de terceros en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint preentrenado, no post-entrenado: no está listo para controlar un robot real sin recorte al cuerpo objetivo y ajuste con demostraciones del robot.
- La cuantización BFP4 introduce un error relativo L2 medio de 0,11055 y un PCC mínimo de 0,991417, notablemente peor que BFP8 (rel-L2 0,00754); en lazos de control puede ser insuficiente según la tarea.
- Las capas no empaquetadas (embeddings, MLPs de visión de anchura 4304, proyecciones de acción, normas y sesgos) permanecen en BF16, por lo que el ahorro de memoria es parcial respecto al total del modelo.
- El formato tile-packed está orientado a Tensix; usarlo en GPU requiere desempaquetar a BF16 con `tensix-bfp-gptq`, con el coste de espacio y tiempo correspondiente.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible como métrica; al ser un modelo de política, el fallo relevante es de acción, no de texto.
- Limitaciones de contexto e idioma: no disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben respetarse `LICENSE` y `LICENSE_Tencent_HY` del modelo base.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay evidencia pública de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy-Embodied-Apexio-1.0-m-hy05-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05
- Revisión del modelo base: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05/tree/fcc2cc0beb7593af8100bee8453c8540e92a8fc6
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/hy-embodied-apexio-1.0-m-hy05-tenstorrent-tensix/
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper (arXiv 2612.13810): https://arxiv.org/abs/2612.13810
- Código del modelo base: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0
- Colección de modelos Hy-Embodied-Apexio-1.0: https://huggingface.co/collections/tencent/hy-embodied-apexio-10
- Página del proyecto: https://tairos.tencent.com/openSourceModels/hy-embodied-apexio-1.0
- Checkpoint nano: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-nano-hy05
- Checkpoint s: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-hy05
