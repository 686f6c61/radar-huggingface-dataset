# zerom-ai/axon-retail-lite

## Resumen

axon-retail-lite es un sistema de predicción de series temporales desarrollado por zerOm AI (Zerom AI Technologies FZ L.L.C.) orientado específicamente al sector retail. Se trata de un modelo fundacional de series temporales de pesos abiertos y tamaño compacto (el tamaño exacto no está disponible) que, en lugar de funcionar en modo zero-shot, se adapta a la historia de cada serie mediante un adaptador propietario que se ajusta antes de cada predicción y se descarta después. La inferencia se sirve a través de una API, sin que se distribuyan pesos desde la página de Hugging Face.

El modelo resuelve la predicción probabilística (cuantiles) de series diarias, semanales y mensuales con un único objetivo, incorporando la historia de cada serie y, cuando se proporcionan, covariables pasadas y covariables futuras conocidas como precios, promociones y festivos. Su relevancia actual radica en el resultado obtenido en el benchmark fev-bench: segundo puesto por win rate y tercero por skill score entre las 72 entradas del repositorio del benchmark en las 20 tareas de retail, con un skill score SQL del 49,36 % frente al 0 % de Seasonal Naive.

Conviene señalar que el modelo no está pensado para otros dominios: en frecuencias distintas o tareas multiobjetivo devuelve una previsión naive estacional, y su puntuación agregada en las 100 tareas de fev-bench baja al 18,60 %.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional de series temporales de pesos abiertos con adaptador propio ajustado por tarea (no disponible el detalle interno de la arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo opera sobre series numéricas, no sobre texto) |
| Licencia | other / evaluation-on-request (evaluación bajo petición; cualquier otro uso requiere acuerdo con zerOm AI) |
| Formato de pesos | no disponible; no se distribuyen pesos desde este repositorio, el acceso es vía API |

## Arquitectura y entrenamiento

La información pública indica que axon-retail-lite es un sistema de predicción que parte de un modelo fundacional compacto de series temporales de pesos abiertos y lo adapta a cada serie antes de predecir, utilizando componentes propietarios de zerOm AI. El mecanismo de personalización es un adaptador pequeño que se ajusta, para cada ventana de predicción, únicamente con la historia disponible antes de la fecha de corte; el adaptador se descarta una vez emitida la predicción. No se especifican ni la arquitectura interna del modelo fundacional (transformer, SSM u otra), ni el número de parámetros, ni el volumen de datos de entrenamiento.

En cuanto a los datos, el modelo fundacional no fue entrenado con ningún conjunto de datos de fev-bench. El sistema ajusta el adaptador, para cada ventana de evaluación, con la historia previa a la fecha de corte de esa ventana. La model card afirma que no se utiliza información del horizonte de predicción, por lo que no existe fuga de datos de test, pero subraya que el sistema se entrena con la historia de la propia tarea objetivo y, por tanto, no es zero-shot.

## Capacidades

- Predicción probabilística mediante cuantiles para series diarias, semanales y mensuales.
- Soporte de un único objetivo (univariate target) por serie.
- Uso de la historia de cada serie como entrada principal.
- Incorporación de covariables pasadas cuando se proporcionan.
- Incorporación de covariables futuras conocidas: precios, promociones, festivos.
- Adaptación por tarea mediante un adaptador ajustado sobre la historia previa a la fecha de corte.
- Fuera de alcance: frecuencias distintas de diaria, semanal o mensual, y tareas multiobjetivo; en esos casos el sistema devuelve una previsión naive estacional.
- No es un modelo de generación de texto; no tiene capacidades de lenguaje, visión, audio ni tool calling.

## Casos de uso

- Planificación de demanda en retail: predecir las ventas diarias, semanales o mensuales de cada referencia usando su histórico y las covariables conocidas (promociones, festivos, precios) para ajustar pedidos y stock de seguridad. El skill score SQL del 49,36 % en las tareas de retail de fev-bench frente a Seasonal Naive indica capacidad de captura de señal estacional y de calendario.
- Previsión de promociones: incorporar la covariable futura conocida de promoción para cuantificar el efecto esperado y planificar la reposición asociada, aprovechando que el sistema admite covariables futuras conocidas.
- Planificación de personal y turnos en tienda: predecir el flujo de ventas o transacciones por tienda con frecuencia diaria y semanal, e integrarlo en la planificación de turnos con un horizonte razonable.
- Gestión de precios y elasticidad: usar el precio como covariable pasada y futura conocida para estimar la evolución de la demanda ante cambios de precio planificados.
- Reabastecimiento por tienda y categoría: generación de previsiones cuantílicas por serie, útil cuando se necesitan intervalos de confianza para criterios de servicio o de coste de inventario.
- Sustitución de modelos naive estacionales en pipelines de business intelligence: el sistema puede colocarse detrás de una API para emitir previsiones que, en el dominio retail, superan de forma consistente al baseline estacional (95,70 % de win rate en las 20 tareas de retail).

