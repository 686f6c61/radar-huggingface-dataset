# weathernext-community/weathernext2-model3

## Resumen

WeatherNext 2 (model3) es un modelo global de prediccion meteorologica a medio plazo desarrollado por Google DeepMind y Google Research, publicado en la comunidad de Hugging Face `weathernext-community`. Cada pasada hacia delante avanza el estado de la atmosfera 6 horas sobre una rejilla de 0,25 grados de latitud/longitud (721x1440), prediciendo 13 niveles de presion de temperatura, geopotencial, viento y humedad, junto con campos de superficie, precipitacion, vientos a 100 m y un conjunto de diagnosticos de ciclones tropicales.

El modelo pertenece a la familia de las Functional Generative Networks (FGN): en lugar de inyectar un campo de ruido en la entrada o ejecutar un muestreador de difusion, extrae un unico vector de ruido de 32 dimensiones por miembro del ensemble y lo utiliza para modular la escala y el desplazamiento de cada capa de normalizacion. Una extraccion produce una prediccion autoconsistente, y un ensemble es simplemente varias extracciones dispuestas en la dimension de batch.

Este repositorio contiene los pesos del entrenamiento numero 3 (`model3`), con datos hasta 2024 y ajuste fino para inicializacion a partir de analisis operativos ECMWF HRES. Con 215,4 millones de parametros, es un modelo compacto en comparacion con los grandes modelos de lenguaje, pero especializado en un dominio cientifico con requisitos de precision fisica elevados. Su relevancia radica en que ofrece prediccion probabilistica global de alta resolucion con un coste computacional muy inferior al de los sistemas numericos tradicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Functional Generative Network (FGN) sobre grafo/mesh, con modulacion de normalizacion por ruido |
| Parametros totales | 215.424.547 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje); ventana temporal de 2 pasos de 6 h para inicializacion |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo meteorologico, no linguistico) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |
| Resolucion espacial | 0,25 grados (721x1440) |
| Nodos de malla | 40.962 |
| Paso temporal | 6 horas por pasada |
| Niveles de presion | 13 |
| Dimension del vector de ruido | 32 |

## Arquitectura y entrenamiento

WeatherNext 2 es una Functional Generative Network que opera sobre una representacion en malla (mesh) de 40.962 nodos que cubre el globo a 0,25 grados de resolucion. A diferencia de los modelos generativos basados en difusion, no inyecta ruido en la entrada ni ejecuta un muestreador iterativo: cada miembro del ensemble recibe un vector de ruido de 32 dimensiones que modula la escala y el desplazamiento de todas las capas de normalizacion de la red. Esto permite generar un ensemble completo en una sola pasada por miembro, con el ensemble mapeado directamente a la dimension de batch.

El checkpoint `model3` corresponde al entrenamiento numero 3 de la familia WeatherNext2, con datos hasta 2024 y ajuste fino para inicializacion desde analisis operativos ECMWF HRES. El modelo predice campos normalizados y requiere un `WeatherNext2FeatureExtractor` que gestiona la normalizacion, los forzamientos temporales (clock forcings) y la conversion de vuelta a unidades fisicas. La inicializacion requiere dos fotogramas cronologicos de analisis HRES separados por 6 horas, con latitud ascendente, los niveles de presion del checkpoint y todos los campos de entrada configurados, incluidos los campos estaticos. El modelo tambien requiere entradas de viento a 100 m, que no estan presentes en los conjuntos de datos de muestra publicados. El soporte en Transformers aun no esta en una version publicada y depende del PR huggingface/transformers#47874.

## Capacidades

- Prediccion meteorologica global a medio plazo con paso de 6 horas por pasada.
- Prediccion de 13 niveles de presion de temperatura, geopotencial, viento y humedad.
- Prediccion de campos de superficie, precipitacion y vientos a 100 m.
- Diagnosticos de ciclones tropicales.
- Generacion de ensembles mediante extraccion de ruido: `num_members` miembros con pesos compartidos y ruido independiente.
- Rollout autorregresivo multi-paso mediante `generate()`, con muestreo de ruido nuevo en cada paso de 6 horas.
- Ensembles multimodelo combinando los cuatro checkpoints entrenados de forma independiente (model1, model2, model3, model4).
- No soporta tool calling, agentes ni capacidades multilingues: es un modelo de dominio cientifico, no un modelo de lenguaje.

## Casos de uso

