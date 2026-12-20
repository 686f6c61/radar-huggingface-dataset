# Xylolabs/Hy-Embodied-Apexio-1.0-m-hy05-Tenstorrent-Tensix

## Resumen

Hy-Embodied-Apexio-1.0-m-hy05-Tenstorrent-Tensix es una exportación cuantizada del modelo tencent/Hy-Embodied-Apexio-1.0-m-hy05, realizada por Xylolabs. Se trata de un modelo de robótica (pipeline `robotics`) orientado a visión-lenguaje-acción (VLA) y IA encarnada, cuyos pesos han sido empaquetados en formato tileado para el acelerador Tensix de Tenstorrent, con dos variantes de precisión: `bfp8-packed` (bfloat8_b) y `bfp4-packed` (bfloat4_b).

El modelo base es el núcleo PerAction de la familia Hy-Embodied-Apexio-1.0 de Tencent, en su variante de tamaño `m`, que combina un backbone de cognición HY-Embodied-0.5 (VLM MoT de 4B totales y 2,2B activos) con un núcleo PerAction de 3,26B parámetros. El objetivo es servir de punto de partida para post-entrenamiento sobre un robot concreto, tras recortar el checkpoint al cuerpo del robot y ajustarlo con demostraciones en formato LeRobot v3.

La relevancia de esta ficha radica en que es una exportación específica para hardware Tenstorrent, no un modelo generalista: cubre 845 matrices lineales empaquetadas en tiles, mientras que embeddings, MLPs de AdaLN/tiempo, MLPs de visión de 4304 de ancho, proyecciones de E/S de acción, normas y sesgos permanecen en BF16. La licencia es Apache-2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT) para PerAction + VLM MoT HY-Embodied-0.5 como Cognition-Sys1 |
| Parametros totales | 3,26B en el núcleo PerAction; 4B en Cognition-Sys1 (2,2B activos) |
| Parametros activos | 2,2B en Cognition-Sys1 (arquitectura MoE); no disponible para PerAction |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat8_b (bfp8-packed) y bfloat4_b (bfp4-packed), empaquetado en tiles Tensix |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors tileados (bfp8-packed, bfp4-packed); embeddings y capas auxiliares en BF16 |

## Arquitectura y entrenamiento

El modelo base combina dos componentes. Por un lado, el núcleo PerAction es un Mixture-of-Transformers de ancho 1664 y profundidad 28 (26 cabezas), con expertos de Percepción, Acción y Predicción y multiplicadores de FFN de 4, 6 y 2 respectivamente, sumando 3,26B parámetros. Por otro, Cognition-Sys1 es el VLM MoT HY-Embodied-0.5 (4B totales, 2,2B activos), que se lee como 32 tokens de registro en secuencia; se entrenó con el embedding de vocabulario congelado y una tasa de aprendizaje de 0,1x, y sus tokens de objetivo se cachean fuera del bucle de control.

El modelo base se entrenó desde cero sobre el espacio de estado-acción de cuerpo completo `pose100` de 100 dimensiones, compartido por todos los embodiments de pre-entrenamiento. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Esta exportación de Xylolabs no reentrena el modelo: aplica cuantización en el espacio de pesos (tile-packed) sobre 845 matrices lineales, con redondeo exacto `bfloat8_b` de TT-NN para bfp8 y búsqueda de exponente compartido por bloque con `EXP_OFFSETS=(0, -1)` para bfp4.

## Capacidades

- Modelo de visión-lenguaje-acción (VLA) para robótica y IA encarnada.
- Generación de acciones en el espacio `pose100` de 100 dimensiones para control de cuerpo completo.
- Percepción visual mediante el VLM Cognition-Sys1 con MLPs de visión de 4304 de ancho.
- Razonamiento de objetivos cacheado fuera del bucle de control (tokens de objetivo).
- Soporte de post-entrenamiento sobre un robot objetivo mediante recorte del checkpoint con `apexio-peraction checkpoint init`.
- Compatibilidad con demostraciones en formato LeRobot v3.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Control de robots de cuerpo completo: el núcleo PerAction genera acciones en el espacio `pose100` de 100 dimensiones, adecuado para robots humanoides o manipuladores con muchos grados de libertad que necesitan una representación de acción unificada.
- Post-entrenamiento específico por robot: se recorta el checkpoint al cuerpo del robot con `apexio-peraction checkpoint init` y se ajusta con demostraciones LeRobot v3, lo que permite adaptar un modelo pre-entrenado a un hardware concreto sin entrenar desde cero.
- Despliegue en aceleradores Tenstorrent: los pesos tileados en `bfp8-packed` (7,88 GB) o `bfp4-packed` (4,87 GB) están pensados para ejecutarse en hardware Tensix (Blackhole, Wormhole), reduciendo el uso de memoria frente al checkpoint BF16.
- Investigación en IA encarnada: el modelo sirve como base reproducible para estudiar transferencia entre embodiments gracias al espacio de acción compartido `pose100`.
- Integración en bucles de control de baja latencia: el núcleo PerAction de la variante `m` reporta 28,1 ms de latencia de acción, adecuado para tareas de manipulación que no requieren control a kilohercio.
- Evaluación de cuantización en robótica: las dos variantes permiten comparar el impacto de bfp8 frente a bfp4 en tareas de control, con métricas de paridad en el espacio de pesos (PCC mínimo de 0,999961 en bfp8 y 0,991417 en bfp4).

