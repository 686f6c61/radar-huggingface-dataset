# tomcupr/Zitra-Titan-v3

## Resumen

Zitra-Titan-v3 es un modelo fundacional para predicción de series temporales desarrollado por el usuario independiente tomcupr y publicado bajo licencia Apache-2.0. Resuelve el problema del forecasting probabilístico multivariante con covariables, ofreciendo predicciones por cuantiles (mediana, q10, q90) en lugar de simples estimaciones puntuales. Su relevancia actual radica en que es el primer modelo de su categoría con licencia plenamente permisiva que supera el 80% de win rate en SQL dentro del benchmark fev-bench, compitiendo con alternativas como TimesFM-3, Chronos-2 o Toto-2.0-2.5B.

El modelo cuenta con 1.061.831.429 parámetros (aproximadamente 1.060 millones) almacenados en formato safetensors, con un tamaño de repositorio de 4,2 GB. Emplea una arquitectura que el autor describe como "multi-architecture" con enrutamiento por series individuales (routing_summary expone pesos por experto y por serie), lo que sugiere un diseño de mezcla de expertos adaptativo, aunque la model card no detalla la topología interna. La longitud de contexto no está especificada explícitamente en la información disponible.

El modelo se distribuye a través de la librería propia zitra-forecast y ofrece integración directa con Pandas, incluyendo calendarios de días festivos para más de 240 países y subdivisiones. Está pensado para ejecutarse en GPUs de consumo con unos 3,5 GB de VRAM, lo que lo sitúa en un rango de despliegue accesible frente a alternativas de mayor tamaño como Toto-2.0-2.5B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multi-architecture con enrutamiento por series (detalle interno no disponible) |
| Parametros totales | 1.061.831.429 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de series temporales, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

La model card describe el modelo como "multi-architecture" e incluye una función `routing_summary()` que devuelve pesos por experto para cada serie, lo que apunta a un mecanismo de enrutamiento que selecciona o pondera submodelos según las características de cada serie temporal de entrada. No se especifica en la información disponible si se trata de un transformer, un modelo de mezcla de expertos clásico o una combinación híbrida; tampoco se detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en forecasting).

El autor declara que la evaluación se realizó con "evaluación estrictamente causal" y "0,0% de solapamiento con datos de benchmark", lo que indica que el checkpoint congelado no vio datos de GIFT-Eval ni de fev-bench durante el entrenamiento. El modelo incorpora de forma nativa calendarios de días festivos públicos para más de 240 países y subdivisiones (por ejemplo "CZ", "DE-BY", "US-CA"), lo que constituye una innovación práctica para forecasting empresarial con estacionalidad calendárica. No se dispone de información sobre la estrategia de tokenización de series, el mecanismo de atención ni innovaciones como decodificación especulativa.

## Capacidades

- Predicción probabilística de series temporales mediante cuantiles configurables (por ejemplo q10, q50, q90).
- Forecasting multivariante con soporte de covariables (42 tareas con covariables evaluadas en fev-bench).
- Enrutamiento adaptativo por serie: `routing_summary()` expone los pesos de experto asignados a cada serie.
- Integración con Pandas mediante `predict_df()`, con columnas de identificador, timestamp y variable objetivo.
- Incorporación nativa de días festivos para más de 240 países y subdivisiones geográficas.
- Modo `fast=True` que omite el enrutamiento con backtest para reducir latencia.
- No se documentan capacidades de generación de texto, código, visión, audio, tool calling ni razonamiento multi-paso; es un modelo especializado exclusivamente en series temporales.

## Casos de uso

- Predicción de demanda minorista: el modelo permite generar pronósticos probabilísticos por tienda y producto usando `predict_df()` con `id_column` y `timestamp_column`, aprovechando los calendarios de festivos para capturar picos estacionales. El caso de Rohlik (retail y fulfillment) se cita en la model card como prueba empresarial zero-shot.
- Planificación de inventario y cadena de suministro: los cuantiles q10/q90 permiten dimensionar stocks de seguridad según el riesgo aceptado, en lugar de depender de una única predicción puntual.
- Previsión de precios de energía: la model card reporta mejoras del 22,3% en SQL sobre `epf_de` frente a Timestral-209M, lo que lo hace adecuado para mercados eléctricos con estacionalidad horaria y semanal.
- Forecasting financiero y macroeconómico: los resultados en `fred_md_2025/cee` (−19,4% SQL frente a Timestral-209M) lo sitúan como opción para series macro con covariables.
- Monitorización de infraestructura y capacidad: series como `loop_seattle` (tráfico) muestran mejoras del 3,4% en MASE, útil para autoescalado y planificación de capacidad.
- Predicción meteorológica y solar: las mejoras del 26,4% en MASE en el dataset `solar` lo hacen aplicable a previsión de generación fotovoltaica y demanda asociada.
- Análisis epidemiológico: el resultado en `uk_covid_nation_1W` (−32,1% SQL) sugiere utilidad en seguimiento de incidencia con datos semanales.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente, `verified: false` en el model-index).

GIFT-Eval (menor es mejor):

