# nums-ai/causilo

## Resumen

Causilo es un modelo fundacional para datos tabulares desarrollado por Nums AI Inc. (Nums AI), diseñado para resolver tareas de clasificación y regresión sobre conjuntos de datos estructurados a través de una interfaz compatible con scikit-learn. A diferencia de los modelos de lenguaje, Causilo se especializa en el aprendizaje sobre tablas: recibe matrices de características y etiquetas, y produce predicciones o probabilidades sin necesidad de ingeniería de características manual ni ajuste de hiperparámetros por parte del usuario.

El modelo se distribuye como dos checkpoints independientes en formato safetensors (uno para clasificación y otro para regresión) dentro de un repositorio de 0,3 GB, lo que sugiere un tamaño compacto y un enfoque de inferencia eficiente. Se instala mediante el paquete `causilo` de Python y requiere Python 3.10–3.12 y PyTorch 2.13 o superior. La model card remite a un informe técnico en arXiv (2609.22866) para los detalles de arquitectura y entrenamiento.

Su relevancia actual radica en la emergencia de los "modelos fundacionales tabulares", una categoría que busca trasladar el paradigma de preentrenamiento y generalización de los LLM al dominio de datos estructurados, donde los métodos clásicos (gradient boosting, regresión logística) siguen dominando. La licencia Causilo 1.0 restringe el uso comercial y de producción sin licencia separada, lo que condiciona su adopción empresarial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional tabular; detalles en el informe tecnico arXiv:2609.22866) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de ventana de tokens; el modelo opera sobre tablas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo tabular, no linguistico) |
| Licencia | Causilo License v1.0 (pesos); Apache-2.0 (codigo Python y wheel) |
| Formato de pesos | safetensors (`classifier/model.safetensors`, `regressor/model.safetensors`) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo mas alla de su naturaleza de modelo fundacional tabular preentrenado. El repositorio contiene dos checkpoints separados: uno para clasificacion (`classifier/`) y otro para regresion (`regressor/`), cada uno con su `config.json` y `model.safetensors`. El informe tecnico citado es "Causilo Technical Report" de Minyong Cho, Minho Jeong, Dooho Lee, Jinmo Lee y Jaemin Yoo (2026), disponible en arXiv con el identificador 2609.22866 y clasificacion primaria cs.LG.

No se dispone de informacion sobre el numero de tokens o instancias de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras estrategias de alineacion. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o mecanismos de atencion lineal. Cualquier dato de arquitectura, preentrenamiento o innovaciones debe consultarse en el informe tecnico referenciado.

## Capacidades

