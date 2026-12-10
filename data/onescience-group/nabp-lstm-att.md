# OneScience-Group/NABP-LSTM-Att

## Resumen

NABP-LSTM-Att es un modelo de clasificación binaria especializado en predecir si un nanobody (anticuerpo de dominio único de camélidos) se une a un antígeno concreto, utilizando únicamente información de secuencia. Lo desarrolla el grupo OneScience-Group y se distribuye con licencia MIT. Resuelve un problema clásico de biología computacional: el cribado de nanobodies requiere experimentos costosos (ELISA, SPR, cristalografía), y un predictor in silico permite priorizar candidatos antes de entrar en el laboratorio.

A diferencia de los modelos de lenguaje generativos, no es un transformer: se trata de una red neuronal recurrente bidireccional (BiLSTM) con convoluciones 1D y atención soft, implementada en TensorFlow/Keras y entrenada sobre el dataset SAbDab-nano. Codifica por separado la región CDR del nanobody (k-mers de tamaño 3, longitud de entrada 24) y la secuencia del antígeno (1-mers, longitud de entrada 2371), extrae características de interacción y emite una probabilidad de unión entre 0 y 1.

Es relevante en el contexto del descubrimiento de fármacos basados en nanobodies, donde el espacio de secuencias es enorme y los modelos ligeros y auditables como este ofrecen una alternativa práctica al cribado masivo. El repositorio incluye pesos preentrenados, vocabularios k-mer y características precalculadas, además de scripts de evaluación y reentrenamiento, con adaptación validada a aceleradores Hygon DCU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BiLSTM bidireccional con convoluciones 1D y atención soft (TensorFlow/Keras) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entradas fijas: CDR 24 posiciones (3-mers), antígeno 2371 posiciones (1-mers) |
| Tipos de cuantización | no disponible (pesos en formato nativo Keras .h5) |
| Idiomas soportados | en (etiqueta de idioma; el modelo opera sobre secuencias biológicas, no texto natural) |
| Licencia | MIT |
| Formato de pesos | Keras HDF5 (.h5); pesos oficiales en `weight/cdr_kmer3_ag_kmer1/Model99.h5` |
| Tarea | Clasificación binaria (unión / no unión) |
| Dataset de entrenamiento | SAbDab-nano |
| Framework | TensorFlow |
| Tamaño del repositorio | 0,9 GB |
| Hardware validado | Hygon DCU (BW DCU), ejecución en un solo dispositivo |

## Arquitectura y entrenamiento

La arquitectura es una red de dos ramas. La rama del nanobody recibe la secuencia CDR codificada como 3-mers con longitud de entrada 24; sus embeddings de secuencia se suman a embeddings posicionales/de índice antes de pasar por una capa convolucional 1D. La rama del antígeno procesa la secuencia codificada como 1-mers con longitud de entrada 2371 mediante su propia capa de embedding y convolución independiente. Las dos corrientes de características se concatenan y se agregan mediante una capa BiLSTM seguida de atención soft, y una capa de salida con activación sigmoide produce una única probabilidad de unión. El objetivo de entrenamiento es entropía cruzada binaria.

El entrenamiento por defecto se ejecuta durante 100 épocas sobre el conjunto de entrenamiento completo, con evaluación sobre validación y checkpoints en `output/checkpoints/`. El paquete de Hugging Face incluye las características precalculadas, los vocabularios k-mer y los pesos preentrenados oficiales, de modo que no es necesario descargar datasets adicionales para el flujo por defecto. Para reconstruir el dataset desde los datos originales de SAbDab-nano se requieren herramientas externas como CD-HIT y Clustal Omega. No se detalla en la información disponible el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF/DPO (no aplicables en este dominio).

## Capacidades

- Predicción de unión nanobody-antígeno a partir de secuencia, con salida de probabilidad entre 0 y 1.
- Codificación separada de la región CDR del nanobody y de la secuencia del antígeno.
- Extracción de características de interacción mediante convolución 1D, BiLSTM y atención soft.
- Evaluación sobre el conjunto de test oficial con métricas AUROC y AUPR.
- Reentrenamiento desde pesos inicializados aleatoriamente usando los conjuntos de entrenamiento y validación precalculados.
- Validación de compatibilidad con aceleradores DCU: inferencia, retropropagación, actualización de parámetros y colocación de dispositivos.
- Soporte de datos personalizados, previa conversión de secuencias a objetos de características CDR y antígeno compatibles con el formato pickle del dataset oficial.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión, audio).

## Casos de uso

