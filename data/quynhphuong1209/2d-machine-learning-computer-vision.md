# quynhphuong1209/2D-Machine-Learning-Computer-Vision

## Resumen

RehabMotion Lite 2D (Kinematic LR) es un clasificador ligero de calidad de movimiento de hombro a partir de secuencias de pose 2D, publicado por el usuario quynhphuong1209. No es un modelo generativo ni una red neuronal profunda: la model card lo describe como un clasificador de regresión logística de 2,66 kB que consume 118 características cinemáticas calculadas sobre ventanas de 16 poses (3,2 segundos a 5 Hz, con avance de 0,8 s). Etiqueta cada ventana como `FAIL`, `NEAR` o `PASS` respecto a una referencia de vídeo en dos ejercicios concretos: péndulo de Codman y ejercicio del bastón (pulley).

La pieza relevante es el pipeline completo: conversión de poses de MediaPipe a coordenadas H36M (`mediapipe_to_h36m`), extracción de 118 características interpretables (ángulos de hombro y codo, etc.) y clasificación en CPU sin GPU ni subida de datos a terceros. El repositorio pesa 0,0 GB y los pesos son cuatro tensores F32; el Hub informa de 593 valores almacenados (354 coeficientes logísticos y tres interceptos, más media y escala de las 118 características). Su relevancia para desarrolladores e investigadores radica en que permite reentrenar el clasificador en segundos sobre datos propios, incluso en navegador mediante la pestaña Train del Space, y comparar contra los pesos publicados con validación por paciente retenido (LOPO).

Los datos de evaluación son muy limitados: cuatro pacientes, ocho vídeos únicos y 631 ventanas en LOPO. Los propios autores advierten de que las etiquetas describen concordancia con una referencia en vídeo y no calidad clínica del ejercicio.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión logística multiclase (lineal) sobre 118 características cinemáticas de ventanas de pose 2D; no es una red transformer ni MoE |
| Parametros totales | 354 coeficientes + 3 interceptos (parámetros del clasificador); 593 valores almacenados en total, incluidos 236 de media y escala de las 118 características |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de 16 poses; a 5 Hz equivale a 3,2 s; avance entre ventanas de 4 muestras (0,8 s) |
| Tipos de cuantizacion | No disponible; los pesos se publican en F32 (`model.safetensors`, 2.660 bytes en disco) |
| Idiomas soportados | en |
| Licencia | apache-2.0 (la model card y las etiquetas del Hub incluyen además la marca `research-only`) |
| Formato de pesos | safetensors (`model.safetensors`); también se menciona exportación a `.npz` para `finetune.py` |

## Arquitectura y entrenamiento

El clasificador es una regresión logística cuyo espacio de entrada se construye a partir de poses 2D: el pipeline convierte la salida de MediaPipe (coordenadas `xy`, visibilidad `vis` y `aspect`) a formato H36M y agrega 118 características por ventana de 16 poses. Las características están nombradas individualmente y se visualizan sobre un esqueleto, lo que permite inspección y depuración. Cada ventana se etiqueta con una de tres clases (`FAIL`, `NEAR`, `PASS`) definidas por acuerdo con una referencia angular en vídeo.

No se detalla en la información disponible el número de tokens o pasos de entrenamiento (concepto que aquí no aplica), ni composición de dataset, ni uso de RLHF/DPO, ni técnicas como decodificación especulativa o atención lineal: el modelo no tiene mecanismo de atención ni generación secuencial de texto. El procedimiento de evaluación es validación cruzada LOPO (dejando fuera un paciente) sobre un cohorte de cuatro pacientes, ocho vídeos únicos y 631 ventanas. La model card indica además que el clasificador se puede ajustar a otros ejercicios en segundos y que, en una comprobación sobre datos públicos con un clasificador reentrenado sobre estas características, se obtuvo un AUC de 0,69 a 0,80 separando repeticiones correctas e incorrectas en personas retenidas.

