# t4taha/predictive-intelligence-platform

## Resumen

Predictive Intelligence es un proyecto de demostracion de codigo abierto (version 0.2.0, caracter no comercial) desarrollado por el usuario t4taha. No es un modelo de lenguaje ni una red neuronal preentrenada: es una plataforma de aprendizaje automatico clasico orientada a prevision de demanda, alertas de inventario y prediccion de abandono de clientes (churn) a partir de ficheros CSV de ventas y de clientes. El repositorio de Hugging Face no contiene pesos entrenados; aloja la model card, los resultados de evaluacion y el generador de datos sinteticos.

La plataforma combina modelos estadisticos (ETS/Holt-Winters), gradient boosting de scikit-learn (`HistGradientBoostingRegressor` con perdida de Poisson e `HistGradientBoostingClassifier`) y lineas base simples (naive, naive estacional, media de 28 dias, regla de "dias desde la ultima compra"). Cada resultado se presenta junto a esas lineas base y se mide sobre datos no vistos, con intervalos de prediccion conformales para la prevision de demanda y calibracion de Platt para el churn.

Su relevancia radica en el enfoque de evaluacion rigurosa (sin look-ahead, validacion temporal, folds rodantes) y en la decision de no distribuir ficheros pickle por motivos de seguridad, ajustando los modelos en memoria en cada carga. Es un proyecto de portfolio, no un producto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal: modelos de scikit-learn (HistGradientBoostingRegressor, HistGradientBoostingClassifier, regresion logistica L2) y ETS/Holt-Winters |
| Parametros totales | no disponible (no hay ficheros de pesos; los modelos se ajustan por fichero subido) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos tabulares y de series temporales) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (tag `en`) |
| Licencia | MIT |
| Formato de pesos | No se distribuyen pesos; el repositorio contiene JSON de evaluacion y codigo del generador de datos sinteticos |

## Arquitectura y entrenamiento

La prevision de demanda usa un `HistGradientBoostingRegressor` global con perdida de Poisson que predice directamente cada dia futuro. Las caracteristicas incluyen el mismo dia de la semana en las ultimas 4 semanas, ventanas de 7 y 28 dias relativas a la media de 56 dias del producto, dias de horizonte, dia de la semana, mes, precio relativo al habitual, precio reciente y marcas de promocion y evento. Se excluyen de entrenamiento las fechas de prevision en las que el producto vendio menos de 7 de los 56 dias previos, para evitar que un pedido al por mayor genere un objetivo extremo. El modelo se elige por menor error en los folds de seleccion; un producto solo cambia de modelo si el alternativo mejora al menos un 20 % y gana todos los folds. Los intervalos de prediccion son conformales y su anchura crece con el horizonte.

Para churn, el objetivo es un cliente activo en los ultimos 365 dias que no compra en los siguientes 90. Las caracteristicas se calculan en cada fecha de corte con datos anteriores: dias desde la ultima compra, pedidos e ingresos en 90 y 365 dias, valor medio de pedido, antiguedad, tendencia de pedidos, dias habituales entre pedidos y su variabilidad, retraso respecto al siguiente pedido esperado, meses activos y numero de productos. Se eliminan caracteristicas casi duplicadas automaticamente. Se comparan lineas base (clase mayoritaria y regla de dias desde la ultima compra), regresion logistica L2 y gradient boosting, con calibracion de Platt y umbral optimo de F1 ajustados en el periodo de validacion.

El protocolo de evaluacion usa tres folds rodantes de 28 dias para prevision (seleccion en los dos primeros, puntuacion unica en el ultimo), pruebas que verifican que cambiar datos posteriores a la fecha de prevision no altera la prevision, y validacion cruzada agrupada por cliente para churn. Las metricas son WAPE, MASE y cobertura de intervalos.

## Capacidades

- Prevision de demanda por producto con intervalos de prediccion conformales.
- Alertas de stock y sugerencias de reposicion a partir de la prevision.
- Deteccion de dias de ventas inusuales y cambios en la demanda.
- Prediccion de riesgo de churn con probabilidad calibrada y umbral optimo de F1.
- Explicabilidad mediante SHAP (tag `explainable-ai`, `shap`) y motivos por cliente.
- Clasificacion tabular generica (pipeline `tabular-classification`).
- Generacion de datos sinteticos de ventas y clientes con semillas reproducibles.
- Comparacion automatica contra lineas base naive, naive estacional y media de 28 dias.
- No soporta tool calling, agentes, razonamiento multi-paso ni vision; no es un modelo de lenguaje.

