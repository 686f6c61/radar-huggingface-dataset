# opoku-kwame/chest-disease-densenet121

## Resumen

ThoraxLab es un proyecto de investigación de IA médica de código abierto que implementa un clasificador de radiografías de tórax frontal para cuatro condiciones: neumonía, opacidad pulmonar, cardiomegalia y derrame pleural. El modelo principal es una DenseNet-121 en PyTorch puro entrenada estrictamente desde pesos aleatorizados, sin pretraining de ImageNet, sobre el dataset CheXpert-v1.0-small (~11 GB, imágenes de 320 px).

El repositorio incluye un pipeline completo: calibración de temperatura por clase, mapas de activación Grad-CAM y Grad-CAM++, backend de inferencia con FastAPI y un frontend React + Vite orientado a estaciones de trabajo radiológicas. El autor lo publica como prototipo de investigación y soporte a la decisión, no como herramienta diagnóstica validada clínicamente.

Su relevancia radica en demostrar un flujo de entrenamiento "from scratch" reproducible y auditable, con tubería de datos sin fuga de pacientes, métricas exactas sin scikit-learn y auditoría de subgrupos por proyección AP/PA, sexo y edad. El artefacto publicado en Hugging Face se distribuye en formato ONNX y el repositorio ocupa 0,0 GB en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (CNN pura en PyTorch), con variantes ResNet-50 v1.5 y ChestNet-Baseline con Squeeze-and-Excitation |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión por imagen) |
| Tipos de cuantizacion | no disponible; exportación a ONNX |
| Idiomas soportados | no disponible (etiquetas en inglés: Pneumonia, Lung Opacity, Cardiomegaly, Pleural Effusion) |
| Licencia | no disponible |
| Formato de pesos | ONNX (tag del repo); checkpoints PyTorch `.pt` mencionados en la model card |

## Arquitectura y entrenamiento

La arquitectura principal es una DenseNet-121 implementada en PyTorch puro con inicialización Kaiming Normal y un tallo dual 3×3 en escala de grises de 1 canal (`chest_preserve`) para preservar texturas pulmonares finas, con opción de tallo 7×7 (`standard`) para ablaciones. El entrenamiento parte de pesos aleatorios (`weights=None`), sin pretraining de ImageNet. Se usa un sesgo inicial de logits consciente de la prevalencia (`log(p/(1-p))`) para que la clase rara Pneumonia (~2-3%) arranque cerca de su prevalencia real. En ResNet-50 se inicializa a cero la gamma de la última BatchNorm de los bloques residuales como estabilizador.

El entrenamiento se realiza sobre CheXpert-v1.0-small con splits estratificados agrupados por paciente (train/val/test), normalización calculada solo en train y aumentos que preservan la anatomía (letterboxing/afines, sin recorte agresivo de ángulos costofrénicos, flip horizontal desactivado por defecto). Se soportan políticas de incertidumbre CheXpert `-1` (`u_ignore`, `u_zeros`, `u_ones`, `u_smooth`), BCE enmascarada, BCE ponderada por `sqrt(N_neg/N_pos)`, Focal BCE y Asymmetric Loss. Hay una cabeza auxiliar multitarea opcional de 14 etiquetas CheXpert (`use_aux_14`) que solo se usa para enriquecer gradientes, no para evaluación ni calibración. El optimizador es AdamW con warmup + coseno, AMP y Mixup. No se indica número de tokens ni composición detallada del dataset más allá de CheXpert-v1.0-small. No se ha usado RLHF ni DPO; es un clasificador supervisado.

## Capacidades

- Clasificación multietiqueta de radiografías de tórax frontales en cuatro condiciones: Pneumonia, Lung Opacity, Cardiomegaly y Pleural Effusion.
- Cabeza auxiliar opcional de 14 etiquetas CheXpert para entrenamiento multitarea.
- Generación de mapas de explicabilidad Grad-CAM y Grad-CAM++ en PyTorch puro, con overlays PNG en base64 hacia la interfaz React.
- Calibración de temperatura por clase y estimación de incertidumbre mediante ECE y Brier.
- Evaluación con ROC-AUC y PR-AUC exactas, intervalos de confianza bootstrap al 95% y auditoría de subgrupos por proyección AP/PA, sexo y edad.
- Backend de inferencia FastAPI con endpoints `/api/health`, `/api/models`, `/api/predict`, `/api/metrics` y `/api/samples`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; no es un modelo generativo.
- No hay capacidades multilingües ni de audio o vídeo.

## Casos de uso

