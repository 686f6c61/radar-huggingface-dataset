# Xylolabs/Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin-Tenstorrent-Tensix

## Resumen

Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin-Tenstorrent-Tensix es una exportación cuantizada en formato tile-packed para aceleradores Tenstorrent Tensix del checkpoint `tencent/Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin`, publicado por Xylolabs. El modelo original es el núcleo PerAction de la familia Hy-Embodied-Apexio-1.0 de Tencent Robotics X, Futian Laboratory y Tencent Hy Team, un sistema VLA (vision-language-action) de inteligencia encarnada afinado sobre RoboTwin 2.0 (50 tareas bimanuales con aloha-agilex) y listo para servir como política de acción.

La relevancia de esta versión concreta es de despliegue: redistribuye los pesos en dos variantes empaquetadas por tiles, `bfp8-packed/` (7,90 GB) y `bfp4-packed/` (4,88 GB), que cubren 845 matrices lineales del núcleo PerAction y de Cognition-Sys1, mientras que embeddings, MLPs de AdaLN/tiempo, MLPs de visión de anchura 4304, proyecciones de E/S de acción, normas y estadísticas de normalización permanecen en BF16. Es un proyecto comunitario independiente, no afiliado a Tenstorrent.

El checkpoint base combina un PerAction core de arquitectura Mixture-of-Transformers (anchura 1664 x profundidad 28, 26 cabezas, 3,26B parámetros) con Cognition-Sys1, un VLM MoT HY-Embodied-0.5 de 4B totales y 2,2B activos con 32 register tokens. La latencia de acción declarada para el tier `m` es de 28,1 ms.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (PerAction core: Perception / Action / Prediction experts) + VLM MoT Cognition-Sys1 |
| Parametros totales | 3,26B en PerAction core; Cognition-Sys1 HY-Embodied-0.5 con 4B totales (2,2B activos) |
| Parametros activos | 2,2B en Cognition-Sys1 (MoE/MoT); no disponible para el PerAction core |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat8_b` (bfp8-packed) y `bfloat4_b` (bfp4-packed), tile-packed para Tensix; resto de tensores en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con LICENSE_Tencent_HY adicional) |
| Formato de pesos | safetensors tile-packed (bfp8-packed/, bfp4-packed/) + BF16 en el resto de tensores |

## Arquitectura y entrenamiento

El modelo sigue un diseño de dos sistemas. El PerAction core es un Mixture-of-Transformers de anchura 1664, profundidad 28 y 26 cabezas de atención, con expertos separados de percepción, acción y predicción, y 3,26B parámetros. Cognition-Sys1 es un VLM MoT HY-Embodied-0.5 de 4B parámetros totales y 2,2B activos, con 32 register tokens, entrenado, que produce goal tokens cacheados por cada subobjetivo. El checkpoint está post-entrenado sobre RoboTwin 2.0 con 50 tareas bimanuales en espacio articular y configuración aloha-agilex.

La cuantización de Xylolabs aplica empaquetado por tiles compatible con TT-NN: `bfp8-packed/` usa el redondeo exacto `bfloat8_b` de TT-NN y `bfp4-packed/` emplea búsqueda de exponente compartido por bloque con `EXP_OFFSETS=(0, -1)`. La paridad en espacio de pesos medida en CPU con PyTorch 2.15.0 frente al checkpoint BF16 sobre las 845 matrices empaquetadas es de PCC mínimo 0,999959 y PCC medio 0,999972 con rel-L2 medio 0,00754 para bfp8, y PCC mínimo 0,991116, PCC medio 0,993867 y rel-L2 medio 0,11055 para bfp4. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de acciones robóticas en espacio articular bimanual (aloha-agilex) para las 50 tareas de RoboTwin 2.0.
- Percepción visual y comprensión de lenguaje integradas mediante Cognition-Sys1 (VLM MoT con register tokens).
- Planificación jerárquica por subobjetivos: los goal tokens se cachean por subgoal y alimentan al PerAction core.
- Modo "always-on" de operación perceptual continua, orientado a interacción en tiempo real con latencia de acción de 28,1 ms en el tier `m`.
- Razonamiento multi-paso implícito en la descomposición de tareas en subobjetivos.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Manipulación bimanual en simulación RoboTwin 2.0: el modelo sirve directamente como política de acción para las 50 tareas del benchmark, con latencia de 28,1 ms por paso de acción, adecuada para bucles de control a decenas de hercios.
- Evaluación de políticas VLA en investigación: al estar afinado sobre RoboTwin 2.0 y publicarse con pesos cuantizados verificables, permite reproducir resultados y comparar variantes de cuantización (bfp8 frente a bfp4) sobre el mismo checkpoint.
- Despliegue en aceleradores Tenstorrent: los pesos tile-packed en `bfloat8_b` y `bfloat4_b` están pensados para cargarse en hardware Tensix (Wormhole/Blackhole), reduciendo el espacio de 12,8 GB del repo a 7,90 GB o 4,88 GB según la variante.
- Transferencia a tareas de pick-and-place y ensamblaje: el espacio de acción bimanual y la planificación por subobjetivos permiten reutilizar el modelo como base para tareas de manipulación con objetos y contenedores similares a los de RoboTwin.
- Investigación en cuantización de modelos de robótica: el repositorio incluye `quant_report.json`, `BENCHMARKS.md` y `MANIFEST` con métricas de paridad por subsistema, útiles para estudiar el impacto de bfp4 en matrices de acción y visión.
- Integración en pipelines de robótica con Hugging Face: al estar etiquetado como `endpoints_compatible` y usar la librería `transformers`, puede servirse desde infraestructura estándar tras desempaquetar a BF16 con `tensix_bfp.packed unpack`.
- Prototipado de agentes encarnados con percepción continua: el diseño always-on con Cognition-Sys1 permite mantener contexto visual y de lenguaje mientras el PerAction core genera acciones, útil para demostraciones de interacción humano-robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas en la información disponible. Los únicos datos cuantitativos son de paridad en espacio de pesos frente al checkpoint BF16:

| Variante | Tamano | Matrices empaquetadas | PCC minimo | PCC medio | rel-L2 medio |
|---|---:|---:|---:|---:|---:|
| bfp8-packed | 7,90 GB | 845 | 0,999959 | 0,999972 | 0,00754 |
| bfp4-packed | 4,88 GB | 845 | 0,991116 | 0,993867 | 0,11055 |

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 12,8 GB; la variante bfp8-packed pesa 7,90 GB y la bfp4-packed 4,88 GB, a lo que hay que sumar los tensores que permanecen en BF16 (embeddings, MLPs de AdaLN/tiempo, MLPs de visión de anchura 4304, proyecciones de acción, normas y estadísticas).
- GPU recomendadas: no disponible; el destino principal son aceleradores Tenstorrent Tensix (Wormhole/Blackhole), no GPU convencionales.
- Cabe en GPU de consumo: no disponible; el peso de 4,88-7,90 GB más los tensores BF16 sugiere que podría caber en GPUs de 16-24 GB tras desempaquetar, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: carga en hardware Tensix mediante el formato tile-packed; para otros entornos, desempaquetado a BF16 con `tensix-bfp-gptq` (`python -m tensix_bfp.packed verify` y `unpack`) y servicio con `transformers`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 28,1 ms por acción para el tier `m` según la tabla de la familia. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tier | Cognition-Sys1 | Parametros PerAction | Latencia de accion | Licencia |
|---|---|---|---:|---:|---|
| Hy-Embodied-Apexio-1.0-nano-hy05 | nano | HY-Embodied-0.5 (entrenado) | 0,47B | 7,8 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-s-hy05 | s | HY-Embodied-0.5 (entrenado) | 1,46B | 17,5 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-m-hy05 (este) | m | HY-Embodied-0.5 (entrenado) | 3,26B | 28,1 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-s-rynn1.1 | s | RynnBrain1.1-2B (entrenado) | 1,46B | 17,5 ms | no disponible |
| Hy-Embodied-Apexio-1.0-nano-umt5 | nano | UMT5-small-trim32k (congelado) | 0,47B | 7,8 ms | no disponible |
| Hy-Embodied-Apexio-1.0-s-umt5 | s | UMT5-small-trim32k (entrenado) | 1,46B | 17,5 ms | no disponible |
| Hy-Embodied-Apexio-1.0-m-umt5 | m | UMT5-small-trim32k (congelado) | 3,26B | 28,1 ms | no disponible |

Comparativas con modelos de otras familias (por ejemplo, políticas VLA de terceros) no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint está especializado en RoboTwin 2.0 (50 tareas, aloha-agilex, espacio articular bimanual); su generalización fuera de esa distribución no está documentada.
- La cuantización bfp4 introduce un rel-L2 medio de 0,11055 frente a BF16, con PCC mínimo de 0,991116; puede degradar tareas sensibles a precisión en las proyecciones de acción.
- Los pesos tile-packed requieren el flujo de verificación y desempaquetado de `tensix-bfp-gptq`; no son cargables directamente por `transformers` sin ese paso previo.
- No hay información sobre sesgos, idiomas soportados ni evaluación de alucinación; el modelo es una política de acción, no un asistente conversacional.
- Licencia Apache-2.0 con un fichero adicional `LICENSE_Tencent_HY`; conviene revisar ambos antes de uso comercial.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No se publican resultados de éxito en tareas ni comparativas con el checkpoint BF16 en simulación, solo paridad en espacio de pesos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper: https://arxiv.org/abs/2612.13810
- Código: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0
- Página del proyecto: https://tairos.tencent.com/openSourceModels/hy-embodied-apexio-1.0
- Colección de modelos: https://huggingface.co/collections/tencent/hy-embodied-apexio-10
