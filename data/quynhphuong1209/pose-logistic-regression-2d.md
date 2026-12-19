# quynhphuong1209/pose-logistic-regression-2d

## Resumen

Pose Logistic Regression (2D) es un clasificador tabular de regresión logística multinomial desarrollado por quynhphuong1209 en el marco de un proyecto de monitorización de rehabilitación de hombro en la Trường Đại học Y tế Công cộng (HUPH). Su tarea es clasificar ventanas de 16 poses corporales 2D (extraídas con MediaPipe Pose y remapeadas al esqueleto H36M de 17 articulaciones) en tres clases de calidad de ejecución de ejercicios de fisioterapia: `FAIL`, `NEAR` y `PASS`.

El modelo es deliberadamente minimalista: 136 características diseñadas a mano (estadísticas por articulación y coordenada sobre la ventana), estandarización y regresión logística multinomial con 411 parámetros en total. No emplea redes neuronales ni requiere GPU, PyTorch o scikit-learn en inferencia; solo `numpy` y `safetensors`. Su relevancia radica en servir como línea base auditable frente a los modelos de deep learning del repositorio hermano `pose-motionbert-stgcn`, y en que cada decisión es trazable a un coeficiente.

El propio autor lo etiqueta como línea base de investigación: supera el azar (33,3 %) con una precisión equilibrada leave-one-patient-out del 44,2 %, pero es débil e inestable entre pacientes y claramente superado por los modelos profundos en la misma tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión logística multinomial sobre características tabulares (StandardScaler + LogisticRegression) |
| Parametros totales | 411 (136 pesos x 3 clases + 3 interceptos), más los parámetros del escalador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada fija de `[16, 17, 3]` (16 muestras de 17 articulaciones H36M con x, y, confianza) |
| Tipos de cuantizacion | No disponible (pesos en punto flotante estándar, fichero de 3 KB) |
| Idiomas soportados | Inglés (etiqueta `en`); la salida son etiquetas de clase, no texto |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 3 KB) |

## Arquitectura y entrenamiento

El modelo no es un transformer ni una red neuronal: es un clasificador lineal multinomial entrenado sobre 136 características tabulares derivadas de ventanas de pose. El pipeline de características parte de 16 muestras de 17 articulaciones H36M con coordenadas `(x, y)` y confianza; las coordenadas se normalizan como `x*2-1` y `(y*2-1)*height/width`, las articulaciones con visibilidad inferior a 0,5 se ponen a cero y cada `(x, y)` se pondera por su confianza. Sobre cada articulación y coordenada se calculan cuatro estadísticas a lo largo de los 16 muestras (la model card detalla el bloque de estadísticas, truncado en la información disponible).

El entrenamiento usa `StandardScaler` seguido de regresión logística multinomial con `C = 0.01` y pesos de clase balanceados. Las etiquetas son proxies basados en reglas, no valoraciones de clínicos, y el estudio incluyó únicamente cuatro pacientes. La validación es leave-one-patient-out, con precisión equilibrada de 44,2 % frente al 33,3 % del azar. No se menciona RLHF, DPO ni ningún ajuste por refuerzo; el modelo se entrena desde cero y no es un fine-tune de ningún checkpoint de Hugging Face. MediaPipe Pose se usa aguas arriba para extraer landmarks, pero sus pesos no se modifican.

## Capacidades

- Clasificación de ventanas de 16 poses (aproximadamente 3,2 s a 5 muestras por segundo) en tres clases: `FAIL`, `NEAR` y `PASS`.
- Salida de probabilidades por clase (`p_fail`, `p_near`, `p_pass`) que suman 1, además de la etiqueta más probable y su confianza.
- Procesamiento de poses 2D en formato H36M de 17 articulaciones, con enmascarado de articulaciones poco visibles (visibilidad < 0,5) y ponderación por confianza.
- Inferencia en CPU en microsegundos, sin dependencias de PyTorch ni scikit-learn (solo `numpy` y `safetensors`).
- Pipeline completo incluido (`pipeline.py`) para analizar vídeos de ejercicios Codman o de palo/polea, con opciones de paso de fotogramas, rotación, visibilidad mínima y superposición de esqueleto coloreado por etiqueta.
- Trazabilidad completa: cada decisión es interpretable a partir de los coeficientes del modelo.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general ni generación de texto.

