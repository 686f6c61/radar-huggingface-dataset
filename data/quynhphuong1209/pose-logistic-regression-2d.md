# quynhphuong1209/pose-logistic-regression-2d

## Resumen
RehabMotion Lite 2D es un clasificador de regresión logística que evalúa la calidad de ejercicios de rehabilitación de hombro a partir de ventanas de 16 poses 2D extraídas con MediaPipe. Lo desarrolla el usuario quynhphuong1209 y se publica bajo licencia Apache-2.0 en el Hub de Hugging Face con la etiqueta de pipeline video-classification. No es una red neuronal pesada: el fichero `model.safetensors` ocupa 2.660 bytes y contiene cuatro tensores F32 (coeficientes logísticos, interceptos y estadísticas de normalización de 118 características cinemáticas).

Resuelve un problema muy acotado: convertir un vídeo de móvil en una etiqueta `FAIL`, `NEAR` o `PASS` frente a una referencia angular, sin GPU y sin subir el vídeo a la nube. La entrada son 118 características de hombro y codo por ventana de 3,2 segundos muestreada a 5 Hz; la salida es una probabilidad por clase y una etiqueta. El modelo se acompaña de un playground (Space) que permite reentrenar el clasificador en el navegador sobre datos propios y comparar con los pesos publicados.

Es relevante ahora por dos motivos: demuestra que tareas de análisis de movimiento pueden resolverse con clasificadores lineales interpretables cuando la representación de entrada (poses 2D) ya está bien diseñada, y porque publica una validación leave-one-patient-out (LOPO) sobre un cohorte pequeño, lo que permite discutir honestamente los límites de generalización en fisioterapia digital.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica multiclase (lineal) sobre 118 caracteristicas cinematicas derivadas de poses 2D (MediaPipe a formato H36M) |
| Parametros totales | 357 parametros de clasificador (354 coeficientes + 3 interceptos); 593 valores almacenados en total, incluyendo 236 valores de media y escala de las 118 caracteristicas |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de 16 poses 2D a 5 Hz (3,2 s), con avance de 4 muestras (0,8 s); no es un transformer con contexto textual |
| Tipos de cuantizacion | No disponible; pesos almacenados en F32 (2.660 bytes en disco) |
| Idiomas soportados | Ingles (etiquetas y documentacion); el modelo no procesa texto, solo senales de pose |
| Licencia | Apache-2.0 (el autor etiqueta ademas el uso como `research-only`) |
| Formato de pesos | safetensors (tambien `.npz` para `finetune.py` generado desde el Playground) |

## Arquitectura y entrenamiento
El modelo no es un transformer ni una red convolucional: es un clasificador lineal multinomial (regresión logística) de tres clases (`FAIL`, `NEAR`, `PASS`). La entrada no son píxeles, sino 118 características cinemáticas calculadas por ventana de 16 poses 2D detectadas con MediaPipe y transformadas a convención H36M mediante `mediapipe_to_h36m`. Las características cubren ángulos de hombro y codo y otras medidas derivadas del esqueleto 2D. Las estadísticas de normalización (media y escala) se almacenan junto a los coeficientes en el mismo `model.safetensors`.

El entrenamiento se documenta sobre el cohorte "Shoulder Rehab Cohort" (4 pacientes, 8 vídeos únicos, 631 ventanas) con validación leave-one-patient-out (LOPO). No se reporta número de tokens, composición de dataset a escala ni uso de RLHF o DPO (no aplica al tipo de modelo). El punto técnicamente destacable es la interpretabilidad: cada una de las 118 características tiene nombre y se visualiza en un vídeo de esqueleto superpuesto al vídeo original (`*_overlay.mp4`), lo que permite auditar qué se está midiendo. Además, el sistema recalcula la frecuencia de movimiento a partir de ciclos completos en la línea temporal de origen, de modo que la velocidad de reproducción no la altera, y compara la predicción 2D con una referencia angular separada para marcar desacuerdos.

