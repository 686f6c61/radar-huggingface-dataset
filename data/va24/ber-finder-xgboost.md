# Va24/ber-finder-xgboost

## Resumen

BER Finder es un modelo de regresión tabular basado en XGBoost que estima la calificación energética (Building Energy Rating, BER) de viviendas irlandesas a partir de 16 variables que un propietario puede conocer razonablemente. Desarrollado por Vaibha Ragavan y publicado con licencia MIT, predice el valor en kWh/m²/año y lo traduce a una banda energética de la escala A0-G.

El modelo se empaqueta como un `Pipeline` de scikit-learn (preprocesado más `XGBRegressor`) guardado con joblib. Se entrenó sobre aproximadamente 1,47 millones de registros del National BER Research Tool de la Sustainable Energy Authority of Ireland (SEAI), con un árbol de hasta 2000 estimadores y parada temprana (mejor iteración en torno a 800). En el conjunto de test alcanza un R² de 0,8994 y un MAE de 28,60 kWh/m²/año, con un 65,5 % de acierto exacto de banda y un 95,8 % dentro de una banda.

Su relevancia es práctica: ofrece una estimación rápida y gratuita del rendimiento energético de una vivienda sin necesidad de una evaluación oficial, útil para orientación preliminar de propietarios, herramientas educativas o demos interactivas. No sustituye en ningún caso a un certificado BER emitido por un asesor registrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XGBoost regressor (árboles con boosting por gradiente) dentro de un `Pipeline` de scikit-learn con preprocesado (codificación ordinal de categóricas, imputación por mediana) |
| Parametros totales | No aplica en el sentido habitual; el artefacto es un modelo de árboles guardado en joblib (tamaño del repo: 0,0 GB; tamaño del fichero `XGBR_final_model.pkl` no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular de 16 columnas) |
| Tipos de cuantizacion | No aplica (modelo de árboles; no hay cuantización de pesos) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Pickle/joblib (`XGBR_final_model.pkl`) dentro de un `Pipeline` de scikit-learn |
| Librería | scikit-learn 1.8.0 y xgboost 2.0.3 (versiones recomendadas por el autor) |
| Tarea (pipeline tag) | `tabular-regression` |
| Entradas | 16 variables: CountyName, DwellingTypeDescr, Year_of_Construction, GroundFloorArea(sq m), NoStoreys, NoOfChimneys, NoOfFansAndVents, UndergroundHeating, MainSpaceHeatingFuel, MainWaterHeatingFuel, WallGroup, HeatSystemControlCat (1-3), SHRenewableResources (1-6), UVWall, UVRoof, UVWindow |
| Salida | `ber_value` (kWh/m²/año), `band` (A0-G) y lista `defaulted` de entradas estimadas automáticamente |

## Arquitectura y entrenamiento

El modelo es un regresor XGBoost sobre datos tabulares, integrado en un `Pipeline` de scikit-learn que incluye una etapa de limpieza personalizada (`clean_cols`), codificación ordinal de las columnas categóricas y imputación por mediana para variables de conteo. Los hiperparámetros principales son `max_depth=10`, `learning_rate=0,05` y hasta 2000 árboles con parada temprana sobre un conjunto de validación, alcanzando la mejor iteración en torno a 800.

El entrenamiento utilizó datos del National BER Research Tool de la SEAI, con aproximadamente 1,47 millones de filas. Se eliminaron las filas con un BER fuera del rango -50 a 1500 kWh/m²/año, además de algunas filas con años de construcción inconsistentes. La partición fue 70 % entrenamiento / 30 % test (semilla 45), extrayendo un subconjunto del entrenamiento para validación y parada temprana. No se informa de RLHF, DPO ni otras técnicas de alineación, algo esperable en un modelo de regresión tabular. El historial de experimentos del autor (27 ejecuciones) muestra que las mayores ganancias provinieron de añadir los valores U de pared, tejado y ventana, seguidos de los controles de calefacción y las energías renovables.

## Capacidades