| Modelo | Licencia | MASE ↓ | CRPS ↓ |
|---|---|---:|---:|
| Zitra-Titan-v3 | Apache-2.0 | 0.6523 | 0.4420 |
| Zitra-Core-v3 | Apache-2.0 | 0.6551 | 0.4473 |
| Timestral-209M | No comercial | 0.6575 | 0.4460 |
| t0-gamma | Apache-2.0 | 0.6608 | 0.4520 |
| TimesFM-3 | No comercial | 0.6668 | 0.4557 |
| Toto-2.0-2.5B | Apache-2.0 | 0.6956 | 0.4759 |
| Chronos-2 | Apache-2.0 | 0.6978 | 0.4854 |

fev-bench (mayor es mejor; runtime menor es mejor):

| Puesto | Modelo | Licencia | Win rate ↑ | SQL ↑ | MASE ↑ | Runtime ↓ |
|---:|---|---|---:|---:|---:|---:|
| 6 | Zitra-Titan-v3 | Apache-2.0 | 80.1% | 50.30% | 39.21% | 5.719 s |
| 7 | Timestral-209M | No comercial | 78.7% | 50.39% | 39.49% | 3.827 s |
| 11 | Zitra-Core-v3 | Apache-2.0 | 75.4% | 49.69% | 38.39% | 1.807 s |
| 13 | t0-gamma | Apache-2.0 | 72.9% | 49.42% | 37.99% | 15.862 s |
| 18 | TimesFM-3 | No comercial | 66.8% | 48.99% | 37.82% | 8.673 s |
| 22 | iAmTime | Apache-2.0 | 60.5% | 46.78% | 35.36% | 599 s |
| 24 | Chronos-2 | Apache-2.0 | 56.9% | 47.28% | 35.50% | 2.738 s |
| 25 | Toto-2.0-2.5B | Apache-2.0 | 55.9% | 44.42% | 32.54% | 13.835 s |

El autor declara además un win rate del 78,9% en WQL (54,60% de skill, puesto 5 de 56) y del 79,4% en MASE (puesto 6 de 56). El modelo se presenta como 2,8 veces más rápido que t0-gamma, 2,4 veces más rápido que Toto-2.0-2.5B y 1,5 veces más rápido que TimesFM-3.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB según el autor.
- Cabe en cualquier GPU de consumo con 6 GB o más de VRAM (por ejemplo RTX 3060, RTX 4060, RTX 2060).
- Puede ejecutarse en CPU, aunque el autor no especifica latencia en ese modo.
- GPU recomendadas para producción: no especificadas; por tamaño, A100 o H100 no son necesarias, y tarjetas tipo RTX 4090, L4 o A10 son suficientes.
- Opciones de despliegue: la librería oficial `zitra-forecast` (instalable desde GitHub) es el único método documentado. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, lo cual es esperable al no ser un modelo de lenguaje.
- Latencia y throughput: el autor reporta un runtime de 5.719 segundos en el conjunto completo de fev-bench, frente a 15.862 s de t0-gamma.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GIFT-Eval MASE ↓ | fev-bench SQL ↑ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Zitra-Titan-v3 | 1.061 M | no disponible | 0.6523 | 50.30% | Apache-2.0 | Hugging Face |
| Timestral-209M | 209 M | no disponible | 0.6575 | 50.39% | No comercial | Hugging Face |
| TimesFM-3 | no disponible | no disponible | 0.6668 | 48.99% | No comercial | Hugging Face |
| Chronos-2 | no disponible | no disponible | 0.6978 | 47.28% | Apache-2.0 | Hugging Face |
| Toto-2.0-2.5B | 2.500 M (aprox.) | no disponible | 0.6956 | 44.42% | Apache-2.0 | Hugging Face |

Zitra-Titan-v3 ofrece el mejor MASE y CRPS de la comparativa con licencia Apache-2.0, a costa de un mayor número de parámetros que Timestral-209M (que no es comercial) y de un runtime superior al de Chronos-2 o Zitra-Core-v3.

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); no hay validación independiente publicada.
- El modelo está especializado exclusivamente en series temporales; no sirve para generación de texto, código ni tareas multimodales.
- No se documenta la longitud de contexto soportada, lo que dificulta dimensionar entradas largas en producción.
- No se especifican los tipos de cuantización disponibles ni el comportamiento en precisión reducida.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el mantenimiento depende de un único desarrollador.
- El ecosistema de despliegue es limitado: solo la librería `zitra-forecast` está documentada, sin integraciones con servidores de inferencia estándar.
- El enrutamiento por series (`routing_summary`) añade transparencia, pero también complejidad de depuración si el comportamiento por serie es anómalo.
- No se dispone de información sobre sesgos del dataset de entrenamiento ni sobre el riesgo de sobreajuste a dominios concretos (retail, energía, macro).
- El número de descargas (97) y de likes (5) es bajo, lo que indica poca adopción comunitaria y escasa validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tomcupr/Zitra-Titan-v3
- Modelo compacto Zitra-Core-v3: https://huggingface.co/tomcupr/Zitra-Core-v3
- Demo en vivo: https://huggingface.co/spaces/tomcupr/zitra-v3-demo
- SDK en GitHub: https://github.com/tomascupr/zitra-forecast
- Leaderboard GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-bench
- Resultados GIFT-Eval en CSV: gift_eval_results.csv (en el repositorio del modelo)
- Resultados fev-bench en CSV: fev_bench_results.csv (en el repositorio del modelo)
