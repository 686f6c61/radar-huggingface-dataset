# Tenbatsu2424/Manekko_PanCancerCT

## Resumen

PC-Manekko (Manekko_PanCancerCT) es un codificador 3D para imagen médica desarrollado por Tenbatsu2424, derivado del modelo base FunAILab/NeCo. Se trata de un vision transformer de 106,5 millones de parámetros totales (68,4 millones en el backbone Primus-S según la model card) preentrenado sobre 21.802 volúmenes de TC multi-anatomía del dataset PanCancerCT. Su propósito no es segmentar ni clasificar directamente, sino extraer representaciones densas y globales de volúmenes de TC que puedan alimentar cabezales o decodificadores específicos de tarea.

La innovación principal es el paradigma de entrenamiento "Manekko" (del japonés, imitar): en lugar de entrenar desde cero con objetivos autosupervisados clásicos, el codificador 3D aprende a imitar las características de un modelo de referencia congelado, NeCo sobre DINOv2-R (ViT-S/14), que procesa cortes axiales, coronales y sagitales del mismo volumen. El estudiante debe igualar tanto las características de parche fusionadas como las afinidades global-a-local.

Es relevante porque demuestra que un modelo pequeño (del orden de 68-106 M de parámetros) puede alcanzar un rendimiento competitivo en segmentación médica 3D cuando se destila desde un modelo de visión natural potente, reduciendo drásticamente los requisitos de cómputo frente a alternativas de mayor tamaño. La licencia Apache 2.0 facilita su uso comercial y su integración en pipelines clínicos de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer 3D (backbone Primus-S), 12 bloques transformer, 6 cabezas de atención, dimensión de características 384 |
| Parametros totales | 106.518.666 (checkpoint safetensors); 68,4 M en el backbone según model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada volumétrica con dimensiones espaciales divisibles por 8) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB), librería transformers con custom_code |

## Arquitectura y entrenamiento

El modelo es un codificador transformer 3D con backbone Primus-S: 12 bloques de atención, 6 cabezas y 384 dimensiones de embedding. Procesa volúmenes de un solo canal (TC) con parcheado espacial de tamaño 8 en cada eje, de modo que las dimensiones D, H y W deben ser divisibles por 8 y admitirse volúmenes rectangulares. La salida incluye un embedding global (`latent`, [B, 384]), una rejilla espacial de características (`patch_latent`, [B, 384, D/8, H/8, W/8]) y los tokens aplanados (`patch_tokens`, [B, N, 384]).

El preentrenamiento se realizó sobre 21.802 volúmenes de TC multi-anatomía del dataset PanCancerCT. La estrategia "Manekko" consiste en que un modelo de referencia congelado, NeCo sobre DINOv2-R (ViT-S/14), procesa los cortes axial, coronal y sagital del volumen, y el estudiante 3D aprende a igualar las características de parche fusionadas y las afinidades global-a-local. Este enfoque de destilación desde visión natural evita depender de aumentaciones o tareas pretexto específicas de imagen médica y aprovecha el conocimiento visual de un modelo preentrenado en imágenes naturales. No se documenta en la información disponible el uso de RLHF ni DPO, algo esperable en un modelo de visión.

## Capacidades

- Extracción de características globales de volúmenes de TC 3D (`latent`, 384 dimensiones).
- Extracción de características espaciales densas en rejilla 3D (`patch_latent` y `patch_tokens`).
- Soporte de volúmenes rectangulares y de un único canal de entrada (TC).
- Base para tareas downstream de segmentación mediante decodificadores específicos (por ejemplo, UNETR).
- Aprendizaje por transferencia: encoder congelado o fine-tuning completo.
- No soporta tool calling, agentes, generación de texto, visión natural ni capacidades multilingües.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Segmentación de órganos y lesiones en TC: el encoder sirve como columna vertebral para un decodificador UNETR entrenado por tarea; la model card reporta 71,9 % de DSC medio con fine-tuning completo sobre 15 datasets de segmentación de cerebro, cuerpo y TC.
- Preprocesado de pipelines clínicos de investigación: extraer embeddings globales de grandes cohortes de TC para agrupar estudios por similitud anatómica o detectar outliers de adquisición.
- Búsqueda por similitud de volúmenes: usar `latent` como firma compacta de 384 dimensiones para recuperar estudios morfológicamente parecidos en un repositorio hospitalario.
- Transferencia con pocas etiquetas: con el encoder congelado (66,3 % DSC medio) se puede entrenar un decodificador ligero cuando el etiquetado es escaso o costoso.
- Detección de anomalías y control de calidad: comparar la rejilla `patch_latent` frente a una distribución de referencia para señalar regiones anatómicamente atípicas o artefactos.
- Investigación en radiómica basada en aprendizaje profundo: sustituir características hechas a mano por representaciones aprendidas de 384 dimensiones para modelos predictivos de pronóstico o respuesta a tratamiento.
- Aceleración de anotaciones: generar propuestas iniciales de segmentación que un radiólogo revise y corrija, reduciendo el tiempo de delineación manual.

