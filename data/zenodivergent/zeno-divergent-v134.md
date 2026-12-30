# ZenoDivergent/zeno-divergent-v134

## Resumen

Zeno v1.34 (ID `ZenoDivergent/zeno-divergent-v134`) es un modelo de prediccion probabilistico del autor ZenoDivergent, publicado bajo licencia Apache 2.0. Su propuesta concreta es una red de anclaje por rango (*range-anchored network*): en lugar de producir una prediccion libre, genera un rango sencillo construido a partir de los errores historicos propios de cada lugar (o, en preguntas de si/no, la media del panel) mas un desplazamiento acotado y aprendido. Una red sin entrenar devuelve exactamente la referencia, lo que convierte al modelo en una correccion residual acotada sobre una linea base estadistica.

El modelo se sirve exclusivamente para tres cohortes definidas por el propietario (markets small, markets-multi big y numinous big); cualquier otra peticion recibe la referencia sin modificar. Esta restriccion de servicio se declara como decision operativa del autor el 30 de diciembre de 2026 y no como evidencia de mejora en todos los campos.

Su relevancia es metodologica: documenta con intervalos de bloque y validacion temporal un esquema de *model-of-models* con ganancia modesta pero medible en conjuntos de si/no (log loss frente a la media del panel) y de rangos numericos (pinball loss frente al rango campeon). No se dispone de datos sobre arquitectura interna, numero de parametros, contexto ni idiomas en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (se describe como red de anclaje por rango, sin detalle de capas ni tipo de transformer) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (tamano del repositorio: 0.2 GB) |

Datos adicionales del repositorio: autor `ZenoDivergent`, 0 descargas, 0 likes, pipeline no disponible, idiomas no disponibles, creado y actualizado el 30 de diciembre de 2026. Etiquetas declaradas: `forecasting`, `model-of-models`, `zeno`.

## Arquitectura y entrenamiento

La model card describe una red de anclaje por rango: la respuesta es un rango simple calculado a partir de los errores pasados propios de cada lugar (o, para preguntas de si/no, la media del panel) mas un movimiento aprendido y acotado. La propiedad destacada es que una red no entrenada devuelve la referencia de forma exacta, de modo que el aprendizaje solo puede apartarse de la linea base dentro de un margen limitado. No se especifican tipo de capas, funcion de perdida de entrenamiento, datos de preentrenamiento ni tecnicas de RLHF o DPO.

El entrenamiento corresponde a la ejecucion `v134/anchored-20261230T170223Z`, con tres semillas por tamano de red y los pesos bloqueados antes de calcular cualquier puntuacion held-out. Las metricas de referencia son pinball loss frente al rango campeon para casos numericos y log loss frente a la media del panel para casos de si/no. La mejora se mide como 1 menos el cociente entre la perdida del modelo y la perdida de la referencia. No se indica numero de tokens, composicion del dataset ni metodo de seleccion de hiperparametros mas alla de que la seleccion se hizo en validacion.

## Capacidades

- Prediccion probabilistica de rangos numericos (metricas de pinball loss) sobre casos individuales de una cohorte.
- Prediccion de preguntas de si/no mediante log loss frente a la media del panel.
- Correccion residual acotada sobre la linea base: la salida no puede alejarse arbitrariamente de la referencia.
- Respuesta restrictiva por cohorte: solo atiende peticiones cuyos forecasters coincidan con los usados al puntuar la cohorte y que incluyan 30 o mas casos resueltos del propio lugar en el caso numerico.
- Finalidad declarada de agregacion de pronosticos (*model-of-models*): usa la salida de los modelos de pronostico que la alimentan.
- No se declaran capacidades de generacion de texto, codigo, matematicas, vision, audio, tool calling, agentes ni multilingue.

## Casos de uso

- Verificacion de pronosticos de mercados binarios: el modelo ajusta la probabilidad de la media del panel sobre el conjunto de casos de una cohorte, con mejoras medidas del +0,58% en markets small y +0,77% en markets-multi big; solo es aplicable cuando los forecasters coinciden con los de la cohorte evaluada.
- Calibracion de agregados en conjuntos de pronosticos internos: dado un lugar con 30 o mas casos resueltos propios, el modelo acota el rango de salida a partir de su historial de errores, lo que permite un ajuste conservador sobre un sistema ya operativo.
- Investigacion sobre metodos de *stacking* con garantia de no degradacion: sirve como referencia reproducible para evaluar si una red pequena mejora a una linea base estadistica, con pesos bloqueados antes de tocar los datos held-out.
- Evaluacion de robustez temporal en pronostico: su documentacion de cohortes con bloques temporales separados (`exam:*` son posteriores en el tiempo) constituye un ejemplo de protocolo de validacion que se puede replicar en otros dominios.
- Analisis de casos donde la mejora no se traslada a peticiones en vivo: el autor documenta que ciertas cohortes (crypto, exam:sea, exam:weather-history) pasaron la seleccion en validacion pero no superaron la regla de conservacion al servirse como peticion individual, lo que resulta util como material de estudio de seleccion y despliegue.
- Base para desarrollos derivados: al estar bajo Apache 2.0 y pesar 0.2 GB el repositorio, se puede integrar en pipelines propios de analisis de pronosticos; cualquier uso en prediccion financiera o meteorologica debe asumir que el propio autor advierte que no es un sistema de trading ni de seguridad.
- Documentacion de cohorte numinous: con +9,92% de mejora en un conjunto de 1.418 casos held-out, sirve como caso de estudio de mejoras amplias en paneles de preguntas de si/no, sujeta a confirmacion prospectiva.

