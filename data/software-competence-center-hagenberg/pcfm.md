# software-competence-center-hagenberg/PCFM

## Resumen

PCFM (Probabilistic Causal Foundation Model) es un modelo fundacional para series temporales desarrollado por el Software Competence Center Hagenberg, orientado específicamente a telemetría de procesos industriales. A diferencia de los modelos fundacionales de series temporales convencionales, PCFM acepta en inferencia un grafo causal dirigido y anotado con retardos —la topología física de una planta— como prompt estructural, de modo que un enrutador espacial de tipo GNN restringe el flujo de información entre variables a las aristas del grafo y lee cada variable conductora en su retardo físico causa-efecto.

El modelo se ha preentrenado con un objetivo unificado de reconstrucción enmascarada sobre un corpus anotado topológicamente de 103.000 millones de puntos temporales distribuidos en 12,8 millones de grafos dirigidos dispersos con retardos anotados. Sus parámetros aprendidos son independientes del número de variables de entrada, por lo que un único conjunto de pesos sirve para configuraciones de sensores arbitrarias.

Con 52,85 millones de parámetros y licencia Apache 2.0, PCFM ejecuta con los mismos pesos, en modo zero-shot y seleccionando la tarea únicamente mediante la máscara de observación, pronóstico univariante, multivariante y con covariables, imputación temporal y simulación estructural de tipo what-if (intervencional), emitiendo cotas probabilísticas mediante una cabeza de cuantiles de nueve niveles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible con detalle (modelo fundacional de series temporales con enrutador espacial tipo GNN, restriccion topologica por grafo causal dirigido con retardos y cabeza de cuantiles de nueve niveles) |
| Parametros totales | 52.852.000 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo numerico de series temporales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento

PCFM es un modelo fundacional de series temporales con restricciones topológicas. Su componente diferencial es un enrutador espacial de estilo GNN que recibe un grafo causal dirigido `G(A, T)` con anotaciones de retardo y limita el flujo de información entre variables a las aristas presentes en el grafo, leyendo cada variable conductora en su retardo físico causa-efecto. El coste espacial es lineal en el número de aristas y los parámetros aprendidos no dependen del número de variables de entrada, lo que permite reutilizar los mismos pesos con configuraciones de sensores distintas. La salida es probabilística mediante una cabeza de cuantiles de nueve niveles.

El preentrenamiento emplea un objetivo unificado de reconstrucción enmascarada sobre un corpus anotado topológicamente de 103.000 millones de puntos temporales en 12,8 millones de grafos dirigidos dispersos con retardos anotados. El corpus combina los conjuntos Salesforce/GiftEvalPretrain, autogluon/chronos_datasets y MMayr/TemporalGraphPretrain. El checkpoint publicado corresponde a un preentrenamiento continuado del checkpoint del artículo original sobre el corpus idéntico y con el mismo currículo de cinco etapas, reduciendo la tasa de aprendizaje máxima a una décima parte. La selección de tarea (pronóstico univariante, multivariante, con covariables, imputación o simulación intervencional) se realiza exclusivamente mediante la máscara de observación, sin cambios en los pesos.

## Capacidades

- Pronóstico univariante zero-shot de series temporales.
- Pronóstico multivariante zero-shot, con el grafo causal como prompt estructural.
- Pronóstico informado por covariables (46 de las 100 tareas de fev-bench incluyen covariables).
- Imputación temporal de valores faltantes mediante enmascaramiento.
- Simulación estructural what-if (intervencional) sobre la topología del proceso.
- Salida probabilística con nueve niveles de cuantiles, que permite cotas de incertidumbre.
- Independencia del número de variables: un mismo checkpoint sirve para cualquier configuración de sensores.
- Aprovechamiento de conocimiento físico del proceso mediante el grafo causal dirigido con retardos.
- No dispone de generación de texto, código, matemáticas, visión, audio, tool calling ni capacidades de agente conversacional; su ámbito es exclusivamente numérico-temporal.

## Casos de uso

- Gemelo digital de planta continua: el modelo recibe la topología física de la planta como grafo causal con retardos y genera pronósticos probabilísticos de las variables de proceso, sirviendo de base para un gemelo digital que se actualiza con telemetría en tiempo real.
- Simulación what-if de consignas: antes de modificar un punto de consigna en un lazo de control, se ejecuta una simulación intervencional sobre el grafo para estimar el efecto en las variables aguas abajo y su incertidumbre.
- Pronóstico de variables críticas con covariables: en procesos con sensores de distinta naturaleza (temperatura, presión, caudal), el modelo lee cada covariable en su retardo físico, lo que mejora la precisión frente a modelos que tratan todas las entradas de forma homogénea.
- Imputación de huecos en historiadores de planta: ante caídas de sensores o pérdidas de comunicación, el modelo reconstruye los valores faltantes condicionados al resto de la red de sensores y al grafo de proceso.
- Detección temprana de desviaciones: comparando la predicción probabilística con la medición real, las bandas de cuantiles permiten identificar desviaciones significativas respecto al comportamiento esperado del proceso.
- Planificación de mantenimiento y análisis de causa raíz: el enrutamiento restringido al grafo permite atribuir cambios en una variable de salida a las variables conductoras conectadas por aristas, facilitando el análisis de propagación de perturbaciones.
- Despliegue en entornos de planta con recursos limitados: con 52,85 millones de parámetros y un repositorio de 0,2 GB, el checkpoint es viable en infraestructura de borde o en servidores modestos, sin necesidad de clústeres de GPU.

