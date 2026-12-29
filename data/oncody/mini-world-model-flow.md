# oncody/mini-world-model-flow

## Resumen

Mini-DIAMOND es un modelo de mundo neuronal condicionado por acciones desarrollado por el usuario oncody y publicado en Hugging Face bajo el identificador `oncody/mini-world-model-flow`. Su objetivo es predecir el siguiente estado visual de un entorno interactivo a partir del estado actual y de la accion aplicada, funcionando como un simulador neuronal ligero entrenado desde cero con tecnicas de flow matching rectificado y aumento de ruido en el contexto.

El modelo se distribuye en formato PyTorch con pesos safetensors, ocupa aproximadamente 0,1 GB en el repositorio y declara 12.343.299 parametros en los metadatos del Hub. La model card menciona de forma inconsistente 18,5M y 12,34M de parametros, por lo que la cifra verificable es la de los metadatos. Su pipeline declarado es `reinforcement-learning` y la licencia es MIT.

Es relevante porque propone una alternativa compacta a los modelos de mundo basados en difusion convencional: usa rectified flow matching para reducir el numero de pasos de integracion y anade ruido al contexto para mejorar la robustez de la prediccion. La model card reporta 36,19 dB de PSNR y 0,9919 de SSIM en validacion a un paso, con un rendimiento aproximado de 135 FPS en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de mundo condicionado por acciones con rectified flow matching y contexto aumentado con ruido; detalles internos no disponibles |
| Parametros totales | 12.343.299 (12,34M) segun metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles en el repositorio |
| Idiomas soportados | No aplica (modelo visual, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Safetensors con libreria PyTorch |

## Arquitectura y entrenamiento

La model card describe un modelo de mundo neuronal condicionado por acciones construido con rectified flow matching. En lugar de una difusion estandar con multiples pasos, el flujo rectificado aprende una trayectoria casi lineal entre la distribucion de ruido y la distribucion de estados visuales, lo que permite generar el siguiente fotograma con un unico paso de integracion. Se incorpora contexto aumentado con ruido, una tecnica pensada para que el modelo no dependa de contextos perfectos durante la inferencia y para reforzar el aprendizaje del condicionamiento por acciones. No se especifica que tipo de backbone se emplea (transformer, U-Net, hibrdo u otro) ni se detallan capas, atencion o dimensiones internas.

El modelo se presenta como entrenado desde cero (`from-scratch`). No se indican el numero de tokens o fotogramas de entrenamiento, la composicion del dataset, el entorno o entornos utilizados, ni si hubo etapas de ajuste con refuerzo, preferencias o supervisado adicional. Tampoco se documentan detalles del optimizador, la tasa de aprendizaje, el numero de pasos de entrenamiento ni la resolucion de las imagenes o fotogramas procesados.

## Capacidades

- Prediccion de estados visuales futuros condicionada por acciones, en un entorno de interaccion tipo mundos de juguete o videojuegos simples.
- Generacion de fotogramas en un solo paso de integracion por rectified flow matching, con rendimiento declarado de aproximadamente 135 FPS.
- Integracion en bucles de planificacion y control dentro de pipelines de aprendizaje por refuerzo, al actuar como simulador neuronal del entorno.
- Condicionamiento por accion para soportar politicas de exploracion y evaluacion de recompensas sobre el entorno aprendido.
- Inferencia en PyTorch con pesos safetensors, sin dependencias declaradas de frameworks adicionales.
- Capacidades de lenguaje, vision generalista, tool calling, function calling, agentes multietapa, audio y modo de razonamiento explicito: no disponibles o no documentadas.

## Casos de uso

- Planificacion basada en modelos en aprendizaje por refuerzo: el modelo puede actuar como simulador del entorno para evaluar trayectorias de acciones antes de ejecutarlas, sustituyendo al entorno real durante el rollout y reduciendo el coste de interacciones.
- Aumento de datos para politicas de control: dada una secuencia de estados y acciones, el modelo genera fotogramas futuros plausibles que pueden usarse como datos sinteticos para entrenar criticos o politicas.
- Prototipado rapido de entornos interactivos: al predecir el siguiente fotograma en un paso y a unos 135 FPS, sirve para construir demos de entornos interactivos ligeros en tiempo real en una sola GPU.
- Investigacion en flow matching aplicado a modelos de mundo: su implementacion compacta de 12,34M de parametros con rectified flow y aumento de ruido en el contexto sirve como referencia para reproducir y comparar variantes de difusion en este dominio.
- Evaluacion de robustez a condiciones ruidosas: el mecanismo de contexto aumentado con ruido permite estudiar como degrada la prediccion cuando el estado de entrada o el historial contienen ruido.
- Simulador de bajo consumo para experimentacion en laboratorio: al ocupar alrededor de 0,1 GB en pesos, puede ejecutarse en equipos modestos y usarse en pruebas unitarias de pipelines de RL o de simulacion.
- Generacion condicionada de video corto en entornos controlados: la prediccion de estados visuales sucesivos puede encadenarse para producir secuencias breves condicionadas por acciones, siempre que la ventana de contexto sea suficiente.

## Benchmarks y rendimiento

Datos publicados en la model card del autor:

| Metrica | Valor |
|---|---|
| PSNR en validacion, 1 paso | 36,19 dB |
| SSIM en validacion, 1 paso | 0,9919 |
| Throughput de inferencia | ~135 FPS |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, FID, FVD u otras metricas de video) en la informacion disponible, ni comparaciones con modelos de mundo similares.

