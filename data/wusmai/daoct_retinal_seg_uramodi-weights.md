# wusmai/daoct_retinal_seg_uramodi-weights

## Resumen

`daoct_retinal_seg_uramodi-weights` es un repositorio de pesos alojados externamente para el bundle de MONAI Model Zoo `daoct_retinal_seg_uramodi`, desarrollado por los autores Ura Modi y Mehul S. Raval (Universidad de Ahmedabad) junto con la Universidad de Washington en San Luis. El checkpoint contiene el estado inicial de un modelo SegFormer (encoder MiT-B5) entrenado para segmentación de capas retinales en imágenes de tomografía de coherencia óptica (OCT), dentro del reto DA-OCT (Diabetic Retinopathy / Age-related Macular Degeneration OCT Challenge, según las etiquetas del repositorio).

El modelo resuelve una tarea de segmentación densa multiclase (10 clases según el mapa de etiquetas del bundle) sobre volúmenes OCT retinales. Estos pesos se emplean como punto de partida en un pipeline de adaptación en servicio (*adaptation-in-serving*) que refina el estado mediante una escalera de autollamamiento de cuatro fases con guardas. El repositorio pesa 0,3 GB y contiene únicamente el archivo `models/weights.pt` (328 MB); los dos checkpoints auxiliares pequeños (`colscan.pt` y `edgefit.pt`) se distribuyen dentro del árbol del bundle, no en este repositorio de pesos.

La relevancia de este release radica en que expone de forma reproducible los pesos validados en competición (puntuación oficial de plataforma 0,80085) como artefacto desacoplado del bundle, lo que permite reproducir el pipeline completo sin depender del almacenamiento del Model Zoo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SegFormer con encoder MiT-B5 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión para segmentación) |
| Tipos de cuantizacion | no disponible (checkpoint en PyTorch `.pt`) |
| Idiomas soportados | no disponible (no es modelo de lenguaje; tarea de visión) |
| Licencia | BSD 2-Clause, solo uso de investigación |
| Formato de pesos | PyTorch (`models/weights.pt`, 328 MB) |
| Dominio | Segmentación de capas retinales en imágenes OCT |
| Numero de clases | 10 (segun el mapa de etiquetas documentado en el bundle) |
| Checkpoint auxiliares | `colscan.pt`, `edgefit.pt` (distribuidos en el bundle, no en este repo) |
| SHA-256 de `weights.pt` | `9ddb8b0d232267d9b8566311dd8148b8314164086c5c0572307600133c313bf3` |

## Arquitectura y entrenamiento

La red es un SegFormer con backbone MiT-B5 (Mix Transformer B5), una arquitectura de segmentación semántica basada en transformers jerárquicos con atención lineal en la ventaja, adecuada para imágenes médico-retinales de alta resolución. El checkpoint `weights.pt` representa el estado inicial sobre el que opera el pipeline de adaptación en servicio: una escalera autollamamiento de cuatro fases con guardas que refina el modelo sobre el equipo de evaluación. Adicionalmente, el pipeline incorpora despacho enrutado por forma (*shape-routed dispatch*) y utiliza dos checkpoints auxiliares (`colscan.pt` y `edgefit.pt`) para componentes accesorios del procesamiento.

No hay información detallada sobre el número de tokens, composición del dataset, ni si se emplearon técnicas de RLHF/DPO, dado que no es un modelo de lenguaje. Los únicos datos de entrenamiento expuestos son: (1) el dominio es el reto DA-OCT con 658 imágenes de test ocultas; (2) el proceso de adaptación entrena sobre la máquina de evaluación, con pasadas hacia atrás cuyos gradientes acumulados son dependientes del orden en GPU. Esto implica un comportamiento casi determinista pero no bit a bit: con semillas fijas y núcleos de convolución deterministas, las repeticiones reproducen las mismas decisiones de adaptación y puntuaciones, con acuerdo de máscaras de 0,9975 Dice medio por clase entre ejecuciones y una variación de puntuación de aproximadamente 0,001.

## Capacidades

- Segmentación densa de 10 clases sobre imágenes OCT retinales (capas retinales y estructuras asociadas).
- Extracción de máscaras a nivel de píxel alineadas con el mapa de etiquetas del reto DA-OCT.
- Integración en el pipeline de adaptación en servicio del bundle: punto de partida para la escalera de autollamamiento de cuatro fases con guardas.
- Capacidad de refinar el modelo en el equipo de inferencia con adaptación *in situ* (no se distribuye como modelo congelado e íntegro: parte de un estado inicial y se adapta en servicio).
- No es un modelo de lenguaje: no dispone de generación de texto, tool calling, agentes, capacidades multilingües ni visión general.

## Casos de uso