- Predicción de regresión tabular: estima un valor BER en kWh/m²/año a partir de 16 variables descriptivas de la vivienda.
- Clasificación en bandas energéticas: traduce la predicción continua a la escala oficial A0-G (8 bandas) y también soporta la escala antigua de 15 bandas (A1-G) usada en los primeros experimentos.
- Gestión de entradas faltantes: la función `predict_ber` del repositorio detecta los valores "no lo sé" (por ejemplo, marcar 5 en los U-values) y los completa automáticamente a partir del año de construcción, devolviendo la lista de entradas estimadas.
- Validación de entradas: `prepare()` comprueba que las respuestas cumplen el rango y formato esperados antes de la inferencia.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, capacidades de agentes ni multilingüismo más allá del manejo de etiquetas en inglés (nombres de condados, tipos de vivienda, combustibles).

## Casos de uso

- Orientación preliminar para propietarios: una aplicación web (como la demo Ber_calculator del autor) permite introducir los 16 datos de la vivienda y obtener una estimación del BER y su banda, útil para decidir si merece la pena solicitar una evaluación oficial.
- Herramientas educativas sobre eficiencia energética: el modelo sirve para mostrar de forma interactiva cómo influyen los U-values, el tipo de calefacción o el año de construcción en la calificación, con un error medio de 28,6 kWh/m²/año.
- Filtrado y priorización en carteras inmobiliarias: gestores con miles de viviendas pueden usar el modelo para identificar inmuebles con alta probabilidad de pertenecer a bandas bajas (E-G) y priorizar auditorías reales.
- Simulación de mejoras: dado que el modelo acepta los U-values de pared, tejado y ventana y las fuentes de calefacción, se pueden comparar escenarios de renovación (cambio de caldera, aislamiento) viendo su impacto estimado en la banda.
- Enriquecimiento de datasets de análisis de vivienda: completar fichas de inmuebles con una estimación del BER cuando no existe certificado, siempre etiquetando el dato como estimación no oficial.
- Investigación sobre el parque edificado irlandés: los datos de la SEAI (1,47 millones de registros) y el modelo reproducible (MIT, código en GitHub) permiten estudiar sesgos y limitaciones de la clasificación energética con fines académicos.
- Prototipado de sistemas de recomendación de subvenciones (solo como señal preliminar): el modelo puede orientar qué viviendas podrían optar a programas de mejora, aunque el texto de la tarjeta advierte explícitamente de que no debe usarse para solicitudes de subvención ni para vender o alquilar.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test reservado (bandas en la escala nueva A0-G):

| Metrica | Valor |
|---|---|
| R² | 0,8994 |
| MAE | 28,60 kWh/m²/año |
| Banda exacta (A0-G) | 65,5 % |
| Dentro de 1 banda | 95,8 % |

Progreso de los experimentos recogido en la tarjeta del modelo (selección del historial de 27 ejecuciones; las filas 0 y 1 se puntuaron sobre el test sin limpiar y no son directamente comparables):

| Ejecucion | Cambio | R² | MAE | Banda exacta | Mejor iteracion |
|---|---|---|---|---|---|
| 0 (`Random forest`, run 1) | Primer modelo: 9 columnas originales, 25 árboles, hoja 6 | 0,5941 | 51,91 | 0,3331 | n/a |
| 1 (`XGBoost`, old features) | depth 10, lr 0,05, sin clip (test sin limpiar) | 0,6277 | 51,60 | 0,3262 | n/a |
| 2 (`XGBR`) | Línea base con 11 columnas | 0,7603 | 44,16 | 0,3508 | 610 |
| 3 (`XGBR_ff1`) | + superficie de planta baja, primera y segunda | 0,7623 | 43,91 | 0,3530 | 801 |
| 4 (`XGBR_ff2`) | ff1 + ratio de huella | 0,7628 | 43,88 | 0,3528 | 798 |

La tarjeta menciona explícitamente que las mayores mejoras llegaron al añadir los U-values de pared, tejado y ventana y después los controles de calefacción y las renovables; no se han publicado en la información disponible los resultados de los experimentos intermedios 5 a 26 ni una comparativa con modelos alternativos (no disponible).

## Requisitos de hardware

