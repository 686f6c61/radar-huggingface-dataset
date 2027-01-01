# quynhphuong1209/2D-Machine-Learning-Computer-Vision

## Resumen

RehabMotion Lite 2D (Kinematic LR) es un clasificador ligero de calidad de ejercicios de rehabilitación de hombro a partir de vídeo 2D. Lo desarrolla el usuario de Hugging Face quynhphuong1209 y se publica bajo el identificador `quynhphuong1209/2D-Machine-Learning-Computer-Vision`. El modelo no es una red neuronal profunda: es una regresión logística entrenada sobre 118 características cinemáticas extraídas de ventanas de 16 poses (3,2 segundos a 5 Hz) procedentes de estimación de pose 2D convertida al formato H36M.

Resuelve un problema concreto de fisioterapia: puntuar automáticamente repeticiones de ejercicios de hombro (Codman y ejercicio del palo) en tres clases (`FAIL`, `NEAR`, `PASS`) comparando contra una referencia en vídeo, sin necesidad de GPU ni de subir el vídeo a la nube. Su relevancia radica en que todo el pipeline (pose 2D, características cinemáticas, clasificador) corre en CPU y el clasificador pesa 2,66 kB, lo que permite reentrenarlo en el navegador con datos propios.

El repositorio tiene un tamaño de 0,0 GB y el Hub informa de 593 valores almacenados en `model.safetensors`, de los cuales 354 coeficientes logísticos y 3 interceptores son parámetros del clasificador y los otros 236 son medias y escalas de las 118 características. No se proporciona información sobre el tamaño del modelo en parámetros de red neuronal porque no la hay.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica multiclase sobre 118 caracteristicas cinematicas derivadas de ventanas de 16 poses 2D (H36M) |
| Parametros totales | 354 coeficientes logisticos y 3 interceptores (593 valores almacenados, incluidos 236 de media y escala de caracteristicas); no es una red neuronal |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de 16 poses a 5 Hz (3,2 segundos), con avance de 4 muestras (0,8 segundos) |
| Tipos de cuantizacion | F32 en el fichero publicado (`model.safetensors`); no se documentan cuantizaciones adicionales |
| Idiomas soportados | Ingles (etiquetas y documentacion) |
| Licencia | Apache-2.0 (con etiqueta adicional `research-only` en los tags) |
| Formato de pesos | safetensors (`model.safetensors`, 2.660 bytes en disco); tambien `.npz` para `finetune.py` |

## Arquitectura y entrenamiento

El modelo es un clasificador lineal (regresión logística) que opera sobre 118 características cinemáticas nombradas y trazables, extraídas de cada ventana de 16 poses 2D. La entrada se obtiene con `mediapipe_to_h36m` a partir de las coordenadas `xy`, visibilidades y relación de aspecto de un estimador de pose 2D; el modelo no incluye el estimador de pose, que debe aportarse aparte. Cada ventana se muestra a 5 Hz, cubre 3,2 segundos y avanza 0,8 segundos. La frecuencia del movimiento se calcula por separado a partir de ciclos completos en la línea temporal original, de modo que la velocidad de reproducción no la altera.

No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO (dado que es un clasificador lineal, no aplica el paradigma de ajuste por preferencias). Los datos de evaluación citados corresponden a una cohorte de rehabilitación de hombro con 4 pacientes, 8 vídeos únicos y 631 ventanas, evaluada con validación leave-one-patient-out (LOPO). El editor del repositorio menciona además una comprobación sobre datos públicos en la que un clasificador reentrenado sobre estas características separó repeticiones correctas de incorrectas con AUC entre 0,69 y 0,80 en personas excluidas del entrenamiento. Existe una herramienta de reentrenamiento en el navegador (pestaña Train del Playground) que compara los pesos publicados con los reentrenados en sujetos excluidos y exporta `model.safetensors` o `.npz`.

## Capacidades

