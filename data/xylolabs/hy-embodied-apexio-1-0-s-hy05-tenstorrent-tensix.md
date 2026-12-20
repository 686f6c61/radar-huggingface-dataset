# Xylolabs/Hy-Embodied-Apexio-1.0-s-hy05-Tenstorrent-Tensix

## Resumen

Hy-Embodied-Apexio-1.0-s-hy05-Tenstorrent-Tensix es una exportación cuantizada en formato tile-packed de bloques `bfloat8_b` (bfp8) y `bfloat4_b` (bfp4) del modelo base `tencent/Hy-Embodied-Apexio-1.0-s-hy05`, publicada por Xylolabs. El modelo original es un VLA (vision-language-action) de robótica embebida desarrollado por Tencent Robotics X, Futian Laboratory y Tencent Hy Team, diseñado como núcleo PerAction preentrenado sobre un espacio de estado-acción de cuerpo completo de 100 dimensiones (`pose100`) y pensado como punto de partida para postentrenamiento en un robot objetivo.

La arquitectura combina un núcleo PerAction de tipo Mixture-of-Transformers (ancho 1024, profundidad 28, 16 cabezas) con expertos de percepción, acción y predicción, y un backbone de cognición HY-Embodied-0.5 (MoT VLM de 4B totales y 2,2B activos) leído como 32 tokens de registro en secuencia. El modelo base suma 1,46B de parámetros PerAction con una latencia de acción declarada de 17,5 ms.

La relevancia de esta ficha concreta es que ofrece pesos empaquetados para el hardware Tensix de Tenstorrent (bfp8 de 5,91 GB y bfp4 de 3,77 GB), con métricas de paridad en espacio de pesos frente al checkpoint BF16: PCC mínima de 0,999960 en bfp8 y 0,991532 en bfp4 sobre 845 matrices lineales empaquetadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (PerAction) + backbone VLM HY-Embodied-0.5 (Cognition-Sys1) |
| Parametros totales | 1,46B PerAction + 4B del backbone de cognición (2,2B activos) |
| Parametros activos | 2,2B en el backbone MoT; no disponible para el núcleo PerAction |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat8_b (bfp8-packed, 5,91 GB) y bfloat4_b (bfp4-packed, 3,77 GB); embeddings, AdaLN/time MLPs, MLPs de visión de ancho 4304, proyecciones de E/S de acción, normas y sesgos permanecen en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con LICENSE_Tencent_HY adicional) |
| Formato de pesos | safetensors tile-packed para Tensix (bfp8-packed/ y bfp4-packed/); verificable y desempaquetable a BF16 con tensix-bfp-gptq |

## Arquitectura y entrenamiento

El núcleo PerAction es un Mixture-of-Transformers de ancho 1024 y profundidad 28 con 16 cabezas de atención, que reparte el cómputo entre expertos de percepción, acción y predicción con multiplicadores de FFN de 4, 6 y 2 respectivamente. El backbone de cognición es HY-Embodied-0.5, un VLM MoT de 4B totales y 2,2B activos, que se lee como 32 tokens de registro insertados en secuencia; sus tokens de objetivo se cachean fuera del bucle de control, de modo que la latencia de acción (17,5 ms declarados) no incluye la inferencia del VLM. El modelo se entrena desde cero sobre el espacio de estado-acción `pose100` de 100 dimensiones compartido por todas las encarnaciones de preentrenamiento, y está pensado para recortarse al cuerpo del robot objetivo con `apexio-peraction checkpoint init` y postentrenarse con demostraciones LeRobot v3.

La exportación de Xylolabs no reentrena el modelo: empaqueta 845 matrices lineales en bloques Tensix. `bfp8-packed/` aplica el redondeo exacto `bfloat8_b` de TT-NN y `bfp4-packed/` usa una búsqueda de exponente compartido por bloque con `EXP_OFFSETS=(0, -1)`. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de acciones robóticas de cuerpo completo en el espacio `pose100` de 100 dimensiones.
- Percepción visual y comprensión de lenguaje mediante el backbone VLM HY-Embodied-0.5.
- Razonamiento de objetivos (goal tokens) desacoplado del bucle de control mediante caché.
- Operación interactiva de tipo "always-on" para agentes embebidos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: parcialmente, mediante la separación entre Cognition-Sys1 y PerAction.
- Capacidades multilingües: no disponible.
- Capacidades especiales: pesos empaquetados para aceleradores Tenstorrent Tensix (Blackhole/Wormhole), con verificación y desempaquetado a BF16.

## Casos de uso

