# tomcupr/Zitra-Core-v3

## Resumen

Zitra-Core-v3 es un modelo fundacional de predicción de series temporales desarrollado por tomcupr (Tomáš Cupr), distribuido bajo licencia Apache-2.0. Se trata de un modelo compacto de 255,6 millones de parámetros, destilado del modelo insignia del mismo autor, Zitra-Titan-v3, y diseñado para ofrecer predicción probabilística multivariante con covariables en entornos de producción con recursos limitados. Su relevancia radica en que compite con modelos notablemente más grandes y con licencias más restrictivas manteniendo un rendimiento cercano en los benchmarks de referencia del sector (GIFT-Eval y fev-bench), a una fracción del coste computacional.

La propuesta de valor del modelo se centra en la eficiencia: según la model card, ofrece un throughput 8,8 veces superior a t0-gamma (28 ms en GPU, 86 ms en CPU por petición de referencia) y requiere aproximadamente 1,0 GB de VRAM para inferencia. Incorpora de serie calendarios de días festivos públicos para más de 240 países y subdivisiones, lo que simplifica su uso en casos de negocio reales como previsión de demanda minorista o planificación logística.

El modelo se publica con la librería propia `zitra-forecast`, un SDK en Python que expone una API de alto nivel (`ZitraForecaster`) para generar predicciones puntuales y por cuantiles, así como para trabajar directamente con DataFrames de pandas. Con 128 descargas y 4 likes en el momento de la consulta, es un proyecto de nicho pero con benchmarks declarados que lo sitúan en el puesto 11 de 56 modelos en fev-bench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional de series temporales, destilado) |
| Parametros totales | 255.614.293 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de la model card usa 512 pasos de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; los identificadores de país para festivos cubren 240+ países) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

La información pública no detalla la arquitectura interna del modelo más allá de que se trata de un modelo fundacional de series temporales destilado de Zitra-Titan-v3. La model card indica que soporta predicción multivariante con covariables y predicción probabilística (salida por cuantiles, con `median`, `quantile(0.1)`, `quantile(0.9)` en la API). No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste por preferencias, ya que estos conceptos no aplican de forma directa a un modelo de forecasting.

La innovación técnica destacable es el proceso de destilación desde un modelo mayor (Titan-v3) que preserva prácticamente el rendimiento del profesor (diferencia de +0,4 % en MASE y +1,2 % en CRPS en GIFT-Eval según la tabla del autor) con un tamaño de 256M de parámetros. Además, la integración nativa de calendarios de festivos por país y subdivisión (`country="CZ"`, `"DE-BY"`, `"US-CA"`) es una funcionalidad poco habitual en modelos fundacionales de series temporales y orientada a casos de negocio reales.

## Capacidades

- Predicción de series temporales univariantes y multivariantes con covariables.
- Predicción probabilística mediante cuantiles configurables (por ejemplo, 0.1, 0.5, 0.9).
- Predicción de horizonte múltiple mediante el parámetro `prediction_length`.
- Integración con DataFrames de pandas a través de `predict_df`, con columnas de identificador, marca temporal y variable objetivo.
- Soporte nativo de días festivos públicos para más de 240 países y subdivisiones administrativas.
- Inferencia rápida en CPU y GPU (28 ms GPU, 86 ms CPU según la model card).
- Capacidad de procesar lotes de alta frecuencia: 1.265 SKUs por segundo en el caso de prueba del autor (10.000 SKUs diarios en 7,9 s).
- No soporta generación de texto, código, visión ni tool calling, al no ser un modelo de lenguaje.

## Casos de uso

- Previsión de demanda minorista: el modelo puede generar predicciones diarias o semanales de pedidos y ventas por SKU y por tienda, incorporando festivos locales mediante el parámetro `country=`. La velocidad declarada (más de 1.200 SKUs por segundo) permite reforecastar catálogos completos en segundos.
- Planificación de inventario y aprovisionamiento: con salidas por cuantiles (por ejemplo, q10/q90) se pueden dimensionar stocks de seguridad y puntos de reorden según el riesgo asumido, en lugar de usar solo la mediana.
- Gestión de capacidad logística: predicción de volumen de pedidos por centro de fulfillment a horizonte de 7 o 28 días, incorporando el efecto de semanas festivas, para ajustar turnos y capacidad de almacén.
- Previsión de series financieras o de negocio: cualquier serie temporal numérica (ingresos, tráfico, consumo) con covariables exógenas puede modelarse con la API `forecast` o `predict_df`.
- Monitorización y alerta de anomalías por desviación: comparar el valor observado con el intervalo de predicción (q10–q90) permite señalizar desviaciones significativas en métricas operativas.
- Previsión energética o de consumo de servicios: series horarias o diarias de consumo con estacionalidad semanal y festivos pueden beneficiarse de la ventana de contexto de la que dispone el modelo (el ejemplo usa 512 pasos).
- Sustitución de modelos estadísticos clásicos en pipelines existentes: al ser Apache-2.0 y de tamaño reducido, se puede desplegar en el mismo clúster que un ARIMA o Prophet, con menor latencia por predicción.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente, `verified: false` en el model-index).

GIFT-Eval (menor es mejor):

| Modelo | Licencia | MASE ↓ | CRPS ↓ |
|---|---|---:|---:|
| Zitra-Titan-v3 | Apache-2.0 | 0.6523 | 0.4420 |
| Zitra-Core-v3 | Apache-2.0 | 0.6551 | 0.4473 |
| Timestral-209M | No comercial | 0.6575 | 0.4460 |
| Timestral-123M | No comercial | 0.6589 | 0.4476 |
| t0-gamma | Apache-2.0 | 0.6608 | 0.4520 |
| TimesFM-3 | No comercial | 0.6668 | 0.4557 |
| iAmTime | Apache-2.0 | 0.6795 | 0.4647 |
| Toto-2.0-2.5B | Apache-2.0 | 0.6956 | 0.4759 |
| Chronos-2 | Apache-2.0 | 0.6978 | 0.4854 |

