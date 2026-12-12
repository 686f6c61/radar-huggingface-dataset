# phelipescript/ddsd-ptbr-tfidf

## Resumen

`phelipescript/ddsd-ptbr-tfidf` no es un modelo de lenguaje neuronal, sino un par de clasificadores de texto clásicos basados en TF-IDF con regresión logística y SVM lineal calibrado, publicados como parte de un trabajo de fin de grado (TCC) sobre detección de habla dirigida al dispositivo (DDSD) en portugués brasileño. La tarea consiste en decidir, a partir de la transcripción de un enunciado, si este se dirigió al ordenador (DD) o no (NDD), lo que resulta útil como filtro de activación en asistentes de voz.

El paquete contiene dos artefactos serializados en formato joblib: un `LogisticRegression` con C=10 y un `CalibratedClassifierCV` sobre SVM lineal con C=1. Ambos comparten un vectorizador TF-IDF de palabras de 1 a 3-gramas con 50.000 términos, `tf` sublineal y normalización L2. Cada fichero almacena un diccionario con `vectorizer`, `model`, `threshold` y `kind`, además de los parámetros completos en ficheros JSON adjuntos.

La relevancia actual es doble: por un lado, ofrece una línea base extremadamente ligera (apta para CPU y despliegue en tiempo real) frente a alternativas neuronales como BERTimbau; por otro, documenta un protocolo de evaluación honesto con umbrales congelados y pruebas sobre voces reales y sintéticas. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF de palabras (1 a 3-gramas, 50.000 términos, `tf` sublineal, normalización L2) + regresión logística o SVM lineal calibrado |
| Parametros totales | no disponible (modelo lineal; el número de coeficientes depende del vocabulario y las clases) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto; procesa un enunciado por vez) |
| Tipos de cuantizacion | no aplica (no hay pesos neuronales; serialización joblib) |
| Idiomas soportados | portugués brasileño (pt) |
| Licencia | MIT |
| Formato de pesos | joblib (pickle de scikit-learn); parámetros también en JSON |
| Librería | scikit-learn 1.9.1 |
| Pipeline | text-classification |
| Dataset de entrenamiento | `phelipescript/ddsd-ptbr-corpus`, configuración `com_correcao` |
| Umbral de decisión | 0,48 (regresión logística) y 0,46 (SVM) |
| Métricas declaradas | accuracy, F1, ROC-AUC |

## Arquitectura y entrenamiento

El modelo no emplea una arquitectura neuronal: se trata de un pipeline clásico de procesamiento de lenguaje natural compuesto por un vectorizador TF-IDF y un clasificador lineal. El vectorizador genera 50.000 términos a partir de n-gramas de palabras de orden 1 a 3, aplica una función de frecuencia de término sublineal y normaliza los vectores con norma L2. Sobre esa representación se entrena, por un lado, una regresión logística con C=10 y, por otro, un SVM lineal con probabilidades calibradas mediante `CalibratedClassifierCV` con C=1.

El hiperparámetro C de cada estimador se seleccionó mediante búsqueda en rejilla con validación cruzada de 5 particiones sobre el conjunto de entrenamiento del corpus `phelipescript/ddsd-ptbr-corpus` en su configuración `com_correcao` (corrección de longitud). El corpus es 100 % sintético: las frases fueron generadas por LLMs, lo que constituye una limitación explícita reconocida por el autor. El preprocesado de entrada incluye eliminación de acentos (normalización NFKD), conversión a minúsculas y sustitución de signos de puntuación y símbolos por espacios, seguido de colapso de espacios en blanco. Los umbrales de decisión (0,48 y 0,46) se congelaron a partir de la validación.

## Capacidades

- Clasificación binaria de enunciados transcritos en portugués brasileño: dirigido al dispositivo (DD) o no dirigido (NDD).
- Salida de probabilidad calibrada (`predict_proba`), lo que permite ajustar el punto de operación según el umbral almacenado.
- Dos variantes intercambiables: regresión logística y SVM lineal calibrado, con rendimiento muy similar.
- Diseñado para integrarse como clasificador en un sistema en tiempo real de asistente de voz, sustituyendo a un modelo neuronal tipo BERTimbau.
- Inferencia en CPU con latencia muy baja, apta para pipelines de audio en streaming.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento. Es exclusivamente un clasificador de texto.
- Capacidad multilingüe limitada al portugués; no se ha entrenado ni evaluado en otros idiomas.