- Clasificación de calidad de ventanas de ejercicio de hombro en tres clases: `FAIL`, `NEAR` y `PASS`, referidas a la concordancia con una referencia de vídeo (no a calidad clínica).
- Extracción de 118 características cinemáticas con nombre y trazabilidad por ventana, más visualización de esqueleto 2D superpuesto.
- Análisis de vídeo mediante el script `pipeline.py` (ejercicios `codman` y `pulley`), que genera vídeo de esqueleto (`*_overlay.mp4`), fotogramas anotados (`*_frames.zip`), CSV y JSON con comparación frente a una referencia angular.
- Evaluación sensible a desacuerdos entre la predicción 2D y la referencia angular.
- Reentrenamiento con datos propios en el navegador (sin subir datos) y exportación de pesos en `.safetensors` o `.npz` para `finetune.py`.
- Cálculo de frecuencia de movimiento desde ciclos completos, independiente de la velocidad de reproducción.
- Medidas descriptivas adicionales en el Space para abducción, escalada a la pared y rotación externa.
- Soporte de tool calling, agentes y razonamiento multietapa: no disponible.
- Capacidades multilingües: limitadas al inglés en documentación y etiquetas.

## Casos de uso

- Telefisioterapia en consulta: el clínico graba al paciente con el móvil y `pipeline.py` devuelve, para cada repetición, una etiqueta `FAIL`/`NEAR`/`PASS` y el vídeo con el esqueleto superpuesto para revisar en la misma sesión; el coste por inferencia es mínimo porque el clasificador es una regresión logística sobre una ventana de 16 poses.
- Seguimiento domiciliario sin nube: el modelo corre en CPU sin GPU ni subida de vídeo, adecuado para pacientes que hacen el ejercicio del palo o el péndulo de Codman en casa y quieren una señal automática de si la repetición se ajusta a la referencia.
- Reentrenamiento por ejercicio en el Playground: un servicio de fisioterapia puede etiquetar unas decenas de repeticiones correctas e incorrectas y reentrenar el clasificador en el navegador, exportando `model.safetensors` para integrarlo en su propio script `ml2d.py` sin enviar datos a terceros.
- Control de calidad de grabaciones en un sistema de rehabilitación: el CSV y JSON con comparación entre la predicción 2D y la referencia angular permiten detectar ventanas en las que la estimación de pose 2D no es fiable y descartar automáticamente esos fragmentos.
- Investigación en reconocimiento de acciones basado en esqueleto: el modelo publica características cinemáticas nombradas de 118 dimensiones por ventana, reutilizables como base para comparar clasificadores lineales, SVM o modelos más complejos sobre la misma cohorte LOPO.
- Análisis retrospectivo de estudios pequeños: con solo 4 pacientes y 8 vídeos en la cohorte de evaluación, el modelo sirve como línea base rápida para estudios piloto de biomecánica de hombro antes de invertir en modelos de aprendizaje profundo.
- Integración en aplicaciones web ligeras: el tamaño de 2.660 bytes en safetensors y la ausencia de GPU permiten incluirlo en un backend de bajo coste o incluso en cliente si se dispone de la estimación de pose local.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados en el model-index, `verified: false`) sobre la cohorte Shoulder Rehab Cohort (4 pacientes, 8 vídeos únicos, 631 ventanas, validación LOPO):

| Métrica | Valor |
|---|---|
| Exactitud equilibrada media por pliegue LOPO (%) | 72,19 |
| Exactitud equilibrada agrupada LOPO (%) | 75,80 |
| Exactitud agrupada LOPO (%) | 85,10 |
| F1 macro agrupado LOPO | 0,7318 |

