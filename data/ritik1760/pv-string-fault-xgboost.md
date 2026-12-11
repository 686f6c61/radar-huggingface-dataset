# Ritik1760/pv-string-fault-xgboost

## Resumen

pv-string-fault-xgboost es un clasificador tabular basado en XGBoost, desarrollado por el usuario Ritik1760, que diagnostica fallos en cadenas fotovoltaicas (PV strings) a partir de la curva I-V medida, la irradiancia y la temperatura de celda. No es un modelo de lenguaje ni una red neuronal: es un conjunto de arboles de decision potenciado por gradiente que resuelve un problema de clasificacion multiclase con seis categorias de estado de la cadena.

El modelo aborda un problema clasico de operacion y mantenimiento en plantas solares: distinguir entre funcionamiento normal, sombreado parcial, cadena abierta, cortocircuito de diodo de bypass, degradacion y suciedad (soiling). La propuesta tecnica consiste en normalizar la curva medida contra una curva de referencia sana simulada con pvlib, remuestrear a 40 puntos y anadir caracteristicas escalares derivadas (ratios de Isc, Voc, Imp, Vmp, Pmp, factor de forma, caidas abruptas y numero de escalones), que alimentan al clasificador.

Es relevante como ejemplo de pipeline completo y reproducible de diagnostico industrial con machine learning clasico: incluye el codigo de extraccion de caracteristicas, un dataset sintetico generado con pvlib y una demo en Spaces. Su rendimiento declarado es muy alto, aunque medido sobre datos sinteticos del mismo simulador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XGBoost (gradient boosted decision trees), objetivo multi:softprob, profundidad 5, early stopping |
| Parametros totales | no disponible (modelo de arboles; el numero de parametros no aplica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular: 40 puntos de curva remuestreada mas 11 caracteristicas escalares) |
| Tipos de cuantizacion | no disponible (no aplica a XGBoost en el sentido habitual) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | JSON de XGBoost (model.json) mas config.json con la lista de clases |

## Arquitectura y entrenamiento

El modelo es un clasificador XGBoost multiclase con objetivo `multi:softprob`, profundidad maxima de arbol 5 y parada temprana. La entrada no es la curva cruda, sino una representacion derivada: una curva de referencia sana se simula con pvlib para la irradiancia y temperatura medidas; la curva medida se normaliza por la Isc y Voc de referencia y se remuestrea en 40 puntos entre 0 y 1,1 veces el Voc esperado, incluyendo sus primeras diferencias para exponer los escalones de los diodos de bypass. A ello se suman 11 caracteristicas escalares: irradiancia y temperatura medidas, ratios de Isc, Voc, Imp, Vmp y Pmp frente a la referencia, factor de forma y su ratio, caida mas pronunciada y numero de escalones.

El entrenamiento se realizo sobre el dataset sintetico Ritik1760/pv-string-fault-iv-curves, generado con pvlib. La model card no especifica el numero de curvas de entrenamiento ni la composicion exacta del split de entrenamiento; solo indica que el test retenido consta de 1.800 curvas. El modelo asume un modulo de referencia de 60 celulas y 3 diodos dentro de una cadena de 12 modulos. El repositorio incluye el codigo de extraccion de caracteristicas (`pvfault/features.py`) para reproducir el pipeline.

## Capacidades

- Clasificacion de curvas I-V de cadenas fotovoltaicas en seis clases: `normal`, `partial_shading`, `open_string`, `bypass_diode_short`, `degradation` y `soiling`.
- Salida de probabilidades por clase (`multi:softprob`), utilizables como medida de confianza.
- Normalizacion automatica frente a una curva de referencia sana simulada con pvlib, lo que permite comparar medidas bajo distintas condiciones de irradiancia y temperatura.
- Deteccion de escalones de diodo de bypass mediante primeras diferencias de la curva remuestreada.
- Extraccion de caracteristicas reproducible incluida en el repositorio.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues: su ambito es exclusivamente la clasificacion tabular de curvas I-V.

## Casos de uso

