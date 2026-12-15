# SathapanaC/thailand-pm25-models

## Resumen

`SathapanaC/thailand-pm25-models` es un repositorio de modelos de regresión Ridge y LightGBM entrenados para predecir la concentración horaria de PM2.5 (mediana urbana) medida por las estaciones de superficie del Departamento de Control de la Contaminación de Tailandia, con horizontes de 6 y 24 horas. Lo publica el usuario SathapanaC con licencia MIT y está pensado para servirse cada hora desde un job de GitHub Actions del repositorio fuente.

No se trata de un modelo de lenguaje sino de un conjunto de modelos tabulares de forecasting de series temporales: el campeón por ciudad y horizonte se selecciona por el menor MAE out-of-fold entre persistencia, naive estacional, CAMS en bruto, ridge y dos variantes de LightGBM, usando validación cruzada de ventana expansiva con un gap igual al horizonte. El repositorio es relevante por su enfoque reproducible y sin código ejecutable al cargar (no incluye ficheros pickle; los modelos LightGBM se guardan en formato de texto `model.lgb.txt` y los ridge en `model.json` con features, resultados de CV, anchos de intervalo calibrados y ventana de entrenamiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión Ridge (campeón en las cuatro combinaciones ciudad/horizonte); LightGBM como alternativa evaluada |
| Parametros totales | No disponible (modelos tabulares; el número de coeficientes depende de las features incluidas en `model.json`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular; ventana de entrenamiento de 2026-10-01 a 2026-12-13/14) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `model.json` (Ridge, con metadatos y features) y `model.lgb.txt` (LightGBM en formato texto); sin pickle |

## Arquitectura y entrenamiento

Cada carpeta ciudad/horizonte contiene un `model.json` con la lista de features, los resultados de validación cruzada, los anchos de intervalo calibrados (banda del 80 %) y la ventana de entrenamiento. Para los modelos LightGBM se añade `model.lgb.txt` en el formato de texto nativo de LightGBM. El campeón se elige por MAE out-of-fold mínimo entre cinco familias: persistencia, naive estacional, CAMS en bruto, ridge y dos variantes de LightGBM.

La validación es una ventana expansiva con un gap igual al horizonte de predicción, lo que evita fuga de información entre entrenamiento y test. El conjunto de entrenamiento es corto: 1.794 filas para +6h y 1.776 filas para +24h, correspondientes a la ventana 2026-10-01 → 2026-12-14 (+6h) y 2026-10-01 → 2026-12-13 (+24h). No se documenta en la información disponible el número exacto de features ni el detalle de ingeniería de características.

## Capacidades

- Predicción horaria de PM2.5 (mediana urbana) a +6h y +24h para Bangkok y Chiang Mai.
- Selección automática del modelo campeón por ciudad y horizonte según MAE out-of-fold.
- Intervalos de predicción calibrados: banda del 80 % reportada por ciudad y horizonte (±9,30 µg/m³ en Bangkok +6h; ±9,58 en Bangkok +24h; ±6,14 en Chiang Mai +6h; ±6,64 en Chiang Mai +24h).
- Carga segura sin ejecución de código: no hay pickle, solo JSON y texto de LightGBM.
- Actualización horaria mediante GitHub Actions en el repositorio fuente.
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento multilingüe ni visión.

## Casos de uso

- Servicio horario de pronóstico de calidad del aire: el job de GitHub Actions carga `model.json` (y `model.lgb.txt` si el campeón es LightGBM) y publica la predicción de +6h y +24h para Bangkok y Chiang Mai cada hora.
- Cuadro de mando ciudadano de PM2.5: integrar las predicciones con la banda del 80 % para mostrar al público un rango de incertidumbre calibrado en lugar de un valor puntual.
- Comparación con CAMS en producción: usar el modelo como benchmark operativo frente a las predicciones de CAMS en bruto (MAE de referencia 7,83 en Bangkok +6h frente a 5,72 del campeón).
- Evaluación de políticas de contaminación: analizar la evolución prevista a 24h para anticipar episodios y activar avisos internos en municipios.
- Investigación reproducible en forecasting tabular: reutilizar el pipeline de validación con gap igual al horizonte como plantilla para otras series ambientales.
- Integración en pipelines de datos: al no requerir pickle, el despliegue en entornos restringidos (sin ejecución de código arbitrario) es directo usando JSON y texto plano.

## Benchmarks y rendimiento

| Ciudad | Horizonte | Campeón | CV MAE (µg/m³) | CAMS bruto MAE | Persistencia MAE | Banda 80 % | Filas de entrenamiento |
|---|---|---|---|---|---|---|---|
| Bangkok | +6h | Ridge | 5,72 | 7,83 | 6,03 | ±9,30 | 1.794 |
| Bangkok | +24h | Ridge | 6,49 | 7,91 | 7,51 | ±9,58 | 1.776 |
| Chiang Mai | +6h | Ridge | 3,90 | 6,80 | 5,32 | ±6,14 | 1.794 |
| Chiang Mai | +24h | Ridge | 4,27 | 6,83 | 4,46 | ±6,64 | 1.776 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, frente a otros modelos de forecasting de calidad del aire) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; son modelos tabulares (Ridge y LightGBM) que se ejecutan en CPU.
- GPU recomendadas: no aplica; no se requiere GPU.
- Cabe en cualquier máquina: el coste de inferencia es despreciable (unos pocos milisegundos por predicción en CPU).
- Opciones de despliegue: carga directa de `model.json` y `model.lgb.txt` desde Python (LightGBM en formato texto) o desde cualquier runtime que lea JSON; no se recomienda pickle porque el repositorio no lo incluye.
- Latencia y throughput: no disponibles de forma explícita; por la naturaleza de los modelos (Ridge y LightGBM con ~1.800 filas de entrenamiento) se espera latencia inferior a milisegundos por predicción.