- Inferencia en CPU: por ser un modelo XGBoost con unos 800 árboles y profundidad 10, la inferencia se ejecuta en CPU sin GPU y con latencia de milisegundos por muestra (latencia y throughput exactos no disponibles).
- VRAM estimada: no requiere GPU; el artefacto en disco se mide en megabytes (el repositorio de Hugging Face figura con 0,0 GB, aunque el tamaño concreto de `XGBR_final_model.pkl` no está publicado).
- GPU recomendadas: no necesario ninguna; no se informa de aceleración GPU ni de configuraciones de referencia (no disponible).
- Cabe en cualquier equipo: incluso Raspberry Pi o un portátil modesto pueden ejecutar la inferencia, dado que el modelo es de árboles y no de redes neuronales; no se han publicado mediciones específicas de latencia en hardware concreto.
- Opciones de despliegue: Python con scikit-learn 1.8.0 y xgboost 2.0.3 cargando el pickle con joblib; el repositorio GitHub incluye `prepare()` y `predict_ber` para facilitar la integración; también se puede servir mediante una API propia o empaquetar en una aplicación Gradio como la demo oficial. No aplica vLLM, llama.cpp, Ollama ni TGI, orientados a modelos de lenguaje.
- Requisito crítico de empaquetado: el pickle no es autocontenido, porque el pipeline referencia `clean_cols` del código del autor; es imprescindible mantener la carpeta `src/` del repositorio junto al script y usar exactamente las versiones recomendadas.

## Comparativa con modelos similares

| Modelo | Tipo | Datos de entrenamiento | Rendimiento (R² test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BER Finder (XGBoost) | Regresor de árboles (paquete XGBoost) | SEAI National BER Research Tool (~1,47 M filas) | 0,8994 (MAE 28,60) | MIT | HF Models + espacio demo + código en GitHub |
| Random forest inicial del mismo autor (experimento 0) | Random forest, 25 árboles | Mismo dataset (9 columnas originales, test sin limpiar) | 0,5941 (MAE 51,91) | MIT | Solo como registro en la tarjeta |
| XGBoost baseline del autor (experimento 1, con features antiguas) | XGBoost, mismo pipeline | Mismo dataset (test sin limpiar) | 0,6277 (MAE 51,60) | MIT | Solo como registro en la tarjeta |
| Otros modelos públicos de estimación de BER irlandés | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada no incluye benchmarking frente a modelos externos de la misma tarea, por lo que la comparación se limita al historial de experimentos del propio autor.

## Limitaciones y advertencias

- No es un certificado BER oficial: la propia tarjeta advierte de que es una estimación y que no debe usarse para venta, alquiler ni solicitudes de subvención; solo un asesor registrado puede emitir un BER.
- Dependencia de la calidad de las entradas: los U-values se agrupan en valores estándar por defecto y no en mediciones exactas; las respuestas "no lo sé" se completan automáticamente a partir del año de construcción, lo que introduce error en esas filas (las bandas suelen acertarse dentro de una posición en el 95,8 % de los casos, pero solo el 65,5 % exacto).
- Riesgo de extrapolación: el modelo se entrenó con BER entre -50 y 1500 kWh/m²/año; entradas fuera de ese rango o combinaciones poco frecuentes (condados o tipos de vivienda raros) pueden producir estimaciones poco fiables.
- Sesgos del dataset: los datos provienen de un registro que puede estar sesgado hacia viviendas que han solicitado evaluaciones oficiales; el propio autor recalca que la SEAI no garantiza la exactitud de los datos y que el modelo no está afiliado ni respaldado por la SEAI.
- Portabilidad y seguridad del artefacto: el modelo se distribuye como pickle (joblib) y depende de código externo (`clean_cols`); solo debe cargarse desde fuentes de confianza y con las versiones exactas de scikit-learn 1.8.0 y xgboost 2.0.3, porque versiones distintas pueden romper la carga o alterar las predicciones.
- Idiomas y etiquetas: las categorías de entrada (nombres de condados, tipos de vivienda, combustibles) están en inglés y vinculadas al sistema irlandés (SEAI); no es aplicable a otros países ni a viviendas fuera de Irlanda.
- Sin contexto conversacional ni capacidades generativas: no puede interpretar texto libre ni razonar sobre el problema; cualquier aplicación debe preparar las 16 variables numéricas/categóricas en el formato esperado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Va24/ber-finder-xgboost
- Demo (Space): https://huggingface.co/spaces/Va24/Ber_calculator
- Código fuente en GitHub: https://github.com/VaibhaRagavan/Ber_Finder/tree/main
- Gráfico de progreso de experimentos: https://huggingface.co/Va24/ber-finder-xgboost/resolve/main/progress.png
- Fuente de datos (SEAI National BER Research Tool): https://ndber.seai.ie/BERResearchTool/ber/search.aspx
