# OneScience-Group/ClimateNet

## Resumen

ClimateNet es un modelo de segmentación semántica a nivel de píxel diseñado para la detección de fenómenos meteorológicos extremos en datos climáticos: ciclones tropicales (TC) y ríos atmosféricos (AR). Fue propuesto originalmente por equipos de LBNL, UC Berkeley, ETH Zurich, NVIDIA y NCAR, y publicado en *Geoscientific Model Development* (2021). El repositorio de Hugging Face, mantenido por OneScience-Group, es una reproducción de ingeniería independiente de las especificaciones públicas del modelo, no los pesos oficiales.

El modelo emplea una arquitectura DeepLabv3+ adaptada a campos atmosféricos de cuatro canales procedentes del modelo CAM5.1, junto con máscaras de segmentación etiquetadas por expertos. Su salida es una clasificación por píxel en tres clases: fondo, ciclón tropical y río atmosférico. Esto permite analizar eventos extremos en simulaciones climáticas y experimentos de calentamiento, así como extraer estadísticas de precipitación condicionadas a la ocurrencia de dichos eventos.

Es relevante porque cubre una tarea de nicho con impacto directo en la investigación climática: la identificación objetiva y reproducible de eventos extremos en grandes volúmenes de datos de reanálisis y simulaciones. El repositorio no incluye pesos entrenados; remite al portal de NERSC para obtenerlos. La licencia del repositorio es Apache 2.0, mientras que el paper original se publica bajo CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepLabv3+ (segmentación semántica, encoder-decoder con ASPP) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión/segmentación, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés, en documentación y metadatos) |
| Licencia | Apache 2.0 (repositorio); paper original CC BY 4.0 |
| Formato de pesos | no disponible (no se incluyen pesos en el repositorio; se remite a portal NERSC) |

## Arquitectura y entrenamiento

La arquitectura es DeepLabv3+, una red de segmentación semántica que combina un backbone convolucional con un módulo ASPP (Atrous Spatial Pyramid Pooling) para capturar contexto multiescala, y un decodificador que refina los bordes de la segmentación. En este caso, la entrada son campos atmosféricos de cuatro canales derivados de CAM5.1 (modelo atmosférico del sistema CESM), y la salida es una máscara por píxel con tres clases: fondo, ciclón tropical y río atmosférico.

El entrenamiento se realizó con máscaras de segmentación etiquetadas por expertos sobre dichos campos. La función de pérdida empleada es entropía cruzada ponderada, lo que compensa el desequilibrio entre clases (los píxeles de fondo son mayoritarios frente a los de TC y AR). El repositorio de OneScience-Group describe el flujo de entrenamiento reproducible mediante scripts (`fake_data.py`, `train.py`, `inference.py`, `result.py`) y soporte para entrenamiento multi-GPU con `torchrun`. No se especifican en la información disponible el número de tokens ni la composición exacta del dataset más allá de los campos CAM5.1 y las máscaras expertas. No se menciona RLHF ni DPO, al no ser un modelo generativo de lenguaje.

## Capacidades

- Segmentación semántica por píxel en tres clases: fondo, ciclón tropical (TC) y río atmosférico (AR).
- Detección de eventos meteorológicos extremos en campos atmosféricos de cuatro canales (CAM5.1).
- Transferencia de segmentación a experimentos de calentamiento climático (climate scenarios).
- Análisis de precipitación condicionada a eventos (conditional precipitation): extracción de estadísticas de precipitación asociadas a TC y AR.
- Evaluación con métricas de segmentación: IoU por clase e IoU medio.
- Entrenamiento multi-GPU mediante `torchrun`.
- Ejecución en GPU, DCU (con DTK 25.04.2) o CPU para validación de conectividad con configuración de muestra pequeña.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso, al no ser un modelo de lenguaje.
- Capacidades multilingües: no aplica; la documentación está en inglés y chino, pero el modelo no procesa texto.

## Casos de uso