- Monitorizacion en tiempo real de inversores y seguidores: integrar el clasificador en el pipeline de telemetria de la planta para etiquetar cada curva I-V capturada y generar alertas cuando la clase predicha no sea `normal`, usando la probabilidad como umbral de confianza.
- Mantenimiento predictivo de cadenas: priorizar inspecciones fisicas segun la clase detectada (por ejemplo, `bypass_diode_short` frente a `soiling`) y reducir desplazamientos innecesarios a los seguidores sanos.
- Diagnostico de sombreado parcial: distinguir sombreado de otras causas de caida de potencia, ya que la forma de la curva y los escalones de bypass son informativos para esta clase.
- Deteccion de suciedad para planificar limpiezas: la clase `soiling` permite programar lavados solo cuando el modelo lo justifica, optimizando costes de agua y mano de obra.
- Analisis post-mortem de historicos: reprocesar curvas I-V almacenadas de los ultimos meses para reconstruir la evolucion de fallos por cadena y validar hipotesis de degradacion.
- Prototipado e investigacion: servir como linea base reproducible (codigo de caracteristicas y dataset sintetico incluidos) para comparar con modelos mas complejos o para generar datos de aumento antes de disponer de trazas reales.
- Formacion y docencia: la demo en Spaces y el pipeline completo permiten ilustrar un caso realista de ingenieria de caracteristicas en series temporales fisicas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test del dataset sintetico PV String Fault I-V Curves (1.800 curvas). No verificados de forma independiente.

| Metrica | Valor |
|---|---|
| Accuracy | 0,9961 |
| Macro F1 | 0,9961 |

Desglose por clase declarado en la model card:

| Clase | Precision | Recall | F1 |
|---|---|---|---|
| normal | 0,993 | 0,993 | 0,993 |
| partial_shading | 0,993 | 0,997 | 0,995 |
| open_string | 1,000 | 1,000 | 1,000 |
| bypass_diode_short | 0,993 | 0,997 | 0,995 |
| degradation | 0,997 | 0,993 | 0,995 |
| soiling | 1,000 | 0,997 | 0,998 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; XGBoost con profundidad 5 y un numero moderado de arboles se ejecuta en CPU y ocupa del orden de megabytes en memoria.
- GPU recomendadas: no requiere GPU. Cualquier CPU moderna es suficiente para inferencia interactiva; una GPU solo tendria sentido para reentrenamientos a gran escala.
- Cabe en cualquier equipo consumer, incluidos portatiles de gama baja y dispositivos edge cercanos al inversor.
- Opciones de despliegue: libreria `xgboost` en Python (carga del `model.json`), servicio HTTP propio, integracion en pipelines de datos existentes; tambien es posible exportar el booster a otros runtimes de arboles si se necesita.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza del modelo (arboles de poca profundidad sobre 51 caracteristicas) se espera inferencia en el orden de microsegundos a milisegundos por muestra en CPU, aunque no se aportan mediciones.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia cualitativa, el enfoque se situa frente a alternativas habituales en diagnostico de curvas I-V (reglas heuristicas sobre el factor de forma, SVM o redes neuronales sobre la curva completa), pero no se aportan resultados de esas alternativas para comparar parametros, contexto, rendimiento ni licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pv-string-fault-xgboost | no aplica (arboles) | no aplica (tabular) | accuracy 0,9961 en test sintetico | MIT | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las metricas se obtuvieron sobre datos sinteticos generados por el mismo simulador (pvlib), por lo que son optimistas y no garantizan el rendimiento en campo.
- El modelo asume un modulo de referencia concreto (60 celulas, 3 diodos) en una cadena de 12 modulos; otros tipos de modulo o configuraciones de cadena requieren recalibrar la curva de referencia y probablemente reentrenar.
- No modela fallos combinados, puntos calientes, degradacion inducida por potencial (PID) ni celulas agrietadas, segun advierte la propia model card.
- La calidad de la prediccion depende de la exactitud de los sensores de irradiancia y temperatura; errores de medida degradan las caracteristicas derivadas.
- Riesgo de falsos negativos ante condiciones no representadas en el dataset sintetico; se recomienda reentrenar o ajustar con trazas I-V reales antes de uso en produccion.
- No procesa texto ni otros dominios; no debe presentarse como modelo generativo ni de lenguaje.
- Licencia MIT: permite uso comercial y modificacion, pero conviene conservar el aviso de copyright y no atribuir al autor garantias de funcionamiento en campo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ritik1760/pv-string-fault-xgboost
- Dataset sintetico: https://huggingface.co/datasets/Ritik1760/pv-string-fault-iv-curves
- Demo en Spaces: https://huggingface.co/spaces/Ritik1760/pv-string-fault-detector
