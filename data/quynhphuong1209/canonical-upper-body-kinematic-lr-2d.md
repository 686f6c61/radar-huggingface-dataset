# quynhphuong1209/canonical-upper-body-kinematic-lr-2d

## Resumen

RehabMotion Lite 2D (Kinematic LR) es un clasificador de regresión logística de muy bajo coste desarrollado por el usuario de Hugging Face quynhphuong1209 para evaluar la calidad de ejercicios de rehabilitación de hombro y codo a partir de vídeo 2D. No es un modelo de lenguaje ni una red neuronal profunda: recibe ventanas de 16 poses (coordenadas de pose estimadas con MediaPipe convertidas al formato H36M) y extrae 118 características cinemáticas que alimentan un clasificador lineal con tres salidas (`FAIL`, `NEAR`, `PASS`).

El modelo está pensado para el seguimiento de ejercicios concretos, como el péndulo de Codman y el ejercicio con bastón, comparando el movimiento del paciente con una referencia angular capturada en vídeo. Su relevancia actual radica en que toda la inferencia se ejecuta en CPU sin GPU y sin subir datos a la nube, lo que permite integrarlo en aplicaciones móviles o de telemedicina, y en que sus características pueden reentrenarse rápidamente con datos propios mediante un entrenamiento en navegador.

