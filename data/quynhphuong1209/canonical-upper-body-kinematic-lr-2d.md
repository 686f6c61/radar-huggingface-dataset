# quynhphuong1209/canonical-upper-body-kinematic-lr-2d

## Resumen

Canonical Upper-Body Kinematic LR (2D) es un clasificador tabular de regresión logística multinomial desarrollado en la Trường Đại học Y tế Công cộng (HUPH, Vietnam) para evaluar la calidad de ejercicios de rehabilitación de hombro a partir de ventanas de pose 2D. No es una red neuronal ni un modelo de lenguaje: transforma ventanas de 16 muestras de 17 articulaciones H36M (coordenadas x, y y confianza) en un espacio canónico centrado en el tórax y normalizado por la longitud del torso, y clasifica cada ventana como FAIL, NEAR o PASS, con opción de abstención selectiva.

Su relevancia radica en que elimina atajos de cámara y postura: frente a baselines en coordenadas crudas que asignaban un 49,7 % del peso a piernas y pies, este modelo asigna un 0,0 % a piernas y cabeza. Combina 64 estadísticas cinemáticas canónicas con 54 descriptores biomecánicos de compensación (flexión de codo, elevación de hombro, inclinación lateral del tronco, asimetría de encogimiento de hombros, altura de muñeca y simetría bilateral de brazos) en 357 parámetros lineales, y se ejecuta íntegramente en CPU con numpy y safetensors.

Entrenado desde cero sobre una cohorte de 4 pacientes, 8 vídeos y 863 ventanas con validación leave-one-patient-out (LOPO), eleva la balanced accuracy estricta de 44,2 % (baseline 2D crudo) a 61,6 % de media por pliegue y 64,8 % agrupada, sin ajuste de hiperparámetros, con un nivel de azar del 33,3 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión logística multinomial sobre características tabulares (StandardScaler + LogisticRegression, C = 0.01, pesos de clase balanceados) |
| Parametros totales | 357 (118 pesos x 3 clases + 3 interceptos), más el escalador |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; procesa ventanas de 16 poses de 17 articulaciones) |
| Tipos de cuantizacion | No disponible (pesos lineales en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors + config.json) |

## Arquitectura y entrenamiento

El modelo no emplea un transformer ni un MoE: es un clasificador lineal multinomial sobre un espacio de características tabulares de 118 dimensiones. Cada ventana de entrada `[16, 17, 3]` (16 muestras de 17 articulaciones H36M con x, y y confianza) se transforma primero a un marco de coordenadas canónico centrado en el tórax y normalizado por la longitud del torso, lo que proporciona invariancia a la distancia de cámara y a la altura del sujeto. Sobre ese espacio se calculan 64 estadísticas cinemáticas canónicas del tren superior y 9 ángulos biomecánicos de compensación (54 descriptores), que alimentan un `StandardScaler` seguido de regresión logística multinomial con `C = 0.01` y pesos de clase balanceados.

El entrenamiento se realizó desde cero sobre la cohorte HUPH Shoulder Rehab Cohort (4 pacientes, 8 vídeos crudos, 863 ventanas) con evaluación estricta leave-one-patient-out. No se documenta uso de RLHF, DPO ni datos externos. La innovación técnica principal es la normalización anatómica que elimina atajos de cámara y postura: el peso asignado a piernas y pies pasa del 49,7 % en baselines de coordenadas crudas al 0,0 %, lo que se traduce en una mejora de +17,4 puntos de balanced accuracy LOPO sin ajuste de hiperparámetros. El repositorio incluye además `finetune.py` para reentrenar o adaptar el clasificador a datasets propios con evaluación LOPO automática a nivel de paciente.

## Capacidades

- Clasificación de calidad de ejercicio de rehabilitación de hombro en tres clases: FAIL, NEAR y PASS.
- Abstención selectiva mediante `predict_selective`, que devuelve ABSTAIN cuando la confianza es insuficiente.
- Procesamiento de ventanas de pose 2D de 16 muestras con 17 articulaciones H36M (x, y, confianza).
- Invariancia a cámara y postura gracias al marco canónico centrado en el tórax y escalado por longitud del torso.
- Extracción de descriptores biomecánicos explícitos: flexión de codo, elevación de hombro, inclinación lateral del tronco, asimetría de encogimiento de hombros, altura de muñeca y simetría bilateral de brazos.
- Pipeline completo de vídeo con 33 landmarks de MediaPipe Pose (`pipeline.py`), que genera CSV por ventana, resumen JSON y vídeo con overlay de esqueleto coloreado por calidad.
- Reentrenamiento y ajuste fino con `finetune.py` sobre datasets NPZ propios, con evaluación LOPO a nivel de paciente.
- Inferencia en CPU con dependencias mínimas (numpy y safetensors); no requiere GPU.
- No soporta generación de texto, tool calling, agentes, visión general ni capacidades multilingües.

## Casos de uso

