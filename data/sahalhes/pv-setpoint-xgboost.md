# sahalhes/pv-setpoint-xgboost

## Resumen

Los modelos PV Set-Point XGBoost son una familia de 12 regresores XGBoost (con exportaciones ONNX equivalentes) que predicen el punto de consigna de potencia activa (P, en kW) y reactiva (Q, en kVAr) de seis inversores fotovoltaicos a partir de 12 variables meteorologicas y electricas. El autor es sahalhes y el trabajo reproduce el articulo arXiv:2412.01054 en el contexto del conjunto de datos DKASC de Alice Springs. Cada par de modelos se entrena de forma independiente por inversor, de modo que el repositorio contiene los artefactos 70_P, 70_Q, 79_P, 79_Q, 93_P, 93_Q, 218_P, 218_Q, 213_P, 213_Q, 73_P y 73_Q.

No se trata de un modelo de lenguaje ni de una red neuronal profunda: son arboles de decision potenciados por gradiente, ligeros (repo de 0,0 GB), pensados para inferencia en el borde (edge computing) y para integrarse en la logica de control de inversores solares. La entrada es un vector fijo de 12 caracteristicas en un orden estricto (corriente, tension de sitio, temperatura, humedad relativa, GHI, DHI, GTI, velocidad y direccion del viento, precipitacion, hour_sin y hour_cos) y la salida es un escalar. La relevancia actual reside en su latencia (10-17 microsegundos por inferencia en CPU) y en la paridad float32 garantizada entre el modelo nativo y el exportado a ONNX.

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones significativas. El entrenamiento se realizo sobre datos de mayo y junio de 2024 remuestreados a 15 minutos (2334 filas de entrenamiento y 584 de test por modelo), aunque la model card tambien documenta una expansion a ano completo 2024 sobre diez sistemas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XGBoost (gradient boosted decision trees), con exportacion ONNX |
| Parametros totales | no disponible (arboles de decision; no aplica el concepto de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de 12 caracteristicas) |
| Tipos de cuantizacion | no disponible; exportacion float32 a ONNX |
| Idiomas soportados | no aplica (modelo numerico, sin capacidad linguistica) |
| Licencia | Apache 2.0 |
| Formato de pesos | XGBoost nativo y ONNX (float32) |

## Arquitectura y entrenamiento

Cada uno de los 12 modelos es un regresor XGBoost independiente que aprende una funcion de las 12 caracteristicas de entrada hacia un unico objetivo escalar (P en kW o Q en kVAr). No hay atencion, ni capas, ni representaciones latentes: el modelo es un ensamblado de arboles de decision que se entrena minimizando una perdida de regresion sobre las 2334 filas de entrenamiento por modelo. Las caracteristicas horarias se codifican de forma ciclica mediante hour_sin y hour_cos, lo que evita discontinuidades en la frontera del dia.

Los datos provienen de DKASC Alice Springs (mayo y junio de 2024, remuestreo a 15 minutos, solo filas de luz diurna). La validacion se realiza sobre 584 filas de test por modelo. El objetivo Q es sintetico: DKASC no mide potencia reactiva, de modo que se genera con una curva Volt-VAR `Q = Cap * 0.48 * clip((V/230 - 1.0)/0.06, -1, 1)` derivada de la tension de sitio medida. Esto implica que los modelos Q validan la tuberia completa y la capacidad de ajustar una consigna guiada por tension, pero no reproducen el hallazgo de Q medida del articulo original. La exportacion a ONNX en float32 mantiene una diferencia absoluta maxima de 1,4e-5 frente al modelo nativo en todo el conjunto de test.

## Capacidades

- Prediccion de potencia activa (P, kW) por inversor a partir de variables meteorologicas y electricas.
- Prediccion de consigna de potencia reactiva (Q, kVAr) mediante curva Volt-VAR sintetica.
- Inferencia de muy baja latencia (10-17 microsegundos por muestra en CPU).
- Exportacion ONNX con paridad float32 verificada (diferencia maxima 1,4e-5).
- Ejecucion en entornos de borde sin GPU (CPUExecutionProvider de onnxruntime).
- Entrenamiento por inversor: seis pares de modelos especializados, uno por fuente (70, 79, 93, 218, 213, 73).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Control de consigna en inversores fotovoltaicos: el modelo predice P y Q a partir de las condiciones instantaneas y permite generar set-points en tiempo real dentro del bucle de control del inversor, con latencias de decenas de microsegundos compatibles con ciclos de control de milisegundos.
- Gestion de reactiva en redes de distribucion: la curva Volt-VAR sintetica permite simular y validar estrategias de soporte de tension en el punto de conexion, usando la tension de sitio como variable de entrada.
- Despliegue en hardware de borde: al ejecutarse en ONNX Runtime sobre CPU y ocupar un repositorio de 0,0 GB, los modelos caben en pasarelas industriales, Raspberry Pi o controladores de planta sin GPU.
- Reproduccion de investigacion: sirve como referencia reproducible del articulo arXiv:2412.01054, con metricas y baselines (SVR, regresion lineal) documentados por modelo.
- Prototipado rapido de gemelos digitales de planta: los 12 modelos permiten construir un gemelo de los seis inversores para simulacion de escenarios meteorologicos.
- Validacion de pipelines MLOps en energia: la paridad ONNX y las metricas por modelo facilitan pruebas de regresion en CI/CD antes de desplegar actualizaciones de control.
- Analisis de sensibilidad meteorologica: al ser arboles de decision, permiten estudiar la contribucion de cada variable (irradiancia, temperatura, viento) a la consigna de potencia.