No se han publicado otros resultados de benchmarks en la información disponible, ni comparaciones numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM para inferencia: 0 GB en GPU; el clasificador ocupa 2.660 bytes en `model.safetensors` y se ejecuta en CPU. El coste dominante está en el estimador de pose 2D externo (MediaPipe), que no forma parte de este repositorio.
- GPU recomendadas: no se requiere GPU; funciona en cualquier CPU. El Space del autor procesa vídeo muestreando a 5 Hz.
- Cabe en cualquier GPU de consumo y también en CPU sin aceleración, sin cuantización adicional aparte del F32 almacenado.
- Opciones de despliegue: ejecución directa con `ml2d.py` en Python, `pipeline.py` para análisis de vídeo, y el Space de Hugging Face (Gradio) para demos; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no son aplicables a un clasificador lineal.
- Latencia y throughput: no disponibles de forma numérica en la información proporcionada; el muestreo es de 5 Hz (0,2 segundos por muestra) y cada ventana cubre 3,2 segundos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RehabMotion Lite 2D (este modelo) | Regresion logistica sobre caracteristicas cinematicas | 354 coeficientes y 3 interceptores | Ventana de 16 poses 2D a 5 Hz (118 caracteristicas) | Apache-2.0 con tag `research-only` | Hugging Face, Space y scripts de reentrenamiento |
| Modelos de deteccion de pose 2D (p. ej. MediaPipe Pose) | Red neuronal profunda | no disponible en la informacion proporcionada | Fotograma de imagen | no disponible | No evaluados en esta ficha; se usan como etapa previa del pipeline |
| Clasificadores de acciones basados en esqueleto (ST-GCN y similares) | Red neuronal sobre grafos | no disponible en la informacion proporcionada | Secuencia de articulaciones | no disponible | No comparados numericamente en la informacion disponible |

No se dispone de comparaciones numéricas con modelos alternativos de la misma tarea en la información proporcionada.

## Limitaciones y advertencias

- Las etiquetas `FAIL`, `NEAR` y `PASS` describen concordancia con una referencia en vídeo y no establecen calidad clínica del ejercicio; el propio autor lo advierte.
- La evaluación se basa en una cohorte muy pequeña: 4 pacientes, 8 vídeos únicos y 631 ventanas, con validación leave-one-patient-out; la exactitud equilibrada media por pliegue (72,19 %) es sensiblemente inferior a la agrupada (85,10 %), lo que indica varianza entre pliegues.
- El modelo requiere un estimador de pose 2D externo (MediaPipe) y conversión a H36M; errores de pose, oclusiones o encuadres inadecuados degradan directamente la clasificación, y el propio pipeline marca desacuerdos frente a vuelta a la línea base angula.
- El modelo solo usa las muestras de 16 poses separadas a 5 Hz; cambios de escala, punto de vista o velocidad pueden alterar las características si no se controla el preprocesado.
- Solo hay etiquetas de referencia de estudio para los ejercicios Codman y del palo; las medidas de abducción, escalada a la pared y rotación externa son descriptivas y no están validadas contra referencia.
- El idioma soportado es únicamente inglés.
- Existe una contradicción en la información proporcionada: la metadatos de licencia indican Apache-2.0, pero las tags incluyen `research-only`; antes de un uso comercial conviene aclarar con el autor la interpretación exacta de esa restricción.
- Al ser un clasificador lineal con 118 características, la capacidad de generalización a nuevos ejercicios, nuevos pacientes o nuevas configuraciones de cámara depende de reentrenar o ajustar el clasificador; las AUC de 0,69 a 0,80 reportadas en datos públicos son un indicio de ese límite.
- El repositorio ocupa 0,0 GB y no incluye el estimador de pose; el despliegue completo requiere instalar `requirements-pipeline.txt` y aportar las dependencias de pose por separado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/quynhphuong1209/2D-Machine-Learning-Computer-Vision
- Pesos (`model.safetensors`): https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/model.safetensors
- Demo interactivo (Space): https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground
- Entrenamiento en navegador: https://quynhphuong1209-rehabmotion-playground.static.hf.space/index.html#train
- Guía técnica: GUIDE.md (referenciada en la model card)
- GIF de demostración: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/motion.gif
- Diagrama de esqueleto: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/skeleton.png
- Configuración y evaluación: config.json (referenciado en la model card)
- Poses sintéticas de ejemplo: example-poses.json (referenciado en la model card)
- Documentación de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
