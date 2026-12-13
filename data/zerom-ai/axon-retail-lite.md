# zerom-ai/axon-retail-lite

## Resumen

axon-retail-lite es un sistema de previsión de series temporales de zerOm (Zerom AI Technologies FZ L.L.C.) orientado especificamente a series de retail. No se distribuye como modelo de pesos abiertos: la model card indica explicitamente que no se publican pesos y que el sistema se sirve a traves de una API propietaria. Internamente adapta un modelo fundacional compacto de series temporales (de pesos abiertos, no identificado) a la historia de cada serie antes de predecir.

La caracteristica definitoria es que no es zero-shot: para cada previsión, el sistema ajusta un adaptador pequeno sobre el historial disponible antes de la fecha de corte y lo descarta despues. Esto implica que cada previsión tarda minutos, no segundos, y que el coste computacional se concentra en el fitting, no en la inferencia.

Es relevante porque propone un enfoque de adaptacion por tarea sobre un modelo fundacional de series temporales, con resultados medidos en fev-bench (49,36% de skill score SQL en las 20 tareas de retail frente al 0% del seasonal naive). Su acceso esta restringido a evaluacion bajo peticion, lo que limita su adopcion directa en produccion sin acuerdo comercial con zerOm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional de series temporales (no identificado) con adaptador pequeno ajustado por tarea; sistema propietario servido via API |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (depende de la longitud del historial de cada serie) |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | no disponible (tarea numerica, no linguistica) |
| Licencia | other, con nombre "evaluation-on-request"; cualquier otro uso requiere acuerdo con zerOm |
| Formato de pesos | no disponible; no se distribuyen pesos, solo acceso via API |

## Arquitectura y entrenamiento

La informacion publica no detalla la arquitectura interna del modelo fundacional subyacente. Lo que si se especifica es el mecanismo operativo: para cada ventana de evaluacion, el sistema ajusta un adaptador sobre el historial de la serie anterior al corte de previsión y lo descarta tras generar la prediccion. El modelo fundacional no fue entrenado con ningun dataset de fev-bench, pero el adaptador si se ajusta con la historia de la propia tarea objetivo, por lo que el sistema no es zero-shot.

El sistema admite una unica variable objetivo y covariables pasadas y futuras conocidas (precios, promociones, festivos). Esta disenado para frecuencias diaria, semanal y mensual; fuera de ese ambito devuelve un seasonal naive. La model card no especifica numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO, dado que el componente fundacional no se describe en detalle.

## Capacidades

- Previsión probabilistica por cuantiles de series temporales de retail con una unica variable objetivo.
- Soporte de frecuencias diaria, semanal y mensual.
- Uso de covariables pasadas y de covariables futuras conocidas (precios, promociones, festivos).
- Adaptacion por tarea: ajuste de un adaptador sobre el historial de cada serie antes de predecir.
- Previsión fuera de ambito (otras frecuencias, multi-target) degradada a seasonal naive.
- No dispone de capacidades de generacion de texto, codigo, vision ni tool calling; es un sistema puramente de forecasting.
- No se documentan capacidades multilingues ni modos especiales (thinking, vision, audio).

## Casos de uso

- Previsión de demanda diaria en tienda o SKU: el sistema ajusta un adaptador sobre el historial de ventas de cada serie y genera cuantiles de demanda, utiles para reposicion de stock con intervalos de incertidumbre.
- Planificacion de promociones: al aceptar covariables futuras conocidas como promociones y precios, permite estimar el efecto de una campana planificada sobre la demanda futura de cada referencia.
- Previsión semanal de ventas por categoria: adecuado para planificacion de compras y asignacion de inventario a medio plazo, con horizontes semanales.
- Planificacion mensual de ingresos o unidades: util para presupuestos y objetivos comerciales donde la granularidad mensual es suficiente y se dispone de historial largo.
- Ajuste de previsiones con festivos: la incorporacion de festivos como covariables futuras conocidas permite corregir la estacionalidad atipica en calendarios comerciales.
- Evaluacion comparativa de sistemas de forecasting: el wrapper publico `models/axon_api` en el repositorio fev permite reproducir su rendimiento en fev-bench y compararlo con alternativas como seasonal naive u otros modelos del leaderboard.
- Analisis de incertidumbre en cadena de suministro: la salida por cuantiles permite dimensionar stock de seguridad segun el nivel de servicio objetivo.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados sobre las 100 tareas de fev-bench mediante el wrapper `models/axon_api`:

