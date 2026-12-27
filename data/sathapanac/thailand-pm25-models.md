# SathapanaC/thailand-pm25-models

## Resumen

`SathapanaC/thailand-pm25-models` es un repositorio de modelos de predicción horaria de PM2.5 para siete ciudades de Tailandia (Bangkok, Chiang Mai, Chiang Rai, Hat Yai, Khon Kaen, Nan y Rayong), publicado por el usuario SathapanaC con licencia MIT. No es un modelo generativo ni una red neuronal profunda: contiene modelos tabulares de regresión (LightGBM, Ridge y combinaciones híbridas) entrenados para predecir la mediana horaria de PM2.5 medida por estaciones terrestres del Pollution Control Department tailandés con horizontes de +6 h y +24 h.

El problema que resuelve es la corrección y mejora de pronósticos de calidad del aire: cada ciudad y horizonte tiene un modelo "campeón" seleccionado por MAE out-of-fold mínimo frente a líneas base de persistencia, naive estacional, CAMS crudo, Ridge y dos variantes de LightGBM. La relevancia práctica está en que muchos modelos superan claramente al CAMS crudo y a la persistencia (por ejemplo, en Nan a +6 h el MAE baja de 18,35 µg/m³ con CAMS a 5,98 µg/m³ en el campeón), y el repositorio se sirve cada hora desde un job de GitHub Actions.

Los artefactos son deliberadamente simples y seguros: `model.json` con features, resultados de validación cruzada, anchuras de intervalos calibrados y ventana de entrenamiento, más `model.lgb.txt` en formato texto de LightGBM. No hay ficheros pickle, de modo que cargar los modelos no ejecuta código arbitrario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos tabulares de regresion: LightGBM (directo y sobre residuo CAMS), Ridge y Ridge + LightGBM hibrido |
| Parametros totales | No disponible (arboles y coeficientes; no se publica el recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de features horarias; ventana de entrenamiento de 2026-10-01 a 2026-12-25) |
| Tipos de cuantizacion | No aplica; pesos en texto (`model.lgb.txt`) y JSON |
| Idiomas soportados | No disponible (salida numerica; el README esta en ingles) |
| Licencia | MIT |
| Formato de pesos | `model.lgb.txt` (formato texto de LightGBM) y `model.json` (metadatos, features, CV, intervalos) |

## Arquitectura y entrenamiento

No hay una arquitectura de red neuronal: el repositorio agrupa, por carpeta de ciudad y horizonte, el modelo ganador entre cinco familias candidatas: persistencia, naive estacional, CAMS crudo, regresión Ridge y dos variantes de LightGBM (directa y sobre el residuo respecto a CAMS). La selección se hace por MAE out-of-fold mínimo usando validación cruzada de ventana expansiva con un hueco (gap) igual al horizonte de predicción, lo que evita fuga de información entre entrenamiento y evaluación.

El entrenamiento cubre ventanas cortas: aproximadamente 1912 a 2064 filas por ciudad y horizonte en los modelos individuales (del 2026-10-01 o 2026-10-02 al 2026-12-25) y 13 972 filas en los modelos agrupados ("Pooled Ridge") que incorporan variables regionales y sirven a varios horizontes de +24 h. Cada `model.json` documenta las features empleadas, los resultados de CV, las anchuras de intervalo calibradas (bandas al 80 %) y la ventana de entrenamiento. No se menciona uso de RLHF, DPO ni datos de texto; el objetivo es una serie temporal numérica.

## Capacidades

- Predicción de mediana horaria de PM2.5 con horizontes de +6 h y +24 h para siete ciudades tailandesas.
- Corrección de pronósticos de un modelo de transporte atmosférico (CAMS) mediante aprendizaje sobre el residuo.
- Regresión directa sobre features horarias cuando el residuo CAMS no aporta.
- Modelos agrupados ("Pooled Ridge") que compartes información regional entre ciudades para horizontes de +24 h.
- Intervalos de predicción calibrados al 80 % (anchuras publicadas por ciudad y horizonte).
- Selección automática de campeón por MAE out-of-fold frente a cinco líneas base.
- Sin soporte de tool calling, agentes, visión, audio, generación de texto ni capacidades multilingües.

## Casos de uso

- Monitorización horaria de calidad del aire en Bangkok: un job de GitHub Actions consulta cada hora los modelos de +6 h y +24 h y publica la predicción de mediana de PM2.5, útil para paneles urbanos de salud pública.
- Avisos preventivos en Chiang Mai durante episodios de contaminación: el modelo de +6 h con LightGBM directo reduce el MAE a 4,23 µg/m³ frente a 7,41 µg/m³ de CAMS crudo, lo que mejora la fiabilidad de alertas tempranas.
- Planificación de actividad al aire libre en Chiang Rai: el modelo Ridge de +24 h (MAE 5,93 µg/m³ frente a 9,97 µg/m³ de CAMS) permite orientar recomendaciones para el día siguiente.
- Sistemas de alerta para zonas con alta variabilidad como Khon Kaen: los modelos de +24 h pooled (MAE 8,86 µg/m³ frente a 16,93 µg/m³ de CAMS) son los más adecuados para avisos diarios pese a su mayor incertidumbre (±22,67 µg/m³).
- Investigación en calidad del aire en Nan: comparar el campeón (MAE 5,98 µg/m³ a +6 h) frente a CAMS (18,35 µg/m³) sirve para evaluar cuánto aporta el aprendizaje estadístico en zonas con poca densidad de estaciones.
- Integración en pipelines de datos: los artefactos en JSON y texto de LightGBM se pueden cargar sin riesgo de ejecución de código y versionar directamente en un repositorio CI/CD.
- Rutas de exposición urbana en Rayong o Hat Yai: previsiones a +6 h con intervalos calibrados como referencia para estimar exposición poblacional (con la advertencia de que se trata de una mediana de ciudad).