fev-bench (mayor es mejor; runtime menor es mejor):

| Puesto | Modelo | Licencia | Win rate ↑ | SQL ↑ | Runtime ↓ |
|---:|---|---|---:|---:|---:|
| 6 | Zitra-Titan-v3 | Apache-2.0 | 80,1 % | 50,30 % | 5.719 s (3,2×) |
| 7 | Timestral-209M | No comercial | 78,7 % | 50,39 % | 3.827 s (2,1×) |
| 11 | Zitra-Core-v3 | Apache-2.0 | 75,4 % | 49,69 % | 1.807 s (1,0×) |
| 13 | t0-gamma | Apache-2.0 | 72,9 % | 49,42 % | 15.862 s (8,8×) |
| 18 | TimesFM-3 | No comercial | 66,8 % | 48,99 % | 8.673 s (4,8×) |
| 22 | iAmTime | Apache-2.0 | 60,5 % | 46,78 % | 599 s (0,3×) |
| 24 | Chronos-2 | Apache-2.0 | 56,9 % | 47,28 % | 2.738 s (1,5×) |
| 25 | Toto-2.0-2.5B | Apache-2.0 | 55,9 % | 44,42 % | 13.835 s (7,7×) |

Métricas adicionales en fev-bench: WQL skill 53,76 % y MASE skill 38,39 %. El autor declara además un caso de prueba sobre datos de Rohlik (retail) en el que el modelo supera a Timestral-209M en las cuatro tareas de pedidos y ventas por SKU, y un MASE a 28 días de 1,260 frente a 1,306 y 1,284 de Timestral-209M y Zitra-Titan-v3 respectivamente.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,0 GB para inferencia según la model card (pesos en safetensors, 0,5 GB de repositorio).
- GPU recomendadas: no se especifican modelos concretos; por el tamaño del modelo cabe en cualquier GPU consumer moderna (RTX 3060 o superior) e incluso en iGPU o CPU.
- CPU: la model card declara 86 ms por predicción de referencia, lo que permite despliegue sin GPU.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: la vía oficial es la librería `zitra-forecast` (instalable desde GitHub). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput declarados: 28 ms GPU y 86 ms CPU por predicción; 1.265 SKUs/s en el caso de prueba del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Licencia | MASE (GIFT-Eval) ↓ | CRPS ↓ | Posición fev-bench |
|---|---|---:|---|---:|---:|---:|
| Zitra-Core-v3 | 256M | Apache-2.0 | 0.6551 | 0.4473 | 11 |
| Timestral-209M | 209M | No comercial | 0.6575 | 0.4460 | 7 |
| t0-gamma | no disponible | Apache-2.0 | 0.6608 | 0.4520 | 13 |
| TimesFM-3 | no disponible | No comercial | 0.6668 | 0.4557 | 18 |
| Chronos-2 | no disponible | Apache-2.0 | 0.6978 | 0.4854 | 24 |
| Toto-2.0-2.5B | 2,5B | Apache-2.0 | 0.6956 | 0.4759 | 25 |

Zitra-Core-v3 se posiciona como la mejor opción Apache-2.0 de terceros en GIFT-Eval según los datos del autor, con la salvedad de que Timestral-209M obtiene mejor CRPS y mejor puesto en fev-bench pero bajo licencia no comercial.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y figuran como no verificados (`verified: false`) en el model-index; no hay validación independiente en el momento de la consulta.
- No es un modelo de lenguaje: no genera texto, código ni mantiene conversaciones; cualquier expectativa en ese sentido es un error de uso.
- No se documentan sesgos específicos, pero al ser un modelo entrenado sobre datos de series temporales reales puede heredar sesgos de representación (por ejemplo, mayor cobertura de dominios retail o energéticos frente a otros).
- Riesgo de alucinación no aplica en el sentido habitual; el riesgo equivalente es una predicción mal calibrada en series con régimen distinto al de entrenamiento, especialmente en horizontes largos.
- No se especifican la longitud máxima de contexto ni el número máximo de covariables soportadas; el ejemplo de la model card usa 512 pasos, pero el límite real no está documentado.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas, pero conviene revisar los términos de los datasets de evaluación citados (GIFT-Eval, fev-bench) si se redistribuyen resultados.
- Depende de una librería propia (`zitra-forecast`) instalada desde GitHub, no desde PyPI, lo que añade riesgo de mantenimiento y de compatibilidad de versiones en producción.
- El proyecto tiene una adopción muy baja (128 descargas, 4 likes), por lo que la comunidad y el soporte son limitados.
- La información sobre arquitectura, datos de entrenamiento y cuantizaciones es inexistente en la documentación pública, lo que dificulta auditorías técnicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tomcupr/Zitra-Core-v3
- Modelo insignia Zitra-Titan-v3: https://huggingface.co/tomcupr/Zitra-Titan-v3
- Demo en vivo: https://huggingface.co/spaces/tomcupr/zitra-v3-demo
- SDK en GitHub: https://github.com/tomascupr/zitra-forecast
- Resultados GIFT-Eval (CSV): https://huggingface.co/tomcupr/Zitra-Core-v3/blob/main/gift_eval_results.csv
- Resultados fev-bench (CSV): https://huggingface.co/tomcupr/Zitra-Core-v3/blob/main/fev_bench_results.csv
- Leaderboard GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-bench