| Benchmark | Metrica | Resultado |
|---|---|---|
| Retail tasks (20) | SQL skill score | 49,36% (seasonal naive = 0%) |
| All 100 tasks | SQL skill score | 18,60% (mayoria de tareas fuera de ambito, resueltas por seasonal naive) |
| Hardware de la API | GPU | 1x NVIDIA A10G (24 GB) |
| Duracion de una ejecucion completa de fev-bench | Tiempo | ~10 horas, mayoritariamente fitting |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- No se distribuyen pesos, por lo que no es posible ejecutar inferencia local; el acceso es exclusivamente via API.
- El backend declarado por el autor es una unica NVIDIA A10G de 24 GB, lo que sugiere que el modelo fundacional y el adaptador caben en una GPU de gama profesional media.
- No cabe plantear despliegue en GPU de consumo (RTX 4090, etc.) porque no hay pesos disponibles.
- Opciones de despliegue: no aplica (no hay soporte de vLLM, llama.cpp, Ollama ni TGI al no publicarse pesos).
- Latencia: una previsión tarda minutos, no segundos, debido al ajuste del adaptador por tarea. La API duerme en reposo y la primera llamada puede tardar varios minutos en despertar.
- Throughput: no disponible; una ejecucion completa de fev-bench (100 tareas) tarda aproximadamente 10 horas.

## Comparativa con modelos similares

No se dispone de datos de parametros, contexto ni licencia de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a lo documentado sobre axon-retail-lite y a referencias genericas del leaderboard fev:

| Modelo | Tipo | Parametros | Contexto | Licencia | Acceso |
|---|---|---|---|---|---|
| axon-retail-lite | Forecasting de retail con adaptacion por tarea | no disponible | no disponible | evaluation-on-request | API bajo peticion |
| Seasonal naive (baseline fev-bench) | Baseline estadistico | no aplica | no aplica | abierta | libre |
| Otros modelos del leaderboard fev | Modelos fundacionales de series temporales | no disponible | no disponible | variable | variable |

La comparativa cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada; el unico punto de referencia numerico es el seasonal naive, frente al que axon-retail-lite obtiene un skill score del 49,36% en retail.

## Limitaciones y advertencias

- No es zero-shot: el adaptador se ajusta con la historia de la propia tarea, lo que puede inflar la percepcion de rendimiento frente a sistemas estrictamente zero-shot y complica la comparacion justa.
- Ambito limitado: solo series con una unica variable objetivo y frecuencias diaria, semanal o mensual. Fuera de ahi devuelve seasonal naive.
- El skill score global en las 100 tareas de fev-bench es solo del 18,60%, reflejo de que la mayoria de tareas quedan fuera de su ambito.
- Latencia elevada: minutos por previsión debido al fitting del adaptador; no apto para escenarios de baja latencia o tiempo real.
- La API duerme en reposo y la primera llamada puede tardar varios minutos, lo que afecta a pipelines automatizados.
- Licencia restrictiva: solo evaluacion bajo peticion; cualquier uso comercial o en produccion requiere acuerdo con zerOm.
- No se distribuyen pesos, lo que impide auditoria, fine-tuning propio o despliegue on-premise.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero si existe riesgo de previsiones erroneas fuera de distribucion o con historiales cortos; no se documentan sesgos especificos.
- No se especifican sesgos conocidos ni limitaciones de idioma (la tarea es numerica).
- El modelo fundacional subyacente no se identifica, lo que limita la trazabilidad tecnica y la reproducibilidad fuera del wrapper publico.

## Enlaces

- Hugging Face: https://huggingface.co/zerom-ai/axon-retail-lite
- Sitio del autor: https://zerom.ai
- Contacto para clave de evaluacion: saurabh.verma@zerom.ai
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-leaderboard
- Repositorio fev (wrapper `models/axon_api`): https://github.com/autogluon/fev