## Capacidades
- Clasificación de calidad de ejercicio de hombro en tres niveles (`FAIL`, `NEAR`, `PASS`) para los ejercicios Codman (péndulo) y de palo (`pulley`), con etiquetas de referencia de estudio.
- Extracción de 118 características cinemáticas por ventana de 16 poses 2D (ángulos de hombro y codo, medidas derivadas del esqueleto).
- Medición de frecuencia de movimiento a partir de ciclos completos en la línea temporal, independiente de la velocidad de reproducción.
- Comparación entre la predicción 2D y una referencia angular separada, con marcado automático de desacuerdos.
- Exportación de resultados en vídeo con esqueleto superpuesto (`*_overlay.mp4`), fotogramas anotados (`*_frames.zip`), CSV y JSON.
- Reentrenamiento con datos propios desde el navegador (pestaña Train del Playground): ajusta el clasificador sobre clips o fotogramas del usuario, lo compara con los pesos publicados en pacientes no vistos y devuelve `model.safetensors` o `.npz`.
- Ejecución en CPU sin GPU y sin subir el vídeo a servidores externos cuando se usa en local.
- No soporta tool calling, ni agentes, ni capacidades multimodales de texto, ni audio. No hay modo de razonamiento explícito ni etiquetas think.

## Casos de uso
- Evaluación domiciliaria de ejercicios de hombro: el paciente graba con el móvil un ejercicio de Codman o de palo y el sistema devuelve `FAIL`, `NEAR` o `PASS` por ventana de 3,2 s a 5 Hz, sin necesidad de GPU ni de enviar el vídeo a la nube.
- Herramienta de apoyo en consulta de fisioterapia: el terapeuta sube un vídeo y obtiene un desglose temporal de la calidad del movimiento junto a una referencia angular separada, con CSV/JSON que documentan desacuerdos para revisión manual.
- Adaptación a nuevos ejercicios en segundos: dado un conjunto etiquetado de repeticiones correctas e incorrectas de otro ejercicio de brazo, se reentrena el clasificador sobre las 118 características y se exporta como `.npz` para `finetune.py`.
- Auditoría de pipeline de visión: como el modelo expone el esqueleto superpuesto y las características con nombre, sirve para depurar problemas de detección de pose (oclusión, cámara mal angulada) antes de escalar a modelos más grandes.
- Investigación en reconocimiento de acciones basado en esqueleto: línea base de referencia (357 parámetros, F32, 2,66 kB) frente a la que medir arquitecturas más complejas en el mismo cohorte y protocolo LOPO.
- Despliegue en dispositivos de borde: el coste de inferencia es mínimo, por lo que encaja en Raspberry Pi, navegador o incluso dentro de la propia aplicación móvil del paciente.
- Formación de fisioterapeutas: el Playground permite visualizar cómo se etiqueta el movimiento y qué características del esqueleto influyen en la decisión, útil para explicar criterios de evaluación.

## Benchmarks y rendimiento
Resultados declarados por el autor en el model-index (no verificados: `verified: false`). Cohorte: Shoulder Rehab Cohort (4 pacientes, 8 vídeos únicos, 631 ventanas, validación LOPO).

| Metrica | Valor |
|---|---|
| Exactitud equilibrada media por pliegue (LOPO, %) | 72,19 |
| Exactitud equilibrada agrupada (LOPO, %) | 75,80 |
| Exactitud agrupada (LOPO, %) | 85,10 |
| Macro-F1 agrupado (LOPO) | 0,7318 |

Datos adicionales del autor fuera del model-index: en datos públicos, un clasificador reentrenado sobre estas características separó repeticiones correctas de incorrectas con AUC de 0,69 a 0,80 en personas excluidas del entrenamiento.

