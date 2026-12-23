# zerom-ai/axon-retail-pro

## Resumen

axon-retail-pro es un modelo de prediccion de series temporales en modo zero-shot desarrollado por zerOm AI, disenado especificamente para series de retail (ventas diarias, semanales y mensuales con un unico objetivo). Combina un modelo fundacional de series temporales de pesos abiertos con componentes propietarios de zerOm AI, y se distribuye unicamente como servicio mediante API: no se publican pesos en la pagina de Hugging Face.

El modelo genera predicciones probabilisticas por cuantiles a partir del historial de cada serie y, cuando se proporcionan, de covariables pasadas y covariables futuras conocidas como precios, promociones y festivos. Su rasgo diferencial es que no requiere entrenamiento, ajuste ni seleccion de hiperparametros sobre las series a predecir (zero-shot), lo que reduce el coste de despliegue en entornos con miles de referencias SKU.

Su relevancia actual radica en los resultados declarados en fev-bench: primer puesto en el dominio Retail del leaderboard oficial (a 21 de diciembre de 2026) con un skill score SQL del 49,64 % frente al 0 % de la referencia Seasonal Naive, y una tasa de victoria del 96,3 % en las 20 tareas de retail. La API se ejecuta sobre una unica NVIDIA A10G de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional de series temporales de pesos abiertos combinado con componentes propietarios de zerOm AI) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | no disponible (tarea numerica de series temporales) |
| Licencia | other, con nombre de licencia "evaluation-on-request"; cualquier otro uso requiere acuerdo con zerOm AI |
| Formato de pesos | no disponible; el modelo se sirve exclusivamente mediante API |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna. Indica que axon-retail-pro combina un modelo fundacional de series temporales de pesos abiertos con componentes propietarios de zerOm AI, y que dicho modelo fundacional se utiliza congelado (frozen) dentro del sistema. No se especifica el numero de parametros, el tipo de bloque (transformer, SSM, hibrido u otro) ni la composicion del dataset de entrenamiento.

El entrenamiento es zero-shot respecto al benchmark de evaluacion: el modelo no se entrena ni se ajusta sobre ningun conjunto de datos de fev-bench, y la model card declara ausencia de fuga de datos de test. El sistema produce predicciones probabilisticas mediante cuantiles para frecuencias diaria, semanal y mensual con un unico objetivo, usando el historial de cada serie y, si se facilitan, covariables pasadas y covariables futuras conocidas (precios, promociones, festivos). Para frecuencias fuera de alcance o tareas multi-objetivo, el sistema devuelve una prediccion seasonal naive.

## Capacidades

- Prediccion probabilistica de series temporales mediante cuantiles, no solo prediccion puntual.
- Cobertura de frecuencias diaria, semanal y mensual con un unico objetivo por serie.
- Modo zero-shot: no requiere entrenamiento, ajuste ni seleccion de modelo sobre las series objetivo.
- Uso de covariables pasadas y de covariables futuras conocidas (precios, promociones, festivos).
- Evaluacion reproducible mediante el wrapper publico `models/axon_api` del repositorio fev de AutoGluon.
- Fallback a seasonal naive para frecuencias no soportadas y tareas multi-objetivo.
- No se declaran capacidades de generacion de texto, codigo, vision, tool calling ni agentes; la tarea es exclusivamente time-series-forecasting.

## Casos de uso

- Planificacion de demanda en retail: predecir ventas diarias por SKU y tienda con intervalos de cuantiles para alimentar politicas de reposicion y niveles de seguridad, aprovechando que el modo zero-shot evita reentrenar un modelo por referencia.
- Gestion de promociones: incorporar como covariables futuras conocidas los calendarios de promociones y precios para estimar el efecto de una campana antes de lanzarla y ajustar el stock previsto.
- Planificacion de plantilla y turnos en tienda: usar series semanales con festivos como covariable futura para dimensionar personal en picos estacionales.
- Presupuestacion y prevision financiera mensual: generar previsiones mensuales con cuantiles para escenarios conservador y optimista en la planificacion de ingresos por linea de producto.
- Deteccion de anomalias en demanda: comparar la demanda observada con los intervalos de prediccion para marcar desviaciones que requieran revision manual.
- Evaluacion comparativa de motores de forecasting: servir como referencia en un pipeline interno que ejecute fev-bench o un conjunto propio y compare skill score frente a Seasonal Naive y otros modelos.
- Prototipado rapido de casos de uso de prediccion: al no requerir ajuste, permite validar en horas la viabilidad de un caso de negocio antes de invertir en un modelo entrenado a medida.

