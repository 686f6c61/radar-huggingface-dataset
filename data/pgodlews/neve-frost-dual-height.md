# pgodlews/neve-frost-dual-height

## Resumen

Névé Dual-Height es una red neuronal tabular de regresión desarrollada por el usuario pgodlews (proyecto Névé), orientada a viticultura y agricultura de precisión. Su función es traducir la temperatura del aire medida a 2 metros de altura a la temperatura mínima a 5 centímetros del suelo durante noches de primavera (abril-mayo), donde el enfriamiento radiativo y el drenaje de aire frío generan heladas a nivel del suelo aunque el termómetro de 2 m marque valores positivos. El modelo se distribuye como un conjunto (ensemble) de 5 semillas por checkpoint en formato safetensors, con entre 71,9k y 79,4k parámetros por miembro y un peso total de 1,4-1,6 MB.

El repositorio incluye cuatro checkpoints: `bridge_2m_to_5cm_de_at` (traduce una lectura observada a 2 m hacia 5 cm), `bridge_2m_to_5cm_de_zeroshot` (entrenado solo con datos de Alemania), `regional_de_at` (estima riesgo sin termómetro local) y `prior_spring_de_at` (se adapta al sitio usando 14 noches de la primavera anterior). La inferencia es muy ligera (1-2 ms por lote en CPU de portátil), lo que lo hace adecuado para despliegue en campo o en estaciones meteorológicas de bajo coste. Los datos de entrenamiento provienen de ERA5 y observaciones de Alemania (2006-2022) y Austria (2020-2022), con licencia CC-BY-4.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal tabular (ensemble de 5 semillas por checkpoint); arquitectura interna no detallada |
| Parámetros totales | 71,9k-79,4k por miembro del ensemble; ~1,4-1,6 MB en safetensors por checkpoint |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular: 13 horas de variables ERA5 + metadatos) |
| Tipos de cuantización | No disponible (pesos ya de muy pequeño tamaño; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (modelo numérico, sin procesamiento de lenguaje) |
| Licencia | CC-BY-4.0 (código de inferencia standalone bajo MIT) |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo es una red neuronal tabular de regresión que opera sobre características derivadas de 13 horas de datos ERA5 nocturnos (18:00-06:00 UTC), con cinco canales por hora: temperatura a 2 m, velocidad del viento, componentes u10 y v10, y cobertura nubosa. A partir de esa secuencia construye características agregadas (`era_7ch`), un vector de metadatos (`meta_vec`) y el mínimo nocturno de ERA5 (`era_min`), que alimentan al ensemble. Cada checkpoint agrupa cinco modelos entrenados con semillas distintas para reducir varianza.

El entrenamiento utiliza el dataset `pgodlews/neve-era5` con observaciones de Alemania (2006-2022) y Austria (2020-2022). El protocolo de evaluación es estricto: celdas no vistas y años futuros (Alemania 2013-2025 evaluada con ajustes de 2006-2012; Austria 2023-2026). Los checkpoints `*_de_at` distribuidos se reajustaron con todos los datos de Alemania 2006-2022 y Austria 2020-2022, por lo que solo Austria 2023-2026 es estrictamente fuera de muestra para esos pesos. No se documenta uso de RLHF ni DPO (no aplica a un modelo de regresión). La innovación principal es el enfoque de "traductor de brecha de altura": convertir la temperatura de 2 m en riesgo de helada a 5 cm, capturando el 75,1% de las heladas "invisibles" a nivel del suelo.

## Capacidades

- Predicción de temperatura mínima nocturna a 2 m y a 5 cm a partir de datos ERA5 regionales.
- Estimación de probabilidad de helada sostenida (≥ 50 minutos por debajo de 0 °C) mediante puntuación Brier.
- Traducción de una lectura observada a 2 m hacia la temperatura equivalente a 5 cm (checkpoint bridge).
- Adaptación al sitio usando 14 noches de la primavera anterior (checkpoint prior_spring).
- Evaluación zero-shot entre países (entrenado en Alemania, evaluado en Austria).
- Inferencia muy rápida (1-2 ms por lote en CPU de portátil).
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües (es un modelo numérico tabular).

## Casos de uso

- Gestión de heladas en viñedos: el checkpoint `bridge_2m_to_5cm_de_at` traduce la lectura de una estación a 2 m hacia el riesgo real a 5 cm, permitiendo activar aspersores o ventiladores antes de que el brote joven se congele aunque el termómetro de 2 m marque +1 °C o +2 °C.
- Estaciones meteorológicas de bajo coste sin sensor de suelo: con el checkpoint `regional_de_at` y solo datos ERA5 más altitud y fecha, se estima el riesgo de helada a 5 cm sin necesidad de termómetro local.
- Adaptación a parcelas concretas: tras una primavera de registro local (14 noches), el checkpoint `prior_spring_de_at` ajusta las predicciones al comportamiento de cubeta fría del sitio, reduciendo el MAE a 0,989 °C en 2 m y 1,219 °C en 5 cm en el benchmark alemán.
- Despliegue transfronterizo: el checkpoint zero-shot entrenado solo con Alemania mantiene un MAE de 0,988 °C en Austria, útil para explotaciones en regiones sin datos locales de entrenamiento.
- Sistemas de alerta temprana en campo: al ejecutarse en 1-2 ms por lote en CPU, puede integrarse en estaciones autónomas o Raspberry Pi que emitan alertas nocturnas sin conexión a GPU.
- Investigación agronómica y evaluación climática: permite reconstruir series históricas de heladas a 5 cm a partir de reanálisis ERA5 para estudiar tendencias o comparar años.
- Planificación de siembra y poda: estimar la probabilidad de helada sostenida (Brier score) en fechas concretas de abril-mayo para decidir calendarios de poda o cobertura.

## Benchmarks y rendimiento

Resultados del protocolo estricto (celdas no vistas + años futuros) publicados en el repositorio:

| Benchmark (n noches de test) | Modelo | MAE 2 m (°C) | MAE 5 cm (°C) | Heladas de suelo capturadas (2 m ≥ 0 °C) | Brier sostenido 2 m (aciertos/falsos @0,5) | Brier sostenido 5 cm (aciertos/falsos @0,5) |
|---|---|---:|---:|---:|---:|---:|
| Alemania 2013-25 (22.433, ajuste 2006-12) | ERA5_raw | 1,271 | 2,748 | 153 / 2.372 | — | — |
| | Linear baseline (F95) | 1,254 | 1,531 | 1.429 / 2.372 | 0,03265 (178 / 22) | 0,05439 (1.715 / 312) |
| | HistGradientBoosting | 1,464 | 1,552 | 1.528 / 2.372 | 0,03481 (605 / 403) | 0,05577 (2.184 / 804) |
| | M1B_Regional | 1,256 | 1,426 | 1.526 / 2.372 | 0,02634 (723 / 287) | 0,04968 (2.345 / 799) |
| | M1B_PriorSpring | 0,989 | 1,219 | 1.584 / 2.372 | 0,01988 (796 / 191) | 0,03964 (2.438 / 528) |
| Alemania bridge 2 m → 5 cm | GBDT_bridge | (obs) | 0,850 | 1.768 / 2.372 | — | 0,02960 (2.660 / 363) |
| | M1B_Bridge_2m_to_5cm | (obs) | 0,793 | 1.782 / 2.372 (75,1%) | — | 0,02681 (2.689 / 346) |
| Austria 2023-26 (8.068) | ERA5_raw | 1,203 | 2,622 | 38 / 611 | — | — |
| | DE→AT Zero-Shot Bridge (0 filas AT) | (obs) | 0,988 | 391 / 611 | — | 0,03085 (574 / 80) |
| | M1B_Pooled_AT_Bridge | (obs) | 0,982 | 398 / 611 | — | 0,02986 (592 / 107) |

## Requisitos de hardware

- VRAM estimada: inferior a 10 MB por checkpoint; el modelo cabe holgadamente en cualquier GPU o en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna ejecuta la inferencia en 1-2 ms por lote.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) y también en Raspberry Pi o estaciones embebidas.
- Opciones de despliegue: código standalone `modeling_dual_height.py` (licencia MIT) descargable vía `huggingface_hub`; los pesos safetensors se cargan con PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo tabular).
- Latencia y throughput: ~1-2 ms por lote en CPU de portátil según la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | MAE 5 cm (°C) Alemania | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Névé Dual-Height (M1B_Bridge) | Red tabular ensemble | 71,9k-79,4k por miembro | 0,793 | CC-BY-4.0 (código MIT) | Hugging Face |
| GBDT_bridge | Gradient boosting | No disponible | 0,850 | No disponible | Baseline interno del repo |
| HistGradientBoosting | Gradient boosting | No disponible | 1,552 | No disponible | Baseline interno del repo |
| Linear baseline (F95) | Regresión lineal | No disponible | 1,531 | No disponible | Baseline interno del repo |
| ERA5_raw | Reanálisis sin modelo | No aplica | 2,748 | No disponible | Datos ERA5 |