- Clasificacion tabular: el modelo `CausiloClassifier` expone `fit` y `predict_proba`, devolviendo probabilidades por clase sobre datos estructurados.
- Regresion tabular: el modelo `CausiloRegressor` expone `fit` y `predict`, generando predicciones continuas.
- Interfaz compatible con scikit-learn: integracion directa en pipelines existentes de Python mediante los metodos habituales (`fit`, `predict`, `predict_proba`).
- Aprendizaje sin ajuste extensivo: segun la model card, el primer `fit` descarga y cachea automaticamente el checkpoint, lo que sugiere un flujo de uso sin configuracion manual de hiperparametros.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no es un modelo generativo de texto).
- Capacidades multilingues: no aplica (modelo tabular, no linguistico).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Clasificacion de riesgo crediticio: usar `CausiloClassifier` sobre tablas de solicitudes de prestamo (variables demograficas, historial, ingresos) para obtener probabilidades de impago; la interfaz scikit-learn permite integrarlo en el flujo de evaluacion existente sin reescribir el pipeline.
- Prediccion de churn en SaaS: entrenar el clasificador con datos de uso, facturacion y soporte para estimar la probabilidad de baja de cada cliente y priorizar acciones de retencion.
- Regresion de precios inmobiliarios: emplear `CausiloRegressor` sobre caracteristicas de viviendas (superficie, ubicacion, antiguedad) para estimar valores de tasacion en un sistema de valoracion automatizada.
- Deteccion de fraude en transacciones: clasificar operaciones como fraudulentas o legitimas a partir de variables tabulares de transaccion, aprovechando `predict_proba` para establecer umbrales ajustables segun el coste de falsos positivos y negativos.
- Prediccion de demanda y series tabulares agregadas: usar el regresor sobre tablas de ventas historicas por producto y periodo para generar previsiones que alimenten la planificacion de inventario.
- Prototipado rapido en investigacion: dado que la licencia permite uso no comercial de investigacion, evaluar Causilo como baseline fundacional frente a gradient boosting en estudios comparativos de aprendizaje tabular, citando el informe tecnico.
- Triaje clinico sobre datos estructurados: clasificar registros de pacientes (analiticas, signos vitales) en categorias de riesgo, siempre que el uso encaje en la licencia y se validen sesgos y calibracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la seccion de benchmarks del repositorio de codigo (https://github.com/nums-ai/causilo#benchmarks) y al informe tecnico (arXiv:2609.22866), pero no se incluyen cifras en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 0,3 GB, lo que sugiere que los pesos caben holgadamente en GPUs de consumo, pero no se confirma el consumo real en memoria durante el entrenamiento o la inferencia.
- GPU recomendadas: no disponible. Dado el tamano del repositorio, es plausible su ejecucion en GPUs de consumo, pero la informacion no lo confirma.
- Compatibilidad con GPU de consumo: no confirmada; el tamano de los checkpoints (0,3 GB en total) lo hace verosimil, pero no se aportan requisitos oficiales.
- Opciones de despliegue: paquete Python `causilo` con PyTorch 2.13+; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo tabular de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de Causilo que permitan una comparacion cuantitativa fiable con alternativas. La model card no menciona modelos comparables ni cifras de benchmark. Categorias alternativas del dominio tabular incluyen metodos clasicos como XGBoost, LightGBM o CatBoost, y otros modelos fundacionales tabulares, pero no se aportan datos comparativos en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Causilo (nums-ai) | no disponible | no aplica | no disponible | Causilo 1.0 (no comercial sin licencia) | Hugging Face, pip |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia restrictiva: el uso comercial o de produccion del modelo, sus derivados o sus salidas requiere una licencia separada de Nums AI Inc.; los servicios alojados, gestionados, API o SaaS tambien requieren licencia, sea de pago o gratuita.
- La afiliacion institucional por si sola no determina la naturaleza no comercial de un uso, segun la propia licencia; conviene revisar el texto completo antes de desplegar.
- Redistribucion: se permite la redistribucion gratuita de copias originales y derivados para investigacion bajo la seccion 3, con la licencia, avisos e informacion de modificaciones exigidos.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero no se documenta la calibracion de las probabilidades ni el comportamiento fuera de distribucion en datos tabulares.
- Sesgos: no se documentan sesgos conocidos ni analisis de equidad sobre los datos de entrenamiento.
- Limitaciones de contexto o idioma: no aplica el concepto de ventana de contexto linguistico; no se especifican limites de numero de filas, columnas o cardinalidad de categorias soportadas.
- Caveats para produccion: no se publican requisitos de hardware, latencia ni throughput, lo que dificulta dimensionar un despliegue; ademas, el modelo apunta a una version posterior (Causilo 1.5) como la mas reciente, por lo que esta version puede quedar desactualizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nums-ai/causilo
- Version posterior (Causilo 1.5): https://huggingface.co/nums-ai/causilo-1.5
- Informe tecnico (arXiv): https://arxiv.org/abs/2609.22866
- Repositorio de codigo: https://github.com/nums-ai/causilo
- Benchmarks del repositorio: https://github.com/nums-ai/causilo#benchmarks
- Licencia (LICENSE en el repositorio del modelo): https://huggingface.co/nums-ai/causilo/blob/main/LICENSE
- Contacto del licenciante: contact@nums.world