## Requisitos de hardware
- VRAM: no disponible; el modelo no requiere GPU. Los pesos ocupan 2.660 bytes en F32 y la inferencia es un producto matricial pequeño sobre 118 características.
- GPU recomendadas: no aplica. Funciona íntegramente en CPU.
- GPU de consumo: irrelevante; cabe en cualquier CPU moderna e incluso en dispositivos embebidos. El coste dominante es la detección de pose con MediaPipe y la descodificación del vídeo.
- Opciones de despliegue: scripts locales del repositorio (`ml2d.py`, `pipeline.py`, `finetune.py`), el Space RehabMotion Playground en Hugging Face, y ejecución en el navegador para el reentrenamiento sin subida de datos. No hay integración documentada con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador lineal).
- Latencia y throughput: no disponible. El muestreo es fijo a 5 Hz (0,2 s por muestra) y cada ventana cubre 3,2 s con avance de 0,8 s, pero no se publican mediciones de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada | Contexto / ventana | Metrica reportada | Licencia |
|---|---|---|---|---|---|---|
| RehabMotion Lite 2D (este) | Regresion logistica | 357 (clasificador) | 118 caracteristicas de pose 2D | Ventana de 16 poses (3,2 s) | Exactitud agrupada 85,1 %; macro-F1 0,7318 (LOPO, 4 pacientes, 631 ventanas) | Apache-2.0 |
| ST-GCN (alternativa tipica) | GNN temporal sobre esqueletos | No disponible | Grafo de esqueleto 3D | Variable | No disponible | MIT (segun repositorio original) |
| MotionBERT (alternativa tipica) | Transformer sobre poses | No disponible | Poses 2D corregidas a 3D | No disponible | No disponible | MIT (segun repositorio original) |
| MediaPipe Pose (dependencia) | CNN/MLP de deteccion de pose | No disponible | Pixeles de video | Por fotograma | No disponible | Apache-2.0 |

No se han publicado comparativas directas entre este modelo y alternativas en la informacion disponible; las filas de ST-GCN, MotionBERT y MediaPipe figuran solo como referencia de categoria, sin datos verificados en esta ficha.

## Limitaciones y advertencias
- Cohorte de evaluacion muy pequeno: 4 pacientes, 8 vídeos únicos y 631 ventanas. La exactitud equilibrada media LOPO (72,19 %) es sensible al número de pliegues y no debe extrapolarse a poblaciones clínicas generales.
- Etiquetas con semantica acotada: `FAIL`, `NEAR` y `PASS` describen acuerdo con una referencia de vídeo, no calidad clínica del ejercicio. El propio autor lo advierte de forma explícita; no use el modelo para decisiones clínicas.
- Solo hay etiquetas de referencia de estudio para los ejercicios Codman y de palo (`pulley`). Otras medidas (abducción, trepa a la pared, rotación externa) son descriptivas.
- El modelo consume poses 2D ya extraídas; errores de MediaPipe (oculsión, ángulo de cámara, iluminación, ropa) se propagan directamente a las características y a la etiqueta.
- Etiqueta `research-only` junto a licencia Apache-2.0: la licencia permite uso comercial, pero la etiqueta del autor apunta a uso de investigación. Conviene aclararlo con el autor antes de un despliegue en producto.
- Sesgos geograficos, demograficos o de fisiotipo: no se documenta composición demográfica del cohorte ni análisis de sesgo; con n=4 no es posible medir subgrupos.
- Idioma: la documentación y las etiquetas están en inglés; el modelo no procesa texto, por lo que no hay soporte multilingüe real más allá de la interfaz.
- Riesgo de sobreajuste al pequeño cohorte de 4 pacientes; el AUC de 0,69-0,80 en datos públicos refuerza que la generalización es modesta.
- El recuento de parámetros y los resultados de benchmark están marcados como no verificados (`verified: false`).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/quynhphuong1209/pose-logistic-regression-2d
- Modelo relacionado (repo RehabMotion-Lite-2D): https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D
- Demo en vivo (Space): https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground
- Entrenamiento en navegador: https://quynhphuong1209-rehabmotion-playground.static.hf.space/index.html#train
- Pesos: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/model.safetensors
- Guía técnica y reproducibilidad (BibTeX): `GUIDE.md` dentro del repositorio del modelo
