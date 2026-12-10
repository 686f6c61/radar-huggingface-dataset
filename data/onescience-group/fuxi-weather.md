# OneScience-Group/FuXi-Weather

## Resumen

FuXi-Weather es un sistema de aprendizaje automatico de extremo a extremo que transforma observaciones satelitales en crudo en predicciones meteorologicas globales. Lo desarrollan equipos de la Shanghai Academy of Artificial Intelligence for Science, la Universidad de Fudan, la CMA (China Meteorological Administration) y colaboradores. El sistema encadena un modulo de asimilacion de datos (FuXi-DA) con modelos de prediccion en cascada de corto y medio plazo, y resuelve el problema de pasar de observaciones dispersas a un estado atmosferico global coherente sin depender de un ciclo clasico de asimilacion variacional.

El repositorio de Hugging Face es una reproduccion de ingenieria independiente de las especificaciones publicas del sistema, no los pesos oficiales. Se entrena con ERA5, radiancias de microondas de tres satelites en orbita polar y ocultaciones radio de GNSS, y soporta ciclos de asimilacion cada seis horas con predicciones hasta diez dias. La arquitectura combina asimilacion en espacio latente enmascarada con modelos de prediccion en cascada; el articulo asociado se publico en Nature Communications.

Es relevante porque demuestra un flujo completo de datos a prediccion, evitando la separacion tradicional entre analisis y modelo numerico, y porque el codigo de reproduccion es abierto bajo Apache 2.0, lo que facilita su validacion y extension en entornos de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema en cascada: asimilacion en espacio latente enmascarada (FuXi-DA) mas modelos de prediccion de corto y medio plazo |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana temporal de ciclo de 6 horas y horizonte de prediccion de hasta 10 dias) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 (repositorio); articulo original CC BY-NC-ND 4.0; pesos originales sujetos a sus propios terminos |
| Formato de pesos | no incluidos en el repositorio (`weight/` vacio); pesos oficiales en Zenodo |

## Arquitectura y entrenamiento

El sistema se estructura en dos etapas. Primero, FuXi-DA realiza asimilacion de datos en un espacio latente enmascarado: fusiona observaciones satelitales dispersas (radiancias de microondas de tres satelites polares y ocultaciones radio GNSS) con el campo de fondo de la prediccion previa para producir un analisis global. Despues, una cascada de modelos de prediccion de corto y medio plazo genera las salidas a distintos horizontes temporales. El entrenamiento optimiza conjuntamente los objetivos de analisis y de prediccion, lo que acopla ambas etapas en lugar de tratarlas como modulos independientes.

Los datos de entrenamiento incluyen ERA5 como referencia de estado atmosferico, ademas de las observaciones satelitales mencionadas. El ciclo operativo es de seis horas: cada ciclo actualiza el analisis global y lanza la prediccion. La inferencia produce salidas con forma `[2,12,20,16,16]` en la configuracion de cascada, y la evaluacion reporta RMSE por tiempo de adelanto en `result/evaluation/`. No se detalla en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (poco probables en un modelo meteorologico).

## Capacidades

- Asimilacion de datos satelitales: fusion de observaciones dispersas (microondas y radio ocultacion) con campos de fondo para generar analisis globales.
- Prediccion meteorologica global: modelos en cascada de corto y medio plazo con horizonte de hasta diez dias.
- Ciclo de analisis cada seis horas: actualizacion continua del estado global y relanzamiento de predicciones.
- Entrenamiento multi-GPU mediante `torchrun` con soporte para GPU y DCU (aceleradores domesticos con DTK compatible).
- Evaluacion integrada: calculo de RMSE por tiempo de adelanto y utilidades de visualizacion.
- Ejecucion en CPU para configuracion de prueba (smoke test) y en GPU/DCU para entrenamiento e inferencia reales.
- No soporta tool calling, agentes ni razonamiento multi-paso en el sentido de los LLM; es un modelo cientifico de dominio especifico.

