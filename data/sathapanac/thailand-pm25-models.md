# SathapanaC/thailand-pm25-models

## Resumen

`SathapanaC/thailand-pm25-models` es un repositorio de modelos de forecasting de series temporales que predice la concentración horaria de PM2,5 en estaciones de tierra del Departamento de Control de la Contaminación de Tailandia (mediana por ciudad) con horizontes de 6 y 24 horas. Lo desarrolla el usuario SathapanaC y se publica bajo licencia MIT, con inferencia programada cada hora mediante un job de GitHub Actions del repositorio fuente.

No se trata de un modelo de lenguaje ni de una red neuronal profunda de gran tamaño: los "campeones" por ciudad y horizonte son combinaciones de Ridge, LightGBM (directo o sobre el residuo de CAMS) y persistencia, seleccionados por el menor MAE out-of-fold entre persistencia, naive estacional, CAMS en bruto, Ridge y dos variantes de LightGBM. El repositorio pesa poco y evita por completo los ficheros pickle: cada carpeta de ciudad/horizonte contiene `model.json` con features, resultados de validación cruzada, anchuras de intervalo calibradas y ventana de entrenamiento, y para LightGBM un `model.lgb.txt` en formato de texto.

Su relevancia es práctica y acotada: cubre ocho ciudades tailandesas (Bangkok, Chiang Mai, Chiang Rai, Hat Yai, Khon Kaen, Nan y Rayong) y sirve como referencia reproducible de una pipeline de forecasting operativa, ligera y auditable, con métricas de error publicadas por modelo. El alcance temporal es muy corto (ventanas de entrenamiento desde el 1 de octubre de 2026), por lo que funciona como sistema de seguimiento a corto plazo, no como modelo estacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos tabulares de regresión sobre features de series temporales: Ridge (con componentes regionales), LightGBM (directo o sobre residuo de CAMS), híbrido Ridge + LightGBM (pooled) y persistencia |
| Parametros totales | No disponible (no se publica el número de árboles, profundidad ni número de coeficientes) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; ventana de entrenamiento 2026-10-01 → 2026-12-28 (entre 1.981 y 14.614 filas por modelo) |
| Tipos de cuantizacion | No aplica; solo serialización en JSON y texto de LightGBM |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; la nomenclatura de ciudades es en inglés) |
| Licencia | MIT |
| Formato de pesos | `model.json` (metadatos, features, CV e intervalos) y `model.lgb.txt` (texto de LightGBM); sin pickle |

## Arquitectura y entrenamiento

El repositorio agrupa un conjunto de modelos por ciudad y horizonte (+6 h y +24 h). Para cada combinación se comparan seis candidatos: persistencia (último valor), naive estacional, CAMS en bruto, Ridge, LightGBM directo y LightGBM sobre el residuo de CAMS, más una variante híbrida pooled Ridge + LightGBM. El campeón es el de menor MAE out-of-fold, evaluado con validación cruzada de ventana expansiva y un *gap* igual al horizonte para evitar fuga de información futura.

No hay información sobre ingeniería de features concreta, hiperparámetros, número de árboles ni función de pérdida más allá de la métrica de selección (MAE). Tampoco se documenta ningún proceso de RLHF/DPO, al no ser un modelo generativo. La innovación destacable es operativa: selección automática de campeón por ciudad y horizonte, calibración de intervalos del 80 % (bandas entre ±3,22 y ±21,26 µg/m³ según ciudad y horizonte) y serialización sin código ejecutable.

Resultados de validación cruzada publicados en la model card:

