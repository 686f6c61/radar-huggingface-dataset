# paranke/vesuvius-surface-model-v2

## Resumen

Vesuvius Surface Model v2 es un checkpoint de segmentación 3D de superficies de papiro entrenado por el investigador independiente paranke (Priyankaranke) para el Vesuvius Challenge, la competición abierta de lectura de los rollos carbonizados de Herculano mediante micro-CT. El modelo predice, en una sola pasada, la banda superficial (recto) de 3 vóxeles de grosor, la normal 3D unitaria de la superficie y un embedding de instancia de hoja de 16 dimensiones a resolución de 2 vóxeles, lo que permite separar capas adyacentes de papiro que aparecen pegadas en el volumen tomográfico.

Se construye sobre el backbone ViT `DINOvol` de `scrollprize/g256_compassrope_qknorm_step_781000`, al que añade un decodificador 3D multiescala y una cabeza conjunta de embeddings, sumando 78,68 millones de parámetros totales. El checkpoint `surface_model_v2_ema.pt` ocupa unos 318 MiB (333.615.768 bytes) y se publica bajo licencia MIT, con lo que es reutilizable sin restricciones para investigación y uso comercial.

Su relevancia es práctica: es el componente base del pipeline `priyankaranke/vesuvius-surface-pipeline`, empleado en las candidaturas al First Letters Prize sobre los rollos PHerc 0257 y PHerc 1218. Los datos de validación en `PHerc0211` (Dice de banda 0,8574, recall de centro 0,9620, error angular de normal 7,92° y ROC-AUC de embedding 0,9994) indican una calidad de reconstrucción de superficie suficiente para alimentar etapas posteriores de extracción de tinta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT 3D `DINOvol` (backbone `scrollprize/g256_compassrope_qknorm_step_781000`) con decodificador 3D multiescala y cabeza conjunta de embedding |
| Parametros totales | 78,68 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision 3D sobre cubos de micro-CT; el backbone se identifica como g256) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`surface_model_v2_ema.pt`, 333.615.768 bytes, SHA-256 `0c503e96c83777f4262aa0d8a166b6e672bdeb1a1c749b4c5971d1ec66cc2e2d`) |

## Arquitectura y entrenamiento

El modelo combina el backbone `DINOvol` de ViT de la Vesuvius Challenge con un decodificador 3D multiescala que produce tres salidas simultáneas: `band_logits` de forma `(B, 1, D, H, W)` que representa una banda de superficie recto de 3 vóxeles pensada para mantener separados los pliegues adyacentes; `normal_xyz` de forma `(B, 3, D, H, W)` con la normal 3D unitaria de la superficie; y `embed_2vx` de forma `(B, 16, D/2, H/2, W/2)`, embeddings de instancia de hoja de 16 dimensiones a resolución de 2 vóxeles que se usan para calcular afinidades locales en 13 direcciones y para el cosido de juntas entre cubos. La variante publicada es la media móvil exponencial (EMA) de los pesos.

El entrenamiento se realizó principalmente sobre el dataset de superficies recto ATLAS-15k de Qual (`Qualzz20/ATLAS-15k`), que cubre 28 rollos, complementado con segmentos públicos multi-pliegue del bucket S3 de la Vesuvius Challenge (`PHercParis4`, `PHerc1667`, `PHerc0500P2`), superficies de `PHerc0211` verificadas por humanos y ventanas de arranque multi-pliegue filtradas por calidad con aumentación de compresión geométrica 3D con prioridad de vacío. No se documenta en la información disponible el número total de tokens o vóxeles vistos, ni si se emplearon técnicas de ajuste por refuerzo.

## Capacidades

- Segmentación 3D de la superficie recto del papiro con una banda de 3 vóxeles que evita fusionar pliegues contiguos.
- Estimación de la normal 3D unitaria de la superficie en cada vóxel, con un error angular medio de 7,92° en validación.
- Generación de embeddings de instancia de hoja de 16 dimensiones a 2 vóxeles de resolución, para afinidades locales en 13 direcciones y cosido de juntas entre cubos.
- Inferencia sobre cubos de micro-CT en una única pasada hacia delante con tres salidas acopladas.
- Integración con el pipeline de extracción de rollos completos y de inferencia de tinta en Studio descrito en `REPRODUCE.md`.
- Ajuste fino con warm-start sobre nuevos rollos partiendo del checkpoint EMA publicado.
- No soporta generación de texto, tool calling, agentes, visión natural ni capacidades multilingües: es un modelo puramente de visión 3D.

## Casos de uso

