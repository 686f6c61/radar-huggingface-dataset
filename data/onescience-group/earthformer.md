# OneScience-Group/Earthformer

## Resumen

Earthformer es un modelo de Transformer espacio-temporal disenado especificamente para la prediccion de sistemas terrestres, como meteorologia y clima. Fue propuesto originalmente por investigadores de Amazon Web Services (AWS) en colaboracion con la Universidad de Ciencia y Tecnologia de Hong Kong, y esta implementacion concreta corre a cargo de OneScience-Group como reproduccion del paper original. Su innovacion principal es un mecanismo de atencion denominado Cuboid Attention, que reduce el coste computacional de los Transformers convencionales al procesar datos geofisicos de alta dimension.

El modelo aborda un problema practico: los Transformers estandar escalan de forma cuadratica con el numero de tokens, lo que resulta prohibitivo cuando se trabaja con volumenes de datos espacio-temporales de alta resolucion como los del dataset SEVIR. Earthformer reorganiza la atencion en bloques tridimensionales (cuboides) que capturan dependencias locales y globales de forma eficiente.

Esta ficha corresponde al repositorio OneScience-Group/Earthformer, una reproduccion con scripts de entrenamiento, inferencia y evaluacion sobre datos SEVIR, con soporte para GPU y DCU. Es relevante para investigadores que necesiten un pipeline reproducible de prediccion meteorologica a corto plazo con datos radar, aunque conviene senalar que los pesos entrenados aun no estan disponibles publicamente segun la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer espacio-temporal con Cuboid Attention |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (operando sobre secuencias espacio-temporales de SEVIR) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (documentacion y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt) |
| Framework | PyTorch |
| Dataset de entrenamiento | SEVIR |
| Paper | arXiv:2207.05833 |

## Arquitectura y entrenamiento

Earthformer es un Transformer espacio-temporal cuyo componente central es el Cuboid Attention. En lugar de aplicar atencion global sobre todos los tokens de una secuencia espacio-temporal (coste cuadratico), el modelo descompone el tensor de entrada en cuboides tridimensionales (dimensiones temporales y espaciales) y aplica atencion dentro y entre cuboides. Esto permite capturar dependencias locales de alta resolucion y dependencias globales a mayor escala con un coste computacional mucho menor que la atencion densa. La arquitectura esta pensada para datos de tipo rejilla, como imagenes de radar o satelite en secuencias temporales.

El entrenamiento en esta reproduccion se realiza sobre el dataset SEVIR, que contiene secuencias de imagenes radar para prediccion meteorologica a corto plazo. Los scripts permiten entrenamiento desde inicializacion aleatoria (`script/train.py`) y entrenamiento multi-GPU mediante `torchrun`. La model card indica que los pesos entrenados sobre SEVIR se encuentran en la carpeta `weights/` pero que los archivos se subiran proximamente, por lo que a fecha de la informacion disponible no hay checkpoints publicados. No se detalla en la informacion proporcionada el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en un modelo de prediccion cientifica).

## Capacidades

- Prediccion espacio-temporal de variables meteorologicas sobre rejillas de datos radar (dataset SEVIR).
- Modelado de dependencias locales y globales en datos geofisicos de alta dimension mediante Cuboid Attention.
- Entrenamiento reproducible desde cero con scripts proporcionados (single-GPU y multi-GPU con `torchrun`).
- Inferencia sobre checkpoints entrenados, con salida en formato `.npz`.
- Evaluacion y visualizacion de resultados de prediccion (`script/result.py`).
- Generacion de datos sinteticos para validacion del pipeline (`script/fake_data.py`), incluyendo configuracion con dimensiones espaciales oficiales de SEVIR (384x384).
- Soporte de ejecucion en GPU (CUDA) y DCU (aceleradores domesticos, con DTK 25.04.2 o superior).
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues conversacionales.

## Casos de uso