| Ciudad | Horizonte | Campeón | CV MAE (µg/m³) | CAMS bruto MAE | Persistencia MAE | Banda 80 % | Filas de entrenamiento |
|---|---|---|---|---|---|---|---|
| Bangkok | +6 h | Híbrido pooled Ridge + LightGBM | 6,22 | 8,35 | 7,26 | ±10,64 | 14.614 |
| Bangkok | +24 h | LightGBM (residuo CAMS) | 7,12 | 8,25 | 8,57 | ±7,87 | 2.115 |
| Chiang Mai | +6 h | Híbrido pooled Ridge + LightGBM | 4,36 | 7,04 | 5,93 | ±8,26 | 14.614 |
| Chiang Mai | +24 h | LightGBM (residuo CAMS) | 4,94 | 7,12 | 5,04 | ±11,27 | 2.115 |
| Chiang Rai | +6 h | Híbrido pooled Ridge + LightGBM | 5,33 | 9,76 | 8,00 | ±8,16 | 14.614 |
| Chiang Rai | +24 h | LightGBM (directo) | 6,12 | 9,86 | 6,72 | ±10,26 | 1.981 |
| Hat Yai | +6 h | LightGBM (directo) | 2,04 | 3,06 | 2,32 | ±7,07 | 2.068 |
| Hat Yai | +24 h | LightGBM (residuo CAMS) | 1,96 | 3,06 | 2,32 | ±3,22 | 2.035 |
| Khon Kaen | +6 h | Híbrido pooled Ridge + LightGBM | 9,62 | 16,71 | 12,64 | ±16,13 | 14.614 |
| Khon Kaen | +24 h | LightGBM (residuo CAMS) | 9,20 | 16,94 | 11,25 | ±21,26 | 2.082 |
| Nan | +6 h | Ridge pooled (con regional) | 6,01 | 18,57 | 8,29 | ±18,16 | 14.614 |
| Nan | +24 h | Persistencia (último valor) | 6,76 | 18,77 | 6,76 | ±14,90 | 2.031 |
| Rayong | +6 h | LightGBM (residuo CAMS) | 6,07 | 13,74 | 10,47 | ±9,64 | 2.114 |
| Rayong | +24 h | LightGBM (directo) | 6,66 | 13,61 | 8,84 | ±7,79 | 2.096 |

## Capacidades

- Predicción de PM2,5 horario a +6 h y +24 h para siete ciudades tailandesas (Bangkok, Chiang Mai, Chiang Rai, Hat Yai, Khon Kaen, Nan y Rayong).
- Objetivo de predicción: mediana urbana de las estaciones de tierra del Departamento de Control de la Contaminación de Tailandia.
- Corrección de sesgo sobre CAMS mediante modelos LightGBM entrenados sobre el residuo de CAMS.
- Modelo híbrido pooled (Ridge + LightGBM) compartido entre ciudades para horizontes cortos.
- Selección automática del campeón por ciudad y horizonte según MAE out-of-fold.
- Intervalos de predicción calibrados al 80 %.
- Fallback trivial a persistencia cuando ningún modelo supera al último valor observado (caso de Nan a +24 h).
- Serialización puramente declarativa (JSON y texto), sin ejecución de código al cargar.
- Operación automatizada horaria mediante GitHub Actions.

## Casos de uso

- **Panel de calidad del aire urbano para ciudadanos**: publicar cada hora la previsión a +6 h y +24 h con banda de incertidumbre del 80 % (por ejemplo, ±10,64 µg/m³ en Bangkok a +6 h) para que la población planifique actividad al aire libre.
- **Integración en sistemas de alerta temprana**: usar el horizonte +24 h y la banda calibrada para activar avisos por umbral de PM2,5 en las ciudades con mejor error (Hat Yai, con MAE de 1,96 µg/m³ a +24 h).
- **Mejora de predicciones de un modelo químico atmosférico**: LightGBM sobre residuo de CAMS corrige el sesgo sistemático del modelo global; en Nan a +6 h se pasa de 18,57 a 6,01 µg/m³ de MAE.
- **Estudio de la calidad del pronóstico por ciudad**: usar los ficheros `model.json` para comparar MAE, bandas y ventanas de entrenamiento y decidir qué ciudades necesitan más sensores o modelos específicos.
- **Pipeline de investigación reproducible**: la elección de campeón por CV expansiva con gap permite replicar el método y sustituir candidatos sin tocar el resto de la pipeline.
- **Sistema embebido o de bajo coste**: la inferencia con Ridge/LightGBM en texto no requiere GPU; se puede ejecutar en un contenedor pequeño o en el propio runner de GitHub Actions.
- **Análisis retrospectivo de episodios de contaminación**: las predicciones horarias almacenadas permiten comparar la evolución observada con la prevista en periodos concretos de la ventana de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible en el sentido habitual (MMLU, HumanEval, GSM8K); no corresponde a un modelo de lenguaje. Los únicos resultados son los errores de validación cruzada de la tabla anterior. Comparación resumida por ciudad (horizonte +6 h y +24 h):