## Benchmarks y rendimiento

Los resultados publicados son sin ensamblado en tiempo de test y coinciden con los de la tesis doctoral.

| Benchmark | Metrica | Resultado | Contexto |
|---|---|---|---|
| GIFT-Eval (97 tareas, zero-shot) | CRPS relativo global (media geometrica frente a Seasonal Naive) | 0,493 | Quinto puesto entre los modelos comparados; por detras de TiRex-2, Chronos-2, TiRex y TimesFM-2.5 |
| GIFT-Eval, porcion multivariante | CRPS relativo con prompt de grafo disperso por defecto (CP) | 0,448 | Mejor puntuacion de la comparacion, por delante de Chronos-2, TiRex-2 y TimesFM-2.5 |
| GIFT-Eval, porcion multivariante | MAE relativo | 0,671 | Mejor de la comparacion |
| fev-bench (100 tareas, 46 con covariables, zero-shot) | Skill score MASE | 30,3 % | Tercer mejor skill score; por detras de Chronos-2 y TiRex-2 |
| fev-bench (100 tareas, 46 con covariables, zero-shot) | Skill score SQL | 37,6 % | Tercer mejor skill score; por detras de Chronos-2 y TiRex-2 |

Los ficheros del repositorio incluyen el desglose completo de GIFT-Eval (global, univariante, multivariante y por tipo de variable y horizonte) y las matrices de skill score por pares de fev-bench bajo MASE y SQL con intervalos de confianza bootstrap del 95 %.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 52,85 millones de parámetros, el checkpoint en precisión de 32 bits ocupa aproximadamente 0,21 GB y en 16 bits unos 0,11 GB, sin contar activaciones ni estructuras del grafo.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU con al menos unos pocos GB de VRAM libre debería poder alojar los pesos; el cuello de botella real será el tamaño del lote, el número de variables y la longitud de las series.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo moderna con varios GB de VRAM, dado el reducido tamaño del checkpoint.
- Opciones de despliegue: la carga requiere el código del modelo del repositorio de GitHub (https://github.com/software-competence-center-hagenberg/pcfm), que incluye el modelo, el arnés de evaluación y la suite de benchmarks what-if. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GIFT-Eval (CRPS rel.) | GIFT-Eval multivariante | fev-bench MASE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| PCFM | 52,85 M | No disponible | 0,493 | 0,448 (mejor de la comparacion) | 30,3 % | Apache 2.0 | Hugging Face y GitHub |
| Chronos-2 | No disponible | No disponible | Mejor que PCFM | Peor que PCFM | Mejor que PCFM | No disponible | No disponible en la informacion |
| TiRex-2 | No disponible | No disponible | Mejor que PCFM | Peor que PCFM | Mejor que PCFM | No disponible | No disponible en la informacion |
| TimesFM-2.5 | No disponible | No disponible | Mejor que PCFM | Peor que PCFM | No disponible | No disponible | No disponible en la informacion |

La informacion proporcionada solo permite ordenar los modelos en los benchmarks citados; no incluye parámetros, contexto ni licencias de los competidores. El rasgo diferencial de PCFM frente a todos ellos es la aceptación de un grafo causal dirigido con retardos como prompt estructural en inferencia.

## Limitaciones y advertencias

- Ámbito restringido a series temporales numéricas: no procesa texto, imágenes ni audio, y no dispone de capacidades conversacionales ni de tool calling.
- Dependencia del grafo: el rendimiento superior en la porción multivariante se obtiene con el prompt de grafo disperso por defecto (CP); la calidad con grafos mal especificados o incompletos no se documenta en la información disponible.
- Resultados sin ensamblado en tiempo de test: los números publicados no incluyen técnicas de ensamblado, por lo que las cifras en producción podrían variar.
- Posición relativa: en GIFT-Eval global queda quinto y en fev-bench tercero, por detrás de Chronos-2, TiRex-2, TiRex y TimesFM-2.5 según la métrica.
- Carga no estándar: requiere el código del repositorio de GitHub; no es cargable directamente con librerías genéricas de transformers.
- Corpus de preentrenamiento orientado a industria de proceso; el comportamiento en dominios muy distintos (finanzas, movilidad, energía) no está validado en la información disponible.
- Sin datos publicados sobre sesgos, tasas de alucinación (en el sentido de predicciones no soportadas por los datos), límites de contexto ni comportamiento multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los conjuntos de datos de preentrenamiento citados si se redistribuyen derivados.
- Repositorio con 0 descargas y 2 likes en el momento de la consulta: ecosistema de usuarios muy reducido, con menor soporte comunitario y menos validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/software-competence-center-hagenberg/PCFM
- Código (modelo, arnés de evaluación y suite de benchmarks what-if): https://github.com/software-competence-center-hagenberg/pcfm
- Corpus de preentrenamiento (shards Apache Arrow con tensores de estado, matrices de adyacencia y de retardos): https://drive.google.com/drive/folders/16f3Z_zU_UgrGPKEJaa2N1BgshHw7V-vm
- Tesis doctoral (referencia principal): https://resolver.obvsg.at/urn:nbn:at:at-ubl:1-108719
- Artículo de conferencia DaWaK 2026: https://doi.org/10.1007/978-3-032-34896-8_15