- Prediccion meteorologica a corto plazo (nowcasting): entrenar el modelo sobre secuencias SEVIR para predecir la evolucion de campos de precipitacion radar en los siguientes fotogramas temporales, aprovechando la atencion espacio-temporal para capturar tanto estructuras locales como patrones de mayor escala.
- Investigacion en modelos espacio-temporales: usar la implementacion como base reproducible para experimentar con variantes de Cuboid Attention y comparar con otros enfoques de prediccion cientifica.
- Validacion rapida de pipelines: generar datos sinteticos con `script/fake_data.py` para verificar carga de datos, entrenamiento, inferencia y visualizacion antes de lanzar experimentos costosos sobre datos reales.
- Entrenamiento distribuido a escala: lanzar entrenamiento multi-GPU con `torchrun --nproc_per_node=8` para reducir tiempos de entrenamiento en clusters con NVIDIA o DCU.
- Reproduccion de resultados academicos: ejecutar el pipeline completo para replicar los experimentos del paper original sobre SEVIR y servir como referencia en publicaciones.
- Despliegue en infraestructura con aceleradores domesticos: ejecutar entrenamiento e inferencia en DCU con DTK, util en entornos donde no se dispone de GPUs NVIDIA.
- Evaluacion comparativa de modelos meteorologicos: utilizar los scripts de evaluacion y visualizacion para comparar predicciones de Earthformer con otros modelos de nowcasting sobre el mismo conjunto de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas numericas (como CSI, MSE o MAE sobre SEVIR) ni comparaciones cuantitativas con otros modelos. Ademas, los pesos entrenados aun no estan disponibles, por lo que no es posible verificar el rendimiento de esta reproduccion concreta.

## Requisitos de hardware

- Entrenamiento e inferencia requieren GPU o DCU reconocida por PyTorch; la CPU solo sirve para generar datos sinteticos y verificar configuracion, no para ejecutar los scripts de entrenamiento e inferencia actuales.
- VRAM estimada: no disponible en la informacion proporcionada (depende del tamano del modelo y de la resolucion espacio-temporal de entrada; SEVIR opera a 384x384).
- GPU recomendadas: no especificadas. El entrenamiento multi-GPU usa el backend NCCL, por lo que se recomiendan GPUs NVIDIA con soporte CUDA y comunicacion multi-GPU (por ejemplo, A100 o H100 en cluster). No se confirma compatibilidad con GPUs de consumo.
- DCU: requiere DTK 25.04.2 o superior (o la version recomendada por OneScience para el cluster).
- Opciones de despliegue: scripts propios de PyTorch (`script/train.py`, `script/inference.py`, `script/result.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Earthformer (esta reproduccion) | Transformer espacio-temporal (Cuboid Attention) | no disponible | no disponible | Apache 2.0 | Pesos aun no publicados; scripts disponibles |
| Earthformer original (AWS/UST) | Transformer espacio-temporal (Cuboid Attention) | no disponible | no disponible | Apache 2.0 | Implementacion oficial en GitHub |
| Otros modelos de nowcasting (p. ej. ConvLSTM, PredRNN) | Redes recurrentes espacio-temporales | no disponible | no disponible | variable | Implementaciones publicas |

No se dispone de datos cuantitativos de rendimiento para establecer una comparacion numerica con alternativas. La comparacion se limita a categoria, licencia y disponibilidad.

## Limitaciones y advertencias

- Los pesos entrenados sobre SEVIR aun no estan publicados; la model card indica que se subiran proximamente, por lo que no es posible usar el modelo directamente sin entrenarlo.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, ni capacidades conversacionales o multilingues.
- La CPU no es suficiente para entrenamiento ni inferencia; se requiere GPU o DCU.
- El rendimiento depende de la calidad y del protocolo de datos SEVIR; los datos sinteticos solo sirven para validar el pipeline y no representan la calidad de prediccion real.
- No se han publicado metricas de rendimiento en la informacion disponible, por lo que no se puede verificar la fidelidad de la reproduccion respecto al paper original.
- Posibles sesgos y limitaciones inherentes a los datos SEVIR (cobertura geografica y temporal limitada a la region y periodo del dataset).
- Riesgo de sobreajuste si se entrena con los hiperparametros por defecto sin validacion adecuada.
- La licencia Apache 2.0 cubre el codigo, pero el uso de los datos SEVIR queda sujeto a las condiciones de sus respectivos proyectos.
- Para produccion, es necesario validar el modelo con datos reales y establecer procedimientos de monitorizacion y reentrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/Earthformer
- Paper original: https://arxiv.org/abs/2207.05833
- Repositorio OneScience en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio de skills en GitHub: https://github.com/onescience-ai/oneskills
- Repositorio OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio de skills en Gitee: https://gitee.com/onescience-ai/oneskills
- Entorno OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
