# zerom-ai/axon-retail-pro

## Resumen

axon-retail-pro es un sistema de previsión de series temporales en modo zero-shot desarrollado por zerOm (Zerom AI Technologies FZ L.L.C.), orientado específicamente a series del sector minorista. Combina un modelo fundacional de series temporales de pesos abiertos, utilizado de forma congelada, con componentes propietarios de zerOm denominados "axon". No se distribuyen pesos desde la página de Hugging Face: el sistema se sirve exclusivamente a través de una API.

El modelo resuelve el problema de generar previsiones probabilísticas (por cuantiles) para series diarias, semanales y mensuales con un único objetivo, incorporando opcionalmente covariables pasadas y covariables futuras conocidas como precios, promociones y festivos. Su carácter zero-shot implica que no se entrena, ajusta ni selecciona nada sobre las series que se van a prever, lo que simplifica su adopción en entornos con muchas series heterogéneas.

Su relevancia actual radica en el resultado obtenido en fev-bench: un 49,64% de skill score SQL en las 20 tareas de retail, frente al 0% de la referencia seasonal naive, lo que lo sitúa primero entre 71 entradas a fecha de 12 de diciembre de 2026. No obstante, el alcance está deliberadamente acotado: las frecuencias distintas de diaria, semanal y mensual, así como las tareas multiobjetivo, quedan fuera de alcance y se responden con una previsión seasonal naive.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional de series temporales congelado más componentes propietarios de zerOm) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | no disponible (tarea de series temporales, no de texto) |
| Licencia | other (evaluation-on-request); cualquier otro uso requiere acuerdo con zerOm |
| Formato de pesos | no disponible (no se distribuyen pesos; acceso vía API) |

## Arquitectura y entrenamiento

La información pública no detalla la arquitectura interna del modelo fundacional subyacente. Lo que sí se especifica es que el sistema combina un modelo fundacional de series temporales de pesos abiertos, empleado de forma congelada, con componentes propietarios de zerOm. El acceso se realiza a través de una API, sin distribución de pesos, por lo que no es posible inspeccionar la arquitectura, el número de parámetros ni el esquema de cuantización.

En cuanto al entrenamiento, el sistema es explícitamente zero-shot: no se entrena, ajusta ni selecciona sobre las series que se van a prever, y no se ha entrenado ni ajustado sobre ningún conjunto de datos de fev-bench, lo que descarta fuga de datos de test. La evaluación se realizó sobre las 100 tareas de fev-bench mediante el wrapper público `models/axon_api` del repositorio de fev. No se han publicado detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO, por lo que estos datos deben considerarse no disponibles.

## Capacidades

- Previsión probabilística por cuantiles para series temporales diarias, semanales y mensuales con un único objetivo.
- Uso de covariables pasadas y de covariables futuras conocidas, como precios, promociones y festivos.
- Funcionamiento zero-shot: no requiere entrenamiento, ajuste ni selección de hiperparámetros sobre las series objetivo.
- Gestión de múltiples series de forma independiente, adecuada para catálogos amplios de productos o tiendas.
- Fallback controlado: para frecuencias fuera de alcance o tareas multiobjetivo devuelve una previsión seasonal naive.
- No se documentan capacidades de generación de texto, código, matemáticas, visión, audio, tool calling ni razonamiento multi-paso, al tratarse de un sistema especializado en series temporales.

## Casos de uso