## Casos de uso

- Asimilacion operativa de satelites: usar FuXi-DA para fusionar radiancias de microondas y ocultaciones GNSS con el fondo de la prediccion anterior, generando un analisis global cada seis horas sin un sistema variacional clasico.
- Prediccion global a medio plazo: encadenar los modelos de corto y medio plazo para producir pronosticos de hasta diez dias, utiles en investigacion climatica y validacion de modelos numericos.
- Ciclos de analisis-prediccion continuos: desplegar el sistema en un bucle de seis horas para mantener un estado atmosferico actualizado, apropiado para experimentos de prediccion por conjuntos.
- Reproduccion y validacion cientifica: ejecutar los scripts de entrenamiento, inferencia y evaluacion para replicar los resultados del articulo y comparar RMSE por tiempo de adelanto.
- Investigacion en asimilacion de datos: modificar el modulo de asimilacion latente para probar nuevas fuentes de observacion o esquemas de enmascaramiento.
- Formacion y docencia: usar la configuracion de prueba en CPU y los datos sinteticos (`fake_data.py`) para ilustrar el flujo completo de un sistema de prediccion ML sin necesidad de grandes recursos.
- Entrenamiento distribuido en clusters: aprovechar el soporte de `torchrun` y DCU para escalar el entrenamiento en infraestructura con aceleradores domesticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion reporta RMSE por tiempo de adelanto en `result/evaluation/`, pero no se incluyen cifras concretas ni comparaciones numericas con otros sistemas.

## Requisitos de hardware

- VRAM estimada: no disponible; depende del tamano de los modelos de asimilacion y prediccion, no especificado.
- GPU recomendadas: no disponible; la model card solo indica que se use GPU o DCU cuando este disponible.
- GPU de consumo: no confirmado; la configuracion por defecto en CPU es solo para pruebas (smoke test), no para inferencia real.
- Aceleradores DCU: soportados con una version compatible de DTK.
- Opciones de despliegue: scripts propios de PyTorch (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto temporal | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| FuXi-Weather (esta ficha) | Asimilacion + prediccion en cascada | Ciclo 6 h, hasta 10 dias | Apache 2.0 (repo); articulo CC BY-NC-ND 4.0 | Repo sin pesos; pesos en Zenodo |
| FuXi (original) | Prediccion meteorologica | No disponible en la informacion | Sujeta a terminos propios | Zenodo (record 10401602) |
| Modelos numericos clasicos (p. ej. IFS) | Asimilacion variacional + modelo fisico | Ciclos operativos | Propietaria/institucional | No aplica |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no incluye pesos entrenados (`weight/` vacio); para usar el modelo real hay que descargarlos de Zenodo y respetar sus terminos.
- Es una reproduccion de ingenieria independiente, no la implementacion oficial; puede divergir de los resultados del articulo.
- El articulo original esta bajo CC BY-NC-ND 4.0, lo que restringe usos comerciales y obras derivadas del propio articulo; la licencia Apache 2.0 del repositorio no cubre los pesos ni los datos originales.
- Idioma limitado a ingles en la documentacion y metadatos.
- Dominio estrictamente meteorologico: no es un modelo de lenguaje general y no soporta tareas de texto, codigo o agentes.
- Riesgo de error acumulado en cascada: los errores del analisis se propagan a la prediccion y crecen con el tiempo de adelanto.
- Dependencia de datos satelitales especificos (tres satelites polares y GNSS); cambios en la disponibilidad de observaciones pueden degradar la asimilacion.
- No se documentan sesgos ni evaluaciones de robustez fuera de las condiciones de entrenamiento.
- Para produccion se requiere GPU o DCU; la configuracion en CPU es solo de prueba.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/FuXi-Weather
- Articulo: https://doi.org/10.1038/s41467-025-62024-1
- Pesos FuXi: https://zenodo.org/records/10401602
- Pesos FuXi Weather (paper): https://zenodo.org/records/15762985
