# quynhphuong1209/pose-logistic-regression-2d

## Resumen

RehabMotion Lite 2D (Kinematic LR) es un clasificador ligero de calidad de ejercicios de rehabilitación de hombro a partir de ventanas de pose 2D. Lo publica el usuario quynhphuong1209 y se distribuye como un conjunto de tensores F32 en `safetensors` de apenas 2.660 bytes: 354 coeficientes logísticos, tres interceptos y 236 valores de normalización (media y escala) para 118 características extraídas de cada ventana de 16 poses.

El modelo resuelve un problema acotado: convertir una grabación de móvil en una etiqueta `FAIL`, `NEAR` o `PASS` respecto a una referencia angular, sin GPU y sin subir el vídeo a un servidor. A diferencia de un transformer de vídeo, no aprende representaciones de píxeles: consume esqueletos ya estimados (formato MediaPipe convertido a H36M mediante `mediapipe_to_h36m`) y aplica una regresión logística sobre características cinemáticas interpretables.

Su relevancia es metodológica más que de escala: sirve como línea base reproducible, ejecutable en CPU y reentrenable en el navegador sobre datos propios. El autor reporta una validación leave-one-patient-out (LOPO) sobre 4 pacientes, 8 vídeos y 631 ventanas, con una accuracy agrupada del 85,1 %. La etiqueta del repositorio incluye `research-only`, aunque el campo de licencia declara Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Regresión logística multinacional sobre características cinemáticas de pose 2D (no es una red neuronal profunda) |
| Parámetros totales | 593 valores almacenados en total: 354 coeficientes logísticos + 3 interceptos (357 parámetros del clasificador) y 236 valores de media/escala de 118 características |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como contexto textual; ventana de 16 poses muestreadas a 5 Hz (3,2 s) con avance de 4 muestras (0,8 s) |
| Tipos de cuantización | No disponible; los pesos se distribuyen en F32 sin cuantizar |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 en el campo de licencia; la lista de tags incluye además `research-only` |
| Formato de pesos | `safetensors` (F32, 2.660 bytes en disco); también `.npz` para `finetune.py` |

## Arquitectura y entrenamiento

El pipeline es una cadena determinista: detección de pose 2D (MediaPipe), conversión al espacio H36M, extracción de 118 características de ángulos y trayectorias de hombro y codo por ventana de 16 poses, y finalmente un clasificador logístico de tres clases. Las características están todas nombradas e inspeccionables, y el autor las describe como "118 shoulder and elbow motion features". El muestreo se define a 5 Hz, con lo que cada ventana cubre 3,2 segundos y solapa con la siguiente en 0,8 segundos.

El entrenamiento se realizó sobre una cohorte pequeña de rehabilitación de hombro: 4 pacientes, 8 vídeos únicos y 631 ventanas, evaluada con validación cruzada LOPO (dejar un paciente fuera). No se reporta número de tokens, composición de dataset a gran escala ni etapas de RLHF o DPO, ya que no hay un modelo generativo subyacente. El autor indica además un experimento transferible: reentrenando el clasificador sobre estas características con repeticiones etiquetadas, se separan repeticiones correctas e incorrectas con AUC de 0,69 a 0,80 en personas excluidas del entrenamiento. Las etiquetas `FAIL`, `NEAR` y `PASS` describen concordancia con una referencia de vídeo, no calidad clínica del ejercicio.

## Capacidades

- Clasificación de ventanas de pose 2D en tres niveles (`FAIL`, `NEAR`, `PASS`) para los ejercicios Codman (péndulo) y de palo/polea.
- Extracción de 118 características cinemáticas interpretables de hombro y codo por ventana.
- Procesamiento en CPU sin GPU y sin subir vídeo a servicios externos.
- Reentrenamiento rápido del clasificador sobre datos propios: el entrenamiento puede hacerse en el navegador (pestaña Train del Playground) y exportar `model.safetensors` o `.npz`.
- Análisis de vídeo de extremo a extremo vía `pipeline.py`, con vídeo de esqueleto superpuesto (`*_overlay.mp4`), frames anotados (`*_frames.zip`), CSV y JSON que comparan la predicción con una referencia angular separada y marcan discrepancias.
- Medidas descriptivas adicionales en el Space para abducción, escalada en pared y rotación externa.
- Cálculo de frecuencia de movimiento a partir de ciclos completos en la línea temporal, independiente de la velocidad de reproducción.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés en la documentación y etiquetas; el modelo no procesa lenguaje natural.
- Capacidades especiales: no aplica visión generativa, audio ni modo de razonamiento; la entrada es una secuencia de poses, no píxeles.

## Casos de uso

