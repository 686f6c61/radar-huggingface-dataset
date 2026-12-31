# Xylolabs/Hy-Embodied-Apexio-1.0-s-hy05-Tenstorrent-Tensix

## Resumen

Hy-Embodied-Apexio-1.0-s-hy05-Tenstorrent-Tensix es una exportación cuantizada en formato tile-packed para aceleradores Tenstorrent Tensix del checkpoint `tencent/Hy-Embodied-Apexio-1.0-s-hy05`, un modelo de visión-lenguaje-acción (VLA) orientado a robótica y embodied AI. La publicación la realiza Xylolabs como proyecto comunitario independiente, no afiliado a Tenstorrent Inc., a partir de la revisión `a28ec850090d` del modelo original de Tencent Robotics X, Futian Laboratory y Tencent Hy Team.

El modelo original combina un núcleo PerAction de tipo Mixture-of-Transformers (1.46B parámetros, anchura 1024, profundidad 28, 16 cabezas) con un backbone de cognición HY-Embodied-0.5 (MoT VLM de 4B totales y 2.2B activos) que se lee como 32 tokens registro en secuencia. Está entrenado desde cero sobre el espacio de estado-acción `pose100` de 100 dimensiones para cuerpo completo, y se distribuye como punto de partida para post-entrenamiento en un robot concreto.

La relevancia de esta variante concreta es la cuantización a `bfloat8_b` (BFP8) y `bfloat4_b` (BFP4) con empaquetado en tiles compatible con el formato nativo de Tenstorrent, lo que reduce el peso a 5.91 GB y 3.77 GB respectivamente frente al checkpoint BF16, manteniendo una correlación de pesos mínima de 0.999960 (BFP8) y 0.991532 (BFP4) sobre las 845 matrices lineales empaquetadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (PerAction core) + HY-Embodied-0.5 MoT VLM como Cognition-Sys1 |
| Parametros totales | 1.46B (PerAction core) + 4B (Cognition-Sys1, 2.2B activos) |
| Parametros activos | 2.2B en Cognition-Sys1 (MoE); PerAction core no es MoE |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (`bfloat8_b`, `bfp8-packed/`), BFP4 (`bfloat4_b`, `bfp4-packed/`); embeddings, AdaLN/time MLPs, MLPs de visión de 4304 de ancho, proyecciones de E/S de acción, normas y sesgos permanecen en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con `LICENSE_Tencent_HY` adicional) |
| Formato de pesos | safetensors tile-packed (BFP8 y BFP4); el checkpoint base en BF16 |

## Arquitectura y entrenamiento

El núcleo PerAction es un Mixture-of-Transformers de anchura 1024 y profundidad 28 con 16 cabezas de atención, que separa expertos de Percepción, Acción y Predicción con multiplicadores de FFN de 4, 6 y 2 respectivamente, sumando 1.46B parámetros. La latencia de acción reportada para esta variante `s` es de 17.5 ms. El componente de cognición es HY-Embodied-0.5, un VLM MoT de 4B totales y 2.2B activos que se lee como 32 tokens registro en secuencia; sus tokens de objetivo se cachean fuera del bucle de control, de modo que no penalizan la latencia del lazo de acción. Durante el entrenamiento de este componente se congeló el embedding de vocabulario y se usó una tasa de aprendizaje de 0.1x.

El modelo se entrena desde cero sobre el espacio `pose100` de 100 dimensiones compartido por todos los embodiments de pre-entrenamiento, y se plantea como punto de partida para post-entrenamiento: se recorta al cuerpo del robot destino con `apexio-peraction checkpoint init` y se ajusta con demostraciones LeRobot v3. La exportación de Xylolabs cubre el backbone Cognition-Sys1 (HY-Embodied-0.5) y el PerAction-S MoT, con 845 matrices lineales empaquetadas en tiles; el resto de componentes se mantienen en BF16. La cuantización BFP8 usa el redondeo exacto de `bfloat8_b` de TT-NN y la BFP4 emplea búsqueda de exponente compartido por bloque con `EXP_OFFSETS=(0, -1)`.

## Capacidades

- Generación de acciones motoras en el espacio `pose100` de 100 dimensiones para cuerpo completo, con latencia de 17.5 ms por paso.
- Percepción visual y comprensión de escena mediante el backbone VLM HY-Embodied-0.5 (4B totales, 2.2B activos).
- Razonamiento de objetivos a través de los 32 tokens registro de Cognition-Sys1, con caché fuera del bucle de control.
- Control continuo y "always-on" de operaciones interactivas (perceptual embodied X-agent).
- Soporte de post-entrenamiento por embodiment: recorte al cuerpo del robot y ajuste con demostraciones LeRobot v3.
- No se documentan capacidades de tool calling, function calling ni agentes multi-paso en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Post-entrenamiento de un robot manipulador concreto: el checkpoint se recorta al cuerpo del robot con `apexio-peraction checkpoint init` y se ajusta con demostraciones LeRobot v3, aprovechando que el pre-entrenamiento sobre `pose100` ya cubre múltiples embodiments.
- Control de brazos robóticos en tareas de pick-and-place: el núcleo PerAction de 1.46B con 17.5 ms de latencia permite cerrar el lazo de control a frecuencia de decenas de hercios sin depender de un servidor externo.
- Robots móviles con percepción visual continua: el backbone HY-Embodied-0.5 aporta comprensión de escena y los tokens de objetivo cacheados evitan recalcular el razonamiento en cada paso de control.
- Despliegue en hardware Tenstorrent (Wormhole, Blackhole): los pesos tile-packed en BFP8 (5.91 GB) o BFP4 (3.77 GB) están formateados para el formato nativo `bfloat8_b`/`bfloat4_b` de TT-NN, reduciendo el uso de memoria frente al BF16.
- Investigación en embodied AI: el modelo sirve como base reproducible para estudiar el efecto del pre-entrenamiento multi-embodiment en el espacio `pose100` antes de especializar.
- Evaluación de cuantización en robótica: las métricas de paridad de pesos (PCC mínimo 0.999960 en BFP8, 0.991532 en BFP4) permiten comparar el impacto de la cuantización sobre el control real.
- Integración en pipelines de simulación a realidad: el checkpoint pre-entrenado se puede post-entrenar con datos de simulación y luego ajustar con demostraciones reales del robot destino.