## Benchmarks y rendimiento

Resultados publicados en fev-bench (envoltorio público `models/axon_api` del repositorio de fev), con ranking de las 72 entradas del repositorio a fecha del 21 de diciembre de 2026:

| Metrica | Resultado |
|---|---|
| Rango en tareas retail (win rate) | 2.º |
| Rango en tareas retail (skill score) | 3.º |
| Tareas retail (20), SQL skill score | 49,36 % |
| Tareas retail (20), win rate | 95,70 % |
| Seasonal Naive, SQL skill score | 0,00 % (referencia) |
| Todas las tareas (100), SQL skill score | 18,60 % |
| Presencia en el leaderboard principal | No aparece; los resultados están en el repositorio del benchmark |
| Hardware de la API | Una NVIDIA A10G (24 GB) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks de lenguaje, puesto que el modelo no es de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo no se distribuye en pesos, por lo que no se puede cuantificar la ocupación de memoria local.
- GPU recomendadas por el autor: una NVIDIA A10G de 24 GB es la máquina detrás de la API pública.
- Compatibilidad con GPU de consumo: no disponible; al no publicarse pesos ni tamaño, no se puede verificar su encaje en GPUs de consumo.
- Opciones de despliegue: acceso vía API. El autor no documenta despliegue con vLLM, llama.cpp ni Ollama.
- Latencia y throughput: el ajuste lleva tiempo; el autor indica que cada previsión tarda minutos, no segundos. Una ejecución completa de fev-bench tarda aproximadamente 10 horas, la mayor parte dedicada al ajuste. La máquina de la API entra en reposo cuando está inactiva y la primera llamada puede tardar unos minutos en despertar.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de otros modelos comparables en las mismas métricas, salvo la referencia de Seasonal Naive que reporta el propio benchmark.

| Modelo | Skill score SQL (retail, fev-bench) | Win rate | Licencia | Disponibilidad |
|---|---|---|---|---|
| axon-retail-lite | 49,36 % | 95,70 % | evaluation-on-request | API bajo petición |
| Seasonal Naive (baseline) | 0,00 % | referencia | no aplica | no aplica |
| Otros modelos de fev-bench | no disponible | no disponible | no disponible | no disponible |

En cuanto a disponibilidad, el autor indica que el modelo ocupa el 2.º puesto por win rate y el 3.º por skill score entre las 72 entradas del repositorio del benchmark, pero no ofrece los nombres ni las puntuaciones de las entradas competidoras.

## Limitaciones y advertencias

- No es zero-shot: el sistema se ajusta a la historia de la tarea objetivo antes de predecir, por lo que no debe esperarse un rendimiento directo sin histórico de la serie.
- Ámbito restringido: solo series diarias, semanales y mensuales con un único objetivo; en otros casos devuelve naive estacional y su rendimiento agregado en las 100 tareas de fev-bench cae al 18,60 % de skill score.
- Licencia restrictiva: licencia "other" con nombre "evaluation-on-request". El uso evaluativo requiere solicitar una clave a saurabh.verma@zerom.ai; cualquier otro uso, incluido comercial, requiere acuerdo con zerOm AI.
- No hay pesos descargables: el acceso es únicamente mediante API, lo que impide inspección, ajuste propio, ejecución on-premise o reproducibilidad local del modelo completo.
- Latencia elevada: cada previsión tarda minutos por el ajuste del adaptador, lo que descarta casos de uso en tiempo real.
- Servicio dependiente de una máquina que entra en reposo: la primera llamada puede tardar varios minutos; conviene un mecanismo de calentamiento si se integra en producción.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo relevante es de mala calibración de los cuantiles en series atípicas o con poca historia, no documentado por el autor.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; el modelo opera sobre datos numéricos y no se documenta cobertura idiomática.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zerom-ai/axon-retail-lite
- Página de investigación de zerOm AI: https://zerom.ai/research
- Benchmarks y protocolo: https://github.com/saurabh-zerom/zerom-ai-benchmarks/tree/main/results/fev-bench
- Vista agregada de todas las entradas del benchmark: https://github.com/saurabh-zerom/zerom-ai-benchmarks/tree/main/results/fev-bench#all-entries-including-those-the-leaderboard-does-not-display
- Registro permanente: https://doi.org/10.5281/zenodo.25468469
- Benchmark fev: https://github.com/autogluon/fev
- Leaderboard fev: https://huggingface.co/spaces/autogluon/fev-leaderboard
- Sitio del autor: https://zerom.ai
- Contacto: saurabh.verma@zerom.ai