- Prediccion operativa a medio plazo: el modelo genera una pasada cada 6 horas sobre rejilla global de 0,25 grados, adecuado para producir pronosticos deterministicos y probabilisticos con un coste muy inferior a los modelos numericos tradicionales.
- Generacion de ensembles probabilisticos: con `num_members=8` o superior se obtiene una distribucion de pronosticos autoconsistentes, util para cuantificar incertidumbre en previsiones de temperatura y precipitacion.
- Prediccion de riesgo de ciclones tropicales: los diagnosticos de ciclones incluidos permiten alimentar sistemas de alerta temprana en regiones costeras.
- Planificacion energetica: los pronosticos de viento a 100 m y temperatura a 2 m alimentan modelos de prevision de generacion eolica y demanda electrica.
- Investigacion climatica y meteorologica: el modelo sirve como referencia para estudiar la generacion de ensembles y comparar con sistemas numericos clasicos.
- Rollouts de varios dias: con `num_steps=20` se obtiene un pronostico a 5 dias, util para planificacion agricola y logistica.
- Ensembles multimodelo: la combinacion de model1 a model4 permite agrupar extracciones independientes de cada entrenamiento para mejorar la calibracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 215,4 M de parametros en safetensors (2,2 GB de repo), la inferencia en fp32 requiere aproximadamente 1 GB de pesos mas activaciones; en fp16/bf16 se reduce a la mitad. Los ensembles escalan linealmente con `num_members` en la dimension de batch.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM puede ejecutar el modelo en fp16. Para ensembles grandes o rollouts de varios pasos se recomienda A100 o H100.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4070, RTX 4090 y superiores, siempre que se ajuste el `batch_size` para limitar las filas evaluadas simultaneamente.
- Opciones de despliegue: Transformers (rama `add-weathernext2` de kashif hasta que se fusione el PR #47874), con `device_map="auto"` y `torch.no_grad()`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Nodos de malla | Vientos 100 m | Licencia |
|---|---|---|---|---|---|
| WeatherNext2 (model1) | 183,8 M | 0,25 grados | 40.962 | si | cc-by-4.0 |
| WeatherNextCyclones | 183,8 M | 0,25 grados | 40.962 | no | cc-by-4.0 |
| WeatherNext2 model3 (este) | 215,4 M | 0,25 grados | 40.962 | si | cc-by-4.0 |

Los cuatro checkpoints de WeatherNext2 (model1 a model4) comparten arquitectura y difieren en el entrenamiento; model1 es el checkpoint por defecto. WeatherNextCyclones es una variante especializada en ciclones tropicales que prescinde de los vientos a 100 m. No se dispone de datos de benchmarks comparativos entre variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El soporte en Transformers no esta en una version publicada: requiere instalar la rama `add-weathernext2` del repositorio de kashif hasta que se fusione el PR #47874.
- El checkpoint requiere entradas de viento a 100 m que no estan presentes en los conjuntos de datos de muestra publicados, lo que complica la reproduccion directa del ejemplo.
- La inicializacion exige dos fotogramas de analisis HRES separados 6 horas, con latitud ascendente y los niveles de presion del checkpoint; un preprocesado incorrecto produce predicciones invalidas.
- El ruido lo muestrea el procesador, no el forward del modelo: no debe pasarse un segundo argumento `noise` ni repetir la mascara sobre los miembros del ensemble.
- `seconds_since_epoch` debe ser el tiempo valido del primer pronostico, no el ultimo fotograma de condicionamiento.
- Es un modelo de dominio cientifico: no soporta lenguaje natural, tool calling ni agentes, y no debe evaluarse con benchmarks de LLM.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero los pronosticos probabilisticos pueden desviarse en eventos extremos fuera de la distribucion de entrenamiento.
- Licencia cc-by-4.0: permite uso comercial con atribucion, pero conviene revisar los terminos de los datos HRES de inicializacion.
- Solo 36 descargas y 0 likes en el momento de la consulta: comunidad pequena y poca validacion externa disponible.

## Enlaces

- Hugging Face: https://huggingface.co/weathernext-community/weathernext2-model3
- Checkpoint por defecto (model1): https://huggingface.co/weathernext-community/weathernext2
- Variante de ciclones: https://huggingface.co/weathernext-community/weathernext-cyclones
- Checkpoint model2: https://huggingface.co/weathernext-community/weathernext2-model2
- Checkpoint model4: https://huggingface.co/weathernext-community/weathernext2-model4
- PR de Transformers: https://github.com/huggingface/transformers/pull/47874
- Demo oficial: https://github.com/google-deepmind/weathernext/blob/main/docs/weathernext2/wn2_demo.ipynb
- Documentacion del modelo: https://github.com/kashif/transformers/blob/add-weathernext2/docs/source/en/model_doc/weathernext2.md
- Paper: https://arxiv.org/abs/2506.10772
