# WildanFrananda/kinetix-shipping-weight-lgb

## Resumen

Kinetix Shipping-Weight Quantile Estimator es un conjunto de tres modelos LightGBM de regresion por cuantiles (`q10`, `q50`, `q90`) entrenados en R puro para estimar el peso de envio de paquetes de comercio electronico en gramos a partir del titulo del producto, su descripcion, dimensiones opcionales y categoria. Lo desarrolla WildanFrananda y se publica bajo licencia CC BY 4.0. No es un modelo de lenguaje: es un modelo tabular de regresion sobre caracteristicas derivadas de texto, con un total de aproximadamente 4,8 MB repartidos entre los tres boosters en formato de texto nativo de LightGBM.

El problema que aborda es concreto: al dar de alta productos de nuevos comerciantes, no siempre se dispone del peso verificado por el transportista, y estimarlo mal encarece o bloquea el envio. El modelo devuelve una terna de cuantiles (`lower_grams`, `median_grams`, `upper_grams`) que puede presentarse como sugerencia editable, ademas de servir como comprobacion de anomalias frente a las declaraciones de peso de las agencias de transporte.

Se entreno sobre 93.437 listados del catalogo Amazon Berkeley Objects (ABO) con 2.584 de validacion y 1.067 de test reservado, aplicando una particion por grupo basada en marca y prefijo de titulo para evitar fugas de SKU casi duplicados entre conjuntos. La relevancia actual esta en su enfoque de ingenieria: artefactos en texto plano sin serializacion `.rds` de R (evitando riesgos como CVE-2024-27322), inferencia en R puro y evaluacion cruzada zero-shot sobre Open Food Facts Indonesia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting de arboles (LightGBM) con objetivo de regresion por cuantiles, tres boosters independientes (q10, q50, q90) |
| Parametros totales | No disponible (modelo de arboles; no aplica el recuento de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada tabular con 12 caracteristicas densas y 4.096 buckets de texto hasheados (FNV-1a) |
| Tipos de cuantizacion | No disponible; los boosters se distribuyen en formato de texto nativo de LightGBM (no cuantizado) |
| Idiomas soportados | Ingles e indonesio (entrenamiento predominantemente en ingles; indonesio solo en evaluacion) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Texto nativo LightGBM (`.txt`): `weight_q10.txt`, `weight_q50.txt`, `weight_q90.txt`; mas `category_weight_baseline.json`, `manifest.json` y `eval_report.json` |

## Arquitectura y entrenamiento

El modelo es un ensemble de tres boosters LightGBM entrenados con `objective = "quantile"` y valores de `alpha` 0,10, 0,50 y 0,90 sobre la transformacion `log1p(weight_grams)`. La entrada se construye a partir de 12 caracteristicas densas y 4.096 buckets de texto hasheados con FNV-1a, derivados de titulo, descripcion, categoria y dimensiones opcionales (`length_mm`, `width_mm`, `height_mm`). El codigo de caracteristicas compartido esta en R puro, en `R/domain/product_text_features.R` del repositorio del servicio.

El entrenamiento se realizo sobre 93.437 listados de Amazon Berkeley Objects (CC BY 4.0), con particion por grupo de marca y prefijo de titulo para impedir que variantes casi duplicadas del mismo SKU cayeran en conjuntos distintos. No se menciona uso de RLHF, DPO ni tecnicas de ajuste fino; es un ajuste supervisado clasico sobre datos tabulares. Como innovacion destacable, el autor evita deliberadamente la serializacion `.rds` de R y publica los boosters como texto plano, y anade una linea base empirica por categoria (`category_weight_baseline.json`) que sirve como puerta de promocion frente al modelo.

## Capacidades

- Estimacion puntual y por intervalos del peso de envio en gramos: devuelve `lower_grams` (q10), `median_grams` (q50) y `upper_grams` (q90).
- Regresion tabular sobre texto de producto en ingles e indonesio, con senales de unidades y formato de paquete (`g`, `kg`, `ml`, `l`, `6x250ml`, `isi 5`).
- Uso de dimensiones fisicas opcionales para mejorar la estimacion de productos voluminosos.
- Inferencia en R puro con `lightgbm::lgb.load()` y `predict_weight_quantiles()`, sin dependencias de serializacion de R.
- Linea base por categoria para comparacion y control de promocion del modelo.
- No soporta tool calling, function calling, agentes, vision, audio ni modos de razonamiento; no es un modelo generativo.

## Casos de uso

- Alta de productos de nuevos comerciantes: estimar el peso de envio a partir del titulo y la descripcion para proponer un valor inicial editable, reduciendo el tiempo de onboarding y los errores de tarifa.
- Comprobacion de anomalias frente a declaraciones de transportista: comparar el peso declarado con el intervalo `[lower_grams, upper_grams]` y marcar discrepancias para revision manual.
- Calculo de tarifas de envio en el checkout: usar `median_grams` como estimacion previa cuando el comerciante aun no ha pesado el producto, con el intervalo para escenarios de coste pesimista.
- Clasificacion de productos por tramos de peso para logistica: agrupar el catalogo en rangos (por ejemplo, menos de 1 kg, 1-5 kg, mas de 5 kg) a partir de la mediana estimada.
- Enriquecimiento de catalogos historicos: completar campos de peso ausentes en listados antiguos usando titulo, descripcion y categoria, con el intervalo como indicador de confianza.
- Evaluacion de proveedores y seleccion de embalaje: estimar el peso del producto para dimensionar cajas y comparar costes entre opciones de paqueteria.
- Analisis de mercado en indonesio: aplicar el modelo zero-shot sobre titulos y cadenas de cantidad de productos de alimentacion, con la advertencia de que sin texto de cantidad la precision cae drasticamente.

## Benchmarks y rendimiento

Resultados publicados por el autor en el informe de evaluacion.

Test reservado de ABO (1.067 listados):

| Modelo | Pinball media | Pinball q10 | Pinball q50 | Pinball q90 | MAE (`log1p`) | APE mediana | Cobertura 80% |
|---|---:|---:|---:|---:|---:|---:|---:|
| Linea base por cuantiles de categoria | 0,3926 | 0,3315 | 0,6360 | 0,2103 | 1,2720 | 79,02% | 81,72% |
| LightGBM por cuantiles (q10/q50/q90) | 0,1824 | 0,1448 | 0,2573 | 0,1450 | 0,5146 | 35,58% | 69,26% |

Evaluacion cruzada zero-shot sobre Open Food Facts Indonesia (443 productos):

| Modelo / entrada | Pinball media | MAE (`log1p`) | APE mediana | Cobertura 80% |
|---|---:|---:|---:|---:|
| Linea base por cuantiles de categoria | 0,3842 | 1,2484 | 150,00% | 80,14% |
| LightGBM (titulo en indonesio, sin cadena de cantidad) | 0,3308 | 1,1197 | 99,96% | 68,85% |
| LightGBM (titulo en indonesio + texto de cantidad) | 0,1753 | 0,5454 | 33,34% | 70,20% |

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo corre en CPU. El conjunto completo ocupa aproximadamente 4,8 MB en disco.
- GPU recomendadas: no aplica; LightGBM con estos tamanos de modelo no requiere GPU.
- GPU de consumo: irrelevante; cabe en cualquier maquina con R y la libreria `lightgbm` instalada.
- Opciones de despliegue: R puro con `lightgbm::lgb.load()` y `predict_weight_quantiles()`; el codigo de caracteristicas esta en el repositorio `kinetix-insight-service`. No se documentan opciones para vLLM, llama.cpp, Ollama o TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo y la naturaleza de LightGBM, se espera inferencia en milisegundos por peticion en CPU, sin cifras publicadas.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. La unica comparacion documentada es interna, frente a la linea base empirica por categoria (`category_weight_baseline.json`), que el modelo supera en todas las metricas del test de ABO y en la evaluacion zero-shot sobre Open Food Facts Indonesia.

| Criterio | Kinetix LightGBM | Linea base por categoria |
|---|---|---|
| Enfoque | Ensemble de tres boosters por cuantiles | Cuantiles empiricos por categoria |
| Pinball media (ABO) | 0,1824 | 0,3926 |
| APE mediana (ABO) | 35,58% | 79,02% |
| Cobertura 80% (ABO) | 69,26% | 81,72% |
| Licencia | CC BY 4.0 | No disponible |

## Limitaciones y advertencias

- Cobertura insuficiente del intervalo del 80%: 69,26% en ABO y 70,20% en Open Food Facts Indonesia frente al 80% nominal; el autor planea calibracion conforme en la v2.
- Sensibilidad a dimensiones en productos voluminosos: sin `length_mm`, `width_mm` y `height_mm` ni senales explicitas de peso, muebles y electrodomesticos pesados pueden subestimarse.
- Vocabulario de entrenamiento predominantemente en ingles: los titulos en indonesio sin texto de unidad o cantidad degradan hacia las prioridades de categoria (APE mediana del 99,96% frente al 33,34% con texto de cantidad).
- No debe sobrescribir pesos verificados por el comerciante de forma silenciosa: el autor recomienda presentar `median_grams` y el intervalo como sugerencias editables.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de estimaciones erroneas fuera de la distribucion de ABO (categorias no representadas, productos muy especializados).
- Licencia CC BY 4.0: permite uso comercial con atribucion; deben conservarse los avisos de copyright de Amazon Berkeley Objects y respetarse la licencia ODbL 1.0 de Open Food Facts, usada solo en evaluacion.
- Dependencia del codigo de caracteristicas en R del repositorio del autor; cualquier cambio en la construccion de la matriz dispersa debe replicar exactamente los 12 campos densos y los 4.096 buckets FNV-1a del `manifest.json`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WildanFrananda/kinetix-shipping-weight-lgb
- Codigo de entrenamiento y servicio: https://github.com/WildanFrananda/kinetix-insight-service
- Codigo de caracteristicas de texto: https://github.com/WildanFrananda/kinetix-insight-service/blob/development/R/domain/product_text_features.R
- Dataset Amazon Berkeley Objects (ABO): https://amazon-berkeley-objects.s3.amazonaws.com/index.html
- Open Food Facts (evaluacion): https://world.openfoodfacts.org
