# OneScience-Group/EchoCast-3D

## Resumen

EchoCast-3D es un modelo generativo de difusion para el *nowcasting* (prediccion a muy corto plazo) de radar meteorologico en tres dimensiones. Lo desarrolla OneScience-Group como reproduccion de ingenieria de un metodo propuesto por equipos del Instituto de Ciencias de la Atmosfera de la Academia China de Ciencias, la Universidad de Hohai e instituciones colaboradoras, publicado en *npj Climate and Atmospheric Science*. El modelo genera cinco volumenes de radar probabilisticos futuros a partir de tres escaneos 3D historicos, cubriendo una ventana de 18 minutos de pasado a 30 minutos de futuro.

La relevancia del modelo reside en que aborda simultaneamente dos problemas dificiles del *nowcasting*: la evolucion espacio-temporal de las tormentas convectivas y la reconstruccion de datos faltantes. Para ello codifica bloques en cuña multi-elevacion como tokens unificados y aprende conjuntamente la evolucion del eco radar y la recuperacion de huecos mediante difusion MaskDiT y reconstruccion enmascarada, con un 75% de tokens enmascarados durante el entrenamiento.

Se trata de un modelo de nicho cientifico (ciencias de la Tierra) y no de un modelo de lenguaje: no procesa texto ni dispone de ventana de contexto en el sentido habitual de los LLM. El repositorio de Hugging Face contiene codigo de entrenamiento e inferencia, pero no incluye pesos preentrenados oficiales, y el conjunto de datos incluido es sintetico y destinado unicamente a validacion de ingenieria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MaskDiT (Diffusion Transformer enmascarado) sobre tokens de bloques en cuna multi-elevacion |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en tokens; protocolo de 3 frames historicos (18 min) a 5 frames futuros (30 min) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentacion); el modelo no procesa lenguaje natural |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`result/checkpoints/echocast_3d.pt`); no se distribuyen pesos preentrenados |

## Arquitectura y entrenamiento

EchoCast-3D emplea una arquitectura de difusion basada en MaskDiT. La entrada son volumenes de radar de cuatro elevaciones (con 366/366/363/363 azimuts y 180/180/120/120 bins de rango en la configuracion de validacion), que se dividen en parches de 3x3 y se codifican como tokens unificados. Con esta configuracion de validacion se obtienen 24.320 tokens, frente a los 24.400 que reporta el articulo. La salida son cinco volumenes futuros generados por denoising iterativo desde ruido gaussiano 3D, lo que permite construir ensembles ejecutando la inferencia con distintas semillas aleatorias.

El entrenamiento combina *score matching* sobre los tokens no enmascarados con una reconstruccion ponderada con peso 0,1 sobre el 75% de tokens enmascarados aleatoriamente. Esta doble objetivo es lo que permite que el modelo recupere huecos en las observaciones mientras aprende la dinamica del eco. El articulo entrena y evalua con volumenes de radar de cuatro elevaciones de la Administracion Meteorologica de China (CMA). El repositorio incluye un dataset sintetico de ocho volumenes consecutivos de seis minutos, con reduccion de muestras, escala del modelo, pasos de difusion y epocas, cuyo unico proposito es validar el pipeline (MaskDiT, reconstruccion de huecos, entrenamiento por difusion, inferencia de ensemble y evaluacion).

## Capacidades

- Generacion de cinco volumenes de radar 3D futuros y probabilisticos a partir de tres frames historicos.
- Reconstruccion conjunta de datos faltantes mediante enmascaramiento del 75% de tokens durante el entrenamiento.
- Formacion de ensembles probabilisticos mediante multiples semillas de inferencia.
- Prediccion de la evolucion de la conveccion severa y de la estructura vertical de la tormenta.
- Soporte de entrenamiento distribuido multi-GPU mediante `torchrun`.
- Evaluacion integrada con metricas CRPS, MAE, RMSE, CSI, FAR y POD a umbrales de 20, 30 y 40 dBZ.
- Visualizacion comparativa de reflectividad compuesta observada frente a la media del ensemble.
- Compatibilidad con entornos GPU y DCU (aceleradores domesticos, con DTK 25.04.2 o superior).
- No soporta *tool calling*, agentes, razonamiento multi-paso en lenguaje natural, vision general ni audio.

## Casos de uso

