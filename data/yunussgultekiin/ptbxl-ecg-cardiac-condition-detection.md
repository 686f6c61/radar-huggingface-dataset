# yunussgultekiin/ptbxl-ecg-cardiac-condition-detection

## Resumen

`ptbxl-ecg-cardiac-condition-detection` es un proyecto de investigación publicado por el usuario yunussgultekiin en Hugging Face que compara diez arquitecturas de deep learning para la detección multi-etiqueta de condiciones cardíacas a partir de electrocardiogramas (ECG) de 12 derivaciones del dataset PTB-XL. El objetivo es predecir cinco superclases diagnósticas (NORM, MI, STTC, CD y HYP) a partir de una señal de 10 segundos junto con la edad y el sexo del paciente.

El proyecto no es un único modelo, sino un protocolo experimental reproducible que entrena y evalúa diez backbones de cinco familias distintas bajo un mismo esquema determinista, con validación cruzada de cinco folds, selección de umbral out-of-fold y registro en MLflow. El mejor resultado reportado es el de `cnn1d__crop`, con un AUROC macro de test de 0,9412 (IC 0,9371–0,9456). Además, incluye un estudio de cinco métodos de aumento de datos y una comparativa de técnicas de IA explicable (saliency, Integrated Gradients y Grad-CAM).

