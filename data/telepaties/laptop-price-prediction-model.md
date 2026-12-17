# telepaties/laptop-price-prediction-model

## Resumen

`telepaties/laptop-price-prediction-model` es un modelo de regresión tabular basado en Support Vector Regressor (SVR) de scikit-learn 1.6.1, publicado por el usuario telepaties (Daniel Lee, estudiante del programa de Management) como proyecto final de la asignatura MN1135 Business Data Science. Su objetivo es estimar el precio de un portátil a partir de nueve especificaciones: marca, tipo de equipo, familia de procesador, RAM, disco duro, peso, densidad de píxeles de la pantalla y la presencia de pantalla táctil y panel IPS.

No es un modelo de lenguaje ni una red neuronal profunda: es un artefacto de machine learning clásico empaquetado con joblib, pensado para integrarse en una aplicación que convierta la predicción en una estimación de precio de referencia. El target se almacena en escala logarítmica natural, de modo que el precio real se obtiene aplicando `exp()` a la salida. El conjunto de datos procede, según el autor, de una versión procesada del dataset público de Kaggle "Laptop Price Prediction using specifications" (Arnab Chaki), con precios expresados en INR.

El interés del modelo es acotado: es un ejemplo docente de flujo completo de regresión tabular (selección de algoritmo con protocolo fijado antes de ver resultados, tuning con validación cruzada de 5 folds solo sobre entrenamiento y evaluación única sobre test), no una herramienta lista para producción. El repositorio ocupa 0.0 GB, no tiene descargas registradas y la licencia no está declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Support Vector Regressor (SVR) de scikit-learn 1.6.1 sobre 23 columnas tras preprocesamiento |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en joblib con StandardScaler y one-hot encoding |
| Idiomas soportados | no aplica al modelo; la model card está en indonesio e inglés (tags `id`, `en`) |
| Licencia | no disponible |
| Formato de pesos | joblib (scikit-learn), acompañado de `feature_names.joblib` |

## Arquitectura y entrenamiento

El modelo es un SVR de scikit-learn entrenado sobre un pipeline de preprocesamiento que incluye: agrupación de niveles categóricos raros (menos de 10 filas de entrenamiento) en la categoría `Other`, codificación one-hot de las variables categóricas (tomando el nivel más frecuente como referencia) y estandarización de las columnas numéricas con StandardScaler. El resultado son 23 columnas de entrada en el orden guardado en `feature_names.joblib`.

El dataset de partida contiene 1.273 filas brutas, reducidas a 1.271 tras eliminar 2 duplicados, con 9 características de entrada y 1 variable objetivo (`Price` en escala logarítmica natural). La partición es 80:20 (1.016 filas de entrenamiento y 255 de test), con `random_state=42` y estratificación por deciles de precio. El algoritmo (SVR) se seleccionó con un protocolo fijado antes de observar los resultados y se ajustó mediante validación cruzada de 5 folds únicamente sobre el conjunto de entrenamiento. No se menciona uso de RLHF, DPO ni técnicas de ajuste por preferencias, algo esperable en un modelo tabular.

## Capacidades

- Regresión tabular: predice el logaritmo natural del precio de un portátil a partir de nueve especificaciones.
- Entrada numérica: RAM (2-64 GB en entrenamiento), peso (0,69-4,7 kg), densidad de píxeles (90,58-352,47 ppi) y HDD (0-2000 GB, con 0 indicando ausencia de disco duro).
- Entrada binaria: pantalla táctil y panel IPS (0/1).
- Entrada categórica: marca (19 niveles), tipo de portátil (6 niveles) y familia de procesador (5 niveles).
- Salida interpretable: el valor devuelto corresponde a la mediana de precio estimada para esas especificaciones, no a un precio exacto.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento ni de procesamiento de visión, audio o texto libre.

## Casos de uso

