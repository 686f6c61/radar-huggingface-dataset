# theshoaibme/PanOrgan-3

## Resumen

PanOrgan-3 es un checkpoint de un modelo fundacional multimodal orientado a imagen médica, publicado por el usuario theshoaibme bajo licencia MIT. El modelo se presenta como parte de un proyecto denominado Pan-Organ Net, cuyo objetivo es construir un sistema de cribado diagnóstico que unifique cuatro modalidades de imagen (resonancia magnética, tomografía computarizada, ecografía y radiografía de tórax) sobre una única arquitectura de respaldo, `PanOrganNetV2`, definida en el fichero `modeling_panorgan.py` del repositorio.

El entrenamiento declarado sigue un esquema en tres fases: aprendizaje autosupervisado (etapa 1), entrenamiento conjunto multimodal (etapa 2a) y calibración de temperatura (etapa 2b), con una evaluación adicional de robustez frente a datos faltantes del tipo MNAR. Los cohortes citados son cinco: `pulmonary_cxr`, `busi_breast_us`, `kidney_ct_mri`, `ultrasound_nerve` y `prostatex_mri`. El repositorio ocupa 0,3 GB e incluye el checkpoint `best.pt`, la configuración, el código de definición del modelo y un informe de evaluación (`thesis_report.json`).

