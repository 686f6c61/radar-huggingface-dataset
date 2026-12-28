# Xylolabs/Hy-Embodied-Apexio-1.0-s-hy05-Tenstorrent-Tensix

## Resumen

Hy-Embodied-Apexio-1.0-s-hy05-Tenstorrent-Tensix es una exportación cuantizada en formatos propietarios de Tenstorrent (bfloat8_b y bfloat4_b, empaquetados por tiles) del modelo tencent/Hy-Embodied-Apexio-1.0-s-hy05, publicada por Xylolabs. No es un modelo nuevo: reproduce los pesos del checkpoint original adaptados al formato tensix que consumen los aceleradores Tenstorrent, y se distribuye con el mismo pipeline (`robotics`) y la misma licencia Apache-2.0.

El modelo base es un sistema de robótica embodied de la familia Hy-Embodied-Apexio-1.0 de Tencent, formado por un núcleo PerAction (Mixture-of-Transformers con 1.46B parámetros, ancho 1024, profundidad 28 y 16 cabezas) y un módulo de cognición HY-Embodied-0.5 (VLM MoT de 4B totales y 2.2B activos) que actúa como Cognition-Sys1. Se entrenó desde cero sobre un espacio estado-acción posicional de 100 dimensiones (`pose100`) compartido entre varios cuerpos, y está pensado como punto de partida para post-entrenar en un robot concreto.

La relevancia de esta ficha está en que permite ejecutar o convertir los pesos a bfloat8/bfloat4 para hardware Tenstorrent, con métricas de paridad de pesos publicadas frente al checkpoint BF16 (PCC mínima de 0.999960 en BFP8 y 0.991532 en BFP4). El repositorio no incluye datos de benchmarks de tareas ni de capacidades lingüísticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (PerAction, 1024 x 28, 16 cabezas) + VLM MoT HY-Embodied-0.5 (Cognition-Sys1) |
| Parametros totales | 1.46B en PerAction + 4B (2.2B activos) en Cognition-Sys1 |
| Parametros activos | 2.2B activos en Cognition-Sys1 (MoT); no disponible para el núcleo PerAction |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat8_b (bfp8-packed, 5.91 GB) y bfloat4_b (bfp4-packed, 3.77 GB); 845 matrices lineales empaquetadas por tiles |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors empaquetados por tiles tensix; reconstruibles a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo base combina dos subsistemas. El primero, PerAction, es un Mixture-of-Transformers de ancho 1024 y profundidad 28 con 16 cabezas que incluye expertos de Percepción, Acción y Predicción con multiplicadores FFN de 4, 6 y 2 respectivamente, sumando 1.46B parámetros. Opera en un espacio estado-acción de 100 dimensiones (`pose100`) y se entrenó desde cero sobre demostraciones de diversos cuerpos; la latencia de acción declarada para la tier `s` es de 17.5 ms. El segundo subsistema, Cognition-Sys1, es el VLM HY-Embodied-0.5 (4B totales, 2.2B activos), cuyas salidas se leen como 32 tokens de registro dentro de la secuencia; su embedding de vocabulario quedó congelado y se entrenó a 0.1x de tasa de aprendizaje, y los tokens de objetivo se cachean fuera del bucle de control.

La cuantización publicada por Xylolabs no entrena nada: empaqueta las 845 matrices lineales del backbone y del PerAction-S MoT en bfloat8_b o bfloat4_b, dejando en BF16 los embeddings, los MLP AdaLN/time, los MLP de visión de ancho 4304, las proyecciones de E/S de acción, las normas y los sesgos. La paridad de pesos se midió en CPU con PyTorch 2.15.0: BFP8 alcanza una PCC mínima de 0.999960 y una relativa L2 media de 0.00750, mientras que BFP4 baja a PCC mínima 0.991532 y relativa L2 media 0.11010. El repo ocupa 9.7 GB en total.

## Capacidades

- Percepción y predicción en el núcleo PerAction (expertos dedicados a percepción, acción y predicción dentro de un MoT).
- Generación de acciones de cuerpo completo en el espacio `pose100` de 100 dimensiones.
- Comprensión visual a través del VLM Cognition-Sys1 (HY-Embodied-0.5), expuesto como 32 tokens de registro.
- Uso como punto de partida para post-entrenamiento: recorte del modelo al cuerpo de un robot con `apexio-peraction checkpoint init` y ajuste sobre demostraciones LeRobot v3.
- Despliegue en aceleradores Tenstorrent mediante tiles bfloat8_b / bfloat4_b, con conversión a BF16 para ejecución en otros stacks.
- Capacidad de tool calling, agentes, razonamiento textual, matemáticas o audio: no disponible en la información proporcionada.

## Casos de uso

