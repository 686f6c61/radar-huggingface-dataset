# OpenSTEF/chronos-2-small-onnx

## Resumen

`OpenSTEF/chronos-2-small-onnx` es una exportación a formato ONNX del modelo fundacional de series temporales `autogluon/chronos-2-small`, publicada por el proyecto OpenSTEF (Open Short-Term Energy Forecasting) para su uso en infraestructura de predicción energética. El repositorio no contiene pesos reentrenados ni ajustados: se trata de una conversión de grafo que reimplementa operadores no soportados por el trazador de ONNX y corrige un buffer de frecuencias de rotary embedding que el cargador original dejaba sin inicializar.

El modelo resuelve el problema de forecasting de series temporales multivariante con covariables futuras, orientado a horizontes de hasta 1344 pasos (14 días a resolución de 15 minutos) y ventanas de contexto de hasta 5760 pasos (60 días). Su relevancia radica en que permite ejecutar Chronos-2 sin dependencia de PyTorch, con variantes estáticas compatibles con CoreML y variantes dinámicas para contextos y horizontes variables, lo que facilita el despliegue en entornos de producción con restricciones de tamaño o de runtime.

El repositorio ocupa 0,8 GB e incluye tres variantes de pesos: fp32 estática, fp32 dinámica e int8 dinámica. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional de series temporales (Chronos-2), arquitectura interna no detallada en la informacion disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | Hasta 5760 pasos (60 dias a resolucion de 15 minutos) en la variante estatica; libre en run time en las dinamicas |
| Horizonte de prediccion | Hasta 1344 pasos (14 dias) en variantes dinamicas; 672 pasos (7 dias) en la estatica |
| Tipos de cuantizacion | fp32 e int8 |
| Idiomas soportados | No disponible (modelo numerico de series temporales, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`chronos-2-small_static.onnx`, `chronos-2-small.onnx`, `chronos-2-small_int8.onnx`) |
| Libreria | onnx |
| Tamano del repo | 0,8 GB |
| Modelo base | `autogluon/chronos-2-small` |
| Exporter | `openstef-checkpoints` @ `032364a387b1219dda6e92ba70c4f46cebf2ced5` |
| Tooling de exportacion | onnx 1.22.0, onnxruntime 1.27.0, torch 2.12.1+cpu |
| Fecha de exportacion | 2026-12-07T08:59:34+00:00 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `autogluon/chronos-2-small` (numero de capas, dimensiones, mecanismo de atencion o datos de entrenamiento). Lo que si se documenta es el proceso de exportacion: los pesos no se reentrenan ni se ajustan, y la conversión a ONNX realiza dos modificaciones a nivel de grafo, ambas verificadas contra el modelo de referencia de PyTorch:

- Reimplementacion de operadores que el trazador de ONNX no soporta: media y suma con consciencia de NaN, `arcsinh` y el reshape de parches, sustituidos por operadores ONNX equivalentes.
- Recalculo del buffer de frecuencias de rotary embedding, que el cargador original dejaba sin inicializar.

La exportacion produce variantes con formas estaticas (todas las dimensiones congeladas) y dinamicas (ejes de entrada libres en tiempo de ejecucion). Las variantes dinamicas permiten variar la longitud de contexto, el horizonte y el numero de series de covariables; las estaticas fijan todo a una ventana concreta, lo que las hace aptas para CoreML y con carga mas rapida.

La desviacion maxima frente a la referencia en PyTorch es de `7.629e-05` para las variantes fp32 y de `13.6` para la variante int8, segun la tabla de variantes de la model card.

## Capacidades

- Prediccion de series temporales univariantes y multivariantes con covariables futuras (hasta 3 covariables en la variante estatica).
- Soporte de mascaras de atencion (`attention_mask`) y de mascaras de covariables futuras (`future_covariates_mask`).
- Manejo de valores NaN en la entrada mediante operadores con consciencia de NaN reimplementados en el grafo ONNX.
- Agrupacion de series mediante `group_ids`, lo que permite procesar lotes de series relacionadas.
- Horizontes de prediccion variables en las variantes dinamicas, hasta 1344 pasos.
- Ejecucion sin PyTorch, unicamente con ONNX Runtime.
- Compatibilidad con CoreML en la variante estatica fp32.
- No se documentan capacidades de generacion de texto, codigo, vision, tool calling ni agentes; el modelo es exclusivamente numerico para forecasting.

## Casos de uso