Los pesos ocupan apenas 2.660 bytes (cuatro tensores F32 en safetensors), con 354 coeficientes logísticos y tres interceptos, más las medias y escalas de las 118 características. Se publica bajo licencia Apache 2.0, aunque el autor marca la etiqueta `research-only` en los tags.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica multinomial sobre 118 caracteristicas cinematicas extraidas de ventanas de 16 poses 2D (no es una red neuronal profunda) |
| Parametros totales | 593 valores almacenados: 354 coeficientes logisticos, 3 interceptos, 236 valores de media y escala de caracteristicas (2.660 bytes en disco, F32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; trabaja con ventanas de 16 poses a 5 Hz (3,2 segundos por ventana, avance de 4 muestras = 0,8 s) |
| Tipos de cuantizacion | No disponible; los tensores se almacenan en F32 |
| Idiomas soportados | Ingles (en); el modelo no procesa lenguaje |
| Licencia | Apache 2.0 (con etiqueta adicional `research-only` en los tags) |
| Formato de pesos | safetensors (`model.safetensors`) y `.npz` para reentrenamiento |

## Arquitectura y entrenamiento

El clasificador no es una red neuronal: es una regresión logística de tres clases (`FAIL`, `NEAR`, `PASS`) que opera sobre 118 características cinemáticas de hombro y codo extraídas de cada ventana de 16 poses. Las poses se obtienen con MediaPipe y se convierten al formato H36M mediante la función `mediapipe_to_h36m`. Cada característica tiene nombre propio y se puede inspeccionar, lo que facilita la interpretabilidad. El muestreo se realiza a 5 Hz y la frecuencia del movimiento se calcula por separado a partir de ciclos completos en la línea temporal de origen, de modo que la velocidad de reproducción no la altera.

Los datos de entrenamiento y evaluación proceden de una cohorte de rehabilitación de hombro con 4 pacientes, 8 vídeos únicos y 631 ventanas, evaluada con validación leave-one-patient-out (LOPO). El autor informa además de una comprobación con datos públicos en la que un clasificador reentrenado sobre estas características separó repeticiones correctas de incorrectas con un AUC de 0,69 a 0,80 en sujetos no vistos durante el entrenamiento. No se menciona uso de RLHF ni DPO, algo esperable dado que no es un modelo generativo.

## Capacidades

- Clasificación de ventanas de movimiento en tres clases discretas: `FAIL`, `NEAR` y `PASS`, en función de la concordancia con una referencia angular en vídeo.
- Extracción de 118 características cinemáticas con nombre propio a partir de poses 2D estimadas con MediaPipe (hombro y codo).
- Evaluación específica para dos ejercicios etiquetados en el estudio: péndulo de Codman y ejercicio con bastón (`pulley`).
- Medidas descriptivas adicionales en el Space: abducción, escalada en pared y rotación externa (sin etiquetas de referencia de estudio).
- Reentrenamiento rápido sobre datos propios (clips o frames etiquetados) mediante el clasificador refit, con comparación frente a los pesos publicados en pacientes no vistos.
- Entrenamiento en navegador sin subida de datos, a través de la pestaña Train del Playground, con exportación a `model.safetensors` o `.npz`.
- Ejecución en CPU sin GPU y sin envío de vídeo a la nube.
- Inspección visual: vídeo con esqueleto superpuesto (`*_overlay.mp4`) y frames anotados (`*_frames.zip`) a 5 Hz.
- Pipelines de vídeo con referencia angular independiente que marcan desacuerdos entre la predicción del modelo y la referencia.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general ni capacidades multilingües (solo inglés en metadatos).

## Casos de uso

- Seguimiento domiciliario del péndulo de Codman: el modelo clasifica cada ventana de 3,2 s como `FAIL`, `NEAR` o `PASS` frente a la referencia angular, lo que permite a la app avisar al paciente en tiempo real sin subir vídeo a servidores.
- Ejercicios con bastón o polea en fisioterapia: mediante la variante `pulley` y el pipeline que compara la predicción 2D con la referencia angular, sirve para reforzar el feedback en sesiones guiadas por vídeo grabado con el móvil.
- Telemedicina y despliegue en dispositivo: al ejecutarse en CPU sin GPU, puede integrarse en apps móviles o navegadores (el Playground funciona en el cliente), lo que encaja con clínicas con requisitos de privacidad estrictos.
- Adaptación a nuevos ejercicios de miembro superior: si el fisioterapeuta etiqueta repeticiones correctas e incorrectas, el clasificador se reentrena en segundos sobre las 118 características y se compara con los pesos originales en pacientes no vistos.
- Investigación en análisis de movimiento: la extracción de 118 características nombradas de hombro y codo permite entrenar modelos propios y auditar qué medida dispara cada clasificación, con esqueleto superpuesto para validar visualmente.
- Control de calidad en estudios piloto de rehabilitación: al trabajar con LOPO y métricas por paciente (balanced accuracy, macro-F1), el pipeline aporta un protocolo reproducible para comparar cohortes pequeñas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en la tarea "Shoulder Rehabilitation Exercise Quality (2D Pose Windows)" sobre la cohorte Shoulder Rehab (4 pacientes, 8 vídeos únicos, 631 ventanas, validación LOPO):

| Metrica | Valor |
|---|---|
| Balanced accuracy media LOPO (%) | 72,19 |
| Balanced accuracy agrupada LOPO (%) | 75,80 |
| Accuracy agrupada LOPO (%) | 85,10 |
| Macro-F1 agrupado LOPO | 0,7318 |

En la comprobación con datos públicos citada en la model card, un clasificador reentrenado sobre estas características obtuvo un AUC de 0,69 a 0,80 en personas no vistas durante el entrenamiento. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo cabe en memoria RAM con 2.660 bytes de pesos y se ejecuta en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU de un móvil o portátil moderno es suficiente para la fase de clasificación.
- Compatibilidad con GPU de consumo: irrelevante para el clasificador; la carga pesada es la estimación de pose con MediaPipe, que también se ejecuta en CPU en el Playground.
- Opciones de despliegue: librería Python `ml2d.py` incluida en el repositorio, pipeline `pipeline.py` para vídeo, el Space de Hugging Face (Playground en navegador) y exportación a `.npz` para `finetune.py`.
- Latencia y throughput estimados: no disponibles. El Space trabaja a 5 Hz (0,2 s por muestra), lo que supone ventanas de 3,2 s y avance de 0,8 s, pero no se publican cifras de tiempo de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RehabMotion Lite 2D (Kinematic LR) | Regresion logistica sobre 118 caracteristicas 2D | 593 valores (2.660 bytes) | 16 poses × 5 Hz (3,2 s) | Balanced accuracy LOPO 72,19 %; accuracy agrupada 85,1 % | Apache 2.0 (tag `research-only`) | Hugging Face (299 descargas, 1 like) |
| RehabMotion-Lite-2D (release hermana) | Misma familia, pesos compatibles | No disponible | Igual que la version Kinematic LR | No disponible | Apache 2.0 (segun tags) | Hugging Face (repo `quynhphuong1209/RehabMotion-Lite-2D`) |
| Otros modelos de clasificacion de rehabilitacion | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se identifican en la información disponible modelos comparables de terceros de la misma categoría y con datos publicados para contrastar.

## Limitaciones y advertencias

- Las etiquetas `FAIL`, `NEAR` y `PASS` describen únicamente la concordancia con una referencia en vídeo; el propio autor advierte de que no establecen calidad clínica del ejercicio.
- Cohorte de evaluación muy pequeña: 4 pacientes, 8 vídeos únicos y 631 ventanas con validación LOPO. Los resultados pueden no generalizar a otras poblaciones, ejercicios o condiciones de grabación.
- Solo dos ejercicios tienen etiquetas de referencia del estudio (Codman y bastón/polea); el resto de medidas del Space son descriptivas y sin referencia.
- El modelo trabaja con estimaciones de pose 2D, por lo que es sensible a oclusiones, ángulos de cámara deficientes, iluminación y errores de MediaPipe; no hay validación sobre datos 3D ni sobre ángulos fuera del plano de la cámara.
- Licencia Apache 2.0 con etiqueta `research-only` en los tags: conviene revisar el alcance antes de un uso clínico o comercial en producción.
- Idiomas: solo inglés en metadatos; el modelo no procesa texto.
- Los benchmarks declarados no están verificados (`verified: false`).
- No hay cifras publicadas de latencia ni de throughput del clasificador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quynhphuong1209/canonical-upper-body-kinematic-lr-2d
- Repositorio de pesos (release hermana): https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D
- Pesos (`model.safetensors`): https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/model.safetensors
- Demo interactiva (Space): https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground
- Entrenamiento en navegador (pestaña Train): https://quynhphuong1209-rehabmotion-playground.static.hf.space/index.html#train
- Guía técnica y método de revisión: `GUIDE.md` en el repositorio
- GIF de demostración: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/motion.gif
- Esquema del esqueleto: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/skeleton.png
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
