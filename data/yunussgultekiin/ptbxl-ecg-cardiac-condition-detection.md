# yunussgultekiin/ptbxl-ecg-cardiac-condition-detection

## Resumen

`yunussgultekiin/ptbxl-ecg-cardiac-condition-detection` es un proyecto de investigación de código abierto que entrena y compara diez arquitecturas de aprendizaje profundo para la detección multi-etiqueta de cinco superclases diagnósticas cardíacas (`NORM`, `MI`, `STTC`, `CD`, `HYP`) a partir de electrocardiogramas de 12 derivaciones de 10 segundos. Lo desarrolla el usuario de Hugging Face `yunussgultekiin` y se distribuye con licencia MIT y pesos en formato PyTorch.

El modelo opera sobre el conjunto de datos público PTB-XL (PhysioNet, versión 1.0.3): 21.799 registros de 18.869 pacientes, de los que se filtra una cohorte final de 21.254 registros de 18.499 pacientes. Cada registro se representa como una matriz de 12 × 1000 muestras a 100 Hz en milivoltios, y la predicción combina la señal con la edad y el sexo del paciente. El mejor resultado del estudio, `cnn1d__crop`, alcanza un AUROC macro de test de 0,9412 con intervalo de confianza (0,9371–0,9456).

Su relevancia radica en el protocolo experimental: división libre de fuga a nivel de paciente con estratificación iterativa sobre 20 objetivos, cinco folds, selección de umbral out-of-fold, intervalos de confianza, registro de modelos con MLflow, estudio comparativo de cinco métodos de aumento de datos y una evaluación de IA explicable (saliency, Integrated Gradients y Grad-CAM con prueba de aleatorización de pesos y test de borrado). Todo ello lo convierte en una referencia reproducible para investigación en ECG, siempre con la advertencia explícita de que no es un dispositivo médico ni está validado clínicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No especificada en detalle; se comparan diez backbones de cinco familias (incluye al menos `cnn1d`). El mejor resultado es de `cnn1d__crop` |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No aplica; entrada fija de 12 derivaciones × 1000 muestras (100 Hz, 10 s) más edad y sexo |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en PyTorch sin cuantización documentada |
| Idiomas soportados | No disponible (tarea de series temporales, no de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (librería `pytorch` declarada; tamaño del repositorio 0,4 GB) |

## Arquitectura y entrenamiento

El proyecto entrena diez arquitecturas pertenecientes a cinco familias de modelos bajo un protocolo único, determinista y completamente trazado. La información disponible no detalla las capas internas de cada backbone; sí indica que la entrada es un ECG de 12 derivaciones muestreado a 100 Hz (1000 muestras por derivación) junto con la edad y el sexo del paciente, y que la salida es multi-etiqueta sobre cinco superclases diagnósticas. El estudio posterior compara cinco métodos de aumento de datos sobre la arquitectura `cnn1d` con pruebas bootstrap emparejadas a nivel de paciente; `cnn1d__crop` es el mejor de los 15 pipelines de entrenamiento (diez arquitecturas más cinco variantes de aumento).

El entrenamiento sigue cinco folds con selección de umbral out-of-fold, entrenamiento del modelo final, evaluación en test, intervalos de confianza y registro en MLflow. La partición es libre de fuga a nivel de paciente (cero grupos con fuga) y usa estratificación iterativa sobre 20 objetivos simultáneos: cinco superclases, nueve grupos de dispositivo, incertidumbre de etiqueta, cuatro grupos de edad y sexo. La cohorte final se reparte en un 20 % de test (4.250 registros, 3.699 pacientes) y cinco folds de desarrollo de aproximadamente el 16 % cada uno (~3.400 registros por fold). No se documenta en la información disponible el número de tokens (no aplica) ni si hubo RLHF o DPO (no aplica a esta modalidad).

## Capacidades

- Clasificación multi-etiqueta de ECG de 12 derivaciones en cinco superclases: `NORM` (normal), `MI` (infarto de miocardio), `STTC` (cambio ST/T), `CD` (trastorno de conducción) y `HYP` (hipertrofia).
- Incorporación de metadatos del paciente (edad y sexo) como entrada adicional junto a la señal.
- Modelado de señales a 100 Hz (1000 muestras por derivación) con ponderación de la probabilidad de etiqueta (subconjunto `certain` según probabilidad máxima por superclase).
- Múltiples alternativas de backbone dentro de cinco familias, comparadas bajo el mismo protocolo.
- Aumento de datos: cinco métodos evaluados sobre `cnn1d` con pruebas estadísticas emparejadas.
- IA explicable: saliency, Integrated Gradients y Grad-CAM, con prueba de aleatorización de pesos y test de borrado para verificar la fidelidad de las atribuciones.
- Trazabilidad experimental con MLflow y registro de modelos.
- No soporta tool calling, ni agentes, ni capacidades multimodales de texto o audio (la modalidad es exclusivamente señal ECG).

## Casos de uso

- Investigación en clasificación multi-etiqueta de ECG: reproducción del protocolo con `./run.sh prepare`, `./run.sh all` y `./run.sh augmentation cnn1d` para comparar arquitecturas bajo condiciones idénticas y evitar fuga a nivel de paciente.
- Estudio comparativo de arquitecturas: los diez backbones de cinco familias permiten analizar el compromiso entre precisión (AUROC macro) y coste computacional sobre el conjunto de test de 4.250 registros.
- Evaluación de técnicas de aumento de datos: los cinco métodos comparados sobre `cnn1d` con bootstrap emparejado por paciente sirven como referencia metodológica para diseñar aumentos en series temporales clínicas.
- Análisis de explicabilidad en ECG: las atribuciones por saliency, Integrated Gradients y Grad-CAM, validadas con aleatorización de pesos y test de borrado, pueden usarse para identificar qué segmentos temporales y derivaciones impulsan cada diagnóstico.
- Filtrado de conjuntos de datos clínicos: la partición estratificada sobre 20 objetivos (superclases, dispositivo, incertidumbre de etiqueta, edad y sexo) es reutilizable como referencia para construir particiones libre de fuga en otros estudios.
- Muestreo de la incertidumbre de etiquetas: la cohorte incluye el 30,2 % de registros con al menos una etiqueta incierta (probabilidad por debajo de 100), lo que permite reproducir análisis de sensibilidad frente a etiquetas dudosas.
- Auditoría de calidad de señal: los registros incluyen notas de ruido estático (15,0 %), deriva de línea base (7,4 %), latidos extra (8,8 %), ruido en ráfagas (2,7 %) y problemas de electrodos (0,1 %), utilizables como subconjuntos estratificados de evaluación.
- Formación y validación metodológica: el proyecto funciona como ejemplo completo de un pipeline de investigación con normalización, folds, umbrales out-of-fold, intervalos de confianza y registro en MLflow.

## Benchmarks y rendimiento

Los únicos datos de benchmark publicados en la información disponible son del estudio propio:

| Modelo / configuración | Métrica | Valor | Intervalo de confianza |
|---|---|---|---|
| `cnn1d__crop` (mejor de 15 pipelines) | AUROC macro en test | 0,9412 | 0,9371–0,9456 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de benchmarks de ECG ajenos al propio estudio (por ejemplo, comparativa con modelos publicados sobre PTB-XL). El proyecto declara que las métricas rastreadas son AUROC y F1, pero no se proporcionan valores de F1 ni el desglose por superclase.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los pesos ocupan 0,4 GB en el repositorio, pero no se documenta el tamaño exacto en parámetros ni los requisitos de memoria en tiempo de ejecución.
- GPU recomendadas: no disponibles. La entrada es pequeña (12 × 1000 muestras por registro) y la arquitectura es una red convolucional 1D (`cnn1d`), lo que sugiere que la inferencia se puede ejecutar en GPU de gama media o incluso en CPU, aunque no se especifican cifras.
- Cabeza en GPU de consumo: no confirmado; por el tamaño del repositorio (0,4 GB) es probable que sí quepa, pero no hay datos de consumo de VRAM publicados.
- Opciones de despliegue: no disponibles. El proyecto se organiza con scripts (`./run.sh prepare`, `./run.sh all`, `./run.sh augmentation cnn1d`) y trazabilidad con MLflow; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que en cualquier caso no son aplicables a un modelo de clasificación de series temporales.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay información suficiente en la fuente para comparar este modelo con alternativas publicadas sobre PTB-XL (por ejemplo, versiones de modelos de ECG 1D o transformers de señales). El propio proyecto compara internamente diez backbones de cinco familias y cinco métodos de aumento de datos, pero no ofrece una tabla frente a modelos externos.

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ptbxl-ecg-cardiac-condition-detection` (`cnn1d__crop`) | No disponible | 12 × 1000 muestras (100 Hz) + edad y sexo | AUROC macro 0,9412 (0,9371–0,9456) | MIT | Hugging Face |
| Alternativas externas sobre PTB-XL | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Uso exclusivamente investigador: la model card declara explícitamente que el proyecto no es un dispositivo médico, no ha sido validado clínicamente y no debe usarse para diagnóstico médico ni para decisiones de tratamiento.
- Riesgo de sobreajuste al conjunto PTB-XL: la evaluación se realiza únicamente sobre este dataset (versión 1.0.3, 100 Hz), con cohorte filtrada (mayores de 18 años y registros con al menos una superclase diagnóstica). No se documenta validación externa.
- Calidad de etiquetas: el 30,2 % de los registros tiene al menos una etiqueta incierta (probabilidad por debajo de 100); 37 registros combinan `NORM` con `MI`, `STTC` o `HYP`. Solo el 74,3 % de los registros fue validado por una persona.
- Sesgos del dataset: los datos provienen de un número limitado de dispositivos y sitios (se estratifica sobre nueve grupos de dispositivo), y la edad está recortada a 90 años en los registros anonimizados como 300. La distribución de superclases es desequilibrada (`HYP` solo el 12,4 %, frente al 44,3 % de `NORM`).
- Idiomas: no aplica; el modelo no procesa texto ni tiene capacidades multilingües.
- Interpretabilidad no equivalente a explicación clínica: las técnicas de IA explicable (saliency, Integrated Gradients, Grad-CAM) se validan con aleatorización de pesos y test de borrado, pero no sustituyen una justificación médica.
- Restricciones de licencia: la licencia MIT permite uso comercial del código y los pesos, pero la licencia del dataset PTB-XL es CC BY 4.0 y exige atribución; el uso clínico está expresamente desaconsejado por la model card.
- Ausencia de documentación de arquitectura: no se detalla la estructura de las diez arquitecturas, el número de parámetros ni los hiperparámetros de entrenamiento en la información disponible, lo que limita la reproducibilidad sin acceder al repositorio de código.
- Datos incompletos para despliegue: no hay cifras de VRAM, latencia ni throughput; cualquier integración en producción requeriría una medición propia.

## Enlaces

- Hugging Face: https://huggingface.co/yunussgultekiin/ptbxl-ecg-cardiac-condition-detection
- Dataset PTB-XL en PhysioNet: https://physionet.org/content/ptb-xl/1.0.3/
- DOI del dataset PTB-XL: https://doi.org/10.13026/kfzx-aw45
- Licencia MIT referenciada en la model card: https://huggingface.co/yunussgultekiin/ptbxl-ecg/blob/main/LICENSE