- Cribado virtual de nanobodies: dada una biblioteca de secuencias CDR y un antígeno diana, el modelo puntúa cada par y permite priorizar los candidatos con mayor probabilidad de unión antes de validar experimentalmente, reduciendo el coste de ELISA o SPR.
- Priorización en pipelines de descubrimiento de fármacos: integrado como filtro previo en un flujo que combine generación de secuencias y selección, descarta pares con baja probabilidad y concentra los recursos en los más prometedores.
- Evaluación reproducible de referencia: los scripts de evaluación permiten reproducir AUROC y AUPR sobre el test oficial, útil para comparar variantes del modelo o nuevos conjuntos de datos con una línea base publicada.
- Reentrenamiento con datos propios: equipos con datos internos de unión nanobody-antígeno pueden reentrenar desde cero usando los scripts y el formato de características documentado, adaptando el predictor a sus dianas de interés.
- Validación de infraestructura DCU: el repositorio incluye scripts de verificación mínima de inferencia y entrenamiento, útiles para comprobar el correcto funcionamiento de aceleradores Hygon en cargas de trabajo de biología computacional.
- Análisis de sensibilidad de secuencias: modificando la CDR o el antígeno de entrada y recalculando la probabilidad, se pueden explorar de forma aproximada qué regiones contribuyen a la predicción de unión.
- Docencia y prototipado en bioinformática: modelo ligero con dependencias acotadas y pesos incluidos, adecuado para demostrar flujos completos de predicción biológica sin infraestructura de GPU de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que el script `evaluate_test_set.py` reporta AUROC, AUPR, tiempo de ejecución y throughput sobre el conjunto de test oficial, pero no incluye los valores numéricos obtenidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es de tamaño reducido (repositorio de 0,9 GB, que incluye pesos, características y vocabularios), por lo que se espera que quepa en GPU de consumo, aunque no se confirma en la información disponible.
- GPU recomendadas: entorno Hygon DCU (validado en BW DCU) según la documentación oficial; no se especifican modelos NVIDIA concretos.
- GPU de consumo: no confirmado; por el tamaño del modelo es plausible, pero no hay datos publicados.
- Despliegue: ejecución mediante scripts de TensorFlow/Keras incluidos en el repositorio (`evaluate_test_set.py`, `train.py`, `train_one_epoch.py`, `verify_minimal_inference.py`, `verify_minimal_training.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Entorno: Python 3.11, paquete `onescience[bio-dcu]`, DTK 26.04 y TensorFlow actualizado.
- Latencia y throughput: no disponibles; el script de evaluación los mide y reporta, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de NABP-LSTM-Att ni de alternativas comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A modo orientativo de categoría:

| Modelo | Enfoque | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| NABP-LSTM-Att | BiLSTM + CNN + atención soft | CDR (3-mers) + antígeno (1-mers) | MIT | Hugging Face, pesos y scripts incluidos |
| Predictores de unión basados en transformers proteicos | Modelos de lenguaje proteicos fine-tuneados | Secuencias completas | variable | no disponible en la información |
| Herramientas clásicas de docking molecular | Simulación física | Estructuras 3D | variable | requieren estructura experimental |

## Limitaciones y advertencias

- Modelo de propósito muy específico: solo predice unión nanobody-antígeno; no es un modelo de lenguaje general ni admite otras tareas.
- Entradas de longitud fija (CDR de 24 posiciones en 3-mers, antígeno de 2371 posiciones en 1-mers); secuencias fuera de ese rango requieren un preprocesado específico y pueden degradar la predicción.
- Requiere convertir datos personalizados al formato pickle de características del dataset oficial; no acepta secuencias en bruto directamente.
- Riesgo de falsos positivos y negativos inherente a un clasificador binario entrenado sobre SAbDab-nano; las predicciones deben validarse experimentalmente antes de cualquier aplicación biomédica.
- Posible sesgo hacia la distribución de secuencias y dianas presentes en SAbDab-nano; el rendimiento en antígenos poco representados no está documentado.
- La reconstrucción del dataset desde los datos originales exige herramientas externas (CD-HIT, Clustal Omega) y no está automatizada por completo.
- Licencia MIT: permite uso comercial y modificación, pero se recomienda citar el artículo asociado y el proyecto original.
- La adaptación está validada en Hygon DCU; el comportamiento en otras plataformas no se detalla en la información disponible.
- No se publican métricas de rendimiento ni cifras de latencia, lo que dificulta estimar su viabilidad en producción sin ejecutar la evaluación incluida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/NABP-LSTM-Att
- Artículo: https://doi.org/10.1016/j.compbiolchem.2025.108490
- Proyecto original: https://github.com/FMoonlightS/NABP-LSTM-Att
- Repositorio OneScience (GitHub): https://github.com/onescience-ai/OneScience
- Repositorio de skills OneScience (GitHub): https://github.com/onescience-ai/oneskills
- Repositorio OneScience (Gitee): https://gitee.com/onescience-ai/onescience
- Repositorio de skills OneScience (Gitee): https://gitee.com/onescience-ai/oneskills
- Entorno OneCode para AI4S: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