## Capacidades

- Clasificación de calidad de movimiento de hombro (y codo) en tres clases: `FAIL`, `NEAR` y `PASS`.
- Mantiene etiquetas de referencia para dos ejercicios: Codman (péndulo) y stick (`pulley`); para abducción, escalada de pared y rotación externa el Space solo devuelve medidas descriptivas adicionales.
- Extracción de 118 características cinemáticas 2D interpretables por ventana de 16 poses.
- Conversión de poses MediaPipe a coordenadas H36M mediante `mediapipe_to_h36m`.
- Ejecución en CPU sin GPU y sin subida de datos (procesamiento local vía CLI o Space).
- Reentrenamiento del clasificador con datos propios mediante la pestaña Train del Playground, comparando con los pesos publicados en personas retenidas; exporta `model.safetensors` o `.npz`.
- Pipeline de análisis de vídeo con salida de vídeo de esqueleto (`*_overlay.mp4`), frames anotados (`*_frames.zip`), CSV y JSON que comparan la predicción 2D con una referencia angular separada y marcan desacuerdos.
- Cálculo de frecuencia de movimiento a partir de ciclos completos en la línea temporal de origen, independiente de la velocidad de reproducción.
- Soporte de tool calling, agentes, razonamiento multi-paso, visión generativa, audio y capacidades multilingües: no disponible (no aplican a un clasificador lineal de pose).

## Casos de uso

