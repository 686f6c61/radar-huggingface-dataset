# SJTU-DENG-Lab/CoDance-phy

## Resumen

CoDance-phy es un modelo de generacion de video condicionada por imagen (image-to-video) desarrollado por SJTU-DENG-Lab, en colaboracion con la Huazhong University of Science and Technology, la East China Normal University y la Hong Kong Polytechnic University. Se construye como un ajuste fino del modelo base nvidia/Cosmos3-Nano y su proposito es predecir como se desarrollara un evento fisico a partir de una imagen inicial y una descripcion textual breve, generando los cinco segundos siguientes de video.

La aportacion principal es el metodo CoDanceRL, un esquema de aprendizaje por refuerzo acoplado que entrena de forma conjunta un razonador vision-lenguaje y un generador de video utilizando como senal de recompensa la comparacion con grabaciones reales de movimiento (regiones de movimiento y trayectorias de puntos). El modelo se distribuye en formato diffusers/safetensors con un tamano de repositorio de 34,9 GB y se evalua en benchmarks de fisica como Physics-IQ Verified, RBench y WorldArena.

Es relevante porque aborda una de las debilidades mas persistentes de los generadores de video: la incoherencia fisica (objetos que no caen, trayectorias imposibles, colisiones mal resueltas). CoDance-phy obtiene un IQ-Score de 48,3 en Physics-IQ Verified, frente a 34,8 del modelo base Cosmos3-Nano y 37,6 de su version con SFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generador de video condicionado por imagen derivado de nvidia/Cosmos3-Nano, acoplado a un razonador vision-lenguaje entrenado con RL |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

CoDance-phy parte del checkpoint nvidia/Cosmos3-Nano y aplica un entrenamiento de refuerzo acoplado denominado CoDanceRL. El bucle de entrenamiento muestrea varias descripciones de lo que podria ocurrir tras un fotograma dado y, para cada descripcion, genera varios videos. Cada video se compara con la continuacion real grabada usando regiones de movimiento y trayectorias de puntos; las diferencias entre videos generados bajo una misma descripcion guian al generador, mientras que la recompensa media de cada descripcion guia al razonador. De este modo, el razonador aprende a proponer descripciones fisicamente plausibles y el generador aprende a renderizarlas con fidelidad fisica.

Los pesos se publican como un ajuste fino sobre Cosmos3-Nano: el procedimiento de descarga combina la configuracion y el tokenizer del modelo base con los pesos y los indices de shard de CoDance-phy en un mismo directorio. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset ni detalles del pipeline de RL (tipo de politica, hiperparametros o funcion de recompensa exacta).

## Capacidades

- Generacion de video image-to-video: a partir de una imagen inicial y una descripcion breve, predice y renderiza los cinco segundos siguientes.
- Razonamiento fisico: modela la evolucion de eventos fisicos (caida de dominoes, trayectorias de objetos, colisiones, manipulacion de objetos).
- Razonamiento vision-lenguaje acoplado: un componente razonador propone descripciones de lo que va a ocurrir y condiciona al generador.
- Generacion a 1280 x 720 y 24 fps en el perfil de evaluacion, con 35 pasos de denoising.
- Soporte de inferencia por CLI (`codance infer`) y evaluacion integrada (`codance score`).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, audio ni modo de pensamiento explicito.

## Casos de uso

- Simulacion fisica para prototipado: dado un fotograma inicial de una escena (por ejemplo, una rampa con una pelota), CoDance-phy genera la continuacion fisicamente plausible, util para previsualizar el resultado de un montaje o una escena antes de rodarla.
- Robotica y manipulacion: el modelo se entrena con grabaciones de robots cocinando, manipulando flores y caminando, por lo que puede usarse para predecir continuaciones de trayectorias de manipulacion en entornos controlados.
- Efectos visuales y postproduccion: generar continuaciones de cinco segundos coherentes con la fisica de la escena a partir de un frame congelado, reduciendo el trabajo manual de animacion de elementos como dominoes o objetos que caen.
- Evaluacion de modelos de video: el repositorio incluye el CLI y el flujo de scoring para reproducir el benchmark Physics-IQ Verified (198 vistas de 66 eventos fisicos), lo que permite usar CoDance-phy como referencia o linea base en investigacion.
- Investigacion en aprendizaje por refuerzo multimodal: el metodo CoDanceRL sirve como caso de estudio reproducible para acoplar un razonador de lenguaje y un generador de video mediante recompensas basadas en movimiento real.
- Generacion de datos sinteticos con coherencia fisica: las continuaciones generadas pueden emplearse como datos de entrenamiento o aumento de dataset en tareas que requieren respetar la fisica de la escena.
- Demostraciones interactivas de image-to-video: con el perfil de 35 pasos y resolucion 1280 x 720 a 24 fps, es adecuado para demos de generacion de video de alta fidelidad en una sola GPU.

## Benchmarks y rendimiento

Resultados en Physics-IQ Verified (198 vistas de 66 eventos fisicos; mayor es mejor en todas las columnas, incluida la MSE score normalizada de forma inversa):

