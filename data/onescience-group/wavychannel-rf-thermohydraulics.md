# OneScience-Group/WavyChannel-RF-ThermoHydraulics

## Resumen

WavyChannel-RF-ThermoHydraulics es un paquete de reproduccion de un experimento de aprendizaje automatico supervisado publicado por OneScience-Group. No es un modelo de lenguaje ni una red neuronal profunda: se trata de dos bosques aleatorios (Random Forest) independientes, cada uno con 800 arboles, entrenados para actuar como surrogate (aproximacion sustitutiva) de simulaciones CFD en canales ondulados parcialmente porosos. El modelo predice dos magnitudes termohidraulicas: el numero de Nusselt medio (`Nuavg`) y la caida de presion (`DelP_Pa`), a partir de siete caracteristicas de operacion y geometria.

El paquete reproduce el experimento original descrito en el articulo "Machine learning surrogate for CFD-based prediction of heat transfer and pressure drop in partially porous wavy channels" y suplemento de datos version 4 alojado en Mendeley Data. Se ajustaron los bosques sobre 3.686 muestras y se evaluaron sobre 922 muestras segun una particion fija 80/20, con el objetivo de que los resultados sean reproducibles bit a bit respecto a la publicacion original.

Su relevancia practica es acotada pero concreta: sirve como referencia reproducible de un surrogate de bajo coste computacional para cribado de disenos termicos, y como ejemplo de empaquetado reproducible (pesos, splits fijos, scripts de entrenamiento e inferencia) dentro del ecosistema OneScience. El tamano del repositorio es de 0,1 GB y la licencia del codigo del modelo es Apache 2.0, mientras que los datos de origen estan bajo CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest (scikit-learn), dos bosques independientes de 800 arboles cada uno |
| Parametros totales | no disponible (modelo basado en arboles, sin parametros neuronales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 7 caracteristicas) |
| Tipos de cuantizacion | no aplica (no hay pesos neuronales; el artefacto es un bundle joblib) |
| Idiomas soportados | en (documentacion y model card) |
| Licencia | Apache 2.0 (codigo del modelo); datos de origen CC BY 4.0 |
| Formato de pesos | joblib bundle con extension `.pth` (no es un state dict de PyTorch) |

## Arquitectura y entrenamiento

La arquitectura no es neuronal. Se compone de dos modelos Random Forest de scikit-learn, uno por cada objetivo de regresion (`Nuavg` y `DelP_Pa`), con 800 arboles cada uno. La entrada son siete caracteristicas tabulares que combinan condiciones de operacion y parametros geometricos del canal ondulado parcialmente poroso; la salida son dos escalares continuos. El entrenamiento consiste en un unico ajuste completo por objetivo (los bosques aleatorios no tienen epocas) sobre 3.686 muestras, con evaluacion sobre 922 muestras de una particion fija 80/20.

El paquete fija la version de scikit-learn a 1.6.0 en `requirements.txt`, lo que es critico para cargar correctamente el checkpoint joblib. Los datos no se alojan en Hugging Face: deben descargarse desde ModelScope (`OneScience/WavyChannel-ThermoHydraulics`) y colocarse en `data/02_processed_data/ML_dataset_longform.csv` y `data/03_splits/random80_20_split.csv`. La particion debe respetarse tal cual, manteniendo la union por `case_uid` y las etiquetas fijas de train/test; no se debe regenerar el split. El bundle publicado solo modifica cadenas de rutas de datos en sus metadatos, sin alterar los bosques ajustados. Se documentan dos hashes SHA256: el del bundle publicado (`d43fe39fc6de27aa26eeb063a8b81c2089150e09a7ea21db1e67d8f136aeab17`) y el del checkpoint de entrenamiento original (`dad800c2ee630455ac421b81c5fc38a0a584c065adca720d0c534d2df065e421`).

## Capacidades

- Prediccion de numero de Nusselt medio (`Nuavg`) en canales ondulados parcialmente porosos.
- Prediccion de caida de presion (`DelP_Pa`) en las mismas configuraciones.
- Regresion tabular supervisada a partir de siete caracteristicas de operacion y geometria.
- Cribado de disenos dentro del rango de parametros cubierto por los datos de entrenamiento.
- Reproduccion determinista del experimento original (particion fija, version de scikit-learn fijada, hashes documentados).
- Ejecucion en CPU sin requisitos de GPU, con coste de inferencia muy bajo.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto: es un surrogate numerico, no un modelo generativo.

## Casos de uso

