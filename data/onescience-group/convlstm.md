# OneScience-Group/ConvLSTM

## Resumen

ConvLSTM es una red neuronal recurrente convolucional disenada para la prediccion de secuencias espaciotemporales. Fue propuesta originalmente por investigadores de la Universidad de Ciencia y Tecnologia de Hong Kong (HKUST) y el Observatorio de Hong Kong en el articulo "Convolutional LSTM Network: A Machine Learning Approach for Precipitation Nowcasting" (NIPS 2015). El modelo sustituye las transformaciones entrada-a-estado y estado-a-estado del LSTM clasico por convoluciones espaciales, lo que permite modelar correlaciones espaciales locales sin perder las dependencias temporales de largo plazo.

El repositorio de Hugging Face `OneScience-Group/ConvLSTM` es una reproduccion de ingenieria independiente de las especificaciones publicadas en el articulo original, integrada en el ecosistema OneScience para ciencia de datos terrestre (Earth Science). No se trata de un modelo de lenguaje: es un modelo de vision y series temporales orientado a la prediccion de precipitaciones a corto plazo (nowcasting) a partir de mapas de radar historicos.

La relevancia actual del modelo radica en su valor como referencia clasica y reproducible para tareas de prediccion espaciotemporal, y en que este repositorio concreto proporciona un flujo de trabajo completo de entrenamiento, inferencia, evaluacion y visualizacion con datos sinteticos, lo que facilita validar la infraestructura antes de escalar a datos reales. El repositorio no incluye pesos entrenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvLSTM (red recurrente convolucional, encoder-forecaster) |
| Parametros totales | no disponible (depende de la configuracion de canales ocultos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 5 frames de entrada; 15 frames de prediccion (secuencias de 20 frames en total) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de la model card; el modelo no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (`.pt`); no se distribuyen pesos entrenados en el repositorio |

## Arquitectura y entrenamiento

ConvLSTM es una extension del LSTM en la que las multiplicaciones matriciales de las puertas de entrada, olvido y salida se reemplazan por operaciones de convolucion 2D. Esto permite que el estado oculto retenga informacion espacial estructurada, algo que un LSTM denso pierde al aplanar la entrada. La implementacion del repositorio emplea una estructura encoder-forecaster: dos capas de encoder y dos capas de forecaster, convoluciones de 3x3, conexiones peephole por canal y la longitud de prediccion completa (15 pasos).

Segun la model card, el modelo original se entreno y evaluo con los 97 dias de mayor precipitacion de los datos de radar meteorologico de Hong Kong entre 2011 y 2013, ademas de secuencias sinteticas Moving-MNIST. Sin embargo, este repositorio concreto no incluye pesos entrenados ni el checkpoint original en Theano que menciona el articulo; solo proporciona un conjunto de datos sintetico (20 imagenes de eco de radar de 100x100 pixeles en `float32`, a intervalos de 6 minutos) para validar el flujo de trabajo de ingenieria. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable dado que no es un modelo generativo de lenguaje.

## Capacidades

- Prediccion de secuencias espaciotemporales: genera los 15 frames futuros a partir de 5 frames historicos de radar.
- Modelado conjunto de correlaciones espaciales y temporales mediante puertas convolucionales.
- Prediccion multi-paso de imagenes a traves de la estructura encoder-forecaster.
- Evaluacion meteorologica: conversion de ecos de radar a tasas de precipitacion mediante la relacion Z-R y calculo de Rainfall-MSE, CSI, FAR, POD y correlacion por paso temporal.
- Entrenamiento distribuido con `torchrun` (data-parallel multi-GPU).
- Soporte de GPU y DCU (aceleradores domesticos, con DTK 25.04.2 o superior).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso simbolico ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Nowcasting de precipitaciones: dado un historial de 5 mapas de radar, predecir los proximos 15 pasos (90 minutos a intervalos de 6 minutos) para alertas meteorologicas tempranas; el modelo esta disenado especificamente para esta tarea.
- Prediccion de video y movimiento: las secuencias Moving-MNIST del articulo original demuestran su utilidad para anticipar frames futuros en videos sinteticos, aplicable a seguimiento de objetos.
- Validacion de flujos de trabajo de IA cientifica: el repositorio permite comprobar de extremo a extremo el entrenamiento, la inferencia, la evaluacion y la visualizacion con datos sinteticos antes de invertir en datos reales.
- Prototipado de modelos meteorologicos: sirve como linea base clasica contra la que comparar arquitecturas mas modernas (Transformers espaciotemporales, Graph Neural Networks) en tareas de nowcasting.
- Entrenamiento distribuido en clusters: con `torchrun` y 8 procesos por nodo se puede escalar el entrenamiento a datos de radar de mayor resolucion.
- Investigacion academica y docencia: implementacion de referencia en PyTorch de un modelo historico de 2015, util para estudiar mecanismos de puertas convolucionales y su reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las metricas calculadas sobre los datos sinteticos solo validan el flujo de ingenieria y no representan el rendimiento sobre los datos de radar reales del articulo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del numero de canales ocultos y del tamano de las imagenes de entrada. Con la configuracion sintetica (100x100, canales reducidos) es muy baja.
- GPU recomendadas: cualquier GPU moderna con soporte CUDA; la model card recomienda GPU o DCU, sin especificar modelos concretos.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer actual con la configuracion por defecto reducida; no se confirma en la informacion disponible.
- Opciones de despliegue: scripts PyTorch del propio repositorio (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.
- Entorno: Python 3.11, paquete `onescience[earth-gpu]` o `onescience[earth-dcu]`; para DCU se requiere DTK 25.04.2 o superior.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / secuencia | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConvLSTM (este repositorio) | RNN convolucional encoder-forecaster | 5 frames de entrada, 15 de salida | no disponible | Apache 2.0 | Codigo en HF, sin pesos entrenados |
| PredRNN / PredRNN++ | RNN espaciotemporal con memoria | variable | no disponible | no disponible | Implementaciones academicas |
| Earthformer | Transformer espaciotemporal cubico | variable | no disponible | no disponible | Implementaciones de investigacion |
| MetNet / GraphCast | Redes meteorologicas a gran escala | global | millones a miles de millones | no disponible | Pesos publicados por sus autores |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El repositorio no incluye pesos entrenados ni el checkpoint original del articulo; es necesario entrenar desde cero.
- Los datos incluidos son sinteticos y no representan la distribucion real de los datos de radar; las metricas obtenidas no son extrapolables.
- El modelo original se entreno con datos de Hong Kong (2011-2013); su generalizacion a otras regiones o regimenes climaticos no esta documentada.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni razonamiento simbolico, y la etiqueta de idioma "en" es meramente administrativa.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si existe riesgo de predicciones fisicamente inconsistentes en escenarios fuera de distribucion.
- La licencia Apache 2.0 permite uso comercial del codigo, pero el uso de datos de terceros queda sujeto a sus propias licencias y terminos.
- Para produccion se recomienda validar con datos reales de radar y comparar con lineas base fisicas antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OneScience-Group/ConvLSTM
- Articulo original (NIPS 2015): https://papers.nips.cc/paper_files/paper/2015/hash/07563a3fe3bbe7e3ba84431ad9d055af-Abstract.html
- Repositorio OneScience en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio de skills en GitHub: https://github.com/onescience-ai/oneskills
- Repositorio OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio de skills en Gitee: https://gitee.com/onescience-ai/oneskills
- Entorno OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
