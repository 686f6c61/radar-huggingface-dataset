# Songyao-Jin/less-fusion-motus-libero-random-cross

## Resumen

`less-fusion-motus-libero-random-cross` es un checkpoint de política robótica de tipo vision-language-action (VLA) desarrollado por Songyao-Jin y colaboradores, publicado como material de reproducción del artículo *Less Fusion, Same Action: Revisiting Redundant Connectivity in Mixture-of-Transformer based Robot Policy Models* (arXiv:2611.37247). Se trata de un fine-tuning del checkpoint denso `Songyao-Jin/less-fusion-motus-libero-dense` sobre los cuatro conjuntos de tareas del benchmark LIBERO, aplicando un patrón de sparsificación aleatoria que elimina 90 de los 270 bloques de atención entre expertos (cross-expert) del modelo, manteniendo intactos todos los bloques internos de cada experto.

El modelo pertenece a la familia Motus, una arquitectura de mezcla de transformers (mixture-of-transformers) con componentes de mezcla de expertos (MoE) orientada a la generación de acciones robóticas a partir de observaciones visuales e instrucciones en lenguaje natural. Este checkpoint concreto actúa como control experimental: iguala el presupuesto de cómputo de la variante *early-half fusion* pero sin su colocación estructurada, lo que permite aislar el efecto de la ubicación del patrón de fusión frente al mero número de bloques eliminados.

