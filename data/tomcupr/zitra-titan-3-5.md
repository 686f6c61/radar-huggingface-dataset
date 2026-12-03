# tomcupr/Zitra-Titan-3.5

## Resumen

Zitra-Titan-3.5 es un modelo fundacional para pronóstico de series temporales (time-series forecasting) publicado por el usuario tomcupr bajo licencia Apache-2.0. Con 3.516 millones de parámetros, se presenta como un modelo de tipo "merge" o unión de cinco modelos base de pronóstico open source: Datadog/Toto-2.0-2.5B, amazon/chronos-2, theforecastingcompany/t0-gamma, ibm-granite/granite-timeseries-patchtst-fm-r2 y anishsaha/iAmTime-base-forecast. El modelo resuelve el problema del pronóstico zero-shot probabilístico sobre series temporales multivariadas con covariables, sin necesidad de entrenamiento por dataset.

La propuesta de valor del modelo se centra en tres ejes: un contexto de hasta 32.768 pasos históricos, soporte integrado de festivos públicos para más de 240 países y la capacidad de aprender de variables exógenas futuras (drivers). Según el autor, ocupa el primer puesto zero-shot en el benchmark fev-bench con una tasa de victoria del 85,94% frente a 47 modelos publicados, y es el primer modelo Apache-2.0 en el leaderboard TIME.

El modelo se distribuye a través de la librería propia `zitra-forecast` (versión 0.3.5), con un checkpoint unificado en safetensors de 7,03 GB que, según la model card, cabe en una GPU de 16 GB. Está pensado para equipos que necesitan pronósticos probabilísticos en energía, telemetría cloud, finanzas, cadena de suministro e IoT sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble / merge de cinco modelos fundacionales de series temporales (Toto-2.0, Chronos-2, t0-gamma, granite-patchtst, iAmTime); multi-arquitectura |
| Parametros totales | 3.516.113.221 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 pasos historicos |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo numerico de series temporales); festivos para 240+ paises |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint unificado de 7,03 GB), PyTorch |
| Libreria | zitra-forecast v0.3.5 |
| Pipeline | time-series-forecasting |
| Modelos base | Datadog/Toto-2.0-2.5B, amazon/chronos-2, theforecastingcompany/t0-gamma, ibm-granite/granite-timeseries-patchtst-fm-r2, anishsaha/iAmTime-base-forecast |
| Salida | Pronostico probabilistico (mediana y cuantiles) |

## Arquitectura y entrenamiento

Zitra-Titan-3.5 no es un transformer monolítico entrenado desde cero, sino una fusión (merge) de cinco modelos fundacionales de pronóstico de series temporales con arquitecturas y enfoques distintos: Toto-2.0 de Datadog, Chronos-2 de Amazon, t0-gamma de The Forecasting Company, granite-timeseries-patchtst-fm-r2 de IBM y iAmTime-base-forecast. La model card describe el sistema como "multi-architecture" y con enrutamiento automático ("routing"), de modo que el modelo selecciona la mejor combinación de componentes para cada serie a partir de su propio historial. El método `routing_summary()` de la API expone qué ruta se ha aplicado.

El modelo produce pronósticos probabilísticos (mediana y cuantiles como q10 y q90) y admite variables exógenas futuras (drivers) además de festivos públicos integrados. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino con RLHF o DPO; al tratarse de un merge, el entrenamiento efectivo corresponde a los modelos base. La model card menciona que ninguno de los datos de test de los 295 benchmarks multi-dominio se utilizó en entrenamiento, y la API ofrece una opción `compile=True` para acelerar llamadas repetidas en GPU y un modo `fast=True` que, según el autor, acelera los lotes 2,7 veces.

## Capacidades

- Pronóstico zero-shot de series temporales sin entrenamiento por dataset.
- Pronóstico probabilístico: devuelve mediana y cuantiles (por ejemplo, q10 y q90).
- Manejo de series multivariadas y con covariables.
- Soporte de variables exógenas futuras (future drivers) como clima, precios o promociones.
- Festivos públicos integrados para más de 240 países.
- Contexto de hasta 32.768 pasos históricos.
- Enrutamiento automático entre los cinco modelos base según la serie.
- Modo `compile` para acelerar llamadas repetidas y modo `fast` para lotes.
- No se documentan capacidades de tool calling, agentes, visión, audio ni generación de texto: es un modelo exclusivamente numérico de forecasting.

## Casos de uso