- **Detección de ciclones tropicales en simulaciones climáticas**: el modelo clasifica cada píxel de los campos CAM5.1 como TC, AR o fondo, permitiendo identificar y rastrear ciclones en grandes volúmenes de salida de modelos climáticos sin intervención manual.
- **Identificación de ríos atmosféricos en reanálisis y simulaciones**: se usa para marcar regiones de río atmosférico en campos de humedad y viento, facilitando el estudio de eventos de precipitación extrema asociados.
- **Análisis de precipitación condicionada a eventos**: combinando la máscara de segmentación con campos de precipitación, se pueden extraer distribuciones de precipitación únicamente en píxeles de TC o AR, útil para estudios de atribución y extremos.
- **Transferencia a experimentos de calentamiento**: el modelo entrenado en clima histórico puede aplicarse a simulaciones de escenarios futuros (warming experiments) para evaluar cambios en la frecuencia e intensidad de eventos extremos.
- **Validación y benchmarking de modelos climáticos**: sirve como herramienta de evaluación objetiva de la representación de TC y AR en distintos modelos atmosféricos, comparando sus salidas segmentadas.
- **Pipeline de investigación reproducible con ModelScope/OneCode**: los scripts permiten validar datos, entrenamiento, inferencia, métricas de segmentación y visualización en un flujo reproducible, adecuado para equipos de investigación que necesitan replicar resultados.
- **Entrenamiento multi-GPU en clústeres**: mediante `torchrun` se puede escalar el entrenamiento a múltiples procesos, útil para reentrenar con datasets más grandes o ajustar el modelo a nuevos dominios climáticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Se recomienda GPU o DCU para entrenamiento e inferencia; la CPU solo se aconseja para validación de conectividad con la configuración de muestra pequeña por defecto.
- Usuarios de DCU deben instalar DTK 25.04.2 o una versión compatible recomendada por OneScience.
- Entorno GPU: se sugiere crear un entorno Conda con Python 3.11 y librerías `libstdcxx-ng=12`, `libgcc-ng=12`, `gcc_linux-64=12`, `gxx_linux-64=12`, e instalar `onescience[earth-gpu]`.
- Entorno DCU: instalar `onescience[earth-dcu]` tras activar DTK y Conda.
- No se especifican modelos de GPU concretos (A100, H100, RTX 4090) ni VRAM estimada en la información disponible.
- Despliegue: scripts de PyTorch (`train.py`, `inference.py`) y entrenamiento multi-GPU con `torchrun`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (segmentación de eventos climáticos extremos) con parámetros, contexto o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El repositorio no incluye pesos entrenados (`weight/` vacío); para usar el modelo es necesario obtener los pesos oficiales en el portal de NERSC, lo que añade un paso externo y posibles dependencias de acceso.
- Es una reproducción de ingeniería independiente, no los pesos ni el código oficiales; los resultados pueden diferir de los publicados en el paper original.
- El modelo está entrenado con campos CAM5.1 de cuatro canales; su aplicación a otros modelos atmosféricos o variables de entrada distintas puede requerir reentrenamiento o ajuste fino.
- Solo distingue tres clases (fondo, TC, AR); no detecta otros fenómenos extremos (por ejemplo, olas de calor, sequías o ciclones extratropicales) salvo que se reentrene.
- Riesgo de falsos positivos y negativos en regiones con patrones atmosféricos ambiguos; la evaluación debe hacerse con IoU por clase y revisión experta.
- La licencia Apache 2.0 aplica al repositorio; el paper original es CC BY 4.0, pero los modelos, código y datos oficiales conservan sus propios términos, que deben verificarse antes de uso comercial.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling ni agentes; cualquier uso en esos contextos es inadecuado.
- La documentación está en inglés y chino; no hay soporte oficial en castellano.
- No se especifican sesgos conocidos más allá del desequilibrio de clases inherente al problema, mitigado con entropía cruzada ponderada.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/ClimateNet
- Paper original (GMD): https://doi.org/10.5194/gmd-14-107-2021
- Portal de pesos y datos oficiales (NERSC): https://portal.nersc.gov/project/ClimateNet/
- Repositorio de paquetes OneScience (índice pip): http://mirrors.onescience.ai:3141/pypi/simple/