## Benchmarks y rendimiento

La model card proporciona métricas de paridad en el espacio de pesos frente al checkpoint BF16, medidas en CPU con PyTorch 2.15.0 sobre las 845 matrices lineales tileadas:

| Carpeta | Tamano | Matrices empaquetadas | PCC minimo de pesos | PCC medio de pesos | L2 relativo medio |
|---|---:|---:|---:|---:|---:|
| bfp8-packed | 7,88 GB | 845 | 0,999961 | 0,999972 | 0,00754 |
| bfp4-packed | 4,87 GB | 845 | 0,991417 | 0,993868 | 0,11055 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K ni métricas de éxito en robots) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 12,7 GB y las carpetas cuantizadas pesan 7,88 GB (bfp8) y 4,87 GB (bfp4), más las capas en BF16.
- GPU recomendadas: no disponible; el formato está orientado a aceleradores Tenstorrent Tensix (Blackhole, Wormhole), no a GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible; los pesos tileados requieren el runtime de Tenstorrent o desempaquetado previo a BF16.
- Opciones de despliegue: verificación y desempaquetado a BF16 con `tensix_bfp.packed` del repositorio `tensix-bfp-gptq`; ejecución en hardware Tensix mediante TT-NN. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 28,1 ms de latencia de acción para la variante `m` (dato del modelo base). Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tier | Cognition-Sys1 | Parametros PerAction | Latencia de accion | Licencia |
|---|---|---|---:|---:|---|
| Hy-Embodied-Apexio-1.0-nano-hy05 | nano | HY-Embodied-0.5 (entrenado) | 0,47B | 7,8 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-s-hy05 | s | HY-Embodied-0.5 (entrenado) | 1,46B | 17,5 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-m-hy05 (base de esta exportacion) | m | HY-Embodied-0.5 (entrenado) | 3,26B | 28,1 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-s-rynn1.1 | s | RynnBrain1.1-2B (entrenado) | 1,46B | 17,5 ms | no disponible |
| Hy-Embodied-Apexio-1.0-nano-umt5 | nano | UMT5-small-trim32k (congelado) | 0,47B | 7,8 ms | no disponible |
| Hy-Embodied-Apexio-1.0-s-umt5 | s | UMT5-small-trim32k (entrenado) | 1,46B | 17,5 ms | no disponible |

La diferencia clave de esta exportación frente a los checkpoints originales de Tencent es el formato: pesos tileados para Tensix en bfp8/bfp4 en lugar de BF16, con menor huella de memoria pero dependiente del ecosistema Tenstorrent.

## Limitaciones y advertencias

- Es un modelo pre-entrenado, no un modelo listo para producción: requiere post-entrenamiento sobre el robot objetivo antes de usarse en control real.
- Los pesos están empaquetados para Tensix; para usarlos en GPU es necesario desempaquetarlos a BF16 con `tensix-bfp-gptq`.
- La cuantización bfp4 introduce un error relativo L2 medio de 0,11055 y un PCC mínimo de 0,991417, mayor que en bfp8; puede degradar el control en tareas sensibles.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; el modelo genera acciones, no texto libre, pero el componente VLM puede producir percepciones erróneas.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: Apache-2.0, compatible con uso comercial; se incluye `LICENSE_Tencent_HY` del modelo base.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No se han publicado métricas de éxito en tareas robóticas para esta exportación cuantizada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Hy-Embodied-Apexio-1.0-m-hy05-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper: https://arxiv.org/abs/2612.13810
- Código: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0
- Colección de modelos: https://huggingface.co/collections/tencent/hy-embodied-apexio-10
- Página del proyecto: https://tairos.tencent.com/openSourceModels/hy-embodied-apexio-1.0