| Modelo | S-IoU | ST-IoU | W-S-IoU | MSE score | IQ-Score |
|---|---:|---:|---:|---:|---:|
| CoDance-phy | 60.2 | 50.0 | 48.3 | 34.5 | 48.3 |
| PhiZero | 57.4 | 36.3 | 26.8 | 41.7 | 40.6 |
| Cosmos3-Super I2V | 46.4 | 49.3 | 34.7 | 27.8 | 39.5 |
| Seedance 2.0 | 57.3 | 33.0 | 41.6 | 24.6 | 39.1 |
| Cosmos3-Nano + SFT | 44.3 | 38.0 | 32.5 | 35.6 | 37.6 |
| MiniMax-H3 Max | 54.9 | 38.2 | 24.5 | 27.2 | 36.2 |
| Cosmos3-Nano | 45.2 | 26.5 | 31.3 | 36.3 | 34.8 |
| Grok-Imagine-Video | 52.7 | 21.4 | 35.7 | 29.6 | 34.8 |
| Magi-1 24B + GeoPhys | — | — | — | — | 33.7 |
| HunyuanVideo 1.5 | 47.1 | 26.9 | 29.7 | 30.0 | 33.4 |
| Wan2.2-I2V-A14B | 51.1 | 20.5 | 28.5 | 28.9 | 32.2 |
| Sora 2 | 37.3 | 27.0 | 26.9 | 14.8 | 26.5 |

S-IoU mide donde ocurre el movimiento, ST-IoU incorpora el instante temporal y W-S-IoU pondera cada region segun su frecuencia de movimiento. El guion indica un valor no reportado. No se han publicado en la informacion disponible resultados de RBench ni de WorldArena, aunque la model card menciona que se evalua en ambos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 34,9 GB en safetensors, por lo que la inferencia en precision completa requiere al menos esa cantidad de memoria mas el overhead del pipeline de difusion.
- GPU recomendadas: no disponibles en la informacion proporcionada. El ejemplo de uso ejecuta la inferencia en una sola GPU (`CUDA_VISIBLE_DEVICES=0`), pero no se especifica el modelo de GPU.
- Cabe en GPU de consumo: no disponible; no se confirma que quepa en GPUs consumer.
- Opciones de despliegue: libreria diffusers y CLI propio (`codance infer`, `codance score`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El perfil de evaluacion usa 35 pasos de denoising y genera 1280 x 720 a 24 fps.

## Comparativa con modelos similares

| Modelo | Tipo | IQ-Score (Physics-IQ Verified) | Licencia | Disponibilidad |
|---|---|---:|---|---|
| CoDance-phy | I2V, ajuste fino de Cosmos3-Nano | 48.3 | OpenMDW-1.1 | Pesos abiertos en Hugging Face |
| Cosmos3-Nano | I2V base | 34.8 | no disponible | Pesos abiertos en Hugging Face |
| Cosmos3-Super I2V | I2V | 39.5 | no disponible | no disponible |
| Seedance 2.0 | Generacion de video | 39.1 | no disponible | no disponible |
| Wan2.2-I2V-A14B | I2V | 32.2 | no disponible | no disponible |
| HunyuanVideo 1.5 | Generacion de video | 33.4 | no disponible | no disponible |
| Sora 2 | Generacion de video | 26.5 | no disponible | no disponible |

CoDance-phy lidera el IQ-Score de Physics-IQ Verified con 48,3, por delante de PhiZero (40,6) y Cosmos3-Super I2V (39,5). Frente a su modelo base Cosmos3-Nano mejora 13,5 puntos de IQ-Score. No se dispone de comparativa de parametros, contexto ni licencias del resto de modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: como generador de video, puede producir continuaciones visualmente plausibles pero fisicamente incorrectas en escenas fuera de la distribucion de entrenamiento; el benchmark muestra que la MSE score (34,5) es inferior a la de PhiZero (41,7), lo que indica margen de mejora en fidelidad pixel a pixel.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud de contexto; la generacion se limita a continuaciones de cinco segundos.
- Restricciones de licencia: los pesos se publican bajo OpenMDW-1.1; es necesario revisar los terminos del archivo LICENSE antes de uso comercial. El modelo base Cosmos3-Nano tiene su propia licencia que debe respetarse al combinar configuracion y pesos.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un lanzamiento muy reciente y poco validado por la comunidad. La inferencia requiere descargar y combinar archivos del modelo base y del ajuste fino en un mismo directorio, lo que anade complejidad operativa. No se documentan requisitos de VRAM ni latencias, por lo que el dimensionamiento en produccion debe medirse empiricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SJTU-DENG-Lab/CoDance-phy
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Licencia de pesos: https://huggingface.co/SJTU-DENG-Lab/CoDance-phy/blob/main/LICENSE
- Paper (arXiv): https://arxiv.org/abs/2611.36916
- Repositorio de codigo: https://github.com/SJTU-DENG-Lab/CoDance
- Pagina del proyecto: https://alexhu-1215.github.io/CoDance-Page/
- Metodo en la pagina del proyecto: https://alexhu-1215.github.io/CoDance-Page/#method
- Coleccion de modelos CoDance: https://huggingface.co/collections/SJTU-DENG-Lab/codance
- Dataset de benchmark Physics-IQ Verified: https://huggingface.co/datasets/Anates-Labs-Research/Physics-IQ-Verified
