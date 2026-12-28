# pgodlews/neve-frost-dual-height

## Resumen

Névé Dual-Height (`2 m` y `5 cm`) es una red neuronal compacta desarrollada por pgodlews como "traductor de brecha de altura" para noches de primavera (abril-mayo). El problema que aborda es concreto: las estaciones meteorológicas estándar miden la temperatura del aire a 2 metros, pero en noches claras y calmas el aire frío se deposita junto al suelo, de modo que los brotes jóvenes de vid o los plantones situados a 5-50 cm pueden congelarse mientras el termómetro a 2 m marca `+1 °C` o `+2 °C`.

El modelo es un ensemble profundo de 5 semillas empaquetado en `safetensors`, con entre 71,9k y 79,4k parámetros por miembro (1,4-1,6 MB en total), capaz de ejecutarse en menos de un milisegundo en cualquier CPU o Raspberry Pi. Se publican cuatro checkpoints que cubren desde la predicción regional sin termómetro local hasta la traslación directa de una lectura a 2 m hacia 5 cm, incluyendo un modo adaptado al sitio tras registrar una primavera completa.

Su relevancia radica en el nicho agronómico y en la apertura total: datos de entrenamiento 100 % abiertos (ERA5, DWD y GeoSphere Austria), licencia MIT, y resultados verificados fuera de muestra sobre 47.572 noches emparejadas, con mejoras sustanciales frente a líneas base lineales y de gradient boosting.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal ligera de tipo perceptrón multicapa (ensemble profundo de 5 semillas); arquitectura exacta no disponible |
| Parametros totales | 71,9k-79,4k por miembro del ensemble; 1,4-1,6 MB en el conjunto de los checkpoints |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica: entrada de serie temporal fija de 13 horas nocturnas (18..06 UTC) con 5 variables ERA5 |
| Tipos de cuantizacion | no disponible (pesos en safetensors, formato `float32` presumible por el ejemplo de uso) |
| Idiomas soportados | no disponible (modelo numérico, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un ensemble profundo de cinco semillas con 71,9k-79,4k parámetros por miembro, orientado a regresión y clasificación probabilística sobre series temporales meteorológicas cortas. La entrada consiste en 13 horas nocturnas de ERA5 (temperatura, velocidad de viento, componentes `u10` y `v10` y cobertura nubosa) más metadatos del sitio (altitud, día del año). Los checkpoints `bridge_2m_to_5cm` añaden como entrada la mínima observada a 2 m, y `prior_spring` incorpora además 14 noches de la primavera anterior en el mismo sitio para adaptarse a los hábitos de "piscina de frío" locales.

Los datos de entrenamiento son completamente abiertos: estaciones de DWD en Alemania (2006-2022), GeoSphere Austria en Austria (2020-2022) y reanálisis ERA5, con superficies de césped estándar. La evaluación cubre 47.572 noches emparejadas, estrictamente fuera de muestra en tiempo y espacio (años futuros y celdas de malla ERA5 no vistas). No se documenta el uso de RLHF, DPO ni otras técnicas de ajuste por preferencias, lo cual es coherente con una tarea de regresión numérica. El checkpoint `bridge_2m_to_5cm_de_zeroshot` se entrena solo con datos alemanes, lo que permite medir transferencia entre países (0,988 °C de MAE en Austria frente a 0,982 °C con entrenamiento local).

## Capacidades

- Predicción de la temperatura mínima nocturna a 2 m y a 5 cm de altura sobre el suelo a partir de 13 horas de reanálisis ERA5.
- Estimación de la probabilidad de congelación sostenida (≥ 50 minutos por debajo de 0 °C) en ambos niveles.
- Salida probabilística completa: media y desviación estándar por nivel, probabilidad puntual de `< 0 °C` y probabilidad de congelación sostenida.
- Traducción de una lectura observada a 2 m hacia la temperatura a 5 cm (`bridge_2m_to_5cm`), capturando congelaciones de suelo "invisibles" en el termómetro a 2 m.
- Predicción regional sin termómetro local, usando solo altitud, fecha y reanálisis ERA5 (`regional_de_at`).
- Adaptación al sitio tras una sola primavera de mediciones locales (14 noches) mediante el checkpoint `prior_spring_de_at`.
- Inferencia ultrarápida (menos de 1 ms en CPU o Raspberry Pi).
- No dispone de capacidades de generación de texto, visión, audio, tool calling, agentes ni razonamiento multilingüe.

## Casos de uso

- Protección antirroche de viñedos: en noches de abril-mayo, el modelo traduce la lectura de una estación a 2 m hacia la temperatura esperada a 5 cm y avisa de congelación sostenida cuando el termómetro convencional aún no marca 0 °C; adecuado por la detección del 75,1 % de congelaciones solo de suelo en el conjunto alemán.
- Planificación de riego y aspersión: la probabilidad de congelación sostenida durante al menos 50 minutos permite decidir la activación de través de texto estándar de vidal/dispositivos de riego antiroche sin encenderlos de más.
- Monitorización en Raspberry Pi sin GPU: el modelo ocupa menos de 2 MB y ejecuta en menos de 1 ms en CPU, lo que permite desplegarlo en estaciones de campo con conectividad y cómputo limitados.
- Predicción sin estación local en parcelas nuevas: el checkpoint `regional_de_at` permite estimar riesgo de congelación a 2 m y 5 cm únicamente con altitud, fecha y datos ERA5, útil para sitios sin sensores instalados.
- Adaptación a la "piscina de frío" de una parcela concreta: tras registrar 14 noches de la primavera anterior, `prior_spring_dé_at` reduce el MAE a 2 m a 0,989 °C y a 5 cm a 1,219 °C en Alemania, capturando mejor el comportamiento local.
- Evaluación transfronteriza de riesgos: el checkpoint cero disparo entrenado solo en Alemania permite estimar siniestros en Austria con 0,988 °C de MAE a 5 cm, útil para aseguradoras agrarias o agricultores que operan en varios países.
- Sistemas de alerta temprana en cultivos de fruitales y hortalizas de bajo porte: cualquier cultivo sensible a heladas a 5-50 cm puede beneficiarse del mismo traslador, siempre que la superficie sea césped segado estándar.

## Benchmarks y rendimiento

Resultados fuera de muestra sobre 47.572 noches emparejadas (verificados en tiempo y espacio):

| Benchmark (`n` noches) | Modelo | MAE 2 m (°C) | MAE 5 cm (°C) | Congelaciones solo de suelo detectadas (`2 m ≥ 0 °C`) | Brier 2 m sostenida (Aciertos / Falsos @ 0,5) | Brier 5 cm sostenida (Aciertos / Falsos @ 0,5) |
|---|---|---|---|---|---|---|
| Alemania `2013-25` (`22.433`) | `ERA5_raw` | 1,271 | 2,748 | 153 / 2.372 | — | — |
| | Línea base lineal (`F95`) | 1,254 | 1,531 | 1.429 / 2.372 | 0,03265 (178 / 22) | 0,05439 (1.715 / 312) |
| | `HistGradientBoosting` | 1,464 | 1,552 | 1.528 / 2.372 | 0,03481 (605 / 403) | 0,05577 (2.184 / 804) |
| | **`M1B_Regional`** | 1,256 | **1,426** | 1.526 / 2.372 | **0,02634** (723 / 287) | **0,04968** (2.345 / 799) |
| | **`M1B_PriorSpring`** | **0,989** | **1,219** | **1.584 / 2.372** | **0,01988** (796 / 191) | **0,03964** (2.438 / 528) |
| Alemania `2 m → 5 cm` (puente) | `GBDT_bridge` | (obs) | 0,850 | 1.768 / 2.372 | — | 0,02960 (2.660 / 363) |
| | **`M1B_Bridge_2m_to_5cm`** | (obs) | **0,793** | **1.782 / 2.372 (75,1 %)** | — | **0,02681** (2.689 / 346) |
| Austria `2023-26` (`8.068`) | `ERA5_raw` | 1,203 | 2,622 | 38 / 611 | — | — |
| | **DE → AT cero disparo** (0 filas AT) | (obs) | 0,988 | 391 / 611 | — | 0,03085 (574 / 80) |
| | **`M1B_Pooled_AT_Bridge`** | (obs) | **0,982** | **398 / 611** | — | **0,02986** (592 / 107) |

## Requisitos de hardware

- VRAM estimada: menos de 10 MB incluso en `float32`; el conjunto completo de los cuatro checkpoints ocupa 1,4-1,6 MB.
- GPU recomendadas: ninguna requerida; el modelo está diseñado para CPU.
- Cabe en cualquier dispositivo: CPU, Raspberry Pi u otro hardware embebido; el autor indica inferencia en menos de 1 ms por muestra.
- Opciones de despliegue: código Python independiente con PyTorch (`modeling_dual_height.DualHeightEnsemble.from_pretrained(...)`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, puesto que no es un LLM.
- Latencia y throughput: menos de 1 ms por inferencia en CPU según la model card; throughput exacto no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/entrada | MAE 5 cm DE (°C) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| **Névé Dual-Height (M1B_Bridge)** | Ensemble profundo 5 semillas | 71,9k-79,4k por miembro | 13 h ERA5 + lectura 2 m | 0,793 | MIT | Hugging Face |
| `GBDT_bridge` (línea base del propio autor) | Gradient boosting | no disponible | mismo esquema | 0,850 | no disponible | resultados en repo |
| `HistGradientBoosting` (línea base regional) | Gradient boosting | no disponible | 13 h ERA5 | 1,552 | no disponible | resultados en repo |
| `ERA5_raw` | Reanálisis directo | no aplica | 13 h ERA5 | 2,748 | — | — |

No se han identificado en la información disponible otros modelos públicos comparables especializados en traslación de temperatura entre 2 m y 5 cm para heladas de primavera.

## Limitaciones y advertencias

- **Temperatura del aire ≠ daño en tejido vegetal:** predecir `< 0 °C` a 5 cm sobre césped no mide la muerte real de yemas o brotes, que depende del estadio fenológico, la humedad, la altura de la espaldera y el abrigo del dosel.
- **Dominio restringido a Europa Central en primavera (abril-mayo):** todas las estaciones de entrenamiento son de Alemania (DWD) y Austria (GeoSphere Austria) sobre superficies de césped segado estándar. Suelo oscuro desnudo, acolchado de grava, laderas costeras pronunciadas u otras estaciones del año pueden comportarse de forma distinta.
- **Usa reanálisis ERA5 nocturno, no errores de previsión en vivo:** al conectarlo a un pronóstico meteorológico operativo (por ejemplo ICON-D2 o ECMWF), la precisión dependerá del error de la previsión en sí, no del modelo.
- **Riesgo de alucinación:** no aplica en el sentido habitual, pero sí existe riesgo de extrapolación fuera de dominio cuando las condiciones de entrada se alejan de las distribuciones de entrenamiento.
- **Licencia MIT:** permite uso comercial sin restricciones significativas; deben conservarse los avisos de copyright.
- **Tamaño de ensemble reducido:** cinco semillas ofrecen una calibración probabilística razonable, pero la incertidumbre puede subestimarse en condiciones extremas no vistas.
- **Sin soporte multilingüe ni de texto:** no es un modelo de lenguaje; las etiquetas de idioma en la ficha de Hugging Face aparecen como no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/pgodlews/neve-frost-dual-height
- Dataset de entrenamiento: https://huggingface.co/datasets/pgodlews/neve-era5
- Resultados completos citados en la model card: `results/m1b_summary.csv` (dentro del repositorio)
- Gráfico de resumen de benchmark: `assets/m1b_dual_height_summary.svg` (dentro del repositorio)
- Código de inferencia: `modeling_dual_height.py` (`DualHeightEnsemble`, dentro del repositorio)