- Postentrenamiento en un robot concreto: el checkpoint sirve como inicialización; se recorta al cuerpo del robot con `apexio-peraction checkpoint init` y se ajusta con demostraciones LeRobot v3, aprovechando que el espacio `pose100` es común a todas las encarnaciones de preentrenamiento.
- Despliegue en aceleradores Tenstorrent: los pesos bfp8-packed (5,91 GB) o bfp4-packed (3,77 GB) se cargan directamente en hardware Tensix, reduciendo el espacio de memoria frente al BF16 y manteniendo una PCC mínima de 0,999960 en bfp8.
- Control de robots de bajo presupuesto de latencia: el núcleo PerAction declara 17,5 ms de latencia de acción, adecuado para bucles de control a decenas de hercios, con los goal tokens del VLM cacheados fuera del bucle.
- Evaluación comparativa de cuantización: los informes `BENCHMARKS.md`, `quant_report.json` y `MANIFEST` permiten comparar bfp8 frente a bfp4 y frente a cuantización RTN en un caso real de VLA.
- Investigación en robótica embebida: el modelo base y el paper arXiv:2612.13810 permiten reproducir y extender el enfoque PerAction + Cognition-Sys1 con distintos backbones (HY-Embodied-0.5, RynnBrain1.1-2B, UMT5-small).
- Integración en pipelines de inferencia con Transformers: el repo declara `library_name: transformers` y `endpoints_compatible`, por lo que puede servirse desde infraestructura estándar tras desempaquetar a BF16.

## Benchmarks y rendimiento

Paridad en espacio de pesos medida en CPU (PyTorch 2.15.0) frente al checkpoint BF16, sobre las 845 matrices lineales empaquetadas:

| Carpeta | Tamano | Matrices empaquetadas | PCC minima de pesos | PCC media de pesos | Rel-L2 media |
|---|---:|---:|---:|---:|---:|
| bfp8-packed/ | 5,91 GB | 845 | 0,999960 | 0,999972 | 0,00750 |
| bfp4-packed/ | 3,77 GB | 845 | 0,991532 | 0,993915 | 0,11010 |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K o métricas de éxito robótico) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 9,7 GB y las carpetas empaquetadas pesan 5,91 GB (bfp8) y 3,77 GB (bfp4), a lo que hay que sumar los componentes que permanecen en BF16.
- GPU recomendadas: no disponible; el destino declarado es hardware Tenstorrent Tensix (Blackhole, Wormhole).
- Compatibilidad con GPU de consumo: no disponible; el formato tile-packed no es directamente cargable en GPU estándar sin desempaquetar a BF16 con `tensix_bfp.packed unpack`.
- Opciones de despliegue: tensix-bfp-gptq (verificación y desempaquetado), Transformers tras desempaquetar a BF16, y endpoints compatibles según la etiqueta `endpoints_compatible`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 17,5 ms de latencia de acción declarada para el núcleo PerAction del tier `s`; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tier | Cognition-Sys1 | Parametros PerAction | Latencia de accion | Licencia |
|---|---|---|---:|---:|---|
| Hy-Embodied-Apexio-1.0-nano-hy05 | nano | HY-Embodied-0.5 (entrenado) | 0,47B | 7,8 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-s-hy05 (base de esta ficha) | s | HY-Embodied-0.5 (entrenado) | 1,46B | 17,5 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-m-hy05 | m | HY-Embodied-0.5 (entrenado) | 3,26B | 28,1 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-s-rynn1.1 | s | RynnBrain1.1-2B (entrenado) | 1,46B | 17,5 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-nano-umt5 | nano | UMT5-small-trim32k (congelado) | 0,47B | 7,8 ms | Apache-2.0 |

La variante de esta ficha se diferencia de `s-hy05` únicamente en el formato de pesos (tile-packed bfp8/bfp4 para Tensix) y en la licencia Apache-2.0 con aviso adicional `LICENSE_Tencent_HY`. No se dispone de comparación con modelos VLA de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint preentrenado, no un modelo listo para producción: requiere recorte al cuerpo del robot y postentrenamiento con demostraciones LeRobot v3 antes de usarse en un robot real.
- La cuantización bfp4 introduce una Rel-L2 media de 0,11010 y una PCC mínima de 0,991532, notablemente peor que bfp8 (Rel-L2 0,00750, PCC 0,999960); para tareas sensibles a precisión conviene bfp8 o BF16.
- Los pesos tile-packed están orientados a Tensix; en GPU estándar es obligatorio desempaquetar a BF16, lo que aumenta el espacio en disco y memoria.
- Los componentes excluidos del empaquetado (embeddings, AdaLN/time MLPs, MLPs de visión de ancho 4304, proyecciones de E/S de acción, normas y sesgos) permanecen en BF16 y deben gestionarse aparte.
- Sesgos conocidos, riesgo de alucinación y limitaciones de idioma: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache-2.0, pero se incluye `LICENSE_Tencent_HY`, cuyos términos adicionales no se detallan en la información disponible; conviene revisarlos antes de uso comercial.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El repo no registra descargas ni likes y se creó en diciembre de 2026, por lo que no hay validación comunitaria publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy-Embodied-Apexio-1.0-s-hy05-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-hy05
- Paper: https://arxiv.org/abs/2612.13810
- Código: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0
- Colección de modelos: https://huggingface.co/collections/tencent/hy-embodied-apexio-10
- Página del proyecto: https://tairos.tencent.com/openSourceModels/hy-embodied-apexio-1.0
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