Su relevancia es fundamentalmente de investigación: permite reproducir la fila de la Tabla 22 del apéndice del artículo y comparar el control aleatorio con las referencias densa y de fusión temprana de la Tabla 3. No está pensado como modelo de producción general, sino como artefacto reproducible para estudiar la redundancia de conectividad en políticas robóticas basadas en MoT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-transformers (MoT) con mezcla de expertos; política vision-language-action |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (checkpoint distribuido en fp32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch DeepSpeed model states (`pytorch_model/mp_rank_00_model_states.pt`, fp32) + `fusion.json` |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Motus, una mezcla de transformers con 30 capas que organiza la computación en expertos y bloques de atención entre expertos. Sobre esa base se aplica el patrón *cross-only random*: un enmascaramiento aleatorio con semilla 42 que elimina 30 de los 60 bloques de atención cross-expert de cada experto en consulta, es decir, 90 de los 270 bloques totales a lo largo de las 30 capas, sin tocar ningún bloque within-expert. Este presupuesto coincide exactamente con el de la variante *early-half fusion* (N = 15), pero con una colocación no estructurada, lo que convierte al checkpoint en el control experimental de la Tabla 22 (Apéndice F.2).

El entrenamiento parte del checkpoint denso de 15k pasos `Songyao-Jin/less-fusion-motus-libero-dense` y se realiza sobre los cuatro suites de LIBERO convertidos con `data/libero/libero_converter.py`. Se ejecutan 15.000 actualizaciones del optimizador con un batch global de 256 (8 GPUs × 8 × 4), usando AdamW con weight decay 0.01, sin gradient clipping y con pesos maestros en fp32. El patrón de fusión queda registrado en `pytorch_model/fusion.json` (`random_cross`, seed 42) y los evaluadores de Motus lo reaplican por defecto mediante `--fusion auto`; la máscara de semilla 42 está fijada por hash en `train/test_fusion_mask.py`. No se incluyen los shards del optimizador de DeepSpeed.

## Capacidades

- Generación de acciones robóticas a partir de observaciones visuales e instrucciones en lenguaje natural (política VLA).
- Ejecución de tareas de manipulación en los suites Spatial, Object, Goal y Long de LIBERO.
- Reproducción exacta del patrón de fusión cross-only random con semilla 42, aplicable de forma automática desde `fusion.json`.
- Evaluación comparativa frente a las referencias densa y early-half fusion del artículo.
- Integración con el pipeline de evaluación Motus (`eval_pool_libero.sh`) y con el repositorio GitHub del proyecto.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo ni modalidades adicionales (audio, thinking mode) en la información disponible.

## Casos de uso

- Reproducción de resultados del artículo: cargar el checkpoint y ejecutar la evaluación de LIBERO para verificar la fila de la Tabla 22 (promedio 96,40 %) con el patrón `random_cross` y semilla 42.
- Estudio de ablación de conectividad: comparar este control aleatorio con las variantes early-half y densa para aislar si la ganancia proviene del número de bloques eliminados o de su colocación estructurada.
- Investigación en eficiencia de políticas MoT: analizar el impacto de eliminar el 33 % de los bloques cross-expert (90 de 270) manteniendo intactos los within-expert sobre el éxito en tareas de manipulación.
- Validación de pipelines de enmascaramiento: usar `fusion.json` y el hash de la máscara en `train/test_fusion_mask.py` como referencia para probar implementaciones propias de reaplicación del patrón.
- Docencia y divulgación: servir como ejemplo reproducible de cómo un control aleatorio puede igualar o superar ligeramente a una variante estructurada (96,40 % frente a 96,15 %) en benchmarks de robótica.
- Base para nuevos fine-tunings: partir de este checkpoint para estudiar otras distribuciones de máscara (por ejemplo, patrones aleatorios con distintas semillas) sobre LIBERO.

## Benchmarks y rendimiento

Resultados de tasa de éxito (%) en LIBERO, 10 tareas × 50 episodios por suite, según el artículo:

| LIBERO | Spatial | Object | Goal | Long | Avg |
|---|:-:|:-:|:-:|:-:|:-:|
| Este checkpoint (cross-only random) | 99,8 | 99,4 | 93,2 | 93,2 | 96,40 |
| Early-half fusion (N = 15) | 99,0 | 98,4 | 92,8 | 94,4 | 96,15 |
| Dense | 98,8 | 99,2 | 94,6 | 94,8 | 96,85 |

La fila cross-only random corresponde a la Tabla 22; los valores por suite de las filas early-half y dense provienen de la Tabla 3 (la Tabla 22 solo reproduce sus promedios).

## Requisitos de hardware

- El checkpoint se distribuye como DeepSpeed model states en fp32 con un tamaño de repositorio de 16,0 GB, por lo que la inferencia requiere al menos esa cantidad de memoria más el overhead del runtime.
- El entrenamiento se realizó con 8 GPUs y batch global de 256 (8 × 8 × 4), lo que sugiere un despliegue multi-GPU para reproducción de entrenamiento; no se especifica el modelo de GPU.
- No se documenta si cabe en GPUs de consumo (RTX 4090, etc.) ni estimaciones de VRAM para cuantización, ya que no se publican versiones GGUF ni cuantizadas.
- Despliegue previsto mediante el pipeline Motus del repositorio GitHub (`models/Motus/`, `inference/libero/eval_pool_libero.sh`) y evaluación con `--fusion auto`.
- No se publican datos de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | LIBERO Avg | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (cross-only random) | no disponible | no disponible | 96,40 | Apache 2.0 | Hugging Face |
| `less-fusion-motus-libero-dense` (base) | no disponible | no disponible | 96,85 | Apache 2.0 | Hugging Face |
| Early-half fusion (N = 15) | no disponible | no disponible | 96,15 | Apache 2.0 | Colección del proyecto |

Las tres variantes comparten arquitectura Motus y datos de entrenamiento LIBERO; difieren únicamente en el patrón de fusión aplicado. No se dispone de comparación con políticas VLA de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación: su finalidad es reproducir una entrada concreta de tabla, no el despliegue en producción.
- El patrón de fusión está fijado a `random_cross` con semilla 42; usar flags explícitos que no coincidan con `fusion.json` puede provocar inconsistencias en la evaluación.
- No se incluyen los shards del optimizador de DeepSpeed, por lo que no es posible reanudar el entrenamiento tal cual desde este repositorio.
- Pesos en fp32 sin versiones cuantizadas publicadas, lo que limita el despliegue en hardware modesto.
- Evaluación limitada al benchmark LIBERO; no hay evidencia de generalización a otros entornos, robots o tareas fuera de ese conjunto.
- No se documentan sesgos, riesgos de alucinación ni comportamiento multilingüe; al ser una política robótica, los riesgos se refieren a fallos de ejecución física en manipulación.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de validación fuera de LIBERO desaconseja su uso directo en aplicaciones reales sin evaluación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Songyao-Jin/less-fusion-motus-libero-random-cross
- Modelo base: https://huggingface.co/Songyao-Jin/less-fusion-motus-libero-dense
- Paper: https://arxiv.org/abs/2611.37247
- Project page: https://songyao-jin.github.io/less-fusion-same-action/
- GitHub: https://github.com/Songyao-Jin/less-fusion-same-action
- Colección de checkpoints: https://huggingface.co/collections/Songyao-Jin/less-fusion-same-action-6b0e85b186dd80488c05bb77