- Verificación de precios en marketplaces: un vendedor introduce las especificaciones de un anuncio nuevo y el modelo devuelve una estimación de referencia para detectar listados anómalamente caros o baratos antes de publicarlos.
- Asesoramiento al comprador: una aplicación compara el precio ofertado de un portátil con la predicción del modelo y señala si la oferta está por encima o por debajo del rango esperado para esas especificaciones.
- Análisis de catálogo para minoristas: dado un inventario de portátiles con sus fichas técnicas, el modelo permite estimar el precio esperado de cada configuración y detectar inconsistencias en la política de precios.
- Valoración de equipos de segunda mano: para portátiles usados con especificaciones conocidas, el modelo ofrece una referencia objetiva que complementa la tasación manual.
- Segmentación de producto: agrupando las predicciones por marca, tipo y familia de procesador se pueden identificar segmentos con precios esperados sistemáticamente altos o bajos.
- Docencia y prototipado de pipelines tabulares: sirve como ejemplo reproducible de un flujo completo con selección de algoritmo, validación cruzada y evaluación única en test, útil en cursos de ciencia de datos aplicada a negocio.
- Integración en un formulario web de estimación: al ser un artefacto joblib pequeño, puede cargarse en un backend Python y exponerse como endpoint que reciba los nueve campos y devuelva `exp(predicción)`.

## Benchmarks y rendimiento

La model card incluye una tabla de métricas calculada una sola vez sobre los 255 portátiles de test, con columnas para la escala logarítmica y para la unidad de precio (INR), pero los valores concretos no están disponibles en la información proporcionada. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El artefacto es un modelo SVR de scikit-learn con 1.016 filas de entrenamiento y 23 columnas: el tamaño en memoria es del orden de kilobytes o pocos megabytes, muy por debajo de cualquier umbral de VRAM relevante.
- No requiere GPU: la inferencia se ejecuta en CPU con scikit-learn y joblib.
- Cabe en cualquier equipo, incluidos portátiles de gama baja y entornos contenedorizados con recursos mínimos.
- Despliegue recomendado: servicio Python (Flask, FastAPI) que cargue el joblib, o integración directa en un notebook o script. No aplican vLLM, llama.cpp, Ollama ni TGI, que son herramientas para modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; para un SVR de este tamaño se espera una inferencia por petición en el orden de milisegundos en CPU, aunque no hay medición publicada.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (regresión tabular de precios de portátiles) con los que contrastar parámetros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo solo es válido dentro del dominio del dataset: portátiles con RAM entre 2 y 64 GB, peso entre 0,69 y 4,7 kg, ppi entre 90,58 y 352,47 y HDD de hasta 2000 GB. Fuera de esos rangos la predicción no es fiable.
- Las categorías de marca, tipo y procesador están limitadas a los niveles vistos en entrenamiento (19, 6 y 5 respectivamente); niveles nuevos se agruparían en `Other` o no estarían soportados.
- La salida es una estimación de referencia (mediana), no un precio exacto; el autor lo advierte explícitamente.
- El dataset tiene 1.271 filas tras deduplicación, un tamaño reducido que limita la generalización y aumenta el riesgo de sobreajuste a la distribución concreta de precios en INR del mercado de origen.
- La licencia no está declarada, por lo que no se puede asumir permiso para uso comercial sin consultar al autor.
- La procedencia exacta del fichero de datos no está documentada en la model card; el autor infiere que deriva del dataset de Kaggle de Arnab Chaki, pero no lo confirma con metadatos.
- No hay información sobre sesgos por marca o tipo de equipo, ni sobre el impacto de precios no representativos en la escala logarítmica.
- Al ser un artefacto joblib, la carga implica ejecutar código serializado: conviene verificar la integridad del fichero antes de desplegarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/telepaties/laptop-price-prediction-model
- Dataset de origen inferido (Kaggle, Arnab Chaki): https://www.kaggle.com/datasets/arnabchaki/laptop-price-prediction