- **Nowcasting operativo de radar 3D**: generar predicciones probabilisticas de volumenes de radar a 30 minutos vista para alimentar sistemas de alerta temprana de conveccion severa, aprovechando la ventana de 18 minutos de observaciones historicas.
- **Prediccion robusta a huecos de datos**: en redes de radar con cobertura incompleta o fallos de escaneo, el modelo reconstruye y predice simultaneamente gracias al entrenamiento con enmascaramiento del 75% de tokens, evitando descartar episodios con datos parciales.
- **Generacion de ensembles para incertidumbre**: ejecutar la inferencia con distintas semillas produce un ensemble que permite estimar la dispersion de la prediccion y calcular CRPS, util para comunicar incertidumbre en avisos meteorologicos.
- **Validacion local sobre geometria real**: el pipeline incluye evaluacion con geometria de cuñas empaquetadas reales, lo que permite validar el modelo contra observaciones de una red de radar concreta antes de su adopcion.
- **Investigacion en modelos generativos para ciencias de la Tierra**: servir como base reproducible para experimentar con MaskDiT, difusion y reconstruccion enmascarada aplicadas a datos geoespaciales volumetricos.
- **Prototipado y formacion en AI4S**: el repositorio y el entorno OneCode permiten validar el flujo completo (datos, entrenamiento, inferencia, metricas y visualizacion) con un dataset sintetico pequeno antes de escalar a datos reales.
- **Entrenamiento distribuido a escala**: el soporte de `torchrun` con 8 procesos por nodo facilita reentrenar el modelo sobre volumenes de datos mayores en clusters GPU o DCU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio advierte explicitamente que los resultados obtenidos con el dataset sintetico validan unicamente la ingenieria del pipeline y no representan el rendimiento formal del articulo. Las metricas que el codigo calcula son CRPS, MAE, RMSE, CSI, FAR y POD a 20, 30 y 40 dBZ, pero no se proporcionan valores numericos.

## Requisitos de hardware

- Se recomienda GPU o DCU para entrenamiento e inferencia; la CPU solo sirve para validacion de conectividad con la configuracion de muestra pequena por defecto.
- VRAM estimada: no disponible. Depende del tamano del modelo, del numero de pasos de difusion y de la resolucion del volumen; el repositorio reduce la escala del modelo en la configuracion de validacion.
- GPU recomendadas: no disponibles de forma explicita. El flujo multi-GPU documentado usa `torchrun` con 8 procesos por nodo, lo que sugiere nodos con 8 aceleradores (A100, H100 u equivalentes) para el entrenamiento a escala del articulo.
- DCU: requiere DTK 25.04.2 o superior, o la version recomendada por OneScience para el cluster en uso.
- Despliegue: scripts de Python (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`) sobre el paquete `onescience[earth-gpu]` o `onescience[earth-dcu]`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, el propio articulo situa el metodo en la linea de los modelos generativos de *nowcasting* de radar 2D y 3D, pero sin cifras disponibles aqui.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EchoCast-3D | no disponible | 3 frames historicos a 5 futuros | no disponible | Apache 2.0 | Codigo en HF; pesos no incluidos |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se distribuyen pesos preentrenados: el articulo no proporciona una URL publica confirmada y el directorio `weight/` esta vacio. Es necesario entrenar desde cero.
- El dataset incluido es sintetico y reducido (muestras, escala del modelo, pasos de difusion y epocas), por lo que no reproduce las distribuciones ni la escala oficiales del radar de la CMA.
- Los resultados obtenidos con el dataset sintetico no representan el rendimiento del articulo y no deben citarse como validacion cientifica.
- El modelo esta especializado en radar meteorologico y no es un modelo de lenguaje: no admite prompts en lenguaje natural, *tool calling* ni tareas generales.
- La documentacion esta solo en ingles.
- El modelo esta entrenado y evaluado con datos de la CMA y cuatro elevaciones; su transferencia a otras redes de radar o geometrias requiere reentrenamiento o validacion local.
- Riesgo de alucinacion en el sentido generativo: al ser un modelo de difusion, puede producir estructuras de eco plausibles pero no observadas, especialmente en regimenes poco representados en el entrenamiento.
- No se han documentado sesgos especificos ni evaluaciones de robustez fuera del dominio de entrenamiento.
- Licencia Apache 2.0 permite uso comercial del codigo, pero la licencia del articulo original figura truncada en la model card y conviene verificarla antes de reutilizar resultados o derivados.
- Para produccion se requiere validacion local con geometria de radar real y calculo de metricas de ensemble antes de cualquier uso operativo.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/EchoCast-3D
- Articulo: Generative machine learning for skilful 3D radar nowcasting: https://doi.org/10.1038/s41612-026-01407-7
- OneCode (entorno AI4S): https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
- OneScience en GitHub: https://github.com/onescience-ai/OneScience
- OneSkills en GitHub: https://github.com/onescience-ai/oneskills
- OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- OneSkills en Gitee: https://gitee.com/onescience-ai/oneskills