## Requisitos de hardware

- VRAM estimada para inferencia con pesos fp32: del orden de 50 MB solo para pesos, mas buffers y activaciones; el consumo total depende de la resolucion de los fotogramas y del coste del decodificador, por lo que la cifra exacta no esta disponible.
- El rendimiento declarado de aproximadamente 135 FPS corresponde a la configuracion de evaluacion del autor; no se especifica la GPU empleada ni el tamano de lote.
- Por su tamano de 12,34M de parametros es esperable que quepa en GPUs de consumo como RTX 3090, RTX 4090 o inferiores, aunque no se ha verificado en la documentacion.
- Puede ejecutarse sobre CPU, si bien no se aportan medidas de latencia en ese caso.
- Opciones de despliegue: inferencia directa con PyTorch y pesos safetensors. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo de difusion o flow matching visual.
- Latencia y throughput: aproximadamente 135 FPS segun el autor; la latencia por fotograma no esta desglosada.

## Comparativa con modelos similares

No se dispone de comparativas con modelos de mundo o flow matching de tamano similar en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| oncody/mini-world-model-flow | 12,34M | No disponible | MIT | Hugging Face, 0 descargas, 0 likes |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La model card presenta cifras contradictorias de parametros (18,5M frente a 12,34M); debe tomarse como referencia la cifra de los metadatos del Hub.
- El modelo es un prototipo recien publicado, con 0 descargas y 0 likes, y sin validacion independiente ni benchmarks frente a otras alternativas.
- La documentacion no detalla la arquitectura interna, los datos de entrenamiento, el entorno simulado ni la resolucion de las imagenes; evaluar su generalizacion fuera del dominio de entrenamiento requiere pruebas propias.
- Al ser un modelo de mundo aprendido, puede acumular error en predicciones autoregresivas de varios pasos: la calidad de PSNR y SSIM documentada es a un solo paso.
- No hay informacion sobre sesgos, sesgos de dominio ni comportamiento ante entradas fuera de distribucion.
- No es un modelo de lenguaje: no soporta instrucciones de texto, tool calling ni agentes conversacionales.
- La licencia MIT permite uso comercial con atribucion y sin garantia; el revisor debe comprobar los terminos exactos del repositorio antes de integrarlo en produccion.
- No se documentan mecanismos de mitigacion de alucinacion ni garantias de coherencia fisica de los fotogramas generados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/oncody/mini-world-model-flow
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