## Casos de uso

- Filtro de activación en asistentes de voz: el clasificador recibe la transcripción generada por un ASR (por ejemplo, Whisper large-v3-turbo) y decide si el enunciado iba dirigido al sistema, reduciendo falsas activaciones antes de invocar comandos o servicios.
- Detección de falsas activaciones en producción: con umbrales congelados y tasas de falsos positivos documentadas (5,6–6,8 % sobre transcripciones conversacionales reales), permite estimar y controlar el coste de activaciones no deseadas en un despliegue.
- Línea base para experimentación académica: sirve como referencia rápida y reproducible frente a modelos neuronales como BERTimbau, con métricas y protocolo de evaluación explícitos en la model card.
- Prototipado de bajo coste: al ejecutarse en CPU y ocupar un repositorio de 0,0 GB, permite validar un pipeline completo de voz a texto más clasificación sin infraestructura GPU.
- Segmentación de transcripciones de conversaciones: aplicado a corpus como CORAA, NURC-SP o TAGARELA, ayuda a marcar qué fragmentos podrían corresponder a interacciones con un dispositivo, aunque con la advertencia de que en esos corpus todas las frases son NDD.
- Evaluación comparativa de ASR más clasificador: el sistema completo documentado (detector de voz, Whisper large-v3-turbo y clasificador) permite medir el impacto del clasificador en pedidos atendidos y falsas activaciones sobre voz real y sintética.
- Investigación en DDSD para portugués brasileño: el paquete y el corpus asociado facilitan reproducir y extender experimentos en una lengua con pocos recursos específicos para esta tarea.

## Benchmarks y rendimiento

Test interno sobre 11.616 frases sintéticas del conjunto `com_correcao` (mitad DD, mitad NDD), evaluadas una sola vez con el umbral congelado:

| Metrica | Regresion logistica | SVM |
|---|---|---|
| Exactitud | 96,09 % | 96,15 % |
| F1 macro | 0,9609 | 0,9615 |
| ROC-AUC | 0,9913 | 0,9906 |
| EER | 3,93 % | 4,01 % |

Transcripciones de conversaciones reales (todas NDD, por lo que toda activación es un falso positivo):

| Corpus | Frases | Regresion logistica | SVM |
|---|---|---|---|
| CORAA | 1.000 | 6,3 % | 6,8 % |
| NURC-SP | 1.000 | 6,3 % | 6,6 % |
| TAGARELA | 912 | 5,6 % | 6,4 % |
| Total | 2.912 | 6,1 % | 6,6 % |

Sistema completo (audio, detector de voz, Whisper large-v3-turbo y clasificador):

| Conjunto | Etiqueta | Regresion logistica | SVM |
|---|---|---|---|
| Voz real | pedidos atendidos (DD) | 87,5 % (70 de 80) | 87,5 % (70 de 80) |
| Voz real | falsas activaciones (NDD) | 5,8 % (6 de 104) | 8,7 % (9 de 104) |
| Voz sintetica | pedidos atendidos (DD) | 93,2 % (345 de 370) | 94,3 % (349 de 370) |
| Voz sintetica | falsas activaciones (NDD) | 4,1 % (15 de 370) | 5,1 % (19 de 370) |
| Audio de corpus publicos | falsas activaciones (NDD) | 8,5 % (51 de 600) | 8,7 % (52 de 600) |

Validación cruzada de 5 particiones en entrenamiento: F1 macro de 0,9585 para regresión logística y 0,9608 para SVM.

## Requisitos de hardware