## Benchmarks y rendimiento

La model card publica métricas de paridad de pesos en espacio de pesos medidas en CPU (PyTorch 2.15.0) frente al checkpoint BF16, sobre las 845 matrices lineales empaquetadas:

| Carpeta | Tamano | Matrices empaquetadas | PCC minimo de pesos | PCC medio de pesos | Rel-L2 medio |
|---|---:|---:|---:|---:|---:|
| Xylolabs BFP8 (`bfp8-packed/`) | 5.91 GB | 845 | 0.999960 | 0.999972 | 0.00750 |
| Xylolabs BFP4 (`bfp4-packed/`) | 3.77 GB | 845 | 0.991532 | 0.993915 | 0.11010 |

No se han publicado resultados de benchmarks de tarea (éxito en manipulación, MMLU, HumanEval, GSM8K u otros) en la información disponible. El desglose por subsistema y las comparaciones con RTN están en `BENCHMARKS.md` y `quant_report.json` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: 5.91 GB en BFP8 y 3.77 GB en BFP4 para los pesos empaquetados; hay que añadir los componentes que permanecen en BF16 (embeddings, AdaLN/time MLPs, MLPs de visión de 4304 de ancho, proyecciones de E/S de acción, normas y sesgos), cuyo tamaño no se detalla.
- GPU recomendadas: no disponible; el formato está pensado para aceleradores Tenstorrent Tensix (Wormhole, Blackhole) mediante TT-NN, no para GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible. El formato tile-packed BFP8/BFP4 no es directamente ejecutable en CUDA; sería necesario desempaquetar a BF16 con `tensix_bfp.packed unpack`.
- Opciones de despliegue: `tensix-bfp-gptq` para verificar y desempaquetar a BF16; ejecución nativa en Tenstorrent mediante TT-NN; el checkpoint base es compatible con la librería `transformers`.
- Latencia y throughput: latencia de acción de 17.5 ms reportada para el núcleo PerAction-S; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tier | Cognition-Sys1 | Parametros PerAction | Latencia de accion | Licencia |
|---|---|---|---:|---:|---|
| Hy-Embodied-Apexio-1.0-nano-hy05 | nano | HY-Embodied-0.5 (entrenado) | 0.47B | 7.8 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-s-hy05 (base de esta ficha) | s | HY-Embodied-0.5 (entrenado) | 1.46B | 17.5 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-m-hy05 | m | no disponible | no disponible | no disponible | no disponible |
| Xylolabs Hy-Embodied-Apexio-1.0-s-hy05-Tenstorrent-Tensix (esta variante) | s | HY-Embodied-0.5 (entrenado) | 1.46B | 17.5 ms | Apache-2.0 |

La variante `nano` ofrece menor latencia (7.8 ms) con 0.47B parámetros de PerAction; la variante `s` multiplica por tres los parámetros de acción y la latencia. La variante `m` aparece en la familia del modelo base, pero sus datos no están en la información disponible. Frente al checkpoint base, esta exportación no cambia la arquitectura, solo el formato de pesos (BFP8/BFP4 tile-packed para Tensix frente a BF16).

## Limitaciones y advertencias

- Es un checkpoint pre-entrenado, no un modelo listo para producción: requiere recorte al cuerpo del robot y post-entrenamiento con demostraciones del embodiment destino.
- Los pesos BFP8/BFP4 están empaquetados en tiles para Tenstorrent Tensix; no son directamente cargables en GPU CUDA sin desempaquetar a BF16.
- La cuantización BFP4 introduce un error rel-L2 medio de 0.11010 y un PCC mínimo de 0.991532, notablemente mayor que en BFP8 (0.00750 y 0.999960); conviene validar el impacto en el control real antes de usar BFP4 en producción.
- No hay benchmarks de tarea publicados en la información disponible, por lo que el rendimiento en manipulación real no está verificado.
- La longitud de contexto y los idiomas soportados no están documentados.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La licencia Apache-2.0 incluye un archivo adicional `LICENSE_Tencent_HY` que debe revisarse antes de uso comercial.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplican los riesgos habituales de un VLM de 4B.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/Xylolabs/Hy-Embodied-Apexio-1.0-s-hy05-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-hy05
- Revisión base: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-hy05/tree/a28ec850090daae34ac50d8aa1320b5029530bd9
- Colección de modelos: https://huggingface.co/collections/tencent/hy-embodied-apexio-10
- Variante nano: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-nano-hy05
- Variante m: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05
- Paper: https://arxiv.org/abs/2612.13810
- Código: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0
- Página del proyecto: https://tairos.tencent.com/openSourceModels/hy-embodied-apexio-1.0
- Herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/hy-embodied-apexio-1.0-s-hy05-tenstorrent-tensix/
