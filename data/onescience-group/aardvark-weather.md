# OneScience-Group/Aardvark-Weather

## Resumen

Aardvark-Weather es un paquete de modelo publicado por OneScience-Group que reproduce el pipeline de inferencia del modelo Aardvark Weather, un sistema de prediccion meteorologica de extremo a extremo presentado en el articulo *End-to-end data-driven weather prediction* (Nature, 2025). A diferencia de los modelos de prediccion numerica clasica, Aardvark transforma observaciones multimodales (satelite, estaciones, barcos y radiosondas) directamente en un estado atmosferico global en rejilla y en predicciones a nivel de estacion, sin pasar por un ciclo de asimilacion de datos convencional.

El paquete incluye los pesos oficiales del encoder, el procesador de pronostico a un dia y el decodificador de temperatura a 2 metros (TAS), junto con el codigo de entrenamiento e inferencia empaquetado en la libreria `onescience`. Genera un estado global de 24 variables en rejilla de 1,5 grados (121 x 240 puntos) y temperatura a 2 m en 8.719 estaciones. El repositorio ocupa 1,3 GB y esta orientado a verificar la conectividad del pipeline oficial y a permitir fine-tuning del decodificador.

Es relevante ahora porque demuestra un flujo AI4S (IA para la ciencia) reproducible sobre pesos oficiales, aunque el propio autor advierte que los resultados actuales constituyen una verificacion de extremo a extremo y no reproducen las metricas RMSE/MAE del articulo. La adaptacion cubre solo el pronostico a un dia de TAS, no el pronostico completo a diez dias descrito en la publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multimodal de tres etapas: observation encoder, global forecast processor y station decoder (PyTorch) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada multimodal de observaciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | other |
| Formato de pesos | checkpoints PyTorch (epoch_96, epoch_0, epoch_18); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un pipeline de tres modulos encadenados. El encoder procesa observaciones multimodales (satelite, estaciones, barcos y radiosondas) y produce una representacion latente; el procesador de pronostico a un dia genera el estado global en rejilla; y el decodificador TAS produce temperatura a 2 m en 8.719 estaciones. La salida global es de 24 variables sobre una rejilla de 1,5 grados con forma `[1, 121, 240, 24]`, y la salida de estaciones es `[1, 8719]`. El paquete incluye los checkpoints `encoder/epoch_96`, `processor/forecast_1/epoch_0` y `decoder/tas/lt_1/epoch_18`, junto con datos de rejilla y factores de normalizacion.

En cuanto al entrenamiento, el articulo original describe un preentrenamiento por etapas seguido de unas 25.000 iteraciones de fine-tuning de extremo a extremo. El paquete de OneScience ofrece un bucle de entrenamiento configurable con validacion, early stopping, planificador de learning rate y checkpoints best/last, y por defecto congela encoder y procesador entrenando solo el decodificador TAS; con `--train-modules all` permite el fine-tuning conjunto de todo el modelo. No se detalla en la informacion disponible el numero de tokens ni la composicion exacta del dataset de entrenamiento original.

## Capacidades

- Prediccion meteorologica global en rejilla: genera un estado de 24 variables a 1,5 grados de resolucion (121 x 240) para el horizonte de un dia.
- Prediccion a nivel de estacion: temperatura a 2 m en 8.719 estaciones.
- Procesamiento multimodal de observaciones: satelite, estaciones terrestres, barcos y radiosondas como entrada del encoder.
- Verificacion de modelos oficiales: inspeccion de muestras, configuracion y checkpoints oficiales.
- Fine-tuning configurable: entrenamiento solo del decodificador o conjunto de todo el modelo.
- Reanudacion de entrenamiento desde checkpoint y evaluacion con metricas en espacio normalizado.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- Capacidades multilingues limitadas a en y zh segun los metadatos.

## Casos de uso