## Comparativa con modelos similares

| Modelo | Tipo | Horizontes | MAE de referencia (Bangkok +6h) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SathapanaC/thailand-pm25-models | Ridge / LightGBM tabular | +6h, +24h | 5,72 µg/m³ | MIT | Hugging Face |
| CAMS en bruto (referencia del propio repo) | Modelo atmosférico global | +6h, +24h | 7,83 µg/m³ | No disponible | Servicio operativo |
| Persistencia (baseline del propio repo) | Baseline trivial | +6h, +24h | 6,03 µg/m³ | No aplica | Implementación propia |

No se dispone de información sobre otros modelos comparables publicados en abierto para PM2.5 horario en Tailandia.

## Limitaciones y advertencias

- Historial de entrenamiento corto: semanas (1.776-1.794 filas), no años; la generalización fuera de la ventana observada no está garantizada.
- Sin datos de temporada de quemas salvo que la ventana de entrenamiento los incluya; el rendimiento en episodios de contaminación extrema puede degradarse.
- Las predicciones son una mediana a nivel de ciudad, no un valor a nivel de calle.
- No es un aviso oficial: no debe usarse como recomendación sanitaria ni como sustituto de las alertas de las autoridades.
- Cobertura geográfica limitada a Bangkok y Chiang Mai.
- Licencia MIT: permite uso comercial y modificación, pero sin garantía alguna.
- Al no incluir pickle, la carga es segura, pero el consumidor debe implementar el parseo de `model.json` y, si procede, de `model.lgb.txt`.
- Riesgo de deriva: el modelo se reentrena con ventanas cortas y puede quedar obsoleto si cambian las condiciones de emisión o la red de estaciones.

## Enlaces

- Hugging Face: https://huggingface.co/SathapanaC/thailand-pm25-models
- Repositorio fuente con el job de GitHub Actions: no disponible en la información proporcionada
- Paper o blog técnico: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
