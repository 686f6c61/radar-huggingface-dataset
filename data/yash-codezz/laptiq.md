# Yash-Codezz/LaptiQ

## Resumen
LaptiQ es un modelo de regresion tabular basado en XGBoost, desarrollado por Yash-Codezz, que estima el precio de un portatil en el mercado indio (en rupias, Rs) a partir de sus especificaciones tecnicas. El modelo se publica como un pipeline de scikit-learn serializado (joblib) que incluye las etapas de preprocesamiento e ingenieria de caracteristicas, de modo que el usuario introduce las especificaciones y obtiene una prediccion de precio.

No se trata de un modelo de lenguaje ni de una red neuronal profunda: es un regresor de arboles potenciados sobre datos tabulares, entrenado con aproximadamente 7.600 anuncios de portatiles del mercado indio. Su relevancia es practica y acotada: sirve para tareas de tasacion automatica, analisis de precios o filtrado en catalogos, y su valor radica en que el pipeline completo esta empaquetado y es directamente reproducible.

La model card reporta un R² de 86,26% y un MAPE de 14,59%. El repositorio ocupa 0,0 GB, no tiene descargas registradas y cuenta con 11 likes en el momento de la consulta.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | XGBoost (gradient boosted decision trees) dentro de un pipeline de scikit-learn |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo tabular, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (no aplica; los arboles no se cuantizan como pesos neuronales) |
| Idiomas soportados | Ingles (`en`); la salida es un valor numerico en rupias |
| Licencia | MIT |
| Formato de pesos | Pipeline serializado en `.pkl` (joblib); requiere el fichero `feature_engineering.py` del repositorio para cargar |

## Arquitectura y entrenamiento
El modelo es un regresor tabular XGBoost cuyo preprocesamiento e ingenieria de caracteristicas estan encapsulados en un pipeline de scikit-learn serializado con joblib. Segun la documentacion del autor, el entrenamiento se realizo con aproximadamente 7.600 anuncios de portatiles del mercado indio, y el objetivo es predecir el precio en rupias a partir de las especificaciones del equipo.

No se detallan en la informacion disponible el numero de arboles, la profundidad maxima, el learning rate, la funcion de perdida ni el esquema de validacion empleado. Tampoco se documenta la composicion exacta del dataset ni si hubo tecnicas de regularizacion o ajuste de hiperparametros. El fichero `feature_engineering.py` forma parte del repositorio y se requiere en tiempo de carga, lo que confirma que parte del tratamiento de caracteristicas esta implementado en codigo Python y no solo en el objeto serializado.

## Capacidades
- Regresion tabular sobre especificaciones de portatiles para estimar un precio en rupias indias (Rs).
- Incluye ingenieria de caracteristicas y preprocesamiento dentro del pipeline de scikit-learn.
- Carga mediante joblib desde Hugging Face Hub, requiriendo descargar tanto `Lapti_Q.pkl` como `feature_engineering.py`.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio ni capacidades multilingues.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Uso principal en inferencia por lotes o expuesto mediante interfaz (el autor publica una demo en Streamlit).

## Casos de uso
- Tasacion automatica en e-commerce: dada la ficha de especificaciones de un portatil (procesador, RAM, almacenamiento, pantalla), el modelo devuelve un precio de referencia en rupias que puede compararse con el precio publicado para detectar anomalias o sobreprecios.
- Deteccion de anuncios fuera de mercado: integrado en un sistema de revision de listados de segunda mano en el mercado indio, permite marcar anuncios cuyo precio se desvia significativamente de la prediccion.
- Analisis de precios de la competencia: procesar catalogos de portatiles de distintos minoristas y generar series de precios normalizadas por especificaciones para estudio de mercado.
- Puntuacion en tiempo real via API o Streamlit: el pipeline es ligero y no requiere GPU, por lo que puede servir predicciones en aplicaciones web con latencia muy baja mediante joblib o una API Python.
- Simulador de configuraciones: permitir al usuario modificar especificaciones (por ejemplo, subir de 8 a 16 GB de RAM) y observar el impacto estimado en el precio.
- Enriquecimiento de datasets de producto: completar campos de precio faltantes en conjuntos de datos tabulares de catalogos, trabajando en procesos batch con pandas.
- Filtrado previo en pipelines de recomendacion: descartar configuraciones fuera de presupuesto antes de aplicar modelos de ranking mas costosos.

## Benchmarks y rendimiento
Datos de evaluacion publicados por el autor en la model card (conjunto de evaluacion no detallado):

| Metrica | Valor |
|---|---|
| R² | 86,26% |
| MAPE | 14,59% |

No se han publicado resultados de benchmarks comparativos frente a otros modelos tabulares en la informacion disponible.

## Requisitos de hardware
- GPU: no necesaria. XGBoost sobre datos tabulares con ~7.600 registros se ejecuta en CPU de forma eficiente.
- VRAM estimada: no disponible; la inferencia en CPU es la via estandar (el repositorio ocupa 0,0 GB).
- GPU recomendadas: ninguna en particular; no aplica a este tipo de modelo.
- Cabe en cualquier maquina consumer, incluso sin GPU discreta.
- Opciones de despliegue: carga directa con `joblib.load` en Python, servicio via Streamlit (el autor publica una demo en https://laptiq.streamlit.app), API propia con FastAPI o Flask, o integracion en procesos batch con pandas. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No se dispone de modelos comparables publicados en la informacion disponible. Como alternativa generica del mismo tipo de tarea (regresion tabular), podrian citarse modelos de la libreria XGBoost o scikit-learn entrenados sobre datos propios (por ejemplo, `HistGradientBoostingRegressor` o `RandomForestRegressor`), pero no hay datos para establecer una comparativa cuantitativa de parametros, contexto y rendimiento con LaptiQ.

## Limitaciones y advertencias
- El propio autor advierte de que los precios reflejan los datos de entrenamiento y pueden diferir del mercado actual; el modelo no captura la inflacion ni cambios de precio posteriores al entrenamiento.
- Dominio muy restringido: solo predice precios de portatiles en el mercado indio, en rupias; introducir especificaciones fuera de ese contexto o de otras regiones produce predicciones poco fiables.
- El dataset es pequeno (~7.600 registros), lo que limita la cobertura de configuraciones poco frecuentes y aumenta el riesgo de error en categorias raras.
- MAPE del 14,59% implica un error medio apreciable; no conviene usar la prediccion como precio exacto, solo como referencia.
- Dependencia de un fichero de codigo (`feature_engineering.py`) ademas del `.pkl`; cambios en ese fichero pueden romper la carga del pipeline. No se documenta versionado ni fijado de versiones de dependencias.
- Licencia MIT: permite uso comercial y modificaciones manteniendo el aviso de copyright.
- Sin documentacion de sesgos, metodologia de evaluacion ni particion train/test; no se puede verificar la ausencia de fuga de datos en el pipeline.
- No apto para tareas fuera de regresion tabular: no genera texto, no razona y no procesa imagenes ni audio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Yash-Codezz/LaptiQ
- Demo en vivo: https://laptiq.streamlit.app
- Repositorio GitHub: https://github.com/Yash-Codezz/Lapti_Q