- Prediccion de carga electrica a corto plazo en redes de distribucion: con contexto de 60 dias a 15 minutos y horizonte de 7 dias, el modelo estatica encaja directamente en los flujos de OpenSTEF para predecir demanda agregada por subestacion o feeder, usando temperatura y calendario como covariables futuras.
- Programacion de generacion renovable: las variantes dinamicas permiten ajustar el horizonte hasta 14 dias para planificar despacho de parques eolicos o solares a partir de series historicas de produccion y covariables meteorologicas previstas.
- Gestion de baterias y almacenamiento: el horizonte de 672 a 1344 pasos a resolucion de 15 minutos cubre las ventanas tipicas de arbitraje diario y semanal, permitiendo optimizar ciclos de carga y descarga con previsiones de precio y demanda.
- Deteccion de anomalias en series industriales: el modelo puede generar la prediccion esperada de una senal y compararla con el valor observado; la variante int8 reduce el tamano del despliegue en gateways o equipos de borde.
- Despliegue en entornos sin PyTorch: al ejecutarse solo con ONNX Runtime, se integra en servicios escritos en C++, C#, Java o Rust, o en dispositivos con CoreML, sin arrastrar el stack de PyTorch.
- Forecasting multivariante con covariables exogenas: el grafo estatico acepta un lote de 4 series (objetivo mas 3 covariables) con mascaras, adecuado para predecir simultaneamente demanda, temperatura, precio y generacion en un mismo horizonte.
- Evaluacion comparativa de pipelines de prediccion: la variante dinamica permite barrer configuraciones de contexto y horizonte sin reexportar el modelo, util para seleccionar la ventana optima por caso de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento documentados son las desviaciones maximas frente a la referencia en PyTorch:

| Variante | Precision | Formas estaticas | Desviacion maxima vs torch |
|---|---|---|---|
| `chronos-2-small_static.onnx` | fp32 | si | 7.629e-05 |
| `chronos-2-small.onnx` | fp32 | no | 7.629e-05 |
| `chronos-2-small_int8.onnx` | int8 | no | 13.6 |

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El repositorio ocupa 0,8 GB, lo que da una cota superior del espacio en disco necesario para los tres archivos de pesos; la memoria en ejecucion depende del tamano de lote, contexto y horizonte.
- GPU recomendadas: no disponibles. Al ejecutarse con ONNX Runtime, puede correr en CPU o en GPU segun el provider de ejecucion configurado (CUDA, CoreML, etc.), pero no se documentan modelos concretos.
- Cabe en GPU de consumo: no se especifica. El tamano del repositorio (0,8 GB) sugiere que la variante fp32 individual es manejable en GPUs de consumo, pero no hay confirmacion en la informacion disponible.
- Opciones de despliegue: ONNX Runtime (unica libreria declarada), con soporte de CoreML para la variante estatica fp32. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La unica comparacion documentada es frente a la referencia en PyTorch del propio modelo base (`autogluon/chronos-2-small`), con las desviaciones indicadas en la seccion de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `OpenSTEF/chronos-2-small-onnx` | No disponible | Hasta 5760 pasos (estatica) | Apache 2.0 | ONNX | Exportacion sin reentrenar de `autogluon/chronos-2-small` |
| `autogluon/chronos-2-small` | No disponible | No disponible | Apache 2.0 | PyTorch (safetensors, no confirmado) | Modelo base de referencia |
| Otros modelos de forecasting | No disponible | No disponible | No disponible | No disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- La variante estatica solo acepta una ventana fija: lote de 4 series, contexto de 5760 pasos y horizonte de 672 pasos. Para cualquier otra configuracion hay que usar una variante dinamica.
- La variante int8 presenta una desviacion maxima de 13.6 frente a la referencia en PyTorch, muy superior a la de las variantes fp32 (`7.629e-05`). Debe validarse su precision en el caso de uso concreto antes de llevarla a produccion.
- Las variantes dinamicas se exportaron con grafos de 672 pasos y el eje de salida libre; aunque aceptan horizontes de hasta 1344 pasos, no hay datos de rendimiento para horizontes superiores a 672.
- El modelo no se ha reentrenado ni ajustado: cualquier sesgo o limitacion del modelo base `autogluon/chronos-2-small` se hereda integramente.
- No se documentan idiomas soportados ni sesgos conocidos; al ser un modelo numerico de series temporales, las consideraciones linguisticas no aplican, pero si las derivadas de los datos de entrenamiento del modelo base, que no se detallan.
- La licencia Apache 2.0 permite uso comercial, pero la atribucion y los derechos sobre los pesos permanecen en los autores originales; en trabajos de investigacion debe citarse el trabajo de `autogluon/chronos-2-small`.
- El tooling `openstef-checkpoints` esta bajo MPL-2.0, licencia que no se extiende a los pesos.
- No hay informacion sobre latencia, throughput ni requisitos de memoria en ejecucion, por lo que el dimensionamiento de produccion debe medirse empiricamente.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un uso muy limitado y poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenSTEF/chronos-2-small-onnx
- Modelo base: https://huggingface.co/autogluon/chronos-2-small
- OpenSTEF (repositorio): https://github.com/OpenSTEF/openstef
- Exporter `openstef-checkpoints`: https://github.com/OpenSTEF/openstef-checkpoints
