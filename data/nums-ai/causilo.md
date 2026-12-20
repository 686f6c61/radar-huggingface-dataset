# nums-ai/causilo

## Resumen

Causilo es un modelo fundacional para datos tabulares desarrollado por Nums AI Inc., disenado para resolver tareas de clasificacion y regresion sobre conjuntos de datos estructurados. A diferencia de los modelos de lenguaje, Causilo se integra mediante una interfaz compatible con scikit-learn (`CausiloClassifier` y `CausiloRegressor`), lo que facilita su adopcion en flujos de trabajo de ciencia de datos existentes sin requerir infraestructura de inferencia especifica de LLM.

El modelo se distribuye como un repositorio de 0,3 GB con dos checkpoints en formato safetensors: uno para clasificacion y otro para regresion. Requiere Python 3.10-3.12 y PyTorch 2.13+, y la primera llamada a `fit` descarga y cachea automaticamente el checkpoint. La libreria `causilo` esta publicada bajo licencia Apache-2.0, mientras que los pesos del modelo se rigen por la Causilo License v1.0, que restringe el uso comercial y los servicios alojados o SaaS sin una licencia separada.

El modelo es relevante en el contexto actual de modelos fundacionales para datos tabulares, una categoria emergente que busca aplicar el paradigma de preentrenamiento y transferencia a problemas de clasificacion y regresion sobre tablas, compitiendo con enfoques como TabPFN o XGBoost/LightGBM en escenarios de pocos datos. Existe una version posterior, Causilo 1.5, publicada bajo el mismo identificador de autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional tabular; se desconoce si es transformer, SSM o hibrido) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de ventana de tokens; el modelo opera sobre filas y columnas de tablas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Causilo License v1.0 (pesos); Apache-2.0 (codigo Python y wheel) |
| Formato de pesos | safetensors (`classifier/model.safetensors` y `regressor/model.safetensors`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Se trata de un modelo fundacional tabular preentrenado que soporta clasificacion y regresion, con dos checkpoints separados en el repositorio (`classifier` y `regressor`). El informe tecnico esta disponible en arXiv (2609.22866), pero los detalles de arquitectura, numero de parametros, volumen de datos de entrenamiento, composicion del dataset y si se emplearon tecnicas de ajuste como RLHF o DPO no se especifican en la model card.

La interfaz de uso sigue el patron de scikit-learn: `fit`, `predict` y `predict_proba`, lo que sugiere que el modelo aprende representaciones a partir de las columnas de entrada y produce predicciones o probabilidades segun la tarea. No se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal en la informacion proporcionada.

## Capacidades

- Clasificacion tabular: el modelo `CausiloClassifier` expone `fit`, `predict` y `predict_proba` sobre datos estructurados en formato de matriz (X, y).
- Regresion tabular: el modelo `CausiloRegressor` expone `fit` y `predict` para variables objetivo continuas.
- Integracion con scikit-learn: la API es compatible con el ecosistema scikit-learn, lo que permite encadenarlo en pipelines existentes.
- Descarga automatica de checkpoints: la primera llamada a `fit` descarga y cachea el checkpoint, simplificando el despliegue.
- Soporte de competiciones: la licencia permite explicitamente la participacion en competiciones publicas de ciencia de datos o machine learning, incluidas las que tienen premios.
- Capacidades multilingues: no disponibles (no aplica a modelos tabulares en el sentido de idiomas naturales).
- Tool calling, agentes y razonamiento multi-paso: no disponibles; no es un modelo de lenguaje.

## Casos de uso

- Clasificacion de riesgo crediticio o scoring financiero: el modelo `CausiloClassifier` puede entrenarse con `fit(X_train, y_train)` sobre variables tabulares de solicitudes de credito y producir probabilidades con `predict_proba`, adecuado para entornos donde se dispone de pocos datos etiquetados y se busca un modelo fundacional que generalice sin ingenieria de caracteristicas extensa.
- Prediccion de abandono de clientes (churn): el clasificador puede aplicarse a tablas de comportamiento de usuarios con columnas como uso, antiguedad y facturacion, generando probabilidades de abandono para priorizar acciones de retencion.
- Estimacion de precios o demanda en regresion: el `CausiloRegressor` permite predecir variables continuas como precios de vivienda, demanda de producto o tiempos de entrega a partir de tablas historicas, integrándose en pipelines de scikit-learn.
- Investigacion academica y competiciones de Kaggle: la licencia permite el uso en competiciones publicas con premios y la redistribucion gratuita para investigacion, lo que lo hace adecuado para experimentacion academica sobre modelos fundacionales tabulares.
- Prototipado rapido en ciencia de datos: al seguir la interfaz de scikit-learn, un analista puede sustituir un `RandomForestClassifier` o `XGBClassifier` por `CausiloClassifier` con cambios minimos en el codigo, evaluando si el modelo fundacional mejora el baseline.
- Evaluacion comparativa de modelos tabulares: investigadores pueden usar Causilo como referencia en estudios comparativos frente a gradient boosting (XGBoost, LightGBM) y otros modelos fundacionales tabulares, aprovechando la disponibilidad de checkpoints separados para clasificacion y regresion.
- Clasificacion de documentos o registros estructurados en entornos de investigacion: en proyectos no comerciales, el modelo puede aplicarse a tablas de registros administrativos o clinicos anonimizados para tareas de clasificacion, siempre que se cumpla la licencia no comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la seccion de benchmarks del repositorio de codigo (https://github.com/nums-ai/causilo#benchmarks) y al informe tecnico en arXiv, pero no se incluyen cifras concretas en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,3 GB, lo que sugiere que los checkpoints son ligeros y podrian caber en GPU de consumo, pero no se confirma el pico de memoria en inferencia.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: probablemente si, dado el tamano del repositorio (0,3 GB), pero no se especifica en la informacion disponible.
- Opciones de despliegue: la libreria `causilo` (instalable con `pip install causilo`) sobre Python 3.10-3.12 y PyTorch 2.13+. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de Causilo en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa. Como referencia cualitativa de la categoria de modelos fundacionales tabulares, se podrian considerar alternativas como TabPFN, pero no se dispone de datos comparativos verificados en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Causilo | no disponible | no aplica (tabular) | no disponible | Causilo License v1.0 (no comercial) | Hugging Face (nums-ai/causilo) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia restrictiva: los pesos se distribuyen bajo Causilo License v1.0. El uso comercial o en produccion, asi como los servicios alojados, gestionados, API o SaaS (pagados o gratuitos), requieren una licencia separada de Nums AI Inc.
- La afiliacion institucional por si sola no determina si un uso es no comercial; debe evaluarse caso por caso segun la licencia.
- La redistribucion gratuita para investigacion de copias originales y derivados esta permitida bajo la Seccion 3, con la licencia, avisos e informacion de modificaciones requeridos.
- La participacion en competiciones publicas de ciencia de datos o machine learning, incluidas las que tienen premios, esta permitida por la Seccion 1(c).
- Existe una version posterior, Causilo 1.5, que la model card recomienda como "latest model"; Causilo puede estar desactualizado respecto a esa version.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero no se documentan tasas de error ni calibracion de probabilidades.
- Limitaciones de contexto o idioma: no aplica; el modelo opera sobre datos tabulares y no procesa texto libre.
- Caveat de produccion: al requerir PyTorch 2.13+ y Python 3.10-3.12, hay que verificar compatibilidad con el entorno de despliegue; ademas, el uso en produccion comercial exige licencia separada.
- No se documentan detalles de arquitectura, parametros ni datos de entrenamiento en la model card, lo que limita la evaluacion tecnica independiente sin consultar el informe tecnico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nums-ai/causilo
- Version posterior (Causilo 1.5): https://huggingface.co/nums-ai/causilo-1.5
- Informe tecnico (arXiv): https://arxiv.org/abs/2609.22866
- Repositorio de codigo: https://github.com/nums-ai/causilo
- Benchmarks en el repositorio: https://github.com/nums-ai/causilo#benchmarks
- Licencia (archivo LICENSE en el repositorio del modelo): https://huggingface.co/nums-ai/causilo/blob/main/LICENSE
- Contacto del licenciante: contact@nums.world