- VRAM estimada: no aplica; la inferencia se ejecuta en CPU. El repositorio ocupa 0,0 GB.
- GPU recomendadas: ninguna necesaria. Cualquier CPU moderna es suficiente para el volumen de inferencia típico de un asistente de voz.
- Cabe en cualquier equipo de consumo: no requiere GPU de consumo ni aceleradores.
- Opciones de despliegue: carga directa con `joblib` y scikit-learn 1.9.1; integración en servicios Python, contenedores ligeros o funciones serverless.
- Latencia y throughput: no se publican cifras concretas en la información disponible; por la naturaleza del modelo (vectorización TF-IDF y clasificador lineal) se espera una latencia del orden de milisegundos por enunciado, aunque este dato no está documentado.
- Requisito crítico: usar scikit-learn 1.9.1, ya que otras versiones pueden no abrir el fichero o alterar el resultado. El autor ejecutó el ejemplo con Python 3.13, joblib 1.6.0 y huggingface_hub 2.2.0.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento DDSD pt-BR | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| phelipescript/ddsd-ptbr-tfidf (RL) | TF-IDF + regresión logística | no disponible (lineal) | no aplica | F1 macro 0,9609 en test sintético; 6,1 % de falsos positivos en conversación real | MIT | Hugging Face, joblib |
| phelipescript/ddsd-ptbr-tfidf (SVM) | TF-IDF + SVM calibrado | no disponible (lineal) | no aplica | F1 macro 0,9615 en test sintético; 6,6 % de falsos positivos en conversación real | MIT | Hugging Face, joblib |
| BERTimbau | Transformer encoder | no disponible en esta información | no disponible en esta información | No disponible en esta información; el autor lo menciona como clasificador alternativo del sistema | no disponible en esta información | Hugging Face |
| Whisper large-v3-turbo | ASR (no clasificador) | no disponible en esta información | no disponible en esta información | No comparable directamente; se usa como etapa previa de transcripción en el sistema del TCC | no disponible en esta información | Hugging Face |

La comparación con BERTimbau y Whisper es contextual: el primero se propone como alternativa neuronal para la misma tarea de clasificación, y el segundo es el componente ASR del sistema completo, no un competidor directo. No se dispone de cifras de BERTimbau en esta tarea dentro de la información proporcionada.

## Limitaciones y advertencias

- Corpus 100 % sintético: las frases de entrenamiento fueron generadas por LLMs y presentan su estilo, distinto de la habla espontánea transcrita. Esto puede producir un sesgo de dominio y degradar el rendimiento sobre conversación real.
- Riesgo de falsos positivos en conversación espontánea: entre el 5,6 % y el 6,8 % de las frases NDD de CORAA, NURC-SP y TAGARELA se clasifican como DD, según el modelo.
- Dependencia estricta de la versión de scikit-learn (1.9.1): otras versiones pueden no cargar el fichero o cambiar los resultados.
- Riesgo de seguridad: los ficheros `.joblib` son pickles y cargarlos ejecuta código. Solo deben cargarse desde el repositorio oficial o fuentes de confianza.
- Normalización obligatoria: es necesario replicar exactamente la función `normalizar` del ejemplo (sin acentos, minúsculas, puntuación y símbolos como espacios) para obtener resultados válidos.
- Umbrales específicos: la decisión debe hacerse con el umbral almacenado en cada fichero (0,48 y 0,46); usar otro punto de corte invalida las métricas publicadas.
- Idioma único: solo portugués brasileño; no hay evidencia de funcionamiento en otras variedades del portugués ni en otros idiomas.
- Alcance limitado: no es un modelo generativo ni un asistente; solo clasifica texto transcrito. No procesa audio directamente.
- Sin datos de sesgos demográficos ni de robustez ante ruido acústico más allá de los escenarios descritos (voz real en sala quieta, ruido de fondo, iPhone y ~2 m).
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del corpus asociado y de los corpus externos utilizados en la evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/phelipescript/ddsd-ptbr-tfidf
- Corpus de entrenamiento: https://huggingface.co/datasets/phelipescript/ddsd-ptbr-corpus
- Repositorio del autor en Hugging Face: https://huggingface.co/phelipescript
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código o demos adicionales.