- Análisis de vídeos domésticos del péndulo de Codman: `pipeline.py exercise.mp4 --exercise codman --out results` procesa en CPU un vídeo grabado con móvil y devuelve la secuencia de `FAIL`/`NEAR`/`PASS` junto con el vídeo de esqueleto y un CSV que marca desacuerdos con la referencia angular.
- Revisión de adherencia en fisioterapia: el profesional puede comprobar, ventana a ventana (3,2 s), si el paciente cumplió el rango de movimiento pactado en el ejercicio del bastón, con medidas auxiliares de abducción, escalada de pared y rotación externa.
- Adaptación a nuevos ejercicios con datos propios: un servicio de rehabilitación puede recoger repeticiones etiquetadas como correctas e incorrectas y reajustar el clasificador sobre las 118 características en segundos, usando el modelo lineal existente como base.
- Formación en navegador: la pestaña Train del Playground permite ajustar el clasificador sobre clips propios sin subida de datos y evaluarlo contra los pesos publicados en pacientes retenidos, útil para prototipar con estudiantes o fisioterapeutas.
- Investigación en reconocimiento de acción basado en esqueleto: la model card sugiere que estas características sirven como línea base reproducible para comparar métodos más complejos (GCN, transformer de esqueleto) en datos de rehabilitación de hombro.
- Integración en herramientas de teleasistencia: por su huella mínima (clasificador de 2.660 bytes y ejecución en CPU), puede incrustarse en aplicaciones de escritorio o servidores locales que analicen vídeos de ejercicio de forma aislada, sin enviar grabaciones a la nube.
- Control interno de calidad en investigación: el pipeline genera JSON con la comparación entre la predicción 2D y una referencia angular independiente, lo que facilita auditar casos límite y documentar la metodología de evaluación.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` (marcados como no verificados), sobre el cohorte Shoulder Rehab Cohort con validación LOPO (4 pacientes, 8 vídeos únicos, 631 ventanas):

| Métrica | Valor | Notas |
|---|---|---|
| Balanced accuracy media por partición LOPO (%) | 72,19 | No verificada |
| Balanced accuracy agrupada (pooled) LOPO (%) | 75,80 | No verificada |
| Accuracy agrupada (pooled) LOPO (%) | 85,10 | No verificada |
| Macro-F1 agrupado (pooled) LOPO | 0,7318 | No verificada |

Además, la model card informa de un AUC de 0,69 a 0,80 en una comprobación sobre datos públicos con un clasificador reentrenado sobre estas características, separando repeticiones correctas e incorrectas en personas retenidas. No se han publicado resultados de benchmarks en la información disponible para otros conjuntos de referencia.

## Requisitos de hardware

- VRAM para inferencia: ninguno, el modelo está diseñado para ejecutarse en CPU. Los pesos son 2.660 bytes en F32.
- GPU recomendadas: no aplica; no requiere GPU ni aceleración específica.
- Consumer GPU: no es necesaria, pero puede ejecutarse en cualquier máquina con CPU y suficiente memoria para MediaPipe y el procesamiento de vídeo.
- Opciones de despliegue: Python con `requirements.txt` (inferencia) y `requirements-pipeline.txt` (procesamiento de vídeo completo); el Space de Hugging Face como demo interactiva; la pestaña Train del Playground para reentrenamiento en navegador. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo generativo de pesos masivos.
- Latencia y throughput estimados: no disponible; la model card solo indica que la inferencia se ejecuta en CPU y que el reajuste tarda segundos.

## Comparativa con modelos similares

La información disponible no incluye comparativas con modelos alternativos de la misma categoría.

| Modelo | Tipo | Parámetros | Contexto/ventana | Datos y licencia | Disponibilidad |
|---|---|---|---|---|---|
| RehabMotion Lite 2D (este modelo) | Regresión logística sobre características 2D | 354 coeff. + 3 interceptos (593 valores almacenados) | Ventana de 16 poses (3,2 s a 5 Hz) | Apache-2.0 + marca research-only, en | Hugging Face, Space y Playground |
| Alternativa de clasificación de ejercicio basada en esqueleto | No disponible | No disponible | No disponible | No disponible | No disponible |
| Alternativas de reconocimiento de acción basadas en GCN/transformer de esqueleto | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El entrenamiento y la evaluación se basan en un cohorte muy pequeño: 4 pacientes, 8 vídeos únicos y 631 ventanas, lo que limita la generalización a otros pacientes, ejercicios y condiciones de grabación.
- La model card advierte de que las etiquetas `FAIL`, `NEAR` y `PASS` indican concordancia con una referencia de vídeo y no establecen calidad clínica del ejercicio.
- La licencia se declara como Apache-2.0, pero las etiquetas incluyen `research-only`: hay una discrepancia que conviene aclarar antes de un uso comercial en producción.
- Solo hay etiquetas de referencia para los ejercicios Codman y stick (pulley); las demás medidas (abducción, escalada de pared, rotación externa) son descriptivas.
- El modelo depende del pipeline de pose 2D (MediaPipe); errores de detección o de visibilidad degradan la calidad de las características.
- Al ser un clasificador lineal, la capacidad representacional es limitada; no captura trayectorias complejas ni secuencias largas más allá de los 3,2 s por ventana.
- Idioma de la documentación y del pipeline: inglés (`en`).
- Riesgo de alucinación: no aplica en el sentido de texto generativo, pero sí existe riesgo de falsos positivos y negativos en la clasificación, documentable mediante los JSON de comparación con la referencia angular.
- No se especifican sesgos por edad, sexo, físico o tipo de cámara; la ausencia de información es en sí misma una advertencia para despliegue sanitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quynhphuong1209/2D-Machine-Learning-Computer-Vision
- Repositorio alternativo de peso y documentación: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D
- Demo interactiva (Space): https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground
- Pestaña de entrenamiento: https://quynhphuong1209-rehabmotion-playground.static.hf.space/index.html#train
- Pesos (`model.safetensors`): https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/model.safetensors
- GIF de ejemplo: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/motion.gif
- Diagrama de esqueleto: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/skeleton.png
- Guía técnica y metodología de revisión: `GUIDE.md` en el repositorio RehabMotion-Lite-2D (sección de reproductibilidad y cita)
- Documentación de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