## Casos de uso

- Línea base de investigación en reconocimiento de acciones basado en esqueleto: se usa para fijar el suelo de rendimiento que cualquier modelo profundo (por ejemplo, MotionBERT + ST-GCN) debe superar en la misma tarea de clasificación de calidad de ejercicio.
- Auditoría e interpretabilidad de clasificadores de pose: al ser un modelo lineal con 411 parámetros, permite inspeccionar qué articulaciones y estadísticas influyen en cada clase, algo imposible en redes profundas.
- Prototipado rápido de monitorización de rehabilitación de hombro: el pipeline procesa vídeos de ejercicios Codman o de palo/polea y genera CSV de ventanas, resumen JSON y vídeo con superposición del esqueleto coloreado por etiqueta.
- Validación de pipelines de extracción de características: sirve para comprobar que la normalización de coordenadas, el enmascarado por visibilidad y la ponderación por confianza funcionan antes de entrenar modelos más complejos.
- Despliegue en entornos sin GPU: al ejecutarse en CPU en microsegundos y con dependencias mínimas, puede integrarse en dispositivos de bajo coste o en servidores sin aceleración para pruebas de concepto.
- Investigación educativa sobre machine learning clásico aplicado a visión por computador: el modelo ilustra el flujo completo desde landmarks hasta clasificación tabular con validación leave-one-patient-out.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precisión equilibrada leave-one-patient-out | 44,2 % |
| Nivel de azar (3 clases) | 33,3 % |
| Número de pacientes del estudio | 4 |
| Velocidad de pipeline en CPU de 12 núcleos | Aproximadamente 5 fotogramas analizados por segundo |
| Tiempo de inferencia del modelo | Microsegundos |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo pesa 3 KB y se ejecuta en CPU.
- GPU recomendadas: ninguna; no requiere GPU.
- Cabe en cualquier equipo consumer: funciona en CPU de portátil (el autor reporta aproximadamente 5 fotogramas analizados por segundo en un CPU de 12 núcleos, incluyendo la extracción de pose con MediaPipe).
- Opciones de despliegue: ejecución directa con `numpy` y `safetensors`; el pipeline incluido usa MediaPipe 0.10.14 y OpenCV 4.11 con Python 3.10. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: la inferencia del clasificador es de microsegundos; el cuello de botella es la extracción de landmarks con MediaPipe y la lectura de vídeo.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Pose Logistic Regression (2D) | Regresión logística tabular | 411 | Ventana fija de 16 poses x 17 articulaciones x 3 | 44,2 % precisión equilibrada LOPO | Apache-2.0 | Hugging Face |
| pose-motionbert-stgcn | Deep learning (MotionBERT + ST-GCN) | No disponible | No disponible | Supera al modelo logístico según la model card (cifras no disponibles) | No disponible | Hugging Face (repositorio hermano) |

No se dispone de datos detallados de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento débil: precisión equilibrada del 44,2 %, solo 10,9 puntos por encima del azar, e inestable entre pacientes.
- Etiquetas proxy basadas en reglas, no valoraciones de clínicos; el modelo no debe usarse como sustituto de una evaluación profesional.
- Estudio con solo cuatro pacientes, lo que limita la generalización.
- El pipeline no filtra una segunda persona en el encuadre; un ayudante junto al paciente puede generar ventanas poco fiables.
- No repara muestras rechazadas y asigna una etiqueta por ventana, no por fotograma.
- Depende de la calidad de la extracción de landmarks con MediaPipe; articulaciones ocluidas o borrosas se enmascaran, lo que puede degradar la clasificación.
- La etiqueta `research-only` aparece en los tags, aunque la licencia declarada es Apache-2.0; conviene verificar las condiciones de uso comercial antes de desplegarlo en producción.
- No es un modelo de propósito general: no genera texto, no razona, no soporta tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/quynhphuong1209/pose-logistic-regression-2d
- Repositorio hermano (modelos de deep learning): https://huggingface.co/quynhphuong1209/pose-motionbert-stgcn
