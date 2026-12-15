# Va24/ber-finder-xgboost

## Resumen

BER Finder es un modelo de regresion tabular basado en XGBoost, empaquetado como `Pipeline` de scikit-learn, que estima el Building Energy Rating (BER) de una vivienda irlandesa en kWh/m²/year a partir de 16 variables que un propietario puede responder razonablemente. La prediccion numerica se mapea despues a una banda energetica (A0 a G). El modelo lo desarrolla Vaibha Ragavan (usuario Va24 en Hugging Face) y se publica bajo licencia MIT.

El modelo se entrena con aproximadamente 1,47 millones de filas procedentes del National BER Research Tool de la Sustainable Energy Authority of Ireland (SEAI), tras filtrar valores fuera del rango -50 a 1500 kWh/m²/year y algunas filas con anos de construccion inconsistentes. La particion es 70/30 con semilla 45, reservando una validacion del conjunto de entrenamiento para early stopping. En el conjunto de test alcanza un R² de 0,8994 y un MAE de 28,60 kWh/m²/year.

Su relevancia practica reside en que ofrece una estimacion orientativa rapida sin necesidad de un assessor registrado, integrable en una aplicacion web o demo. El propio autor advierte explicitamente de que no es un certificado BER oficial ni sirve para venta, alquiler o solicitudes de subvencion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XGBoost regressor (arboles de decision con boosting por gradiente) dentro de un `Pipeline` de scikit-learn con preprocesamiento |
| Parametros totales | no disponible (modelo basado en arboles; el autor reporta tamanos de fichero de entre 16 y 25,8 MB segun experimento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (regresion tabular sobre 16 variables de entrada) |
| Tipos de cuantizacion | no disponible (no aplica a modelos de arboles XGBoost) |
| Idiomas soportados | no disponible (entradas categoricas en ingles referidas a Irlanda) |
| Licencia | MIT |
| Formato de pesos | joblib (pipeline de scikit-learn serializado) |

## Arquitectura y entrenamiento

El modelo es un `XGBRegressor` de XGBoost envuelto en un `Pipeline` de scikit-learn que incluye el preprocesamiento: codificacion ordinal de columnas categoricas e imputacion por mediana para variables de conteo. Los hiperparametros reportados incluyen `max_depth=10`, `learning_rate=0.05`, 2000 arboles y early stopping sobre un conjunto de validacion separado del de entrenamiento.

Las 16 entradas son: condado, tipo de vivienda, ano de construccion, superficie de planta baja, numero de plantas, chimeneas, ventiladores y rejillas, calefaccion radiante de suelo, combustible principal de calefaccion y agua caliente, categoria de control del sistema de calefaccion, recursos renovables, grupo de pared, y valores U de pared, techo y ventana. Los valores U se agrupan en valores por defecto estandar en lugar de mediciones exactas; si el usuario responde "no lo se", la aplicacion rellena el valor a partir del ano de construccion y lo marca como estimado automaticamente.

El registro de experimentos del autor (27 ejecuciones) documenta la progresion: se parte de un R² de 0,5941 con un random forest inicial y 9 columnas, y las mayores ganancias llegan al anadir los valores U de pared, techo y ventana (R² de 0,8469 a 0,8765 en los pasos relevantes) y despues los controles de calefaccion y las renovables (R² de 0,8862 a 0,9010).

## Capacidades

- Regresion tabular sobre 16 variables de entrada para predecir un valor continuo de BER en kWh/m²/year.
- Mapeo del valor predicho a una banda energetica discreta de A0 a G.
- Manejo de valores ausentes mediante imputacion por mediana en variables de conteo y relleno automatico basado en el ano de construccion para valores U.
- Codificacion ordinal de variables categoricas dentro del pipeline.
- Inferencia ligera en CPU, sin necesidad de GPU.
- No soporta generacion de texto, codigo, vision, tool calling ni razonamiento multi-paso: es exclusivamente un modelo de regresion tabular.

## Casos de uso

- Estimacion orientativa del BER para propietarios: una aplicacion web recoge las 16 respuestas del usuario y devuelve un valor estimado y su banda, util como primera referencia antes de contratar un assessor registrado.
- Filtrado previo en portales inmobiliarios: permite etiquetar anuncios con una banda energetica aproximada cuando no existe certificado BER publicado, siempre con aviso de que es una estimacion.
- Educacion y concienciacion energetica: mostrar al propietario como cambiarian las bandas al modificar valores U, controles de calefaccion o renovables, gracias a la respuesta inmediata del modelo en CPU.
- Analisis exploratorio de politicas publicas: agregar predicciones sobre cohortes sinteticas de viviendas para estudiar la distribucion esperada de bandas por condado o ano de construccion.
- Priorizacion de rehabilitaciones en un parque de viviendas: identificar viviendas con banda estimada baja para orientar estudios tecnicos posteriores, sin sustituir la evaluacion oficial.
- Prototipado de demos y Spaces: el pipeline joblib de ~20 MB se despliega facilmente en un Space de Hugging Face o en un contenedor pequeno sin GPU.
- Validacion de modelos: servir como baseline de regresion tabular frente a otros enfoques (random forest, redes neuronales tabulares) sobre el mismo dataset de SEAI.

## Benchmarks y rendimiento

Resultados reportados por el autor en el conjunto de test reservado:

| Metrica | Valor |
|---|---|
| R² | 0,8994 |
| MAE | 28,60 kWh/m²/year |
| Banda exacta (A0 a G) | 65,5 % |
| Dentro de 1 banda | 95,8 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) porque no aplican a un modelo de regresion tabular. El registro completo de 27 experimentos del autor esta disponible en la model card, con R² desde 0,5941 en el primer random forest hasta 0,9010 en el mejor experimento XGBoost.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; es un modelo de arboles XGBoost que se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier consumer GPU y en cualquier CPU moderna; el fichero joblib pesa del orden de 16 a 25 MB segun la variante.
- Opciones de despliegue: carga directa con `joblib.load` en Python, servicio via FastAPI o Flask, o integracion en un Space de Hugging Face. No aplica vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por la naturaleza de XGBoost con 2000 arboles y profundidad 10, la inferencia por instancia es del orden de milisegundos en CPU, aunque el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | R² (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BER Finder (XGBoost) | Regresion tabular XGBoost | no disponible (arboles, ~20 MB) | no aplica | 0,8994 | MIT | Hugging Face |
| Random forest inicial del autor (run 0) | Regresion tabular | no disponible (~25,8 MB) | no aplica | 0,5941 | MIT | Solo en el registro de experimentos |
| XGBoost baseline del autor (run 2) | Regresion tabular XGBoost | no disponible (~16,1 MB) | no aplica | 0,7603 | MIT | Solo en el registro de experimentos |

No se dispone de comparativas con modelos externos de estimacion de BER en la informacion proporcionada.

## Limitaciones y advertencias

- No es un certificado BER legal: el autor indica explicitamente que no debe usarse para venta, alquiler ni solicitudes de subvencion; solo un assessor registrado puede emitir un BER.
- El modelo no esta afiliado ni respaldado por SEAI, y SEAI no garantiza la exactitud de los datos de origen.
- Los valores U se agrupan en valores por defecto estandar y no son mediciones exactas; cuando el usuario no sabe el valor, se rellena a partir del ano de construccion, lo que introduce error adicional.
- Solo el 65,5 % de las predicciones coinciden en banda exacta; aunque el 95,8 % cae dentro de una banda, la banda exacta no es fiable para decisiones individuales.
- MAE de 28,60 kWh/m²/year implica errores de decenas de kWh/m²/year, relevantes en viviendas con BER bajo.
- Ambito geografico limitado a Irlanda: las variables categoricas (condado, tipo de vivienda, grupos de pared) y los valores por defecto estan calibrados con datos irlandeses y no son transferibles a otros paises.
- El modelo se entrena con datos historicos de SEAI; puede reflejar sesgos de las viviendas registradas (sobrerrepresentacion de ciertos tipos o epocas) y no generalizar a construcciones atipicas.
- El repositorio de Hugging Face muestra 0 descargas y 0 likes en el momento de la consulta, y no se indica una demo activa (la model card contiene un marcador de posicion para el enlace del Space).
- No se especifican semillas multiples ni intervalos de confianza; los resultados provienen de una unica particion 70/30 con semilla 45.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Va24/ber-finder-xgboost
- Codigo en GitHub: https://github.com/VaibhaRagavan/Ber_Finder/tree/main
- Fuente de datos (SEAI National BER Research Tool): https://ndber.seai.ie/BERResearchTool/ber/search.aspx
- Demo: no disponible (la model card incluye un marcador de posicion sin URL)