- Verificacion de reproducibilidad cientifica: cargar los pesos oficiales y el sample incluido para comprobar que el pipeline encoder-procesador-decodificador produce salidas con las formas esperadas (`[1,121,240,24]` y `[1,8719]`), util como test de integracion en un entorno AI4S.
- Investigacion en prediccion meteorologica data-driven: servir de base para experimentar con fine-tuning del decodificador TAS sobre nuevos datos con esquema oficial, comparando frente a la linea base del articulo.
- Generacion de campos globales de temperatura: obtener un estado atmosferico de 24 variables a 1,5 grados para un dia, adecuado para analisis exploratorio o como entrada de modelos downstream.
- Prototipado de servicios de temperatura en estaciones: producir predicciones de temperatura a 2 m en 8.719 estaciones para evaluar la viabilidad de un producto de pronostico localizado.
- Docencia y formacion en AI4S: el paquete incluye scripts de entrenamiento, inferencia e inspeccion de resultados, lo que permite ilustrar un pipeline cientifico completo con datos y pesos reales.
- Benchmarking de infraestructura: medir tiempos de inferencia y consumo de GPU/DCU con los pesos oficiales para dimensionar despliegues de modelos cientificos.
- Integracion en plataformas OneCode: el paquete esta pensado para ejecutarse desde el entorno OneCode de programacion AI4S de un clic.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El propio autor indica que los resultados actuales constituyen una verificacion de conectividad y extremo a extremo y no reproducen las metricas RMSE/MAE del articulo; las metricas `normalized_mae` y `normalized_rmse` se calculan en el espacio normalizado del sample oficial y no son comparables con las metricas en unidades fisicas de la publicacion.

## Requisitos de hardware

- Inferencia con los pesos oficiales requiere GPU NVIDIA; tambien hay soporte para entorno DCU.
- CPU valida solo para inspeccion de recursos y checkpoints; no se recomienda para inferencia completa.
- VRAM estimada: no disponible (el repositorio ocupa 1,3 GB, pero no se detalla el consumo en inferencia).
- GPU recomendadas: no disponible; el autor solo indica GPU NVIDIA o DCU sin modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: scripts `scripts/inference.py`, `scripts/train.py` y `scripts/result.py` sobre la libreria `onescience[earth-gpu]` o `onescience[earth-dcu]`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aardvark-Weather (este paquete) | no disponible | 1,5 grados, 24 variables; 8.719 estaciones; horizonte 1 dia | Verificacion end-to-end, sin metricas del paper | other | Hugging Face |
| GraphCast (DeepMind) | no disponible | 0,25 grados, horizonte 10 dias | no disponible en esta informacion | no disponible | no disponible |
| Pangu-Weather (Huawei) | no disponible | 0,25 grados, horizonte 7 dias | no disponible en esta informacion | no disponible | no disponible |

No se dispone de datos de rendimiento comparables en la informacion proporcionada para establecer una comparacion cuantitativa rigurosa.

## Limitaciones y advertencias

- El paquete solo cubre el pronostico a un dia de temperatura TAS; no implementa el pronostico a diez dias ni la salida de viento a 10 m descritos en el articulo.
- Los resultados actuales no reproducen las metricas RMSE/MAE del articulo; son una verificacion de conectividad.
- Las metricas `normalized_mae` y `normalized_rmse` estan en espacio normalizado y no son comparables con las del paper en unidades fisicas.
- El entrenamiento con un unico sample oficial reutiliza la misma tarea para entrenamiento y validacion, por lo que no constituye una validacion independiente ni aporta diversidad de datos.
- La licencia es "other" y no se detallan los terminos exactos; es necesario revisar las condiciones antes de un uso comercial.
- Requiere GPU NVIDIA o DCU para inferencia; el rendimiento en CPU no es representativo.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso.
- Riesgo de sesgos y alucinacion en el sentido meteorologico: no hay informacion sobre el dominio de entrenamiento ni sobre el comportamiento fuera de la distribucion.
- Idiomas declarados limitados a en y zh en los metadatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/Aardvark-Weather
- Articulo en Nature: https://www.nature.com/articles/s41586-025-08897-0
- Codigo oficial: https://github.com/anna-allen/aardvark-weather-public
- Pesos oficiales (dataset): https://huggingface.co/datasets/av555/aardvark-weather
- Dataset del paquete: https://huggingface.co/datasets/OneScience/Aardvark-Weather
- Entorno OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
