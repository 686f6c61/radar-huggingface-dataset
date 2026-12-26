# yaseralabbasi1/smart-financial-sentiment-auditor-v1

## Resumen
El modelo `yaseralabbasi1/smart-financial-sentiment-auditor-v1` es un clasificador de sentimiento orientado a auditoría financiera desarrollado por el usuario de Hugging Face `yaseralabbasi1`. Se presenta como una "Smart Financial & Sentiment Auditor", un sistema que combina una red neuronal BiLSTM entrenada con Keras/TensorFlow para clasificar texto en cuatro niveles de sentimiento (`positive`, `neutral`, `negative`, `profane_toxic`) y un modelo de regresión Ridge sobre características TF-IDF para predecir el volumen de informes y el tiempo de respuesta asociado.

El problema que aborda es el análisis automatizado de comentarios, facturas, transacciones y quejas financieras o sociales en árabe e inglés, con una capa de mapeo hacia flujos contables y niveles de severidad. El interés práctico radica en su propuesta de pipeline mixto (deep learning para clasificación + regresión lineal para forecasting) y su semilla como clasificador ligero de sentimiento en contextos financieros, si bien las métricas reportadas (~60% de accuracy y ~59.6% de macro-F1) indican un modelo experimental de bajo rendimiento. El tamaño del repositorio es de 0.1 GB y no se especifican parámetros totales, longitud de contexto ni formato de pesos estándar.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | BiLSTM (red neuronal recurrente bidireccional) en Keras/TensorFlow + Ridge Regression lineal sobre TF-IDF |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a clasificador de texto por documento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (ar) e ingles (en) |
| Licencia | no disponible |
| Formato de pesos | `.keras` (bilstm_auditor.keras) y `.joblib` (bundle.joblib con TF-IDF, modelo lineal y mapeo) |

## Arquitectura y entrenamiento
El sistema integra tres componentes en un único pipeline: una BiLSTM para clasificación multiclase de sentimiento en cuatro etiquetas (`positive`, `neutral`, `negative`, `profane_toxic`), un modelo de regresión Ridge sobre vectores TF-IDF para predecir el tamaño esperado de las quejas y la velocidad de respuesta, y una capa de "mapeo de auditoría financiera" que asocia cada categoría a una ruta operativa y un grado de riesgo.

No se especifican los datos de entrenamiento (volumen de tokens, composición del dataset), ni si se empleó RLHF, DPO o algún mecanismo de ajuste fino adicional. Tampoco se declara el tokenizador ni el preprocesado aplicado al texto, más allá de la construcción de características TF-IDF para la parte lineal. El proyecto se distribuye con un script `code/auditor_pipeline.py` preparado para ejecutarse en Google Colab y un directorio `plots/` con curvas de pérdida y matrices de confusión, lo que sugiere un entrenamiento supervisado convencional con los propios datos del autor.

## Capacidades
- Clasificación de sentimiento en cuatro categorías: positivo, neutro, negativo y profano/tóxico.
- Análisis de textos financieros y sociales en árabe e inglés.
- Predicción de volumen de informes/quejas y velocidad de respuesta mediante regresión Ridge con TF-IDF.
- Mapeo automático de cada categoría a un flujo contable y nivel de severidad.
- Uso interactivo mediante HF Space (tag `interactive-space`).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio.
- No se documenta modo "thinking" ni etiquetas think.

