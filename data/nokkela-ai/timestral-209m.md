# nokkela-ai/Timestral-209M

## Resumen

Timestral-209M es un modelo fundacional de series temporales para prediccion *zero-shot*, publicado por nokkela-ai como copia independiente (fork) del checkpoint original de mistralai. Con 209,3 millones de parametros, forma parte de una familia de cuatro tamanos (5M, 28M, 123M y 209M) disenada para pronosticar series temporales sin reentrenamiento especifico por dominio. El modelo resuelve tanto forecasting univariante como multivariante, admite covariables pasadas y conocidas en el futuro, y devuelve predicciones probabilisticas en 21 cuantiles entre 0,01 y 0,99.

La arquitectura es un transformer basado en parches (*patch-based*) con atencion temporal y atencion entre variates, 24 capas y dimension de embedding de 768. Cada parche agrupa 32 pasos temporales y se codifica junto a los indicadores de valores ausentes. El modelo acepta contextos de hasta 32.768 pasos temporales (1.024 parches) y pronostica hasta 1.024 pasos en un unico forward pass; horizontes mayores se generan por bloques, anadiendo la mediana de cada bloque al contexto.

Su relevancia radica en que declara resultados estado del arte *zero-shot* en los tres benchmarks de referencia del sector (GIFT-Eval, TIME y fev-bench), superando alternativas como t0-gamma, TimesFM-3, Toto-2.0-2.5B y Chronos-2 con un modelo de 209M parametros, lo que lo hace viable en GPU de consumo. El repositorio se creo el 29 de diciembre de 2026 y no registra descargas ni *likes* en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en parches con atencion temporal y atencion entre variates; 24 capas, dimension de embedding 768; 32 pasos temporales por parche |
| Parametros totales | 209.312.256 (209M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | Hasta 32.768 pasos temporales (1.024 parches) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de series temporales; no procesa texto) |
| Licencia | other (licencia personalizada; consultar terminos del repositorio) |
| Formato de pesos | safetensors (tamano del repositorio: 0,8 GB) |
| Horizonte de prediccion | Hasta 1.024 pasos (32 parches) en un unico forward pass; horizontes mayores por bloques |
| Salida | 21 cuantiles probabilistical (0,01, 0,05, 0,10, 0,15, ..., 0,85, 0,90, 0,95, 0,99) |
| Entradas | Variates objetivo univariantes o multivariantes, covariables pasadas y conocidas en el futuro (numericas o categoricas, con target encoding); valores ausentes marcados como NaN |
| Libreria | timestral (PyTorch >= 2.4, Python >= 3.10) |
| Inferencia | PyTorch en CPU o GPU |
| Modelo base | mistralai/Timestral-209M |

## Arquitectura y entrenamiento

Timestral-209M es un transformer *patch-based* que codifica la serie temporal en parches de 32 pasos, cada uno embebido a partir de sus valores y de los indicadores de valores ausentes. Sobre esa secuencia de parches aplica dos mecanismos de atencion: atencion temporal (entre parches de la misma serie) y atencion entre variates (entre las distintas series de un problema multivariante). El modelo tiene 24 capas y una dimension de embedding de 768, dando lugar a los 209.312.256 parametros registrados en los metadatos del Hub.

El bloque de salida genera 21 cuantiles de forma conjunta, lo que permite obtener predicciones probabilisticas calibradas y calcular metricas como CRPS sin post-procesado adicional. Para horizontes superiores a 1.024 pasos, el modelo predice por bloques de 32 parches y anade la mediana de cada bloque al contexto, un esquema autoregresivo sobre la prediccion puntual. No se dispone en la informacion proporcionada del numero de tokens o pasos temporales usados en el entrenamiento, de la composicion del dataset ni de si se aplico RLHF, DPO u otra fase de alineamiento; estos datos figuran como no disponibles.

## Capacidades

- Forecasting univariante y multivariante en modo *zero-shot*.
- Pronostico probabilistico mediante 21 cuantiles (0,01 a 0,99).
- Soporte de covariables pasadas (*past-only*) y de covariables conocidas en el futuro (*known-future*).
- Manejo de covariables numericas y categoricas; las categoricas se codifican con *target encoding*.
- Tratamiento explicito de valores ausentes mediante NaN e indicadores de ausencia en el embedding del parche.
- Contextos largos de hasta 32.768 pasos temporales.
- Prediccion de horizontes largos por bloques mas alla de los 1.024 pasos de un unico forward pass.
- Inferencia en CPU y GPU con PyTorch.
- No dispone de generacion de texto, codigo, vision, audio ni *tool calling*: es un modelo puramente numerico orientado a series temporales.