- Seguimiento domiciliario con móvil: el paciente graba su ejercicio y el modelo devuelve `PASS`, `NEAR` o `FAIL` por ventana de 3,2 segundos, todo en CPU y sin subir el vídeo, lo que encaja con requisitos de privacidad en fisioterapia remota.
- Línea base de investigación en reconocimiento de acciones basado en esqueleto: al ser una regresión logística de 593 valores, sirve como comparador reproducible frente a modelos más complejos en datasets pequeños de rehabilitación.
- Reentrenamiento rápido por ejercicio: un fisioterapeuta etiqueta repeticiones correctas e incorrectas de un ejercicio nuevo y ajusta el clasificador en segundos con las mismas 118 características, reportándose AUC de 0,69 a 0,80 en sujetos no vistos.
- Auditoría de calidad de etiquetas: el pipeline compara la predicción 2D con una referencia angular independiente y marca desacuerdos, útil para detectar ventanas mal etiquetadas en un corpus nuevo.
- Educación y formación clínica: el vídeo de esqueleto superpuesto y las probabilidades por ventana permiten mostrar al paciente el ángulo proyectado del hombro y la trayectoria de la muñeca, con transparencia sobre qué se ha medido.
- Prototipado en salud digital con presupuesto de cómputo nulo: el modelo corre en un portátil o en un Space sin GPU, lo que permite validar una idea de producto de rehabilitación antes de invertir en un modelo entrenado de extremo a extremo.
- Control de calidad en estudios con cohortes reducidas: la validación LOPO sobre 4 pacientes sirve como plantilla metodológica para evaluar generalización entre sujetos en placeholders de datos clínicos pequeños.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` (no verificados por terceros) sobre el dataset "Shoulder Rehab Cohort (4 pacientes, 8 vídeos, 631 ventanas, LOPO)":

| Métrica | Valor |
|---|---|
| Mean Fold LOPO Balanced Accuracy (%) | 72,19 |
| Pooled LOPO Balanced Accuracy (%) | 75,8 |
| Pooled LOPO Accuracy (%) | 85,1 |
| Pooled LOPO Macro-F1 | 0,7318 |

En el experimento de transferencia reportado en la model card (reentrenamiento del clasificador sobre las mismas características con repeticiones etiquetadas, evaludado en personas excluidas del entrenamiento) se cita un AUC entre 0,69 y 0,80. No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el clasificador ocupa 2.660 bytes en F32 y se ejecuta en CPU, sin acelerador gráfico.
- GPU recomendadas: ninguna. El cuello de botella real es la extracción de pose 2D previa (MediaPipe), que también funciona en CPU.
- Cabe en cualquier dispositivo: portátiles, Raspberry Pi o el propio navegador mediante el Playground alojado.
- Despliegue: ejecución local con `ml2d.py` y `ML2D().predict(window[None])`, o pipeline completo con `pipeline.py exercise.mp4 --exercise codman --out results`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no se reportan cifras medidas. El procesamiento se hace a 5 Hz de muestreo y el clasificador es una operación trivial sobre 118 características; la latencia dominante procederá de la estimación de pose.
- Entorno mínimo: Python con `requirements.txt` para el clasificador y `requirements-pipeline.txt` para el pipeline de vídeo; opción `--no-frames --no-overlay` para reducir tiempo de salida.

## Comparativa con modelos similares

RehabMotion Lite 2D ocupa un nicho muy estrecho y no se han encontrado modelos directamente comparables en la información disponible. Referencias posibles de la categoría (reconocimiento de acciones basado en esqueleto) no tienen datos aquí, por lo que se indica "no disponible" para la comparación.

| Modelo | Parámetros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| RehabMotion Lite 2D | 593 valores almacenados (357 params del clasificador) | 16 poses a 5 Hz (3,2 s) | Apache 2.0 con tag `research-only` | Hugging Face, Space y Playground en navegador |
| Alternativas de reconocimiento de acciones por esqueleto | No disponible | No disponible | No disponible | No disponible |
| Modelos de vídeo de propósito general | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Cohorte de validación muy pequeña: 4 pacientes, 8 vídeos y 631 ventanas; las métricas LOPO (85,1 % de accuracy, Macro-F1 0,7318) tienen alta varianza y no permiten extrapolar a población clínica general.
- Las etiquetas `FAIL`, `NEAR` y `PASS` miden concordancia con una referencia de vídeo, no calidad clínica del ejercicio; no debe usarse para decisiones terapéuticas.
- Solo dos ejercicios (Codman y palo/polea) tienen etiquetas de referencia del estudio; las medidas descriptivas de abducción, escalada en pared y rotación externa son solo informativas.
- Dependencia crítica del estimador de pose 2D previo: errores o cambios de vista (p. ej. oclusiones, grabación frontal frente a lateral) degradan las 118 características, y la comparación es sobre proyección 2D, sin información de profundidad.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí hay riesgo de falsos positivos y negativos en la clasificación, especialmente en clases desbalanceadas (de ahí la diferencia entre accuracy del 85,1 % y balanced accuracy del 75,8 %).
- Idioma: solo inglés; el modelo no procesa texto.
- Ambigüedad de licencia: el campo declara Apache 2.0 pero la lista de tags incluye `research-only`, lo que supone una restricción potencial para uso comercial en producción que debe aclararse antes de desplegar.
- No es un modelo de extremo a extremo: requiere el pipeline de pose y criterios de muestreo concretos (5 Hz, ventana de 16 poses, avance de 4 muestras) para reproducir resultados.
- El Playground que permite entrenar en el navegador exporta fuera del servidor (nada se sube), pero la reentrenación con pocas repeticiones etiquetadas puede sobreajustar con facilidad.
- Los resultados del `model-index` están marcados como no verificados; no hay evaluación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quynhphuong1209/pose-logistic-regression-2d
- Repositorio de la model card (alias): https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D
- Space / demo interactiva: https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground
- Playground con pestaña de entrenamiento: https://quynhphuong1209-rehabmotion-playground.static.hf.space/index.html#train
- Pesos `model.safetensors`: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/model.safetensors
- GIF de demostración: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/motion.gif
- Diagrama de esqueleto: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/skeleton.png
- Guía técnica y método de revisión: `GUIDE.md` en el repositorio (secciones "Aligned Video Review" y "Reproducibility and Citation")
- Documentación de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