La relevancia del modelo radica en su propuesta de combinar segmentación, clasificación y predicción conforme en un solo artefacto, con métricas de calibración publicadas. No obstante, la información disponible es incompleta: no se especifican el número de parámetros, la longitud de contexto (no aplica en el sentido de los modelos de lenguaje), los idiomas ni los resultados de segmentación y cobertura conforme, que aparecen como `None` en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `PanOrganNetV2` (definida en `modeling_panorgan.py`; no se detalla si es transformer, CNN o híbrida) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best.pt`, cargado con `torch.load`) |

## Arquitectura y entrenamiento

La arquitectura se denomina `PanOrganNetV2` y se distribuye como código Python dentro del repositorio, no como una clase registrada en una librería estándar. La model card no describe la composición interna de la red (número de capas, tipo de bloques, mecanismos de atención, resolución de entrada ni estrategia de fusión multimodal). Los tags del repositorio indican `multi-modal`, `foundation-model`, `segmentation`, `classification` y `conformal-prediction`, lo que sugiere una cabecera compartida con salidas para clasificación y segmentación, más un módulo de predicción conforme.

El entrenamiento declarado se organiza en tres etapas: aprendizaje autosupervisado (Stage 1 SSL), entrenamiento conjunto multimodal (Stage 2a) y calibración con escalado de temperatura (Stage 2b). Se menciona además una evaluación de estrés de missingness MNAR, es decir, robustez ante datos ausentes no aleatorios. No se especifican el volumen de datos, la composición exacta de los cohortes, el número de tokens o imágenes de entrenamiento, ni si se emplearon técnicas de RLHF o DPO (poco probables en un modelo de imagen médica). Tampoco se detalla ninguna innovación técnica concreta más allá de la combinación de calibración y predicción conforme.

## Capacidades

- Clasificación de imágenes médicas en cuatro modalidades: MRI, CT, ecografía (US) y radiografía de tórax (CXR).
- Segmentación de estructuras anatómicas, con métricas previstas de Dice, IoU y HD95 (aunque los valores publicados aparecen como `None`).
- Calibración de probabilidades mediante escalado de temperatura (temperatura óptima declarada de 0,9390).
- Predicción conforme con cobertura marginal y tasa de abstención (MC2 conformal prediction, alpha = 0,10), si bien los resultados numéricos no están disponibles en la información proporcionada.
- Evaluación de robustez frente a datos faltantes MNAR.
- Capacidad multimodal: el mismo checkpoint cubre varios cohortes y modalidades.
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo.

## Casos de uso

- Cribado pulmonar asistido: el modelo puede clasificar radiografías de tórax del cohorte `pulmonary_cxr` y marcar casos sospechosos para revisión radiológica, aprovechando la calibración de probabilidades para priorizar la cola de lectura.
- Segmentación de lesiones mamarias en ecografía: sobre el cohorte `busi_breast_us`, el modelo podría delimitar contornos de lesiones y aportar una máscara preliminar que el especialista valide, reduciendo el tiempo de anotación manual.
- Análisis renal multimodal: con el cohorte `kidney_ct_mri`, el modelo podría combinar información de CT y MRI para clasificar hallazgos renales en un mismo pipeline, algo útil cuando un paciente cuenta con estudios de ambas modalidades.
- Apoyo a la estadificación de próstata: en `prostatex_mri`, el modelo podría emplearse como clasificador auxiliar sobre resonancias prostáticas, con la ventaja de que la calibración permite fijar umbrales de decisión más interpretables.
- Control de calidad y abstención en producción: gracias a la predicción conforme con alpha = 0,10, el sistema puede abstenerse de clasificar casos con conjuntos de predicción grandes, derivándolos a revisión humana y reduciendo el riesgo de errores silenciosos.
- Investigación en robustez multimodal: la evaluación MNAR permite estudiar cómo se degrada el rendimiento cuando faltan modalidades o secuencias, un escenario habitual en datos clínicos reales; el checkpoint sirve como base para experimentos reproducibles.
- Prototipado académico de modelos fundacionales médicos: al estar bajo licencia MIT y distribuirse con código de definición y métricas, es adecuado para trabajos de tesis o comparativas internas, siempre que se validen los resultados con datos propios.

## Benchmarks y rendimiento

Los únicos resultados numéricos publicados en la model card corresponden a clasificación y calibración sobre el conjunto de test reservado:

| Metrica | Sin calibrar | Calibrada |
|---|---:|---:|
| macro_f1 | 0,8905 | 0,8905 |
| accuracy | 0,8793 | 0,8793 |
| ece | 0,0792 | 0,0598 |
| brier | 0,2105 | 0,2077 |

Temperatura óptima declarada: 0,9390.

Las tablas de segmentación (Dice, IoU, HD95) y de cobertura conforme (cobertura marginal, tamaño medio del conjunto, tasa de abstención) aparecen con valores `None` en la información disponible, por lo que no se han podido verificar. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ni comparaciones con otros modelos de imagen médica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 0,3 GB, lo que sugiere un checkpoint relativamente compacto, pero no se indica el número de parámetros ni la resolución de entrada.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, es plausible que quepa en GPUs de consumo (RTX 3060/4070/4090), pero se trata de una estimación no confirmada por el autor.
- Cabe en GPU de consumo: probablemente sí, aunque no confirmado.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` sobre `best.pt`) e importación de `modeling_panorgan.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PanOrgan-3 | no disponible | no aplica | macro_f1 0,8905; accuracy 0,8793; ECE calibrado 0,0598 | MIT | Hugging Face |
| Alternativas de imagen médica multimodal | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Los resultados de segmentación y de cobertura conforme aparecen como `None` en la model card; no pueden considerarse validados.
- No se especifican el número de parámetros, la arquitectura interna ni los datos de entrenamiento, lo que dificulta evaluar la reproducibilidad.
- El modelo no es un dispositivo médico ni ha pasado por un proceso regulatorio; no debe usarse para diagnóstico clínico sin validación externa y supervisión profesional.
- Riesgo de sesgo por cohortes: los cinco cohortes citados pueden no representar la diversidad demográfica, de equipos o de protocolos de adquisición de un hospital real.
- Riesgo de alucinación o falsos positivos en clasificación y segmentación, especialmente ante distribuciones de imagen distintas a las de entrenamiento.
- La calibración se ha ajustado con una temperatura concreta (0,9390); su validez fuera del conjunto de test declarado no está garantizada.
- La licencia MIT permite uso comercial, pero no exime de las obligaciones regulatorias aplicables a software sanitario.
- El repositorio tiene un número muy bajo de descargas (51) y ningún "like", lo que sugiere escasa validación por parte de la comunidad.
- No se declaran idiomas soportados; al no ser un modelo de lenguaje, esta fila no aplica, pero conviene tenerlo en cuenta si se integra en interfaces clínicas.

## Enlaces

- Hugging Face: https://huggingface.co/theshoaibme/PanOrgan-3
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