- Investigación académica reproducible: entrenar DenseNet-121 desde cero sobre CheXpert para estudiar el efecto de la inicialización aleatoria frente a pretraining de ImageNet en clasificación de patologías torácicas.
- Docencia de machine learning médico: el módulo `LEARN.md` y el código del repo sirven como curso práctico de 12 módulos sobre pipelines de visión médica, calibración y explicabilidad.
- Prototipado de estaciones de trabajo radiológicas: el frontend React + Vite consume el backend FastAPI para visualizar predicciones, métricas y overlays Grad-CAM en una interfaz oscura de tipo visor clínico.
- Auditoría de equidad en modelos médicos: el pipeline evalúa rendimiento por proyección AP/PA, sexo y edad, útil para detectar sesgos antes de cualquier validación clínica.
- Selección de arquitectura: las configuraciones `densenet121_full.json` y `resnet50_full.json` permiten comparar DenseNet-121 con ResNet-50 v1.5 bajo las mismas condiciones de datos y pérdidas.
- Calibración de incertidumbre: los módulos `calibrate.py` y `metrics.py` permiten ajustar temperatura por clase y medir ECE/Brier sin depender de scikit-learn, útil para integrarse en pipelines regulados.
- Desarrollo de infraestructura de inferencia: la exportación a ONNX y el backend FastAPI sirven de base para integrar clasificadores de rayos X en prototipos de PACS o sistemas de triaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que `evaluate.py` genera un `latest_report.json` con ROC-AUC, PR-AUC, IC bootstrap, ECE y Brier, pero no se aportan valores numéricos en la información facilitada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para DenseNet-121 en imágenes de 320 px, la inferencia suele requerir del orden de 1-2 GB en FP32, pero no se ha confirmado en la model card.
- GPU recomendadas: no disponible. El autor recomienda Kaggle o Colab con GPU para entrenar el conjunto completo (~224k imágenes).
- Cabida en GPU de consumo: no disponible explícitamente; se asume posible en GPU de consumo por el tamaño de la arquitectura, pero no está confirmado.
- Opciones de despliegue: backend FastAPI propio (`uvicorn backend.main:app --reload --port 8000`), exportación ONNX y frontend React + Vite que consume `/api`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un CNN de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Dataset | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| opoku-kwame/chest-disease-densenet121 | DenseNet-121 from scratch | CheXpert-v1.0-small | no disponible | Hugging Face (0 descargas, 0 likes) | ONNX, sin benchmarks publicados |
| ResNet-50 v1.5 (misma repo) | ResNet-50 from scratch | CheXpert-v1.0-small | no disponible | En el mismo repositorio | Configuración alternativa de comparación |
| ChestNet-Baseline (misma repo) | CNN ligera con SE | CheXpert-v1.0-small | no disponible | En el mismo repositorio | Línea base rápida |
| DenseNet-121 con pretraining ImageNet | DenseNet-121 | CheXpert / MIMIC-CXR | variable según implementación | Amplia (torchvision, timm) | Punto de referencia habitual, pero fuera de la información facilitada |

No se dispone de otros modelos comparables dentro de la información proporcionada.

## Limitaciones y advertencias

- La model card declara explícitamente que es un prototipo de investigación y soporte a la decisión, no una herramienta diagnóstica validada clínicamente; no debe usarse para diagnóstico ni decisiones de tratamiento.
- Entrenado sin pretraining de ImageNet y sin datos externos, lo que puede reducir generalización frente a modelos preentrenados.
- Sesgos conocidos no cuantificados en la información disponible; el pipeline incluye auditoría por subgrupo (AP/PA, sexo, edad) pero no se publican resultados.
- Riesgo de alucinación o falsos positivos/negativos en condiciones raras, ya que Pneumonia representa aproximadamente el 2-3% del dataset.
- Calibración de temperatura por clase ajustada a CheXpert; puede no transferirse a otros centros o equipos.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Tamaño del repositorio en Hugging Face: 0,0 GB en el momento de la consulta, lo que sugiere que los pesos entrenados podrían no estar publicados y solo se distribuya el artefacto ONNX.
- Idiomas no disponibles; etiquetas y documentación en inglés.
- No es un modelo de lenguaje: carece de soporte de chat, agentes o contexto textual.

## Enlaces

- Hugging Face: https://huggingface.co/opoku-kwame/chest-disease-densenet121
- CheXpert (Stanford AIMI): https://aimi.stanford.edu/datasets/chexpert-chest-x-rays
- Repositorio del proyecto: no disponible como URL pública en la información facilitada; la model card hace referencia a `LEARN.md` y `ARCHITECTURE.md` dentro del propio repositorio.