- Pronóstico de carga energética: el modelo puede predecir demanda eléctrica a partir de históricos largos (hasta 32.768 pasos) incorporando temperatura y calendario de festivos como drivers, lo que resulta adecuado por su soporte nativo de festivos en 240+ países.
- Telemetría cloud y capacidad de infraestructura: pronosticar métricas de CPU, memoria o tráfico con intervalos probabilísticos (q10/q90) para dimensionar recursos y definir alertas con margen de riesgo.
- Cadena de suministro y previsión de demanda: usar históricos de ventas junto con promociones y precios futuros como covariables, aprovechando el pronóstico probabilístico para planificar stock con niveles de servicio.
- Finanzas y riesgo: generar distribuciones de pronóstico en lugar de un único punto, útil para escenarios de stress y planificación de tesorería.
- IoT y mantenimiento predictivo: pronosticar lecturas de sensores y detectar desviaciones comparando la observación real con los cuantiles del modelo.
- Retail con estacionalidad fuerte: la model card incluye un "holiday stress test" sobre una cadena de supermercados europea, escenario en el que el modelo se compara con Chronos-2 y Timestral-209M con pronóstico fijado a 7 días vista.
- Prototipado rápido vía demo: la demo ZeroGPU permite subir un CSV y obtener pronósticos en el navegador, útil para validar viabilidad antes de integrar el SDK.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| fev-bench (100 tareas, snapshot nov. 2026) | Primary Win Rate | 85,94 |
| fev-bench | Primary Skill Score | 0,5054 |
| fev-bench | SQL Win Rate | 85,94 |
| fev-bench | WQL Win Rate | 85,34 |
| fev-bench | MASE Win Rate | 85,11 |
| GIFT-Eval (97 configuraciones, snapshot nov. 2026) | Normalized MASE | 0,6530 |
| GIFT-Eval | Normalized CRPS | 0,4427 |
| Real-TSF / TIME (98 tareas, snapshot nov. 2026) | Normalized CRPS | 0,5293 |
| Real-TSF / TIME | Normalized MASE | 0,6314 |
| Real-TSF / TIME | Average Rank | 9,63 |

El autor afirma que el modelo es el número 1 zero-shot en fev-bench, con un 85,9% de victorias en enfrentamientos directos frente a 47 modelos publicados, y el número 1 con licencia Apache-2.0 en el leaderboard TIME. Todos los valores están marcados como `verified: false` en el model-index.

## Requisitos de hardware

- VRAM estimada: el checkpoint safetensors unificado ocupa 7,03 GB; el autor indica que el modelo cabe en una GPU de 16 GB.
- GPU recomendadas: no se especifican modelos concretos; la model card hace referencia a "una GPU de 16 GB", lo que incluye tarjetas consumer como RTX 4080 o superiores; para producción a mayor escala se asume A100/H100, aunque no se detalla.
- Cabe en GPU consumer: sí, según el autor, en tarjetas de 16 GB de VRAM.
- Opciones de despliegue: librería `zitra-forecast` v0.3.5 (instalación vía pip desde el repositorio GitHub); demo en Hugging Face Spaces con ZeroGPU. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles de forma numérica; se menciona `compile=True` para acelerar llamadas repetidas y `fast=True` para lotes con una mejora de 2,7 veces según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Zitra-Titan-3.5 | 3,52B | 32.768 pasos | Apache-2.0 | Merge de cinco modelos; #1 zero-shot en fev-bench segun autor |
| Datadog/Toto-2.0-2.5B | 2,5B (segun nombre) | No disponible | No disponible en la informacion | Uno de los modelos base del merge |
| amazon/chronos-2 | No disponible | No disponible | No disponible en la informacion | Modelo base; comparado en el holiday stress test de la model card |
| theforecastingcompany/t0-gamma | No disponible | No disponible | No disponible en la informacion | Modelo base del merge |
| Timestral-209M | 209M (segun nombre) | No disponible | No disponible | Usado como referencia en el holiday stress test |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada más allá de su papel como modelos base o referencias del autor.

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); conviene reproducirlos antes de tomar decisiones de producción.
- El modelo es un merge de cinco modelos base; su comportamiento depende de la calidad y licencias de esos componentes, y el enrutamiento automático puede no ser óptimo en dominios poco representados.
- Es un modelo exclusivamente numérico: no procesa texto, no soporta tool calling ni agentes, y no debe evaluarse con métricas de LLM.
- El contexto de 32.768 pasos es amplio, pero no se documenta el comportamiento con series muy cortas, alta frecuencia extrema o datos faltantes.
- El soporte de festivos cubre 240+ países, pero no se detalla la precisión por país ni la cobertura de festivos regionales.
- La licencia Apache-2.0 permite uso comercial sin restricciones según el autor, pero conviene revisar las licencias de los modelos base por si imponen condiciones adicionales.
- No se documentan sesgos específicos ni tasas de alucinación; en forecasting el riesgo equivalente es la sobreconfianza en los cuantiles, que no se cuantifica en la información disponible.
- El ecosistema depende de la librería `zitra-forecast` (versión 0.3.5), instalada desde GitHub, lo que implica menor madurez que frameworks establecidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tomcupr/Zitra-Titan-3.5
- Demo en vivo (ZeroGPU): https://huggingface.co/spaces/tomcupr/zitra-demo
- Repositorio del SDK: https://github.com/tomascupr/zitra-forecast
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-bench
- Leaderboard GIFT-Eval: https://huggingface.co/spaces/Salesforce/GiftEval
- Leaderboard TIME: https://huggingface.co/spaces/Real-TSF/TIME-leaderboard
- Modelo relacionado Zitra-Core-3.5: https://huggingface.co/tomcupr/Zitra-Core-3.5
- Modelo relacionado Zitra-Tab-3.5: https://huggingface.co/tomcupr/Zitra-Tab-3.5
- Modelo base Datadog/Toto-2.0-2.5B: https://huggingface.co/Datadog/Toto-2.0-2.5B
- Modelo base amazon/chronos-2: https://huggingface.co/amazon/chronos-2
- Modelo base theforecastingcompany/t0-gamma: https://huggingface.co/theforecastingcompany/t0-gamma
- Modelo base ibm-granite/granite-timeseries-patchtst-fm-r2: https://huggingface.co/ibm-granite/granite-timeseries-patchtst-fm-r2
- Modelo base anishsaha/iAmTime-base-forecast: https://huggingface.co/anishsaha/iAmTime-base-forecast