Es relevante porque aborda dos problemas habituales en la literatura de ECG: la fuga de pacientes entre particiones (aquí se garantiza cero grupos con fuga mediante estratificación iterativa a nivel de paciente sobre 20 objetivos) y la falta de comparativas justas entre arquitecturas bajo un protocolo común. El autor lo marca explícitamente como uso exclusivamente investigador y no como dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (se comparan diez backbones de cinco familias; el mejor es `cnn1d__crop`) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (entrada: señal ECG de 12 × 1000 muestras a 100 Hz, 10 segundos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo sobre señales, no texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (librería `pytorch`; tamaño del repo 0,4 GB) |

## Arquitectura y entrenamiento

El proyecto entrena diez arquitecturas pertenecientes a cinco familias de modelos bajo un protocolo compartido, determinista y totalmente trazado con MLflow. Cada pipeline pasa por cinco folds, selección de umbral out-of-fold, entrenamiento del modelo final, evaluación en test, intervalos de confianza y registro del modelo. La arquitectura seleccionada para el estudio de aumento de datos es `cnn1d`, sobre la que se comparan cinco métodos de aumento con tests bootstrap emparejados a nivel de paciente.

Los datos provienen de PTB-XL v1.0.3 (21.799 registros, 18.869 pacientes, licencia CC BY 4.0). Tras aplicar criterios de exclusión (sin superclase diagnóstica, menores de 18 años y un problema de integridad por derivación plana) la cohorte final queda en 21.254 registros de 18.499 pacientes. Se usan señales de 100 Hz (12 × 1000 muestras por registro) en milivoltios como `float32`, sin filtrar. El split es 20% test y cinco folds de desarrollo del 16%, con estratificación iterativa sobre 20 objetivos (5 superclases, 9 grupos de dispositivo, incertidumbre de etiqueta, 4 grupos de edad y sexo) y cero grupos de pacientes con fuga. Se compararon 20 semillas candidatas para elegir el split. La distribución de superclases es: NORM 44,3%, MI 25,7%, STTC 24,6%, CD 22,9% y HYP 12,4%. El 30,2% de los registros tiene al menos una etiqueta incierta (likelihood < 100) y el 74,3% fue validado por humanos.

## Capacidades

- Clasificación multi-etiqueta de cinco superclases diagnósticas (NORM, MI, STTC, CD, HYP) a partir de ECG de 12 derivaciones.
- Procesamiento de señales temporales de 10 segundos a 100 Hz (12 × 1000 muestras) en formato `float32` en milivoltios.
- Integración de metadatos del paciente (edad y sexo) junto con la señal.
- Evaluación con umbrales seleccionados out-of-fold y métricas AUROC y F1.
- Estudio de aumento de datos con cinco métodos comparados sobre `cnn1d`.
- IA explicable: saliency, Integrated Gradients y Grad-CAM, con comprobación de aleatorización de pesos y test de borrado.
- Trazabilidad experimental mediante MLflow.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Investigación comparativa de arquitecturas en ECG: el proyecto permite reproducir y comparar diez backbones bajo un protocolo idéntico, útil para grupos académicos que quieran evaluar nuevas propuestas frente a una línea base rigurosa.
- Detección de infarto de miocardio (MI) en cribado retrospectivo: el modelo puede aplicarse sobre registros de 12 derivaciones de 10 segundos para señalar posibles infartos, con la advertencia de que no está validado clínicamente.
- Clasificación de alteraciones ST/T (STTC) y trastornos de conducción (CD) en estudios poblacionales: útil para análisis de cohortes retrospectivas sobre PTB-XL o datasets con formato compatible.
- Análisis de hipertrofia (HYP) en investigación epidemiológica: la baja prevalencia (12,4%) hace relevante el uso de umbrales ajustados y métricas por clase.
- Estudio de aumento de datos en señales biomédicas: el código y los resultados del estudio de cinco métodos de aumento sirven como referencia metodológica para otros proyectos de series temporales médicas.
- Auditoría de IA explicable en modelos médicos: las técnicas de saliency, Integrated Gradients y Grad-CAM con test de borrado permiten verificar que el modelo atiende a regiones fisiológicamente relevantes.
- Control de calidad de datasets: el pipeline de preparación (detección de derivaciones planas, búsqueda de casi-duplicados, estratificación sin fuga de pacientes) es reutilizable para construir splits reproducibles en otros datasets de ECG.

## Benchmarks y rendimiento

| Modelo | Metrica | Valor |
|---|---|---|
| `cnn1d__crop` | AUROC macro en test | 0,9412 (IC 0,9371–0,9456) |

El autor indica que `cnn1d__crop` obtiene el mayor AUROC macro de test de los 15 runs (diez arquitecturas más cinco métodos de aumento). No se han publicado en la información disponible resultados desglosados por clase ni comparativas numéricas con modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,4 GB, lo que sugiere que el conjunto de pesos es pequeño y probablemente cabe en GPUs de consumo, pero no se especifican requisitos concretos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada.
- Opciones de despliegue: PyTorch (librería declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con modelos externos. El proyecto sí compara internamente diez arquitecturas de cinco familias y cinco métodos de aumento, pero los nombres concretos de las arquitecturas y sus resultados individuales no se detallan en la model card.

| Aspecto | Este proyecto | Alternativas |
|---|---|---|
| Parametros | No disponible | No disponible |
| Contexto / entrada | ECG 12×1000 a 100 Hz | No disponible |
| Rendimiento | AUROC macro 0,9412 (mejor run) | No disponible |
| Licencia | MIT | No disponible |
| Disponibilidad | Hugging Face (repo 0,4 GB) | No disponible |

## Limitaciones y advertencias

- Uso exclusivamente investigador: el autor declara explícitamente que no es un dispositivo médico, no ha sido validado clínicamente y no debe usarse para diagnóstico ni decisiones de tratamiento.
- Sesgos potenciales: la cohorte procede de un único dataset (PTB-XL) con distribución demográfica concreta (edad mediana 62, rango 18–90; 11.045 registros masculinos y 10.209 femeninos), lo que limita la generalización a otras poblaciones y equipos.
- Calidad de etiquetas: el 30,2% de los registros tiene al menos una etiqueta incierta (likelihood < 100) y solo el 74,3% fue validado por humanos; 37 registros combinan NORM con MI, STTC o HYP.
- Ruido en señal: hay notas de calidad en el 15,0% (ruido estático), 7,4% (deriva de línea base), 8,8% (latidos extra), 2,7% (ruido en ráfaga), 0,1% (problemas de electrodo) y 0,1% (marcapasos).
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación; no se reportan métricas por clase ni matrices de confusión en la información disponible.
- Restricciones de licencia: MIT para el código y los pesos; el dataset PTB-XL tiene licencia CC BY 4.0, que debe respetarse al redistribuir datos derivados.
- Caveat de producción: el proyecto está orientado a reproducción experimental (MLflow, folds, umbrales out-of-fold); no se documentan procesos de empaquetado, versionado de inferencia ni monitorización para despliegue real.
- Idiomas: no aplica; el modelo opera sobre señales, no sobre texto.

## Enlaces

- Hugging Face: https://huggingface.co/yunussgultekiin/ptbxl-ecg-cardiac-condition-detection
- Dataset PTB-XL en PhysioNet: https://physionet.org/content/ptb-xl/1.0.3/
- DOI del dataset: https://doi.org/10.13026/kfzx-aw45