- Cribado de disenos termicos: evaluar rapidamente combinaciones de geometria y condiciones de operacion dentro del rango de entrenamiento para descartar configuraciones antes de lanzar simulaciones CFD costosas.
- Estimacion rapida de caida de presion: obtener `DelP_Pa` en milisegundos para alimentar calculos de bombeo o balances de energia en etapas tempranas de diseno.
- Estimacion rapida de transferencia de calor: predecir `Nuavg` para comparar variantes de canal ondulado con relleno poroso parcial.
- Validacion de pipelines CFD: usar el surrogate como referencia de orden cero para comprobar que una nueva simulacion no se desvia de forma grosera de las tendencias observadas.
- Docencia y formacion: ilustrar el flujo completo de un surrogate de CFD (datos, split fijo, entrenamiento, evaluacion y reproducibilidad) con un paquete autocontenido y ligero.
- Reproducibilidad de resultados publicados: verificar los valores MAE/RMSE del articulo original con los scripts incluidos y los hashes documentados.
- Integracion en pipelines de optimizacion: al ser un modelo de arboles en CPU, puede invocarse dentro de bucles de optimizacion de hiperparametros geometricos sin necesidad de acelerador.

## Benchmarks y rendimiento

Resultados de test reportados en la model card (particion fija 80/20, 922 muestras):

| Objetivo | Metrica | Reproducido | Reportado en el suplemento |
|---|---|---|---|
| `Nuavg` | MAE | 0,083817 | 0,083819 |
| `Nuavg` | RMSE | 0,276695 | 0,276695 |
| `DelP_Pa` | MAE | 0,640271 | 0,639853 |
| `DelP_Pa` | RMSE | 2,000163 Pa | 1,997940 Pa |

Las diferencias entre lo reproducido y lo reportado son minimas (del orden de 1e-6 en `Nuavg` y de 1e-3 en `DelP_Pa`), lo que respalda la reproducibilidad del experimento. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- Inferencia en CPU: no requiere GPU; el bundle joblib y scikit-learn 1.6.0 se ejecutan en cualquier CPU moderna.
- Memoria RAM: no disponible de forma explicita; el repositorio completo ocupa 0,1 GB, por lo que la huella en memoria es reducida.
- GPU recomendadas: no aplica.
- Cabe en GPU de consumo: no aplica (no usa aceleracion por GPU).
- Despliegue: scripts de Python (`scripts/inference.py`) con scikit-learn 1.6.0; entrenamiento via SLURM (`scripts/run_experiment.slurm`) o ejecucion directa en nodo de computo.
- Latencia y throughput: no disponibles de forma explicita; por la naturaleza de Random Forest con 800 arboles y 7 caracteristicas, la inferencia es del orden de milisegundos por muestra en CPU.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Se puede contextualizar frente a alternativas genericas, pero sin datos de rendimiento verificables:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WavyChannel-RF-ThermoHydraulics | Random Forest (surrogate CFD) | no disponible (800 arboles x 2) | no aplica | Apache 2.0 (codigo), CC BY 4.0 (datos) | Hugging Face + ModelScope |
| Surrogates CFD neuronales (genericos) | MLP/CNN/GNN | variable | no aplica | variable | variable |
| Simulacion CFD directa | solver numerico | no aplica | no aplica | variable | variable |

La comparacion cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier uso fuera de regresion tabular termohidraulica es inadecuado.
- Solo valido dentro del rango de parametros cubierto por los datos de entrenamiento; extrapolar fuera de ese rango produce predicciones no fiables.
- Requiere estrictamente scikit-learn 1.6.0 para cargar el checkpoint joblib; otras versiones pueden fallar o dar resultados distintos.
- El archivo `weight/best_model.pth` es un bundle joblib, no un state dict de PyTorch; cargarlo con `torch.load` fallara.
- La particion train/test es fija y no debe regenerarse; alterarla invalida la comparacion con los resultados publicados.
- Los datos no estan en Hugging Face: hay que descargarlos de ModelScope y respetar la union por `case_uid`.
- Los ficheros JSON de validacion archivados hacen referencia al hash del fichero de entrenamiento original; las predicciones recargadas desde el bundle publicado deben verificarse por separado.
- Licencias separadas: el codigo del modelo es Apache 2.0, pero los datos de origen son CC BY 4.0; el uso comercial debe cumplir ambas.
- Riesgo de sobreajuste a la configuracion concreta del canal ondulado parcialmente poroso estudiada; no es un surrogate general para cualquier geometria.
- No se documentan sesgos eticos relevantes por tratarse de un modelo fisico, pero si existe el riesgo de usar predicciones fuera de dominio sin validacion CFD.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/WavyChannel-RF-ThermoHydraulics
- Dataset en ModelScope: https://www.modelscope.cn/datasets/OneScience/WavyChannel-ThermoHydraulics
- Datos originales (Mendeley Data v4): https://data.mendeley.com/datasets/5b5n3cg32n/4
- DOI de los datos: https://doi.org/10.17632/5b5n3cg32n.4
- Articulo asociado: https://doi.org/10.1016/j.aitf.2026.100051
- Repositorio OneScience en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio OneSkills en GitHub: https://github.com/onescience-ai/oneskills
- Repositorio OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio OneSkills en Gitee: https://gitee.com/onescience-ai/oneskills