## Benchmarks y rendimiento

Resultados declarados por el autor. La mejora es 1 menos (perdida del modelo / perdida de la referencia): pinball loss frente al rango campeon en cohortes numericas y log loss frente a la media del panel en cohortes de si/no.

| Cohorte | Tamano | Casos held-out | Mejora | Intervalo de bloque al 95% | Rango del 90% retenido | Solo entradas de la peticion (held-out) |
|---|---|---:|---:|---|---:|---|
| markets | small | 18.470 | +0,58% | [+0,28%, +0,90%] (552 bloques) | no disponible (si/no) | +0,58% [+0,28%, +0,90%] |
| markets-multi | big | 6.025 | +0,77% | [+0,40%, +1,23%] (41 bloques) | no disponible (si/no) | +0,77% [+0,40%, +1,23%] |
| numinous | big | 1.418 | +9,92% | [+7,27%, +14,49%] (32 bloques) | no disponible (si/no) | +9,89% [+7,24%, +14,48%] |

Otros datos de rendimiento recogidos en la model card:

| Elemento | Resultado |
|---|---|
| Red grande en ensemble meteorologico en tiempo posterior | -2,81% |
| Cohortes validadas pero no servidas | crypto, exam:sea, exam:weather-history |
| Motivo de no servirlas | Falla la regla de conservacion al enviar cada caso como peticion en vivo (registro propio corto, sin vecinos) |
| Detalle de la comprobacion | `served-path-check.json` |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 0,2 GB, pero no se especifica el numero de parametros ni el formato de pesos, por lo que no se puede calcular una cota de memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama, TGI ni ningun servidor de inferencia).
- Latencia y throughput: no disponible.
- Nota de servicio: el despliegue real del modelo solo atiende las tres cohortes listadas; el resto de peticiones devuelve la referencia, lo que afecta directamente a cualquier evaluacion de carga que se quiera reproducir.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (modelos de agregacion de pronosticos o *model-of-models* con anclaje a linea base) ni datos para establecer comparaciones de parametros, contexto, rendimiento o disponibilidad.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zeno v1.34 | no disponible | no disponible | +0,58% / +0,77% / +9,92% en tres cohortes (ver tabla) | Apache 2.0 | Hugging Face, repo de 0,2 GB, 0 descargas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una repuntuacion de resultados ya vistos, no una prueba prospectiva: las cohortes de ejemplos guardados retienen preguntas del mismo periodo, y solo las cohortes `exam:*` son posteriores en el tiempo.
- Una peticion solo se responde cuando sus forecasters son exactamente los usados al puntuar la cohorte y, en el caso numerico, cuando incluye 30 o mas casos resueltos del propio lugar.
- El historial de mar y meteorologia tiene pocos bloques temporales; las ganancias en esos dominios necesitan confirmacion prospectiva.
- La red grande perdio un 2,81% en ensemble meteorologico en tiempo posterior; esa cohorte y todas las no listadas reciben la referencia.
- Se validaron en ejecucion pero no se sirven, por fallar la regla de conservacion en peticion en vivo: crypto, exam:sea y exam:weather-history (detalle en `served-path-check.json`).
- Los avisos no se miden. El autor declara explicitamente que no es un sistema de trading ni de seguridad.
- No se han documentado sesgos, riesgos de alucinacion, cobertura de idiomas ni restricciones adicionales de licencia; la licencia Apache 2.0 permite uso comercial, pero el alcance funcional del modelo es muy limitado por diseno.
- La model card no detalla parametros, arquitectura interna ni datos de entrenamiento, lo que impide auditar el modelo mas alla de los resultados declarados.

## Enlaces

- Hugging Face: https://huggingface.co/ZenoDivergent/zeno-divergent-v134
- Ejecucion de entrenamiento citada: `v134/anchored-20261230T170223Z` (sin URL en la informacion disponible)
- Fichero de comprobacion de ruta de servicio citado: `served-path-check.json` (sin URL en la informacion disponible)