## Casos de uso

- Prediccion de demanda en retail: el modelo puede consumir dos o mas anos de datos horarios o diarios (hasta 32.768 pasos de contexto) junto a covariables como dia de la semana o promociones conocidas en el futuro, y devolver cuantiles para planificar stock con niveles de servicio objetivo.
- Pronostico de consumo electrico y gestion de red: con covariables *known-future* como festivos o temperaturas previstas, genera distribuciones de carga a 24-72 horas que alimentan sistemas de despacho y reserva de capacidad.
- Planificacion financiera y tesoreria: forecasting multivariante de flujos de caja o ventas por producto usando el cuantil 0,1 y 0,9 para construir escenarios pesimista y optimista sin reentrenar por serie.
- Monitorizacion de infraestructura y capacity planning: prediccion de metricas de CPU, memoria o latencia por servicio con covariables categoricas (region, cluster) para anticipar saturaciones y disparar escalado.
- Mantenimiento predictivo de sensores industriales: series multivariantes de temperatura, vibracion y presion con valores ausentes frecuentes, donde el modelo aprovecha los indicadores de NaN y produce intervalos de confianza para umbrales de alerta.
- Gestion de inventario y reposicion en cadena de suministro: prediccion por bloques de horizontes superiores a 1.024 pasos (por ejemplo, varios meses en datos horarios) anadiendo la mediana de cada bloque al contexto.
- Evaluacion comparativa de modelos de forecasting en investigacion: al declarar resultados en GIFT-Eval, TIME y fev-bench, sirve como linea base *zero-shot* para nuevos metodos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el *model-index* de la model card (no verificados de forma independiente; `verified: false`):

| Benchmark | Metrica | Timestral-209M | t0-gamma | TimesFM-3 | Toto-2.0-2.5B | Chronos-2 |
|---|---|---|---|---|---|---|
| GIFT-Eval | MASE (menor es mejor) | 0,658 | 0,661 | 0,667 | 0,696 | 0,698 |
| GIFT-Eval | CRPS (menor es mejor) | 0,446 | 0,452 | 0,456 | 0,476 | 0,485 |
| TIME | MASE (menor es mejor) | 0,626 | 0,637 | 0,640 | 0,642 | 0,662 |
| TIME | CRPS (menor es mejor) | 0,522 | 0,534 | 0,536 | 0,539 | 0,556 |
| fev-bench | SQL skill score (mayor es mejor) | 50,39 | 49,42 | 48,99 | 44,42 | 47,28 |
| fev-bench | MASE skill score (mayor es mejor) | 39,49 | 37,99 | 37,82 | 32,54 | 35,50 |

Resultados dentro de la familia Timestral segun la model card:

| Benchmark | Metrica | Timestral-5M | Timestral-28M | Timestral-123M | Timestral-209M |
|---|---|---|---|---|---|
| GIFT-Eval | MASE (menor es mejor) | 0,705 | 0,678 | 0,659 | 0,658 |
| GIFT-Eval | CRPS (menor es mejor) | 0,479 | 0,461 | 0,448 | 0,446 |
| TIME | MASE (menor es mejor) | 0,652 | 0,638 | 0,628 | 0,626 |
| TIME | CRPS (menor es mejor) | 0,545 | 0,534 | 0,525 | 0,522 |
| fev-bench | SQL skill score (mayor es mejor) | 46,19 | 48,42 | 50,18 | 50,39 |
| fev-bench | MASE skill score (mayor es mejor) | 34,54 | 37,27 | 39,19 | 39,49 |