- **Investigación en segmentación retinal OCT**: el modelo actúa como checkpoint de referencia en el reto DA-OCT, permitiendo reproducir exactamente el estado inicial validado (puntuación oficial 0,80085) sobre los 658 casos de test oculto del reto.
- **Reproducción de resultados de competición**: el desacoplamiento de los pesos del bundle MONAI Model Zoo facilita la replicación de la puntuación de plataforma (0,80085) y la ruta del bundle (0,80211), con la trazabilidad SHA-256 documentada.
- **Desarrollo de sistemas de *adaptation-in-serving***: los pesos y el pipeline superpuesto sirven de base para investigar aprendizaje continuo en producción con guardas de validación, dado que el modelo refina su estado en el dispositivo de inferencia.
- **Evaluación de técnicas de self-training**: la escalera de autollamamiento de cuatro fases y las decisiones de adaptación ya guardadas con agreement de máscaras (Dice medio 0,9975) sirven de entorno de referencia para comparar métodos de autollamamiento en segmentación médica.
- **Construcción de pipelines MONAI de segmentación médica**: el bundle puede consumirse desde MONAI Model Zoo con despacho enrutado por forma, útil para prototipos de servicios de análisis retinal en laboratorio.
- **Benchmarking de robustez en segmentación OCT**: la reproducibilidad con variación de ~0,001 en puntuación y acuerdo de máscaras documentado, permite validar métricas y protocolos de evaluación en estudios comparativos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Puntuacion oficial de la plataforma DA-OCT | 0,80085 |
| Rerun fiel Y4 del pipeline original (658 imagenes de test oculto) | 0,80230 |
| Rerun de la ruta del bundle MONAI (658 imagenes) | 0,80211 (-0,00019 vs original; +0,00126 vs plataforma) |
| Acuerdo de mascaras (Dice medio por imagen, clase-promediado) en rerun del bundle | 0,9935 |
| Acuerdo de mascaras (Dice medio por clase) entre repeticiones con semillas fijas | 0,9975 |
| Variacion de puntuacion entre repeticiones | ~0,001 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; las métricas reportadas son específicas del reto DA-OCT y del protocolo Y4 de rerun del pipeline.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explícita; el checkpoint pesa 328 MB en precisión nativa, por lo que la inferencia del SegFormer MiT-B5 requiere en torno a 2–4 GB de VRAM según resolución y tamaño de batch (estimación por tamaño del modelo, no documentada por el autor).
- **GPU recomendadas**: no disponibles en la documentación; se requiere GPU para el entrenamiento de adaptación in-situ (pasadas hacia atrás con acumulación de gradientes), como señala el autor.
- **Consumer GPU**: el tamaño del checkpoint (328 MB) es compatible con GPUs consumer modernas con 8 GB o más; no hay confirmación explícita del autor.
- **Opciones de despliegue**: consumo desde MONAI Model Zoo mediante bundle y ruta de despacho enrutado por forma; integración con MONAI Bundle API. Otros entornos de despliegue no documentados.
- **Latencia y throughput**: no disponibles. El pipeline está documentado como casi determinista, no bit a bit, con repeticiones reproductibles en decisiones y puntuaciones (variación de ~0,001).

## Comparativa con modelos similares

No disponible. La información proporcionada no menciona modelos comparables de segmentación retinal OCT, ni sus parámetros, contextos, rendimiento, licencias o disponibilidad.

## Limitaciones y advertencias

- La licencia BSD 2-Clause se acompaña explícitamente de la restricción "Research use only" (solo uso de investigación). Es necesario evaluar con el titular de derechos el uso comercial en producción.
- El modelo no es bit-determinista: la acumulación de gradientes en las pasadas hacia atrás es dependiente del orden en GPU, lo que produce variación de aproximadamente 0,001 en la puntuación entre ejecuciones, aunque las decisiones de adaptación se reproducen.
- El modelo se adapta en servicio (entrena en el equipo de inferencia), lo que implica coste computacional y de memoria superior a la inferencia pura, y complica la auditoría de resultados en producción.
- La puntuación reportada se basa en 658 imágenes del test oculto del reto DA-OCT; el rendimiento fuera de esa distribución (otras poblaciones, otros escáneres OCT, otras patologías) no está documentado.
- No disponibilidad de idiomas y de cuantizaciones documentadas: es un modelo de visión especializado, no un modelo general, por lo que no debe esperarse transferencia a tareas fuera de la segmentación OCT.
- Sesgos conocidos: no documentados por el autor; los datasets de retos médicos suelen tener sesgo de dominio (población, dispositivo, protocolo) que afecta a la generalización.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero el modelo puede producir máscaras incorrectas con baja confianza en regiones fuera de distribución; se recomienda validación humana en aplicaciones clínicas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wusmai/daoct_retinal_seg_uramodi-weights
- Bundle MONAI Model Zoo: `daoct_retinal_seg_uramodi` (documentación completa, procedencia, uso y mapa de 10 clases) — referenciado en la model card, sin URL directa en la información proporcionada.
- Reto DA-OCT: referencia en etiquetas (`DA-OCT-Challenge`), sin URL directa en la información proporcionada.
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la información proporcionada.
