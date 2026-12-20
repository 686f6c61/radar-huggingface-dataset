# VillanovaAI/Chronos-2-LoRA-Eurostat-Nights-EU

## Resumen

Chronos-2-LoRA-Eurostat-Nights-EU es un adaptador LoRA (PEFT) publicado por VillanovaAI que especializa el modelo base autogluon/chronos-2 para la predicción de series temporales de pernoctaciones turísticas mensuales procedentes de Eurostat. El adaptador se entrena sobre el dataset VillanovaAI/Eurostat-Tourism-Nights-EU-Monthly y se distribuye con licencia Apache 2.0 en formato safetensors, lo que permite cargarlo sobre el modelo base sin duplicar sus pesos completos.

La relevancia de esta ficha es acotada: se trata de un adaptador de nicho, con cero descargas y cero likes en el momento de la consulta, orientado a un dominio muy concreto (turismo y pernoctaciones en la UE). No es un modelo de lenguaje generalista, sino un modelo de forecasting de series temporales, por lo que sus capacidades, benchmarks y requisitos de hardware deben interpretarse en ese contexto. El acceso al repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face.

La información disponible en la model card es mínima: no se publican detalles de arquitectura del adaptador, hiperparámetros de entrenamiento, métricas de evaluación ni idiomas soportados. Esta ficha refleja únicamente lo que consta en la información proporcionada y marca como "no disponible" todo lo que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base autogluon/chronos-2 (arquitectura del base no disponible en la informacion proporcionada) |
| Parametros totales | No disponible (adaptador LoRA; el tamano del repo es 0.0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango que se aplica sobre autogluon/chronos-2, un modelo de forecasting de series temporales de la familia Chronos de AutoGluon. La información proporcionada no detalla el rango del adaptador, las capas objetivo, la tasa de aprendizaje ni el número de pasos de entrenamiento. Tampoco se especifica si el ajuste se realizó con supervisión directa sobre las series de Eurostat o con algún esquema de validación temporal concreto.

El dataset de entrenamiento declarado es VillanovaAI/Eurostat-Tourism-Nights-EU-Monthly, que por su nombre corresponde a series mensuales de pernoctaciones turísticas de Eurostat. No se publica el número de series, la ventana temporal cubierta, la frecuencia de muestreo efectiva ni la composición del conjunto. No hay información sobre técnicas de regularización, aumentación de datos o evaluación out-of-sample. Tampoco se menciona el uso de RLHF/DPO, algo esperable en un modelo de forecasting y que no aplica en este contexto.

## Capacidades

- Predicción de series temporales univariadas o multivariadas (según lo que soporte el modelo base chronos-2, no detallado en la información).
- Especialización en series mensuales de pernoctaciones turísticas procedentes de Eurostat.
- Forecasting de horizonte corto y medio (horizonte exacto no disponible).
- Integración con el ecosistema PEFT: el adaptador se carga sobre el modelo base mediante la librería peft.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.
- No se documenta soporte multilingüe ni modo thinking.

## Casos de uso

- Planificación de capacidad hotelera: usar el adaptador para proyectar la demanda mensual de pernoctaciones por región y anticipar necesidades de personal y habitaciones con varios meses de antelación.
- Ajuste de precios dinámicos en turismo: alimentar un motor de revenue management con predicciones mensuales de pernoctaciones para calibrar tarifas por temporada.
- Cuadros de mando de administraciones públicas: integrar el forecasting en paneles de indicadores turísticos de Eurostat para detectar desviaciones respecto a la tendencia esperada.
- Investigación económica aplicada: emplear el adaptador como línea base ajustada al dominio para comparar con modelos estadísticos clásicos (ARIMA, ETS) en estudios de estacionalidad turística.
- Detección temprana de anomalías: comparar los valores observados con las predicciones del adaptador para identificar caídas o picos anómalos en pernoctaciones (por ejemplo, eventos climáticos o sanitarios).
- Prototipado rápido de pipelines de forecasting: al ser un adaptador LoRA, permite experimentar con el ajuste al dominio sin reentrenar el modelo base completo, lo que reduce el coste computacional en entornos de investigación.
- Evaluación comparativa de adaptadores: servir como referencia para comparar el efecto de distintos ajustes LoRA sobre el mismo modelo base chronos-2 en tareas de series temporales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Al tratarse de un adaptador LoRA sobre chronos-2, el requisito vendrá determinado por el modelo base, cuyos parámetros no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base chronos-2.
- Opciones de despliegue: carga mediante la librería peft sobre el modelo base autogluon/chronos-2. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje y no necesariamente aplicables a forecasting de series temporales).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VillanovaAI/Chronos-2-LoRA-Eurostat-Nights-EU | Adaptador LoRA sobre chronos-2 | No disponible | No disponible | Apache 2.0 | Gated en Hugging Face |
| autogluon/chronos-2 (modelo base) | Modelo de forecasting de series temporales | No disponible en la informacion | No disponible | No disponible en la informacion | Público en Hugging Face |
| Chronos (versiones previas de AutoGluon) | Modelo de forecasting de series temporales | No disponible en la informacion | No disponible | No disponible en la informacion | Público en Hugging Face |

No se dispone de información suficiente para comparar métricas de rendimiento con alternativas. La comparativa se limita a aspectos de tipo, licencia y disponibilidad.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face para descargar el adaptador.
- Dominio muy acotado: el adaptador está ajustado a pernoctaciones turísticas mensuales de Eurostat; su rendimiento fuera de ese dominio no está documentado.
- Sin métricas publicadas: no hay benchmarks, curvas de error ni validación out-of-sample, por lo que no es posible evaluar su calidad predictiva a priori.
- Sin información sobre sesgos: no se documenta el sesgo derivado de la cobertura geográfica o temporal del dataset de Eurostat utilizado.
- Riesgo de extrapolación: como todo modelo de forecasting, puede degradarse ante cambios estructurales (shocks turísticos, cambios en la metodología de Eurostat) no presentes en los datos de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base chronos-2 tiene su propia licencia que debe verificarse antes de un despliegue en producción.
- Dependencia del modelo base: el adaptador no es autónomo; requiere cargar autogluon/chronos-2 y la librería peft.
- Sin información sobre idiomas ni documentación multilingüe: la model card no declara idiomas soportados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/VillanovaAI/Chronos-2-LoRA-Eurostat-Nights-EU
- Modelo base: https://huggingface.co/autogluon/chronos-2
- Dataset de entrenamiento: https://huggingface.co/datasets/VillanovaAI/Eurostat-Tourism-Nights-EU-Monthly
