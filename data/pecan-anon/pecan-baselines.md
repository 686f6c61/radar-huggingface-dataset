# pecan-anon/pecan-baselines

## Resumen

PECAN baselines es un repositorio de artefactos que contiene una familia de clasificadores de identificación de lenguaje de programación (programming language identification) reentrenados desde cero sobre el benchmark PECAN. Lo publica el usuario anónimo pecan-anon y no se trata de un modelo generativo de lenguaje, sino de un conjunto de modelos discriminativos clásicos (Guesslang, SCC con Naive Bayes y SCC++ con Random Forest y XGBoost) cuyo objetivo es servir de línea base reproducible frente a los codificadores neuronales del benchmark PECAN.

El problema que resuelve es la clasificación de fragmentos de código entre 319 lenguajes de programación. Todos los modelos se entrenaron sobre los mismos 28.623.869 fragmentos de entrenamiento de PECAN y se evaluaron sobre el split de test oficial completo (9.179.661 fragmentos, 319 lenguajes). Ninguno de los modelos originales de los autores de Guesslang, SCC o SCC++ se reutiliza: se reimplementan y reentrenan con los datos de PECAN.

Su relevancia actual es metodológica: ofrece cifras de referencia (accuracy, Macro-F1, Top-5, Pop-20 y latencia por fragmento) para comparar arquitecturas neuronales contra baselines clásicos bajo un protocolo idéntico. El repositorio ocupa 40,5 GB, usa TF-Keras y joblib como librerías, y se distribuye con licencia MIT. No es un modelo de chat ni de generación: no tiene ventana de contexto en el sentido habitual de los LLM ni pesos en safetensors o GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos discriminativos clásicos: Guesslang (DNN-linear sobre n-gramas de tokens), SCC (TF-IDF con hashing + Naive Bayes multinomial), SCC++ (TF-IDF + Random Forest y XGBoost) |
| Parametros totales | No disponible (no se publica recuento de parámetros; el artefacto mayor es el Random Forest de 38,6 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (clasificador por fragmento, no modelo autorregresivo) |
| Tipos de cuantizacion | No disponible (no se distribuyen pesos cuantizados) |
| Idiomas soportados | No aplica a lenguajes naturales; clasifica 319 lenguajes de programación |
| Licencia | MIT |
| Formato de pesos | TensorFlow SavedModel (`saved_model.pb`, `variables/`, `languages.json`) para Guesslang; `model.joblib` (scikit-learn), `idf.npy`, `labels.json`, `manifest.json` para SCC; `model_rf.joblib` y `model_xgboost.json` para SCC++ |

## Arquitectura y entrenamiento

Guesslang retenido conserva la arquitectura original (clasificador DNN-linear combinado sobre n-gramas de tokens, commit upstream 42ec637 de la rama v2.2.x) y solo se modificó para ampliar el conjunto de etiquetas de 54 a 319 lenguajes y modernizar la API de TensorFlow, sin cambios de hiperparámetros. Se entrenó con batch size 100 durante 286.000 pasos (aproximadamente una época sobre los 28,6 millones de fragmentos).

SCC usa un `HashingVectorizer` con 2^18 = 262.144 buckets (analizador de palabras, minúsculas, recuentos no negativos), seguido de ponderación IDF y normalización L2, y alimenta un Naive Bayes multinomial con suavizado alpha = 0,1. La anchura de hash se barrió de 2^15 a 2^22 sobre 50.000 fragmentos de validación. SCC++ comparte un vocabulario TF-IDF de los 10.000 términos más frecuentes y entrena dos modelos: un Random Forest de 100 árboles con profundidad máxima 550 y hasta 2.000.000 de hojas por árbol, y un XGBoost de 300 rondas con profundidad 10, learning rate 0,1 y subsample de filas 0,8. En todos los casos se entrenó una sola vez con semilla 42. La innovación destacable no es arquitectónica sino de protocolo: reentrenamiento completo sobre el mismo corpus y evaluación sobre el test oficial íntegro, con `manifest.json` por carpeta registrando hiperparámetros, versiones de librería, recuentos de filas y accuracy de validación.

## Capacidades

- Identificación del lenguaje de programación de un fragmento de código entre 319 lenguajes.
- Clasificación multietiqueta con salida de probabilidades y ranking (permite calcular Top-5 y Pop-20).
- Evaluación desagregada por popularidad del lenguaje (Head, Torso, Tail), útil para medir el rendimiento en lenguajes poco representados.
- Inferencia de muy baja latencia: 0,02 ms por fragmento en SCC, 0,04-0,05 ms en SCC++, 1,72 ms en Guesslang.
- Reproducibilidad completa mediante manifiestos y scripts de entrenamiento y scoring en el repositorio de artefactos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües de lenguaje natural.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Enrutamiento de ficheros en pipelines de análisis estático: clasificar cada fragmento o fichero entrante para seleccionar el linter, el parser o el analizador SAST adecuado, usando SCC++ por su latencia de 0,04 ms por fragmento.
- Etiquetado masivo de corpus de código: procesar millones de fragmentos de un repositorio o de un crawler con el modelo Naive Bayes (0,02 ms por fragmento) para construir índices por lenguaje antes de un análisis más costoso.
- Detección de lenguaje en editores y plataformas de revisión: Guesslang retenido ofrece la mayor accuracy (0,880) y un Top-5 de 0,948, adecuado cuando prima la precisión sobre la latencia.
- Investigación en clasificación de código: servir de línea base reproducible frente a codificadores neuronales del benchmark PECAN, con cifras oficiales de accuracy y Macro-F1 sobre 319 lenguajes.
- Monitorización de diversidad lingüística en plataformas de código: los cortes Head/Torso/Tail permiten detectar sesgos de cobertura hacia lenguajes populares y ajustar políticas de soporte.
- Filtrado previo en pipelines de LLM: descartar o separar fragmentos por lenguaje antes de enviarlos a un modelo generativo, reduciendo coste y evitando prompts mal formados.
- Auditoría de datasets: verificar la composición por lenguaje de un corpus antes de entrenar un modelo propio, comparando la distribución observada con la del benchmark PECAN.

## Benchmarks y rendimiento

Resultados sobre el split de test oficial de PECAN (9.179.661 fragmentos, 319 lenguajes):

| Modelo | Accuracy | Macro-F1 | Top-5 | Pop-20 | Head | Torso | Tail | ms / fragmento |
|---|---|---|---|---|---|---|---|---|
| Guesslang (reentrenado) | 0,880 | 0,803 | 0,948 | 0,736 | 0,914 | 0,780 | 0,735 | 1,72 |
| SCC++ Random Forest | 0,812 | 0,753 | 0,902 | 0,656 | 0,850 | 0,703 | 0,639 | 0,04 |
| SCC++ XGBoost | 0,805 | 0,746 | 0,899 | 0,635 | 0,839 | 0,700 | 0,668 | 0,05 |
| SCC (Naive Bayes, corregido) | 0,785 | 0,736 | 0,890 | 0,590 | 0,822 | 0,669 | 0,653 | 0,02 |
| SCC (Naive Bayes, tal cual) | 0,777 | 0,734 | 0,883 | 0,545 | 0,813 | 0,656 | 0,657 | 0,02 |

El Macro-F1 se promedia sobre las 319 etiquetas. Accuracy de validación declarada: 0,836 (SCC corregido), 0,834 (SCC tal cual), 0,845 (Random Forest) y 0,836 (XGBoost).

## Requisitos de hardware

- Guesslang: requiere TensorFlow/Keras para cargar el SavedModel; no se especifica VRAM ni requisitos de GPU en la información disponible.
- SCC: carga `model.joblib` con scikit-learn y `idf.npy`; el artefacto es ligero y puede ejecutarse en CPU.
- SCC++ Random Forest: el fichero `model_rf.joblib` ocupa 38,6 GB, por lo que necesita RAM abundante (o swap) para cargarlo; no se indica VRAM.
- SCC++ XGBoost: `model_xgboost.json` ocupa 1,4 GB, manejable en una máquina de escritorio.
- No cabe en GPU de consumo en el caso del Random Forest por tamaño de artefacto; no se publican requisitos de GPU recomendadas.
- Opciones de despliegue: carga directa con TensorFlow, scikit-learn y XGBoost según el artefacto; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida: 1,72 ms (Guesslang), 0,04 ms (RF), 0,05 ms (XGBoost) y 0,02 ms (Naive Bayes) por fragmento. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Enfoque | Accuracy (test PECAN) | Macro-F1 | Latencia | Licencia |
|---|---|---|---|---|---|
| Guesslang (reentrenado) | DNN sobre n-gramas | 0,880 | 0,803 | 1,72 ms | MIT |
| SCC++ Random Forest | TF-IDF + RF | 0,812 | 0,753 | 0,04 ms | MIT |
| SCC (corregido) | TF-IDF + Naive Bayes | 0,785 | 0,736 | 0,02 ms | MIT |

No se dispone de datos de los codificadores neuronales de PECAN en la información proporcionada, por lo que no se incluye comparación directa con ellos.

## Limitaciones y advertencias

- Son líneas base reentrenadas, no los modelos originales publicados por los autores de Guesslang, SCC y SCC++.
- SCC usa características hasheadas en lugar del vocabulario exacto de la referencia, lo que introduce colisiones y difiere del setup publicado.
- SCC++ limita la capacidad de los árboles (profundidad 550 y 2.000.000 de hojas en RF; profundidad 10 en XGBoost) en lugar de submuestrear datos, por lo que no reproduce exactamente la rejilla original.
- Cada modelo se entrenó una sola vez con semilla 42; no hay estimación de varianza entre semillas.
- El repositorio ocupa 40,5 GB y el Random Forest de 38,6 GB puede ser inviable en entornos con RAM limitada.
- No es un modelo generativo: no admite prompts, tool calling ni razonamiento; su uso está acotado a clasificación de fragmentos.
- No se declaran idiomas naturales soportados; la ficha de Hugging Face no incluye la etiqueta de idiomas.
- No se publican sesgos conocidos ni evaluación de robustez frente a código ofuscado o minificado.
- Licencia MIT permite uso comercial, pero conviene citar el benchmark PECAN y los trabajos originales de SCC y SCC++.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pecan-anon/pecan-baselines
- Artefacto con scripts de entrenamiento, manifiestos y scoring: https://anonymous.4open.science/r/pecan-benchmark
- Dataset PECAN: https://huggingface.co/datasets/pecan-anon/pecan-anon
