# quynhphuong1209/canonical-upper-body-kinematic-lr-2d

## Resumen

RehabMotion Lite 2D (Kinematic LR) es un clasificador ligero de calidad de movimiento para ejercicios de rehabilitación de hombro, desarrollado por el usuario quynhphuong1209. Convierte ventanas de 16 poses 2D extraídas de vídeo (por ejemplo, de una grabación con móvil) en 118 características cinemáticas del hombro y el codo, y las evalúa con una regresión logística de 2,66 kB (354 coeficientes y 3 interceptos, más 236 valores de normalización). El resultado es una etiqueta `FAIL`, `NEAR` o `PASS` por ventana, orientada a ejercicios como el péndulo de Codman y el ejercicio con palo.

El modelo no es una red neuronal profunda de gran escala: es un pipeline de estimación de pose 2D (formato compatible con MediaPipe convertido a H36M) seguido de un clasificador lineal entrenado sobre características geométricas interpretables. Su relevancia práctica está en que se ejecuta íntegramente en CPU, sin GPU ni subida de vídeo a la nube, y en que sus características pueden reentrenarse en segundos en el navegador para adaptarse a otros ejercicios de brazo con repeticiones etiquetadas.

Está pensado para investigación y prototipado en fisioterapia y biomecánica. El propio autor advierte de que las etiquetas describen la concordancia con una referencia de vídeo y no establecen calidad clínica del ejercicio. Los pesos ocupan 2.660 bytes en disco y el repositorio completo es de 0,0 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de estimación de pose 2D (MediaPipe/H36M) + clasificador de regresión logística sobre 118 características cinemáticas |
| Parámetros totales | 354 coeficientes de regresión logística y 3 interceptos (593 valores almacenados en total, incluyendo 236 de normalización) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de 16 poses a 5 Hz (3,2 segundos por ventana; avance de 4 muestras, 0,8 s) |
| Tipos de cuantización | No disponible (pesos F32, 2.660 bytes en disco) |
| Idiomas soportados | Inglés (en); la salida es de etiquetas y métricas numéricas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 tensores F32) |

## Arquitectura y entrenamiento

La inferencia se compone de tres etapas: captura de vídeo a 5 Hz (0,2 s por muestra), estimación de pose 2D con puntos clave convertidos al formato H36M mediante `mediapipe_to_h36m`, y extracción de 118 características por ventana de 16 poses. Sobre ese vector de características, un clasificador de regresión logística con 354 coeficientes y 3 interceptos produce una probabilidad para cada una de las tres clases (`FAIL`, `NEAR`, `PASS`). El modelo incluye además los 236 valores de media y escala usados para normalizar las 118 características.

El entrenamiento se realizó sobre una cohorte de rehabilitación de hombro con 4 pacientes, 8 vídeos únicos y 631 ventanas, evaluada con validación por sujeto deja-uno-fuera (LOPO). El autor menciona una comprobación adicional en datos públicos en la que un clasificador reajustado sobre estas mismas características alcanzó un AUC de 0,69 a 0,80 separando repeticiones correctas e incorrectas en personas no vistas durante el entrenamiento. No se detallan en la información disponible el número de patrones de entrenamiento, el esquema de aumentos de datos ni el uso de RLHF o DPO (no aplicable a un modelo lineal). El entrenamiento puede repetirse desde el navegador en la pestaña Train del Playground, sin subir datos, y exportarse como `model.safetensors` o `.npz` para `finetune.py`.

## Capacidades

- Clasificación de calidad de ejercicio de hombro en ventanas de vídeo: devuelve `FAIL`, `NEAR` o `PASS` para cada ventana de 16 poses.
- Extracción de 118 características cinemáticas interpretables de hombro y codo a partir de pose 2D.
- Análisis de vídeo completo con `pipeline.py`: genera vídeo de esqueleto superpuesto, fotogramas anotados, CSV y JSON, con comparación frente a una referencia angular y marcado de desacuerdos.
- Medidas descriptivas adicionales para abducción, escalada de pared y rotación externa (sin etiquetas de referencia de estudio para esos ejercicios).
- Cálculo de frecuencia de movimiento a partir de ciclos completos en la línea temporal original, independiente de la velocidad de reproducción.
- Reentrenamiento en navegador sobre datos propios para adaptar el clasificador a otros ejercicios de brazo con repeticiones etiquetadas.
- Ejecución en CPU sin GPU y sin subida de vídeo a servicios externos.
- No soporta tool calling, agentes, visión general, audio ni razonamiento multi-paso; es un clasificador de vídeo especializado.

## Casos de uso

- Monitorización de ejercicios de péndulo de Codman: el modelo procesa una grabación de móvil del paciente y emite etiquetas por ventana, comparándolas con una referencia angular para señalizar desviaciones.
- Ejercicio con palo o polea (`pulley`): `pipeline.py` genera un vídeo de esqueleto superpuesto y un CSV con predicciones y avisos de desacuerdo respecto a la referencia angular, útil para revisión por un fisioterapeuta.
- Prototipado de aplicaciones de fisioterapia doméstica: al ejecutarse en CPU y sin subir datos, puede integrarse en aplicaciones locales o en el navegador sin infraestructura de servidor.
- Adaptación a nuevos ejercicios: un equipo clínico puede etiquetar repeticiones correctas e incorrectas de un nuevo movimiento y reajustar el clasificador en la pestaña Train del Playground, exportando los pesos para `ml2d.py`.
- Investigación en reconocimiento de acciones basado en esqueleto: las 118 características con nombre sirven como entrada a otros clasificadores o para estudios de reproducibilidad sobre datos públicos.
- Evaluación de la calidad de seguimiento de pose: el vídeo de esqueleto y los fotogramas anotados permiten verificar visualmente qué puntos clave se midieron y detectar errores de estimación.
- Filtrado previo en pipelines de tele-rehabilitación: como paso barato en CPU, puede descartar ventanas manifiestamente incorrectas antes de aplicar modelos más costosos o revisión humana.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (validación LOPO; métricas no verificadas de forma independiente):

