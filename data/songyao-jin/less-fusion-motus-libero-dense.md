# Songyao-Jin/less-fusion-motus-libero-dense

## Resumen

less-fusion-motus-libero-dense es un checkpoint de política robótica (vision-language-action) publicado por Songyao-Jin como parte del trabajo *Less Fusion, Same Action: Revisiting Redundant Connectivity in Mixture-of-Transformer based Robot Policy Models*. Se trata del modelo Motus original afinado sobre las cuatro suites del benchmark LIBERO manteniendo su conectividad densa nativa entre expertos, y sirve como referencia frente a las variantes con patrones de fusión temprana y aleatoria que el paper evalúa.

El modelo parte del checkpoint Stage-2 de Motus (motus-robotics/Motus), una arquitectura Mixture-of-Transformers orientada a control robótico que combina percepción visual, instrucciones en lenguaje natural y generación de acciones. El fine-tuning se realizó durante 15.000 actualizaciones de optimizador con batch global de 256 sobre datos LIBERO convertidos con el script libero_converter.py del repositorio.

Su relevancia es metodológica más que de producto: es el punto de partida que permite reproducir los brazos experimentales del paper (Early-layer-fusion y Random) y evaluar el modelo denso como línea base. No es un modelo de propósito general ni un asistente conversacional; su único pipeline declarado es robotics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoE) para vision-language-action, base Motus |
| Parametros totales | no disponible (repo de 16,0 GB en fp32) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos fp32) |
| Idiomas soportados | no disponible (las instrucciones de LIBERO están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | DeepSpeed model states (`pytorch_model/mp_rank_00_model_states.pt`) + `fusion.json` |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura Motus, descrita por el autor como Mixture-of-Transformers con conectividad densa entre expertos. El paper estudia precisamente si esa conectividad densa es redundante frente a patrones de fusión más restrictivos (fusión en capas tempranas y conexiones aleatorias), y este checkpoint es la referencia densa de esa comparación (Tabla 12 del paper). El fichero `fusion.json` registra el patrón `dense`, de modo que cualquier fine-tuning iniciado desde este checkpoint hereda ese patrón salvo que se indique lo contrario con `--fusion`.

El entrenamiento parte del checkpoint Stage-2 publicado de Motus. Los datos son las cuatro suites de LIBERO convertidas mediante `data/libero/libero_converter.py`. Se ejecutaron 15.000 actualizaciones de optimizador con batch global de 256, usando AdamW con weight decay 0,01 y sin gradient clipping, en precisión fp32 con pesos maestros gestionados por DeepSpeed. El lanzador es `scripts/less_fusion/train_libero.sh dense` con la configuración `configs/libero.yaml`. No se incluyen los shards del optimizador del checkpoint DeepSpeed.

## Capacidades

- Generación de acciones robóticas a partir de observaciones visuales e instrucciones en lenguaje natural (visión-lenguaje-acción).
- Ejecución de tareas de manipulación en las cuatro suites de LIBERO.
- Punto de partida para fine-tuning con patrones de fusión alternativos (early-layer fusion y random).
- Evaluación comparativa como línea base densa dentro del estudio *Less Fusion, Same Action*.
- No se documentan capacidades de tool calling, agentes multi-paso, matemáticas, código ni modo thinking.
- Cobertura multilingüe no disponible; las instrucciones de LIBERO están en inglés.

## Casos de uso

- Reproducción de experimentos del paper: cargar el checkpoint con `snapshot_download` y evaluarlo con `inference/libero/eval_pool_libero.sh new --ckpt $ckpt/pytorch_model --tag dense` para obtener la referencia densa frente a las variantes fusionadas.
- Fine-tuning con fusión temprana: usar este checkpoint como `finetune.checkpoint_path` en `configs/libero_early.yaml` para iniciar un brazo experimental que restringe la conectividad entre expertos en las primeras capas.
- Fine-tuning con conexiones aleatorias: análogamente con `configs/libero_random.yaml`, permitiendo comparar el efecto del patrón de fusión sobre la tasa de éxito en LIBERO.
- Investigación sobre redundancia en MoE robóticos: analizar si la conectividad densa aporta ventajas medibles frente a patrones dispersos, usando este modelo como control.
- Validación de pipelines de evaluación: servir como checkpoint de referencia para verificar que el entorno de simulación LIBERO y los scripts de evaluación están correctamente configurados antes de lanzar experimentos propios.
- Base para adaptación a nuevos dominios de manipulación: al ser un modelo VLA afinado con instrucciones, puede reutilizarse como inicialización para fine-tuning en conjuntos de datos robóticos propios, siempre que se respete la interfaz de Motus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la Tabla 12 del paper (arXiv:2611.37247) para los resultados de los brazos Early-layer-fusion y Random, pero no reproduce cifras en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint se distribuye en fp32 con un tamaño de 16,0 GB, por lo que la carga en fp32 requiere al menos ~16 GB solo para pesos, más memoria para activaciones y observaciones visuales.
- GPU recomendadas: no especificadas por el autor; por tamaño, una A100 (40/80 GB) o H100 son opciones seguras para fp32. Una RTX 4090 (24 GB) podría ser ajustada en fp32 y requeriría conversión a fp16/bf16, no documentada.
- Cabe en GPU de consumo: probablemente solo tras conversión de precisión; no hay instrucciones publicadas para ello.
- Opciones de despliegue: el flujo documentado es el repositorio GitHub del proyecto con DeepSpeed y los scripts de `inference/libero/`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de política robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| less-fusion-motus-libero-dense | no disponible (16 GB fp32) | no disponible | VLA sobre LIBERO | Apache 2.0 | Hugging Face |
| motus-robotics/Motus (Stage-2) | no disponible | no disponible | VLA base | no disponible en la informacion | Hugging Face |
| Variantes early-fusion y random del mismo paper | mismas que el base | no disponible | VLA sobre LIBERO | Apache 2.0 | Colección del autor en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada; las cifras están en el paper.

## Limitaciones y advertencias

- Modelo especializado en robótica de manipulación sobre LIBERO; no es un LLM de propósito general y no debe usarse como asistente conversacional.
- Entrenado únicamente con las cuatro suites de LIBERO; el rendimiento fuera de ese dominio no está caracterizado.
- El checkpoint se distribuye en fp32 (16 GB) sin versiones cuantizadas, lo que limita su despliegue en hardware modesto.
- No incluye los shards del optimizador de DeepSpeed, por lo que no permite reanudar el entrenamiento exactamente donde se dejó, solo iniciar fine-tunings nuevos.
- Las instrucciones del dataset están en inglés; no hay evaluación multilingüe.
- Riesgo de alucinación y sesgos: no documentados por el autor; al ser un modelo de acción, los fallos se manifiestan como ejecuciones incorrectas en el robot o simulador.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Motus y de los datos LIBERO antes de un despliegue en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Songyao-Jin/less-fusion-motus-libero-dense
- Paper: https://arxiv.org/abs/2611.37247
- Página del proyecto: https://songyao-jin.github.io/less-fusion-same-action/
- GitHub: https://github.com/Songyao-Jin/less-fusion-same-action
- Colección de checkpoints: https://huggingface.co/collections/Songyao-Jin/less-fusion-same-action-6b0e85b186dd80488c05bb77
- Modelo base: https://huggingface.co/motus-robotics/Motus