No se han identificado modelos públicos comparables de traducción de altura 2 m → 5 cm para heladas; las alternativas de la tabla son los baselines incluidos en el propio repositorio.

## Limitaciones y advertencias

- Ámbito geográfico limitado: entrenado con datos de Alemania y Austria; el rendimiento fuera de Europa central no está validado.
- Estacionalidad: diseñado para noches de primavera (abril-mayo); no se documenta su comportamiento en otras estaciones.
- Dependencia de ERA5: las predicciones requieren las 13 horas de variables ERA5 (temperatura, viento, nubosidad); errores en el reanálisis se propagan al resultado.
- Los checkpoints `*_de_at` distribuidos están reajustados con datos de Alemania 2013-2022, por lo que esas métricas no son estrictamente fuera de muestra; solo Austria 2023-2026 lo es.
- Riesgo de alucinación no aplica en el sentido habitual (modelo numérico), pero sí existe riesgo de predicciones erróneas en condiciones meteorológicas atípicas no representadas en el entrenamiento.
- Licencia CC-BY-4.0: permite uso comercial con atribución; el código de inferencia standalone es MIT.
- No es un modelo de lenguaje: no procesa texto ni mantiene conversaciones; su uso requiere integrarlo en un pipeline que prepare las características de entrada.
- El repositorio tiene un tamaño de 0,0 GB y solo 49 descargas, lo que indica un proyecto reciente y con validación externa limitada.

## Enlaces

- Hugging Face: https://huggingface.co/pgodlews/neve-frost-dual-height
- Dataset de entrenamiento: https://huggingface.co/datasets/pgodlews/neve-era5
- Código de inferencia standalone: `modeling_dual_height.py` dentro del repositorio (licencia MIT)
- Resultados del benchmark: `results/m1b_summary.csv` dentro del repositorio
- Configuración de checkpoints distribuidos: `config.json` dentro del repositorio