## Benchmarks y rendimiento

Los resultados de validación cruzada publicados en la model card (MAE en µg/m³) son los siguientes:

| Ciudad | Horizonte | Campeon | CV MAE | Raw CAMS MAE | Persistence MAE | Banda 80% | Filas de entrenamiento |
|---|---|---|---|---|---|---|---|
| bangkok | +6h | LightGBM (CAMS residual) | 6,55 | 8,25 | 7,39 | ±8,59 | 2064 |
| bangkok | +24h | Pooled Ridge (+ regional) | 6,42 | 8,19 | 8,56 | ±12,82 | 13972 |
| chiang_mai | +6h | LightGBM (direct) | 4,23 | 7,41 | 5,89 | ±7,54 | 2064 |
| chiang_mai | +24h | Pooled Ridge + LightGBM hybrid | 4,47 | 7,19 | 5,05 | ±7,03 | 13972 |
| chiang_rai | +6h | LightGBM (direct) | 5,86 | 9,75 | 7,95 | ±10,54 | 1948 |
| chiang_rai | +24h | Ridge regression | 5,93 | 9,97 | 6,73 | ±8,24 | 1912 |
| hat_yai | +6h | LightGBM (direct) | 1,92 | 2,86 | 2,26 | ±3,40 | 1999 |
| hat_yai | +24h | LightGBM (CAMS residual) | 1,98 | 2,80 | 2,21 | ±5,05 | 1966 |
| khon_kaen | +6h | LightGBM (CAMS residual) | 10,00 | 16,98 | 12,84 | ±17,92 | 2031 |
| khon_kaen | +24h | Pooled Ridge (+ regional) | 8,86 | 16,93 | 11,03 | ±22,67 | 13972 |
| nan | +6h | LightGBM (CAMS residual) | 5,98 | 18,35 | 8,11 | ±6,01 | 1980 |
| nan | +24h | Pooled Ridge (+ regional) | 6,08 | 18,37 | 6,70 | ±7,62 | 13972 |
| rayong | +6h | LightGBM (direct) | 6,12 | 13,69 | 10,55 | ±9,19 | 2045 |
| rayong | +24h | Pooled Ridge + LightGBM hybrid | 6,83 | 13,42 | 8,93 | ±5,67 | 13972 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) porque el modelo no es de propósito general; las métricas relevantes son las de la tabla anterior.

## Requisitos de hardware

- VRAM: no disponible; se trata de modelos de árboles y regresión lineal que caben sobradamente en memoria RAM de pocos cientos de MB.
- GPU: no requiere GPU; la inferencia puede ejecutarse en CPU.
- Cabe en cualquier portátil o incluso en un runner de GitHub Actions (de hecho, el autor sirve las predicciones cada hora así).
- Opciones de despliegue: scripts propios con LightGBM (formato texto) y scikit-learn/Ridge para los modelos lineales; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo / referencia | Tipo | Horizontes | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `SathapanaC/thailand-pm25-models` | LightGBM / Ridge híbridos | +6 h y +24 h | MAE 1,92–10,00 µg/m³ (ciudades cubiertas) | MIT | Hugging Face |
| CAMS crudo (línea base) | Modelo atmosférico | Global | MAE 2,80–18,37 µg/m³ en la misma ventana | No disponible | Servicio Copernicus |
| Persistencia | Línea base trivial | +6 h y +24 h | MAE 2,21–12,84 µg/m³ | No aplica | No aplica |
| Naive estacional | Línea base trivial | +6 h y +24 h | Comparado en CV, valores no publicados en la tabla | No aplica | No aplica |

No se han identificado en la información disponible otros modelos comparables de predicción horaria de PM2.5 para Tailandia.

## Limitaciones y advertencias

- Historial de entrenamiento corto: apenas unas semanas (2026-10-01 a 2026-12-25), no años.
- Ausencia de datos de temporada de quemas salvo que la ventana de entrenamiento indique lo contrario, lo que puede degradar el rendimiento en episodios extremos.
- La predicción es una mediana de ciudad, no un valor a nivel de calle.
- No es un aviso oficial; no debe usarse como recomendación sanitaria sin validación de una autoridad competente.
- Riesgo de sobreajuste a las condiciones concretas del último trimestre de 2026.
- Incertidumbre elevada en algunos horizontes (banda de ±22,67 µg/m³ en Khon Kaen a +24 h).
- Licencia MIT: uso comercial permitido con atribución; no hay restricciones adicionales documentadas.
- No hay información sobre sesgos geográficos más allá de la cobertura limitada a siete ciudades tailandesas.

## Enlaces

- Hugging Face: https://huggingface.co/SathapanaC/thailand-pm25-models
- Repositorio fuente (job de GitHub Actions): no disponible en la información proporcionada
- Paper o blog del autor: no disponible
- Demos: no disponible