## Benchmarks y rendimiento

Resultados publicados en la model card (DSC medio de primer plano sobre 15 datasets de segmentación de cerebro, cuerpo y TC, con decodificador UNETR, preprocesado nnU-Net y 150 épocas):

| Regimen | Mean foreground DSC |
|---|---:|
| Encoder congelado | 66,3 % |
| Fine-tuning completo | 71,9 % |

No se han publicado en la información disponible resultados de benchmarks comparativos adicionales (MMLU, HumanEval, GSM8K u otros), que además no aplican a un modelo de visión médica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 106,5 M de parámetros en fp32 el peso ocupa aproximadamente 0,43 GB, por lo que la VRAM vendrá dominada por el volumen de entrada y las activaciones 3D.
- GPU recomendadas: cualquier GPU con suficiente memoria para el volumen; para volúmenes grandes se recomienda A100, H100 o RTX 4090. En GPUs de consumo (RTX 3060 12 GB en adelante) es viable con volúmenes moderados.
- Cabe en GPU de consumo: sí, previsiblemente, dado el tamaño reducido del modelo y el repo de 0,4 GB.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere código personalizado); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no están orientados a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PC-Manekko (este) | 106,5 M totales (68,4 M backbone) | Volúmenes 3D TC, dims divisibles por 8 | DSC 66,3 % congelado / 71,9 % fine-tuning | Apache 2.0 | Hugging Face |
| FunAILab/NeCo (base) | No disponible en la información | Cortes 2D (ViT-S/14) | No disponible | No disponible | Hugging Face |
| Alternativas 3D médicas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos suficientes para comparar con otros codificadores 3D médicos de forma cuantitativa.

## Limitaciones y advertencias

- Modelo de extracción de características: no realiza segmentación ni diagnóstico por sí mismo; requiere entrenar un decodificador específico de tarea.
- Entrenado exclusivamente con TC (dataset PanCancerCT); su generalización a resonancia magnética u otras modalidades no está garantizada, aunque la evaluación reportada incluye datasets de RM cerebral y corporal.
- Sesgos potenciales derivados de la composición del dataset PanCancerCT (distribución de anatomías, equipos y poblaciones no documentada en la información disponible).
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de características poco fiables en volúmenes fuera de distribución.
- Requiere normalización de intensidad y recorte específico por anatomía según el suplemento del paper; el modelo no los aplica internamente.
- Depende de `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; conviene auditar el repositorio antes de usarlo en producción.
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo de investigación médica no debe emplearse como dispositivo médico sin las validaciones regulatorias correspondientes.
- Sin soporte documentado de cuantización ni de despliegue en runtimes de inferencia estándar de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tenbatsu2424/Manekko_PanCancerCT
- Paper: https://arxiv.org/abs/2611.37538
- Paper (HTML, tabla 2): https://arxiv.org/html/2611.37538v1#S4
- Código de entrenamiento: https://github.com/MIAGroupUT/Manekko
- Colección de modelos Manekko: https://huggingface.co/collections/Tenbatsu2424/manekko-3d-volume-features-6afec9043062848ccb05469c
- Modelo base: https://huggingface.co/FunAILab/NeCo
- Dataset de preentrenamiento: https://huggingface.co/datasets/FLARE-MedFM/PancancerCTSeg