- Previsión de demanda diaria en tienda: el sistema genera cuantiles de ventas por producto y día a partir del histórico de cada serie y de covariables como promociones y festivos, lo que permite dimensionar stock con intervalos de confianza en lugar de una única cifra puntual.
- Planificación de reposición semanal: con series semanales y covariables de precio y campañas, el modelo produce previsiones agregadas por categoría que alimentan los ciclos de pedido a proveedor sin necesidad de reentrenar por referencia.
- Gestión de promociones: al aceptar covariables futuras conocidas, permite simular el efecto de descuentos y acciones comerciales planificadas sobre la previsión base antes de lanzarlas.
- Planificación de personal en tienda: las previsiones mensuales y semanales de tráfico o ventas sirven para ajustar turnos y horas de personal en función de la demanda esperada con margen probabilístico.
- Detección temprana de desviaciones: al comparar la previsión con la demanda real, los equipos de operaciones pueden identificar series con comportamiento anómalo y priorizar su revisión manual.
- Evaluación comparativa de motores de previsión: el sistema puede usarse como referencia zero-shot en pruebas internas sobre las 20 tareas de retail de fev-bench, ya que su integración está documentada mediante el wrapper `models/axon_api`.

## Benchmarks y rendimiento

| Benchmark | Metrica | axon-retail-pro | Referencia seasonal naive |
|---|---|---|---|
| fev-bench, 20 tareas de retail | SQL skill score | 49,64% | 0% |
| fev-bench, 100 tareas totales | SQL skill score | 18,85% | 0% |

Según la model card, el resultado de retail sitúa al sistema en primera posición entre 71 entradas a fecha de 12 de diciembre de 2026. El resultado agregado sobre las 100 tareas refleja que la mayoría quedan fuera de alcance y se responden con seasonal naive. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El sistema se consume vía API; no es posible ejecutarlo localmente al no distribuirse pesos.
- La infraestructura declarada detrás de la API es una única NVIDIA A10G con 24 GB de VRAM.
- No se especifican requisitos de VRAM para el usuario final, ya que el cómputo ocurre en servidores de zerOm.
- Opciones de despliegue: únicamente la API de zerOm con clave de evaluación; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: la máquina que sirve la API entra en reposo cuando está inactiva, por lo que la primera llamada puede tardar varios minutos en despertar. Una ejecución completa de fev-bench tarda aproximadamente 6 horas.
- Throughput estimado: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| axon-retail-pro | Sistema de previsión zero-shot vía API | no disponible | no disponible | Series de retail diarias, semanales y mensuales con covariables | evaluation-on-request | Solo API, bajo solicitud |
| Seasonal naive | Referencia estadística | no aplica | no aplica | Última observación estacional | abierta | Cualquiera |
| Modelos fundacionales de series temporales de pesos abiertos | Modelo fundacional | no disponible | no disponible | Previsión generalista | variable según modelo | Pesos descargables |

La comparación con alternativas concretas no está disponible en la información proporcionada; la model card solo referencia seasonal naive como línea base y menciona que el sistema incorpora un modelo fundacional de pesos abiertos sin identificarlo.

## Limitaciones y advertencias

- Alcance restringido: solo cubre series diarias, semanales y mensuales con un único objetivo; otras frecuencias y tareas multiobjetivo reciben una previsión seasonal naive, lo que se refleja en el 18,85% agregado sobre las 100 tareas de fev-bench.
- No se distribuyen pesos: no es posible auditar el modelo, ejecutarlo en local ni adaptarlo con fine-tuning.
- Licencia restrictiva: el uso está limitado a evaluación previa solicitud; cualquier otro uso requiere acuerdo con zerOm, lo que condiciona su adopción en producción.
- Dependencia de la API: la latencia inicial puede ser de varios minutos por el reposo de la máquina, un factor a considerar en flujos interactivos o pipelines con timeouts ajustados.
- No se documentan sesgos conocidos ni tasas de alucinación; en previsión de series, el riesgo equivalente es una calibración deficiente de los cuantiles, que no se ha publicado de forma desagregada.
- No hay información sobre el rendimiento en idiomas ni sobre la composición del modelo fundacional subyacente, lo que limita la evaluación de su comportamiento en dominios distintos del retail.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zerom-ai/axon-retail-pro
- Sitio de zerOm: https://zerom.ai
- Leaderboard de fev-bench: https://huggingface.co/spaces/autogluon/fev-leaderboard
- Repositorio de fev: https://github.com/autogluon/fev
- Contacto para clave de evaluación: saurabh.verma@zerom.ai