- Reconstrucción de superficies de papiro en rollos de Herculano: el modelo predice banda y normal por vóxel sobre cubos de micro-CT, de modo que el pipeline puede trazar la lámina de papiro a través del volumen carbonizado sin mezclar pliegues adyacentes.
- Segmentación de instancias de hoja en zonas multi-pliegue: los embeddings `embed_2vx` a 2 vóxeles alimentan afinidades en 13 direcciones para separar hojas físicamente distintas que aparecen solapadas en la tomografía.
- Cosido de cubos en rollos completos: las juntas entre cubos adyacentes se resuelven comparando los embeddings de instancia en la región de solape, lo que permite componer un volumen continuo a partir de inferencias independientes.
- Preparación de datos para lectura de tinta: la superficie recto y las normales generadas sirven de geometría de referencia para proyectar la intensidad de la tomografía y alimentar los modelos de detección de tinta en Studio.
- Ajuste fino específico por rollo: con warm-start desde `surface_model_v2_ema.pt` se puede adaptar el modelo a las características de un rollo concreto (ruido, resolución, número de pliegues) usando pocas ventanas etiquetadas.
- Investigación reproducible en el Vesuvius Challenge: el checkpoint, su SHA-256 y las métricas `best.json`/`metrics.json` permiten reproducir los resultados de validación en `PHerc0211` y comparar nuevas aproximaciones contra una línea base pública.
- Evaluación de calidad de segmentación en nuevos volúmenes: usar `band_dice`, `centre_recall`, `normal_deg` y `embed_roc_auc` como conjunto de métricas estándar para validar reconstrucciones antes de pasar a la etapa de lectura.

## Benchmarks y rendimiento

| Metrica | Valor (validacion `val_pherc0211`) |
|---|---|
| `band_dice` | 0,8574 |
| `centre_recall` | 0,9620 |
| `normal_deg` | 7,92° |
| `embed_roc_auc` | 0,9994 |

No se han publicado resultados de benchmarks comparativos frente a otros modelos en la información disponible. Las métricas completas se encuentran en los ficheros `best.json` y `metrics.json` del repositorio.

## Requisitos de hardware

- El checkpoint pesa 333.615.768 bytes (aproximadamente 318 MiB) en precisión de entrenamiento; en FP16 el peso ronda los 160 MiB y los 78,68 M de parámetros permiten inferencia en GPU de consumo.
- VRAM estimada: no disponible de forma explícita; por el tamaño de parámetros y el carácter 3D de las activaciones (volúmenes `D x H x W` y `D/2 x H/2 x W/2`), el consumo vendrá dominado por el tamaño del cubo de entrada más que por los pesos.
- GPU recomendadas: no disponibles en la información proporcionada. El tamaño del modelo es compatible con GPU de consumo tipo RTX 3090/4090, si bien el requisito real dependerá de las dimensiones del cubo de micro-CT procesado.
- Opciones de despliegue: PyTorch con descarga vía `hf download paranke/vesuvius-surface-model-v2 surface_model_v2_ema.pt --local-dir ./runs/surface_model_v2` y ejecución a través del repositorio `priyankaranke/vesuvius-surface-pipeline` (ajuste fino, extracción de rollo completo, cosido de cubos e inferencia de tinta en Studio). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión 3D.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `paranke/vesuvius-surface-model-v2` | 78,68 M | Segmentación 3D de superficie de papiro (banda, normal, embedding) | Cubos de micro-CT; backbone g256 | MIT | Hugging Face y GitHub |
| `scrollprize/g256_compassrope_qknorm_step_781000` | no disponible | Backbone ViT 3D `DINOvol` del Vesuvius Challenge | ViT con RoPE y QK-norm, resolución g256 | no disponible | Hugging Face |
| Otros modelos de segmentación de superficie del Vesuvius Challenge | no disponible | Segmentación de superficies de papiro | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en micro-CT de rollos de papiro carbonizados de Herculano; no es transferible a otras modalidades de imagen ni a tareas de lenguaje.
- Las métricas de validación provienen de un único rollo (`PHerc0211`); el rendimiento en otros rollos con distinta resolución, ruido o densidad de pliegues no está documentado.
- Riesgo de alucinación en el sentido de superficies espurias: en zonas con vacío, tinta o daño estructural el modelo puede predecir bandas o normales inconsistentes; el propio entrenamiento incorpora aumentación con prioridad de vacío para mitigarlo, pero no lo elimina.
- La salida `embed_2vx` tiene resolución de 2 vóxeles, por lo que la separación de hojas muy próximas queda limitada por esa granularidad.
- No se documentan sesgos demográficos ni lingüísticos por no tratarse de un modelo de lenguaje, pero sí un sesgo de dominio hacia los rollos y datasets de entrenamiento (ATLAS-15k, `PHercParis4`, `PHerc1667`, `PHerc0500P2`, `PHerc0211`).
- La licencia MIT permite uso comercial y modificación sin restricciones, siempre que se conserve el aviso de copyright y la licencia; no obstante, el uso de los datasets subyacentes puede estar sujeto a sus propias condiciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y el checkpoint es reciente, por lo que no existe validación independiente de la comunidad.
- Para producción es necesario reproducir el pipeline completo (`REPRODUCE.md`): el checkpoint por sí solo no genera texto legible, sino geometría de superficie y embeddings que alimentan etapas posteriores.

## Enlaces

- Hugging Face: https://huggingface.co/paranke/vesuvius-surface-model-v2
- Modelo base: https://huggingface.co/scrollprize/g256_compassrope_qknorm_step_781000
- Dataset ATLAS-15k: https://huggingface.co/datasets/Qualzz20/ATLAS-15k
- Repositorio del pipeline: https://github.com/priyankaranke/vesuvius-surface-pipeline
- Instrucciones de reproducción: https://github.com/priyankaranke/vesuvius-surface-pipeline/blob/main/REPRODUCE.md