## Benchmarks y rendimiento

Resultados declarados en fev-bench (100 tareas, evaluadas a traves del wrapper publico `models/axon_api` del repositorio fev):

| Metrica | Resultado |
|---|---|
| Rank en dominio Retail | 1.o, por win rate y por skill score, en el leaderboard oficial con todos los tipos de modelo mostrados (a 21 de diciembre de 2026) |
| Tareas Retail (20), skill score SQL | 49,64 % (Seasonal Naive = 0 %) |
| Tareas Retail (20), win rate | 96,3 % |
| Todas las tareas (100), skill score SQL | 18,85 % (la mayoria de tareas quedan fuera del alcance del sistema y se predicen con seasonal naive) |
| Hardware detras de la API | una NVIDIA A10G (24 GB) |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval o GSM8K), que no aplican a un modelo de forecasting.

## Requisitos de hardware

- Inferencia: el autor indica que la API se ejecuta sobre una unica NVIDIA A10G de 24 GB; no se detallan requisitos de VRAM para despliegue propio porque no se distribuyen pesos.
- GPU recomendadas: A10G (24 GB) segun el autor; no se especifican otras.
- GPU de consumo: no disponible, al no existir distribucion de pesos ni formatos GGUF.
- Opciones de despliegue: exclusivamente API gestionada por zerOm AI; no se indican soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card advierte de que la maquina de la API se suspende en inactividad y que la primera llamada puede tardar varios minutos en despertar; una ejecucion completa de fev-bench tarda aproximadamente 6 horas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en fev-bench Retail | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| axon-retail-pro | Forecasting zero-shot via API | no disponible | no disponible | 1.o en Retail; skill score SQL 49,64 %; win rate 96,3 % | evaluation-on-request | Solo API, bajo solicitud |
| Seasonal Naive | Referencia estadistica | no aplica | no aplica | Skill score SQL 0 % (referencia) | no aplica | Abierto |
| Otros modelos del leaderboard fev-bench | Diversos | no disponible | no disponible | Por debajo de axon-retail-pro en Retail segun el autor | no disponible | no disponible |

La informacion disponible no identifica por nombre a los modelos competidores concretos del leaderboard ni sus cifras, por lo que la comparativa se limita a la referencia Seasonal Naive y a la posicion declarada en el ranking.

## Limitaciones y advertencias

- Alcance restringido: solo series diarias, semanales y mensuales con un unico objetivo; otras frecuencias y tareas multi-objetivo se resuelven con seasonal naive.
- El skill score agregado sobre las 100 tareas de fev-bench es del 18,85 %, muy inferior al del dominio Retail, porque la mayoria de tareas quedan fuera de alcance.
- No se distribuyen pesos: no es posible auditoria del modelo, ajuste fino ni despliegue on-premise con los artefactos publicados.
- Licencia "evaluation-on-request": el uso comercial o de produccion requiere acuerdo expreso con zerOm AI; el acceso se solicita por correo a saurabh.verma@zerom.ai.
- La API se suspende en inactividad, con latencia de arranque de varios minutos en la primera llamada, lo que afecta a despliegues sensibles a la latencia.
- No hay informacion publica sobre sesgos, tasas de alucinacion, robustez ante series anomalas ni comportamiento con valores atipicos o faltantes.
- Los resultados de benchmark son declarados por el autor y no se ha verificado de forma independiente en la informacion disponible.
- Reputacion del repositorio: 0 descargas y 0 likes en Hugging Face en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zerom-ai/axon-retail-pro
- Pagina de investigacion: https://zerom.ai/research
- Registros de benchmark (scores, ficheros y protocolo): https://github.com/saurabh-zerom/zerom-ai-benchmarks/tree/main/results/fev-bench
- Registro permanente (Zenodo): https://doi.org/10.5281/zenodo.25468469
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-leaderboard
- Repositorio fev (AutoGluon): https://github.com/autogluon/fev
- Sitio del autor: https://zerom.ai