## Benchmarks y rendimiento

Resultados en el conjunto de test (584 filas por modelo). R2 mas alto es mejor; MAPE expresado como porcentaje de la capacidad del inversor (RMSE / capacidad x 100).

| Modelo | Cap. (kW) | R2 XGB | R2 SVM | R2 Lin. | MAPE XGB % | MAPE SVM % | MAPE Lin. % | Latencia ONNX (us) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 70_P | 5,0 | 0,999940 | 0,998204 | 0,998786 | 0,1887 | 1,0354 | 0,8510 | 15,93 |
| 70_Q | 5,0 | 0,999963 | 0,969998 | 0,983224 | 0,0329 | 0,9321 | 0,6970 | 10,24 |
| 79_P | 7,0 | 0,999966 | 0,998916 | 0,999899 | 0,1488 | 0,8452 | 0,2574 | 15,41 |
| 79_Q | 7,0 | 0,999964 | 0,981091 | 0,983233 | 0,0324 | 0,7400 | 0,6968 | 11,61 |
| 93_P | 6,0 | 0,999951 | 0,998613 | 0,999847 | 0,1803 | 0,9572 | 0,3180 | 16,38 |
| 93_Q | 6,0 | 0,999966 | 0,976824 | 0,984140 | 0,0312 | 0,8192 | 0,6777 | 10,39 |
| 218_P | 5,2 | 0,999952 | 0,998975 | 0,999379 | 0,2311 | 1,0724 | 0,8342 | 15,99 |
| 218_Q | 5,2 | 0,999964 | 0,971457 | 0,982784 | 0,0321 | 0,9092 | 0,7061 | 10,15 |
| 213_P | 6,1 | 0,999924 | 0,999094 | 0,999577 | 0,2642 | 0,9094 | 0,6217 | 16,19 |
| 213_Q | 6,1 | 0,999964 | 0,977738 | 0,986751 | 0,0324 | 0,8029 | 0,6194 | 10,42 |
| 73_P | 5,0 | 0,999924 | 0,998503 | 0,999520 | 0,2573 | 1,1453 | 0,6484 | 16,60 |
| 73_Q | 5,0 | 0,999965 | 0,969955 | 0,987452 | 0,0321 | 0,9328 | 0,6028 | 10,04 |

La model card tambien documenta una expansion a ano completo 2024 sobre diez sistemas (212, 213, 214, 218, 70, 73, 79 y otros), con R2 de XGB para P entre 0,9999 y 1,0000 y MAPE entre 0,18 % y 0,28 %, y para Q con R2 entre 0,9616 y 0,9992. El lote completo de 584 filas se infiere en 2-4 ms.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; los modelos se ejecutan en CPU y no requieren GPU.
- GPU recomendadas: ninguna necesaria. Cualquier GPU es valida pero innecesaria.
- Cabe en cualquier GPU de consumo y en hardware de borde sin GPU (Raspberry Pi, pasarelas industriales).
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider), XGBoost nativo, integracion en servicios Python.
- Latencia: 10-17 microsegundos por inferencia individual en CPU; 2-4 ms para el lote completo de 584 filas.
- Throughput estimado: del orden de decenas de miles de inferencias por segundo en un solo nucleo, segun la latencia medida.

## Comparativa con modelos similares

| Modelo | Tipo | R2 (P, rango) | MAPE P (%) | Licencia | Despliegue |
|---|---|---|---|---|---|
| PV Set-Point XGBoost | XGBoost + ONNX | 0,9999-1,0000 | 0,15-0,28 | Apache 2.0 | CPU, borde |
| Baseline SVM (SVR, RBF) | SVM | 0,9974-0,9991 | 0,85-1,37 | no disponible | CPU |
| Baseline regresion lineal | Regresion lineal | 0,9986-0,9996 | 0,26-0,96 | no disponible | CPU |

Los baselines SVM y regresion lineal forman parte del propio estudio de reproduccion y se incluyen en la model card como referencia interna. No se dispone de comparacion con otros modelos publicos de prediccion de set-points fotovoltaicos en la informacion proporcionada.

## Limitaciones y advertencias

- El objetivo Q es sintetico (curva Volt-VAR), no una medicion real; los resultados de Q no reproducen el hallazgo de Q medida del articulo original.
- Entrenamiento limitado a mayo y junio de 2024 en el conjunto principal; la generalizacion estacional depende de la expansion a ano completo documentada aparte.
- Solo filas de luz diurna: el modelo no cubre comportamiento nocturno.
- Entrada fija de 12 caracteristicas en orden estricto; cualquier cambio de orden o de escala invalida las predicciones.
- Un modelo por inversor: no hay generalizacion entre fuentes sin reentrenamiento.
- No es un modelo linguistico; no soporta texto, razonamiento ni agentes.
- Riesgo de sobreajuste a las condiciones especificas de Alice Springs (clima desertico).
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- No se han documentado sesgos en la informacion disponible, si bien la cobertura geografica y temporal limitada constituye un sesgo implicito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sahalhes/pv-setpoint-xgboost
- Dataset: https://huggingface.co/datasets/sahalhes/dkasc-6inverter-setpoints
- Articulo de referencia: https://arxiv.org/abs/2412.01054
