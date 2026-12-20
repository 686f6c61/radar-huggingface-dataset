# VillanovaAI/Timestral-28M-FT-Eurostat-Turnover-IT

## Resumen

Timestral-28M-FT-Eurostat-Turnover-IT es un modelo de series temporales de 27,8 millones de parámetros, desarrollado por VillanovaAI como ajuste fino (fine-tuning) del modelo base mistralai/Timestral-28M. Está especializado en la predicción del volumen de negocio mensual del sector turístico italiano a partir de datos de Eurostat, tal y como indica su pipeline `time-series-forecasting` y el dataset de entrenamiento `VillanovaAI/Eurostat-Tourism-Turnover-IT-Monthly`.

El modelo se distribuye en formato safetensors con la librería `timestral` y una licencia derivada de Mistral (mistral-modified-mit). Su relevancia radica en ser un ejemplo de modelo fundacional compacto para series temporales ajustado a un dominio muy concreto (turismo en Italia), lo que permite inferencia en hardware muy modesto. El acceso está restringido (gated) en Hugging Face, por lo que es necesario aceptar condiciones antes de descargarlo.

No hay información pública sobre idiomas soportados ni sobre el proceso de entrenamiento más allá de los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de series temporales basado en mistralai/Timestral-28M) |
| Parametros totales | 27.821.184 (27,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | mistral-modified-mit (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base mistralai/Timestral-28M. Por el nombre y la librería asociada (`timestral`), se trata de un modelo de series temporales de escala reducida (27,8 M de parámetros) sobre el que se ha realizado un ajuste fino supervisado con el dataset `VillanovaAI/Eurostat-Tourism-Turnover-IT-Monthly`, orientado a la predicción mensual del volumen de negocio turístico en Italia según datos de Eurostat.

No se han publicado en la información proporcionada datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). Tampoco se especifica si el ajuste fue completo o mediante técnicas como LoRA, aunque la etiqueta `base_model:finetune` sugiere un fine-tuning del modelo base.

## Capacidades

- Predicción de series temporales univariadas o multivariadas (pipeline `time-series-forecasting`).
- Especialización en el volumen de negocio mensual del sector turístico italiano (datos Eurostat).
- Inferencia sobre datos mensuales con periodicidad estacional (turismo).
- No hay evidencia de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No se documentan capacidades de visión, audio ni modo "thinking".
- El modelo está pensado para uso como modelo de forecasting, no como modelo de lenguaje general.

## Casos de uso

- Predicción de ingresos turísticos en Italia: el modelo puede generar pronósticos mensuales del volumen de negocio del sector a partir de series históricas de Eurostat, útil para planificación presupuestaria de organismos públicos de turismo.
- Planificación de capacidad hotelera: cadenas hoteleras pueden usar los pronósticos para ajustar plantilla y ocupación prevista en temporada alta y baja.
- Análisis de estacionalidad regional: investigadores pueden emplear el modelo para estudiar patrones estacionales del turismo italiano y comparar con otras series.
- Integración en cuadros de mando (dashboards): al ser un modelo de 27,8 M de parámetros, puede desplegarse en servidores modestos para alimentar paneles de indicadores turísticos en tiempo casi real.
- Evaluación de políticas públicas: administraciones pueden simular escenarios de demanda turística a corto plazo para evaluar el impacto de campañas de promoción.
- Investigación académica en series temporales: sirve como baseline ajustado a un dominio concreto para comparar con modelos genéricos de forecasting (ARIMA, Prophet, modelos fundacionales como Chronos o TimesFM).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (27,8 M de parámetros en fp32 ≈ 111 MB; en fp16 ≈ 56 MB), más el overhead de la librería `timestral`.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere GPU de datacenter (A100, H100) para inferencia.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM (GTX 1650, RTX 3060, RTX 4090, etc.), e incluso en CPU.
- Opciones de despliegue: la librería nativa es `timestral`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son frameworks orientados a LLM, no a este tipo de modelo).
- Latencia y throughput estimados: no disponibles; por el tamaño reducido se espera latencia de milisegundos en CPU y GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Timestral-28M-FT-Eurostat-Turnover-IT | 27,8 M | No disponible | Forecasting turismo Italia | mistral-modified-mit | Gated en HF |
| mistralai/Timestral-28M (base) | 27,8 M | No disponible | Forecasting general | No disponible | Público en HF |
| Chronos (Amazon) | ~8 M – 710 M (varias tallas) | No aplica | Forecasting general | Apache 2.0 | Público en HF |
| TimesFM (Google) | ~200 M | No aplica | Forecasting general | Apache 2.0 | Público en HF |

La comparativa se basa en categorías generales de modelos fundacionales de series temporales; no se dispone de datos de rendimiento comparativo para este ajuste fino concreto.

## Limitaciones y advertencias

- Sesgos conocidos: al estar ajustado únicamente con datos de Eurostat sobre turismo en Italia, el modelo puede degradarse fuera de ese dominio y periodo temporal.
- Riesgo de alucinación: en modelos de forecasting, el riesgo se traduce en pronósticos poco fiables si la serie de entrada se sale de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no se documenta la longitud de contexto ni el soporte multilingüe; el modelo no es un LLM y no procesa texto libre.
- Restricciones de licencia: licencia mistral-modified-mit, derivada de Mistral; es necesario revisar los términos antes de uso comercial. El acceso está restringido (gated) en Hugging Face y requiere aceptar condiciones.
- Caveats para producción: no hay benchmarks publicados, ni documentación de entrenamiento, ni garantías de calibración de intervalos de predicción. Se recomienda validar con datos propios antes de usar en decisiones reales.

## Enlaces

- Hugging Face: https://huggingface.co/VillanovaAI/Timestral-28M-FT-Eurostat-Turnover-IT
- Modelo base: https://huggingface.co/mistralai/Timestral-28M
- Dataset de entrenamiento: https://huggingface.co/datasets/VillanovaAI/Eurostat-Tourism-Turnover-IT-Monthly
- Perfil del autor: https://huggingface.co/VillanovaAI