- Post-entrenamiento en un robot de fábrica: el modelo se recorta al cuerpo objetivo y se ajusta con demostraciones LeRobot v3, aprovechando que el punto de partida ya está entrenado sobre `pose100` y evita empezar desde cero.
- Control de manipulación con bucle a 17.5 ms por acción: el caché fuera del bucle de los tokens de objetivo de Cognition-Sys1 permite mantener el coste de cognición fuera de la ruta crítica.
- Plataforma experimental en hardware Tenstorrent: los paquetes bfp8-packed y bfp4-packed permiten validar el modelo en Blackhole/Wormhole sin conversión manual, usando el repositorio tensix-bfp-gptq para verificar o desempaquetar a BF16.
- Investigación en transferencia entre cuerpos: al compartir un espacio estado-acción de 100 dimensiones, sirve para comparar políticas entre morfologías distintas con el mismo interfaz.
- Integración en pipelines de datos robóticos: el formato LeRobot v3 de entrada y la separación explícita entre percepción, acción y predicción facilitan el etiquetado de subtareas.
- Prototipado de agentes embodied con memoria de objetivo: los 32 tokens de registro del VLM actúan como resumen de estado persistente entre pasos de control.
- Evaluación de cupage: comparar bfp8-packed (PCC mínima 0.999960) y bfp4-packed (0.991532) frente a BF16 para decidir el compromiso memoria/precisión en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas en la información disponible. La única métrica publicada es la paridad de pesos frente al checkpoint BF16:

| Carpeta | Tamano | Matrices empaquetadas | Min weight PCC | Mean weight PCC | Mean rel-L2 |
|---|---:|---:|---:|---:|---:|
| Xylolabs BFP8 (`bfp8-packed/`) | 5.91 GB | 845 | 0.999960 | 0.999972 | 0.00750 |
| Xylolabs BFP4 (`bfp4-packed/`) | 3.77 GB | 845 | 0.991532 | 0.993915 | 0.11010 |

## Requisitos de hardware

- Repositorio completo: 9.7 GB; `bfp8-packed/` ocupa 5.91 GB y `bfp4-packed/` 3.77 GB.
- VRAM estimada: no disponible de forma explícita; el modelo base combina 1.46B parámetros de PerAction con 4B (2.2B activos) del VLM, por lo que el checkpoint BF16 reconstruido supera lo que suele cabe en una GPU de consumo individual.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabida en GPU de consumo: no confirmada; requiere estimación propia a partir del tamaño reconstruido en BF16.
- Opciones de despliegue: formato tensix para aceleradores Tenstorrent (Blackhole, Wormhole); conversión a BF16 con `tensix-bfp-gptq` para stacks estándar. No se documentan instrucciones para vLLM, llama.cpp o Ollama.
- Latencia declarada: 17.5 ms por acción para la tier `s` (frente a 7.8 ms de la tier `nano` y 28.1 ms de la tier `m`).

## Comparativa con modelos similares

| Modelo | PerAction | Cognition-Sys1 | Latencia de acción | Licencia |
|---|---|---:|---:|---|
| Hy-Embodied-Apexio-1.0-nano-hy05 | 0.47B | HY-Embodied-0.5 (entrenado) | 7.8 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-s-hy05 (base de esta ficha) | 1.46B | HY-Embodied-0.5 (entrenado) | 17.5 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-m-hy05 | 3.26B | HY-Embodied-0.5 (entrenado) | 28.1 ms | Apache-2.0 |

La ficha publicada aquí es una variante cuantizada del modelo `s`, por lo que comparte licencia y arquitectura con los tres checkpoints anteriores; no se dispone de comparativos con modelos de otras familias.

## Limitaciones y advertencias

- El checkpoint es un modelo pre-entrenado, no post-entrenado: sin ajuste sobre las demostraciones del robot objetivo no debe esperarse control directo de un cuerpo concreto.
- Los formatos bfp8-packed y bfp4-packed son específicos de Tenstorrent; fuera de ese hardware hay que desempaquetar a BF16 con `tensix-bfp-gptq`, con la pérdida de compresión que implica.
- BFP4 y las métricas de paridad de pesos no dicen nada sobre la calidad de la política resultante: la relativa L2 media de 0.11010 en BFP4 indica una desviación apreciable frente a BF16.
- La exportación solo cubre 845 matrices lineales; embeddings, AdaLN/time MLP, visión de 4304 de ancho, proyecciones de E/S, normas y sesgos siguen en BF16, lo que afecta al uso real.
- No hay datos de idiomas ni de comportamiento multilingüe; el modelo es de robótica y no se documentan capacidades conversacionales.
- No se documentan sesgos ni tasas de alucinación realizadas: no disponible.
- El proyecto es independiente y no está afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El repositorio no tiene descargas ni likes; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Hy-Embodied-Apexio-1.0-s-hy05-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-hy05/tree/a28ec850090daae34ac50d8aa1320b5029530bd9
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/hy-embodied-apexio-1.0-s-hy05-tenstorrent-tensix/
- Paper: https://arxiv.org/abs/2612.13810
- Código del modelo base: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0
- Colección de modelos en Hugging Face: https://huggingface.co/collections/tencent/hy-embodied-apexio-10
- Página del proyecto: https://tairos.tencent.com/openSourceModels/hy-embodied-apexio-1.0
- Ficheros de referencia en el repo: BENCHMARKS.md, quant_report.json, MANIFEST, NOTICE, LICENSE, LICENSE_Tencent_HY