## Casos de uso

- Planificacion de stock: a partir de un CSV de ventas, la plataforma ajusta ETS y gradient boosting por producto en segundos, genera previsiones con intervalos conformales y calcula puntos de reposicion y alertas para revision humana.
- Deteccion de anomalias en ventas: compara cada dia observado con la prevision y las lineas base para marcar dias inusuales o cambios de tendencia, util en control de calidad de datos de ventas.
- Priorizacion de retencion de clientes: puntua a cada cliente activo con probabilidad de churn calibrada y muestra los factores determinantes, para dirigir ofertas de retencion a los clientes con mayor riesgo.
- Analisis exploratorio de datos comerciales: el generador de datos sinteticos con semillas permite crear conjuntos de ventas y clientes reproducibles para probar pipelines antes de disponer de datos reales.
- Evaluacion de modelos tabulares: sirve como referencia metodologica para validar que no hay fuga de informacion (look-ahead) en previsiones y que la validacion temporal esta bien planteada.
- Docencia y prototipado: el codigo de evaluacion y el generador son reutilizables para ensenar validacion temporal, metricas WAPE/MASE y calibracion de probabilidades.
- Integracion en un panel interno: la demo en vivo analiza ficheros en memoria sin almacenarlos, lo que permite desplegarla como herramienta de apoyo con datos pseudonimizados.

## Benchmarks y rendimiento

El repositorio incluye resultados en `evaluation/synthetic_benchmark.json` (6 conjuntos sinteticos, semillas 101-106, nunca usados para ajuste), `evaluation/real_data_benchmark.json` (UCI Online Retail II) y `evaluation/live_demo.json`. La model card extraida solo muestra el encabezado de la seccion de resultados ("Forecast error on unseen days (WAPE, lower is better)") sin las cifras, por lo que no se pueden reproducir los numeros.

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: los modelos son de scikit-learn y ETS, ejecutables en CPU.
- VRAM estimada: no aplica.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo consumer, incluidos portatiles basicos, siempre que el CSV quepa en memoria.
- Despliegue: el proyecto se presenta como demo web (frontend en Vercel) con ajuste en memoria; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a modelos tabulares.
- Latencia y throughput: la model card indica que el ajuste se realiza "en segundos" por fichero subido; no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Predictive Intelligence (t4taha) | Pipeline tabular/series temporales con scikit-learn y ETS | No aplica | No aplica | MIT | Repositorio con codigo y evaluacion, sin pesos |
| Prophet (Meta) | Prevision de series temporales | No aplica | No aplica | MIT | Libreria open source |
| Nixtla StatsForecast / MLForecast | Prevision de series temporales | No aplica | No aplica | Apache 2.0 / MIT (segun componente) | Librerias open source |
| AutoGluon-Tabular (AWS) | AutoML tabular | No aplica | No aplica | Apache 2.0 | Libreria open source |

La comparativa se limita a categorias equivalentes de herramientas; no hay modelos de lenguaje comparables porque este proyecto no lo es.

## Limitaciones y advertencias

- Es un proyecto de portfolio no comercial (version 0.2.0); no esta pensado para uso en produccion sin revision.
- No se distribuyen ficheros de modelo; el repositorio solo contiene evaluacion y generador de datos sinteticos.
- Fuera de alcance: compras o precios automaticos sin revision y decisiones sobre personas con efectos legales o similares (credito, empleo, seguros).
- Los identificadores de cliente deben ser pseudonimos; la plataforma rechaza IDs con forma de correo electronico o telefono.
- Riesgo de alucinacion no aplica (no es un modelo generativo), pero las previsiones pueden ser erroneas si el historico es corto o irregular; los intervalos conformales acotan esa incertidumbre.
- El modelo asume el ultimo precio conocido y ausencia de promociones o eventos si el fichero no incluye filas planificadas.
- Solo documentado en ingles; no hay soporte multilingue declarado.
- Licencia MIT permite uso comercial del codigo, pero el autor declara el proyecto como no comercial.
- No se cargan ficheros pickle por riesgo de ejecucion de codigo arbitrario.

## Enlaces

- Hugging Face: https://huggingface.co/t4taha/predictive-intelligence-platform
- Demo en vivo: https://predictive-intelligence-frontend.vercel.app
- Conjunto de datos de referencia: UCI Online Retail II (mencionado en la model card, sin enlace directo proporcionado)