La mejora de 123M a 209M es marginal (0,001 en MASE de GIFT-Eval y 0,002 en CRPS de GIFT-Eval), por lo que el modelo de 123M puede ser una alternativa mas economica si el despliegue es sensible al coste. No se han publicado en la informacion disponible datos de latencia ni de throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 209,3M parametros en precision completa (fp32) los pesos ocupan aproximadamente 0,84 GB; en fp16/bf16 aproximadamente 0,42 GB. El repositorio completo pesa 0,8 GB, lo que sugiere pesos en fp32 o bf16.
- El cuello de botella real no es el peso de los parametros, sino la memoria de activaciones con contextos de 32.768 pasos (1.024 parches) y atencion sobre variates; no se dispone de cifras publicadas de VRAM para ese caso.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, cualquier GPU con al menos 2-4 GB de VRAM libre deberia poder cargar los pesos; para contextos maximos se recomienda una GPU con 16 GB o mas (por ejemplo RTX 4090, A100, H100), aunque esto es una estimacion, no un dato del autor.
- Cabe en GPU de consumo: si, por tamano de pesos; la viabilidad con contexto maximo no esta confirmada en la documentacion disponible.
- Opciones de despliegue: la model card solo menciona inferencia con PyTorch en CPU o GPU a traves de la libreria `timestral` (instalable con `pip install git+https://github.com/mistralai/timestral.git`, Python >= 3.10 y torch >= 2.4). No se mencionan vLLM, llama.cpp, Ollama ni TGI; al no ser un modelo de texto, esas herramientas no aplican.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GIFT-Eval MASE | TIME MASE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Timestral-209M | 209M | 32.768 pasos | 0,658 | 0,626 | other | Hugging Face (nokkela-ai y mistralai) |
| t0-gamma | No disponible | No disponible | 0,661 | 0,637 | No disponible | No disponible en la informacion |
| TimesFM-3 | No disponible | No disponible | 0,667 | 0,640 | No disponible | No disponible en la informacion |
| Toto-2.0-2.5B | 2,5B (segun nombre) | No disponible | 0,696 | 0,642 | No disponible | No disponible en la informacion |
| Chronos-2 | No disponible | No disponible | 0,698 | 0,662 | No disponible | No disponible en la informacion |
| Timestral-123M | 123M | 32.768 pasos (misma familia) | 0,659 | 0,628 | other | Hugging Face (mistralai) |

Timestral-209M lidera las tres metricas frente a sus competidores directos segun los datos declarados por el autor, con una ventaja especialmente amplia sobre Toto-2.0-2.5B, que usa mas de diez veces mas parametros. La comparacion con Timestral-123M muestra que el salto de rendimiento por pasar de 123M a 209M es muy reducido.

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor con el campo `verified: false`; no han sido verificados por un tercero independiente.
- El modelo es un fork de nokkela-ai de `mistralai/Timestral-209M`; para citas, trazabilidad o soporte conviene referirse al repositorio original de mistralai.
- La licencia es `other` (personalizada): es imprescindible revisar los terminos del repositorio antes de cualquier uso comercial, ya que no se detallan en la informacion proporcionada.
- Es un modelo de forecasting numerico; no procesa texto, no tiene capacidades de razonamiento linguistico ni de generacion y no debe evaluarse con benchmarks de lenguaje.
- La documentacion no detalla composicion del dataset de entrenamiento, dominios cubiertos ni sesgos conocidos. Como todo modelo *zero-shot*, puede degradarse en dominios o frecuencias muy alejados de su distribucion de entrenamiento.
- El rendimiento *zero-shot* en series con alta estacionalidad no observada, cambios de regimen o valores atipicos extremos no esta documentado.
- Para horizontes superiores a 1.024 pasos la prediccion es por bloques, realimentando la mediana de cada bloque; esto puede acumular error en horizontes muy largos.
- El modelo no tiene descargas ni *likes* registrados, y el repositorio se creo el 29 de diciembre de 2026: no hay historial de uso en produccion.
- No se dispone de informacion sobre cuantizacion, latencia, throughput ni requisitos de VRAM validados; cualquier presupuesto de despliegue debe medirse en el entorno objetivo.

## Enlaces

- Repositorio del modelo (fork): https://huggingface.co/nokkela-ai/Timestral-209M
- Repositorio original: https://huggingface.co/mistralai/Timestral-209M
- Familia completa: https://huggingface.co/mistralai/Timestral-5M , https://huggingface.co/mistralai/Timestral-28M , https://huggingface.co/mistralai/Timestral-123M
- Codigo fuente: https://github.com/mistralai/timestral/
- Leaderboard GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- Leaderboard TIME: https://huggingface.co/spaces/Real-TSF/TIME-leaderboard
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-bench
- Banner del fork de Nokkela.AI: https://raw.githubusercontent.com/NokkelaAI/nokkela-huggingface-fork-banner/main/nokkela-fork-banner.svg