| Ciudad | MAE campeón +6 h | MAE campeón +24 h | CAMS bruto +6 h | Persistencia +6 h |
|---|---|---|---|---|
| Bangkok | 6,22 | 7,12 | 8,35 | 7,26 |
| Chiang Mai | 4,36 | 4,94 | 7,04 | 5,93 |
| Chiang Rai | 5,33 | 6,12 | 9,76 | 8,00 |
| Hat Yai | 2,04 | 1,96 | 3,06 | 2,32 |
| Khon Kaen | 9,62 | 9,20 | 16,71 | 12,64 |
| Nan | 6,01 | 6,76 | 18,57 | 8,29 |
| Rayong | 6,07 | 6,66 | 13,74 | 10,47 |

## Requisitos de hardware

- **VRAM**: no aplica; no se usa GPU. Los modelos son regresiones Ridge y árboles LightGBM con entre 1.981 y 14.614 filas de entrenamiento.
- **GPU recomendadas**: ninguna. CPU genérica es suficiente; incluso un runner de GitHub Actions estándar.
- **Consumer GPU**: sí, cabe en cualquier equipo, incluido una Raspberry Pi o un portátil antiguo.
- **Memoria RAM**: no disponible en cifras exactas; por el tamaño de los conjuntos (decenas de miles de filas y un número limitado de features) el consumo es del orden de megabytes a decenas de megabytes.
- **Opciones de despliegue**: inferencia directamente desde `model.lgb.txt` con la librería LightGBM y desde `model.json` con cualquier framework que implemente Ridge; ejecución programada con GitHub Actions como en el repositorio fuente. No hay soporte nativo documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El propio repositorio incluye internamente sus referencias de comparación (persistencia, naive estacional y CAMS en bruto), cuyos MAE figuran en la tabla de benchmarks: el campeón supera a CAMS en todas las ciudades y horizontes, y a la persistencia en la mayoría de los casos (excepción: Nan a +24 h, donde la persistencia es el campeón con 6,76 µg/m³).

| Referencia interna | Ámbito | MAE (µg/m³) | Licencia / disponibilidad |
|---|---|---|---|
| Persistencia (último valor) | Todas las ciudades | 2,32 – 12,64 a +6 h | No aplica |
| Naive estacional | Todas las ciudades | No disponible en detalle | No aplica |
| CAMS en bruto | Todas las ciudades | 3,06 – 18,57 a +6 h | Servicio externo (no detallado) |
| Campeón Ridge / LightGBM / híbrido | Por ciudad y horizonte | 1,96 – 9,62 | MIT, disponible en Hugging Face |

## Limitaciones y advertencias

- **Historial de entrenamiento corto**: ventanas de semanas, no de años (del 1 de octubre al 28 de diciembre de 2026); los modelos no han visto la temporada de quemas tailandesa, salvo lo indicado por la ventana de entrenamiento.
- **Riesgo de degradación estacional**: sin datos de la época seca ni de episodios extremos de contaminación, la validez fuera del periodo de entrenamiento es incierta.
- **Resolución espacial gruesa**: la predicción es una mediana a nivel de ciudad, no un valor a nivel de calle; no sirve para decisiones de exposición individual.
- **No es un aviso oficial**: el proyecto no tiene carácter de recomendación sanitaria oficial.
- **Sesgos de sensor**: depender de estaciones de tierra oficiales implica sesgo de muestreo espacial (cobertura desigual entre ciudades) y posible sesgo instrumental no documentado.
- **Dependencia de CAMS**: varios campeones usan LightGBM sobre el residuo de CAMS; si cambia la versión o la disponibilidad de CAMS, la predicción puede degradarse.
- **Incertidumbre amplia en algunos casos**: bandas del 80 % de hasta ±21,26 µg/m³ (Khon Kaen a +24 h) y ±18,16 µg/m³ (Nan a +6 h) indican baja fiabilidad en esas combinaciones.
- **Licencia MIT**: permite uso comercial y modificación con atribución y aviso de licencia; no incluye garantía de precisión.
- **Sin validación externa independiente**: las métricas proceden del propio autor y de una ventana temporal única.
- **Dataset y modelos no versionados en detalle**: no se documenta el número de features ni el código exacto de entrenamiento en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SathapanaC/thailand-pm25-models
- Repositorio fuente y job de GitHub Actions: no disponible en la información proporcionada (el repositorio no se enlaza en la model card)
- Paper o documentación técnica: no disponible
- Demo o espacio de Hugging Face: no disponible