- Monitorización de ejercicios de rehabilitación de hombro en vídeo: el pipeline procesa vídeos de un paciente realizando ejercicios de péndulo de Codman o de palo/polea y clasifica cada ventana de 3,2 s como FAIL, NEAR o PASS, generando un CSV con probabilidades por clase y un vídeo con overlay del esqueleto coloreado por calidad. Es adecuado porque la normalización canónica elimina la dependencia de la distancia y el ángulo de cámara.
- Telemedicina y seguimiento remoto de fisioterapia: el modelo se ejecuta en CPU con numpy y safetensors, por lo que puede desplegarse en servidores modestos o en el propio dispositivo del paciente para analizar vídeos grabados en casa sin infraestructura GPU.
- Auditoría clínica de sesiones: al ser un modelo lineal con 357 parámetros y descriptores biomecánicos explícitos, cada predicción es inspeccionable; los clínicos pueden revisar qué ángulos de compensación (flexión de codo, inclinación del tronco, asimetría de hombros) empujan hacia FAIL o NEAR.
- Sistemas de abstención en producción clínica: `predict_selective` permite descartar ventanas con baja confianza y derivarlas a revisión humana, lo que reduce falsos positivos en un contexto donde las etiquetas son proxies basados en reglas de rango de movimiento (ROM) y no valoraciones independientes de clínicos.
- Investigación en reconocimiento de acciones basado en esqueleto: el repositorio incluye `finetune.py` para reentrenar el clasificador sobre ventanas de pose de otros ejercicios o con etiquetas de clínicos, con evaluación LOPO automática a nivel de paciente, lo que facilita estudios comparativos reproducibles.
- Integración en plataformas web de rehabilitación: la model card enlaza una plataforma web en vivo (rehab-ai-monitor.com) y un repositorio GitHub, de modo que el modelo puede incrustarse como componente de clasificación de calidad dentro de una aplicación de seguimiento de ejercicios.
- Generación de datasets etiquetados para entrenamiento: el pipeline produce CSV por ventana con `p_fail`, `p_near`, `p_pass`, etiqueta y confianza, útiles para construir conjuntos de datos etiquetados de calidad de movimiento a partir de vídeos sin anotación manual.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| Mean Fold LOPO Balanced Accuracy (%) | 61,63 |
| Pooled LOPO Balanced Accuracy (%) | 64,83 |
| Pooled LOPO Accuracy (%) | 75,67 |
| Macro-F1 | 0,6226 |

Contexto adicional declarado por el autor: nivel de azar del 33,3 % (tres clases), baseline 2D crudo con balanced accuracy LOPO de 44,2 %, mejora de +17,4 puntos con el mismo `C = 0.01`, y recall de la clase NEAR del 38,0 %. El dataset de evaluación es HUPH Shoulder Rehab Cohort (4 pacientes, 8 vídeos crudos, 863 ventanas, LOPO).

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo es lineal con 357 parámetros y se ejecuta en CPU con numpy y safetensors.
- GPU recomendadas: no se requiere GPU; cualquier CPU es suficiente para la inferencia del clasificador. La extracción de pose con MediaPipe Pose en el pipeline de vídeo es la parte más costosa y también funciona en CPU.
- Cabe en cualquier GPU consumer y en cualquier CPU; no hay requisito de VRAM.
- Opciones de despliegue: inferencia directa con `ml2d.py` (numpy + safetensors), pipeline completo de vídeo con `pipeline.py` (MediaPipe 0.10.14 y opencv-python >= 4.8, Python 3.10+), y reentrenamiento con `finetune.py` (scikit-learn, numpy, safetensors).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Canonical Upper-Body Kinematic LR (2D) | Regresión logística tabular sobre pose 2D | 357 | Ventana de 16 poses x 17 articulaciones | Balanced accuracy LOPO 61,63 % (media) / 64,83 % (agrupada); Macro-F1 0,6226 | Apache-2.0 | Hugging Face |
| motionbert-stgcn-cross-topology-selective-fusion-3d (repo hermano del mismo autor) | Modelo 3D de pose y acción (MotionBERT + ST-GCN con fusión selectiva) | No disponible | Pose 3D | No disponible en la información proporcionada | No disponible | Hugging Face |
| Baseline 2D en coordenadas crudas (referencia del autor) | Clasificador 2D sin normalización canónica | No disponible | Ventana de pose 2D cruda | Balanced accuracy LOPO 44,2 % | No disponible | No disponible |

No se dispone de datos de otros modelos comparables de clasificación de calidad de ejercicio con pose 2D en la información proporcionada.

## Limitaciones y advertencias

- Las etiquetas de entrenamiento son proxies de rango de movimiento basados en reglas, no valoraciones independientes de clínicos; el modelo aprende a imitar esas reglas, no el juicio clínico real.
- La cohorte es muy pequeña: 4 pacientes, 8 vídeos crudos y 863 ventanas. La generalización a otros pacientes, ejercicios o poblaciones no está validada.
- La balanced accuracy LOPO es moderada (61,63 % de media por pliegue) y el recall de la clase NEAR es bajo (38,0 %), por lo que la clase intermedia se detecta con dificultad.
- La model card indica estado de investigación ("research-only" en los tags) pese a la licencia Apache-2.0; conviene tratar el uso clínico en producción con cautela y validación adicional.
- El modelo solo procesa ventanas de pose 2D de una persona con 17 articulaciones H36M; no maneja múltiples personas, oclusiones graves ni pose 3D.
- Depende de MediaPipe Pose aguas arriba para extraer los 33 landmarks; errores de detección de pose se propagan a la clasificación.
- El idioma declarado es inglés y la documentación está en inglés; no hay soporte multilingüe.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte del estado de investigación y de las etiquetas proxy; no hay garantías de validez clínica.
- El recuento de parámetros no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/quynhphuong1209/canonical-upper-body-kinematic-lr-2d
- Repositorio hermano 3D: https://huggingface.co/quynhphuong1209/motionbert-stgcn-cross-topology-selective-fusion-3d
- Plataforma web en vivo: https://rehab-ai-monitor.com
- GitHub: https://github.com/quynhphuong1209/Rehabilitation-AI-Monitor