| Tarea | Conjunto | Métrica | Valor |
|---|---|---|---|
| Clasificación de calidad de ejercicio de hombro (ventanas de pose 2D) | Cohorte de rehabilitación de hombro (4 pacientes, 8 vídeos, 631 ventanas, LOPO) | Exactitud equilibrada media por pliegue LOPO | 72,19 % |
| Igual | Igual | Exactitud equilibrada agrupada LOPO | 75,80 % |
| Igual | Igual | Exactitud agrupada LOPO | 85,10 % |
| Igual | Igual | Macro-F1 agrupada LOPO | 0,7318 |

Comprobación adicional en datos públicos (declarada por el autor): un clasificador reajustado sobre las 118 características obtuvo un AUC de 0,69 a 0,80 separando repeticiones correctas e incorrectas en sujetos no vistos durante el entrenamiento. No se publican comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo son 2.660 bytes de pesos F32 y funciona en CPU.
- GPU: no necesaria. No se especifican GPU recomendadas porque el modelo no requiere acelerador.
- Cabe en cualquier GPU de consumo (y en CPU): el cuello de botella probable es la estimación de pose 2D, no el clasificador.
- Despliegue: `ml2d.py` para inferencia directa con `model.safetensors`; `pipeline.py` para análisis de vídeo completo; `finetune.py` con ficheros `.npz`; Playground de Hugging Face Spaces y entrenamiento en navegador.
- Latencia y throughput: no disponibles de forma explícita en la información proporcionada. El muestreo del pipeline es de 5 Hz (0,2 s por muestra) y cada ventana de 16 poses cubre 3,2 s, con avance de 0,8 s.
- Dependencias: `requirements.txt` y `requirements-pipeline.txt` incluidas en el repositorio.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos comparables de clasificación de calidad de ejercicio de hombro basados en pose 2D con pesos publicados. Como referencia estructural, se compara con enfoques genéricos de reconocimiento de acciones basado en esqueleto, sin datos de rendimiento disponibles para ellos en esta búsqueda.

| Modelo | Tipo | Parámetros | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RehabMotion Lite 2D (Kinematic LR) | Regresión logística sobre 118 características de pose 2D | 354 coeficientes + 3 interceptos | Ventana de 16 poses a 5 Hz (3,2 s) | Apache-2.0 | Hugging Face, Space, entrenamiento en navegador |
| Modelos genéricos de skeleton-based action recognition | Redes profundas (GCN, transformers de esqueleto) | No disponible | No disponible | No disponible | No disponible |
| Clasificadores de calidad de ejercicio comerciales | No disponible (propietarios) | No disponible | No disponible | Propietaria | Servicios privados |
| MediaPipe Pose (etapa previa del pipeline) | Estimación de pose 2D | No disponible | Fotograma a fotograma | Apache-2.0 | Disponible como librería |

## Limitaciones y advertencias

- Las etiquetas `FAIL`, `NEAR` y `PASS` describen la concordancia con una referencia de vídeo; el autor indica explícitamente que no establecen calidad clínica del ejercicio.
- La cohorte de evaluación es muy pequeña: 4 pacientes, 8 vídeos y 631 ventanas. La variabilidad clínica real, la diversidad de complexión, ropa, iluminación o cámara no está cubierta.
- Las métricas están marcadas como no verificadas por un tercero y provienen del propio autor.
- Solo hay etiquetas de referencia de estudio para los ejercicios de Codman y con palo; abducción, escalada de pared y rotación externa solo disponen de medidas descriptivas.
- El modelo trabaja con pose 2D y una vista fija; la proyección a 2D introduce error angular y puede confundir movimientos fuera del plano.
- Idiomas: la documentación e interfaz están en inglés y el modelo no genera texto; la cobertura multilingüe no es aplicable.
- Aunque la licencia es Apache-2.0, la etiqueta `research-only` aparece en el repositorio, lo que aconseja revisar las condiciones del autor antes de un uso comercial o clínico.
- Riesgo de alucinación no aplicable por ser un clasificador; el riesgo relevante es de falsos positivos o negativos en la etiqueta de calidad, con exactitud equilibrada LOPO del 72,19 % medio y Macro-F1 de 0,7318.
- No se recomienda su uso como herramienta diagnóstica ni como única fuente de decisión clínica sin supervisión profesional.

## Enlaces

- Hugging Face: https://huggingface.co/quynhphuong1209/canonical-upper-body-kinematic-lr-2d
- Repositorio de pesos: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D
- Demo interactiva (Space): https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground
- Entrenamiento en navegador: https://quynhphuong1209-rehabmotion-playground.static.hf.space/index.html#train
- Pesos: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/model.safetensors
- Guía técnica: GUIDE.md dentro del repositorio
- Vídeo de ejemplo: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/motion.gif
- Diagrama de esqueleto: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/skeleton.png
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
