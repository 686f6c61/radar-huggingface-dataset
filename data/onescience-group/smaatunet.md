# OneScience-Group/SmaAtUNet

## Resumen

SmaAt-UNet es una red neuronal convolucional ligera disenada especificamente para la prediccion inmediata de precipitaciones (precipitation nowcasting). El modelo toma como entrada secuencias de mapas de radar de precipitacion y predice la distribucion de precipitacion en varios pasos temporales futuros. Fue propuesto por investigadores de la Universidad de Maastricht y combina una arquitectura U-Net con el Convolutional Block Attention Module (CBAM) y convoluciones separables en profundidad, lo que permite mantener un rendimiento competitivo con un numero reducido de parametros.

Este repositorio concreto (OneScience-Group/SmaAtUNet) es una reproduccion de ingenieria independiente de las especificaciones publicas del paper original, orientada a validar flujos de trabajo de entrenamiento, inferencia y evaluacion sobre datos sinteticos. No se trata de un modelo de lenguaje: es un modelo de vision por computador para regresion de imagenes meteorologicas, con entradas de 12 mapas de radar de 288x288 pixeles y salidas de 6 mapas de prediccion a intervalos de 5 minutos.

Es relevante para desarrolladores e investigadores que necesiten un punto de partida reproducible y ligero para tareas de nowcasting, ya que el repositorio incluye scripts de entrenamiento, inferencia, evaluacion y visualizacion, ademas de soporte para entrenamiento distribuido con torchrun.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Attention U-Net con CBAM y convoluciones separables en profundidad |
| Parametros totales | no disponible (el paper lo describe como "ligero"; no se indica cifra exacta en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de 12 mapas de radar de 288x288 pixeles |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de idioma del repositorio; el modelo no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt) para checkpoints de entrenamiento; no se distribuyen pesos preentrenados |

## Arquitectura y entrenamiento

SmaAt-UNet es una variante de U-Net que incorpora dos innovaciones principales: el Convolutional Block Attention Module (CBAM), que aplica atencion secuencial sobre canales y regiones espaciales para realzar las caracteristicas mas relevantes, y convoluciones separables en profundidad (depthwise-separable convolutions) que reducen el coste computacional y el numero de parametros frente a convoluciones estandar. El modelo opera como un regresor de imagenes: recibe 12 mapas consecutivos de precipitacion de radar (60 minutos a intervalos de 5 minutos) y emite 6 mapas de prediccion (30 minutos).

Segun el paper original, el modelo se entreno con aproximadamente 420.000 mapas de radar de precipitacion del KNMI neerlandes correspondientes al periodo 2016-2019, a intervalos de 5 minutos, y se evaluo tambien sobre datos binarios de cobertura nubosa de Francia. En este repositorio de reproduccion no se incluyen pesos preentrenados ni datos reales: se proporcionan secuencias de radar sinteticas normalizadas con las mismas dimensiones que la tarea oficial (entrada 12x288x288, objetivo 6x288x288) para validar el flujo de trabajo de ingenieria. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de vision.

## Capacidades

- Prediccion de precipitacion a corto plazo: genera 6 mapas consecutivos de precipitacion futura (30 minutos) a partir de 12 mapas historicos (60 minutos).
- Regresion multi-paso de imagenes: produce multiples pasos temporales en una sola pasada.
- Extraccion de caracteristicas con atencion: CBAM realza canales y regiones espaciales relevantes, y el repositorio permite generar y guardar mapas de atencion.
- Prediccion de cobertura nubosa: el paper evalua el modelo tambien sobre datos binarios de nubosidad.
- Evaluacion integrada: calculo de MSE, MAE, Precision, Recall, F1, CSI, FAR y HSS.
- Entrenamiento distribuido: soporte para data-parallel con torchrun en multiples GPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso textual ni capacidades multilingues: es un modelo puramente visual y meteorologico.

## Casos de uso