## Casos de uso
- Triage de quejas financieras: el modelo clasifica cada mensaje en `neutral`, `negative` o `profane_toxic` para enrutar rápidamente casos críticos a auditoría humana, aprovechando la etiqueta de riesgo y la salida de regresión sobre velocidad de respuesta esperada.
- Monitorización de opinión sobre sucursales o productos: análisis en lote de comentarios de clientes en árabe e inglés para agregar métricas de sentimiento por sucursal o línea de negocio.
- Detección temprana de sospecha de fraude: la categoría `profane_toxic` actúa como señal asequible para priorizar revisión de transacciones o reclamaciones marcadas.
- Estimación de carga operativa: la componente de Ridge Regression sobre TF-IDF permite predecir volumen de informes y tiempos de respuesta de soporte para planificar turnos.
- Análisis de contenido social financiero: clasificación de menciones de marca o producto en redes sociales en árabe e inglés con un modelo ligero, adecuado para entornos con recursos limitados.
- Prototipado educativo o demostrativo: el pipeline Colab y el Space interactivo permiten mostrar de extremo a extremo un sistema de auditoría con clasificación y regresión, aunque los ~60% de accuracy lo hacen insuficiente para producción sin reentrenamiento.
- Filtrado de toxicidad en canales de atención financiera: el etiquetado `profane_toxic` permite moderar mensajes antes de pasarlos a un agente humano o a un LLM de mayor tamaño.

## Benchmarks y rendimiento
El autor reporta las siguientes métricas en la model card:

| Metrica | Valor |
|---|---|
| BiLSTM Accuracy | ~60,07% |
| Macro-F1 | ~59,59% |
| Regression MAE (log) | 0,5374 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. No hay comparación con modelos de referencia en la documentación proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el modelo es muy pequeño en tamaño de repo (0,1 GB) y probablemente de pocos millones de parámetros, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM debería ser suficiente; incluso CPU puede servir para inferencia en lote.
- Cabe en consumer GPU: sí, presumiblemente en GPUs básicas (GTX 1650, RTX 3050, RTX 4090, etc.), aunque los valores exactos no están documentados.
- Opciones de despliegue: Keras/TensorFlow para el BiLSTM y `joblib` para la parte TF-IDF+Ridge; el proyecto incluye un script de Colab y un Space de Hugging Face como demo. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yaseralabbasi1/smart-financial-sentiment-auditor-v1` | no disponible | no aplica | Accuracy ~60,07%, Macro-F1 ~59,59% | no disponible | Hugging Face, Space interactivo |
| Modelos de sentimiento financiero basados en Transformers (p. ej. FinBERT, AraBERT-sentiment) | 100M-500M aprox. | 512 tokens típicos | Superiores en general, aunque no se dispone de cifras exactas en esta búsqueda | Según cada modelo (MIT, Apache 2.0, etc.) | Hugging Face |
| Clasificadores clásicos (TF-IDF + regresión logística / SVM) | no disponible | no aplica | Comparables o superiores a ~60% en datasets bien construidos | Según implementación | Librerías estándar |

No se dispone de resultados de benchmarks cruzados en la información proporcionada, por lo que la comparativa se limita a características estructurales.

## Limitaciones y advertencias
- Rendimiento modesto: ~60% de accuracy y ~59,6% de macro-F1 son cifras bajas para clasificación de sentimiento en cuatro clases, insuficientes para producción sin reentrenamiento o validación exhaustiva.
- Licencia no especificada: no se indica licencia en la model card ni en los metadatos, lo que impide valorar el uso comercial y la redistribución.
- Idiomas limitados a árabe e inglés, sin evidencia de robustez en dialectos o registros informales.
- Sin documentación de datos de entrenamiento: no se conoce la composición del dataset, lo que dificulta evaluar sesgos y riesgo de sobreajuste.
- Riesgo de alucinación bajo (es un clasificador, no generativo), pero sí riesgo de falsos positivos/negativos en la categoría `profane_toxic` con implicaciones reputacionales o legales.
- No se especifican parámetros, contexto ni cuantizaciones; el modelo no está pensado para generación de texto ni para tareas de razonamiento o agentes.
- Posible sobreajuste al dominio específico del autor (comentarios y facturas en contextos concretos); sin pruebas de generalización fuera de ese dominio.
- No se documenta validación externa ni protocolo de evaluación, por lo que las métricas reportadas deben tomarse con cautela.

## Enlaces
- Hugging Face: https://huggingface.co/yaseralabbasi1/smart-financial-sentiment-auditor-v1
- Space interactivo: no disponible como URL separada (la model card menciona la etiqueta `interactive-space`, sin URL adicional)
- Paper, blog o repositorio adicional: no disponible en la información proporcionada