- Nowcasting de precipitacion operativo: dado un historico de 60 minutos de radar, el modelo predice los proximos 30 minutos en 6 mapas, adecuado para alertas meteorologicas a muy corto plazo en servicios de proteccion civil.
- Validacion de pipelines de meteorologia: el repositorio incluye datos sinteticos y scripts para verificar extremo a extremo el entrenamiento, la inferencia, la evaluacion y la visualizacion antes de pasar a datos reales.
- Investigacion academica en nowcasting: sirve como linea base ligera para comparar con arquitecturas mas pesadas (ConvLSTM, MetNet, etc.) gracias a su bajo coste de parametros.
- Prediccion de cobertura nubosa: el mismo modelo puede adaptarse a tareas de segmentacion binaria de nubes, como se evaluo en el paper con datos franceses.
- Entrenamiento distribuido en clusters: con torchrun y 8 procesos por nodo se puede escalar el entrenamiento sobre grandes volumenes de mapas de radar.
- Generacion de mapas de atencion para interpretabilidad: util para analizar que regiones del radar influyen en la prediccion, gracias a los mapas de atencion que exporta el script de inferencia.
- Prototipado en GPU de consumo o incluso CPU: al ser un modelo ligero, permite validar configuraciones con muestras reducidas antes de desplegar en hardware mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio indica explicitamente que los resultados sobre datos sinteticos solo validan el flujo de trabajo de ingenieria y no representan las metricas del paper sobre el conjunto de test real de radar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un modelo convolucional ligero con entradas de 12x288x288, la huella de memoria es reducida y cabe holgadamente en GPU de consumo.
- GPU recomendadas: se recomienda GPU o DCU; para entrenamiento distribuido se documenta el uso de 8 procesos por nodo con torchrun.
- Compatibilidad con GPU de consumo: si, el modelo esta disenado para ser ligero; se puede usar CPU para validacion de conectividad con la configuracion de muestra pequena por defecto.
- Opciones de despliegue: scripts propios en PyTorch (train.py, inference.py, result.py); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Entorno DCU: requiere DTK 25.04.2 o superior (o la version recomendada por OneScience para el cluster actual).

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas como ConvLSTM, MetNet o variantes de U-Net para nowcasting. La comparativa cualitativa se limita a lo siguiente:

| Modelo | Tipo | Parametros | Contexto de entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmaAt-UNet (este repo) | Attention U-Net + CBAM | no disponible (ligero) | 12 mapas 288x288 | Apache 2.0 | Reproduccion sin pesos preentrenados |
| U-Net estandar | CNN encoder-decoder | mayor que SmaAt-UNet | variable | variable | Amplia |
| ConvLSTM | RNN convolucional | no disponible | secuencias | variable | Amplia |

## Limitaciones y advertencias

- No se distribuyen pesos preentrenados: el repositorio no incluye checkpoints sinteticos ni entrenados, por lo que el usuario debe entrenar desde cero.
- Los datos incluidos son sinteticos: las metricas obtenidas no representan el rendimiento real del paper sobre radar neerlandes o frances.
- Modelo puramente visual: no procesa texto, no soporta tool calling ni agentes, y la etiqueta de idioma "en" no implica capacidades linguisticas.
- Riesgo de sobreajuste al dominio: entrenado (en el paper) con radar del KNMI, su generalizacion a otras redes de radar o regiones geograficas no esta garantizada.
- Ventana temporal fija: la entrada esta limitada a 12 mapas y la salida a 6; no admite secuencias mas largas sin cambios en la arquitectura.
- Licencia Apache 2.0 permite uso comercial, pero el uso de codigo y datos de terceros queda sujeto a sus propias licencias y terminos.
- Alucinacion en sentido estricto no aplica, pero el modelo puede generar predicciones fisicamente inconsistentes en eventos extremos o con datos de entrada ruidosos.
- No se documentan sesgos especificos; en datos meteorologicos el sesgo dependera de la distribucion geografica y temporal del conjunto de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/SmaAtUNet
- Paper (arXiv): https://arxiv.org/abs/2007.04417
- Repositorio principal OneScience en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio de skills OneScience en GitHub: https://github.com/onescience-ai/oneskills
- Repositorio principal OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio de skills OneScience en Gitee: https://gitee.com/onescience-ai/oneskills
- Entorno OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
