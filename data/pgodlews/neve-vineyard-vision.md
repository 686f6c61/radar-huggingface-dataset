# pgodlews/neve-vineyard-vision

## Resumen

`neve-vineyard-vision`, publicado por pgodlews, es una familia de tres redes neuronales pequenas en PyTorch que predicen la estructura fisica de parcelas de vinedo a partir de ortofotografia aerea de 20 cm de resolucion y de caracteristicas de terreno derivadas de LiDAR. El modelo responde a tres preguntas operativas: si la parcela exige cable aereo o trabajo manual frente a traccion mecanica directa, si la ladera esta abancalada en terrazas y que separacion tienen las filas de vid en centimetros.

El objetivo practico es sustituir la inspeccion manual parcela a parcela en cartografia regional, planificacion de ventiladores de helada y encuestas agricolas. Los detectores clasicos basados en FFT sobre imagen 2D se degradaban al cambiar de municipio; esta propuesta fusiona imagen RGB de 32 m x 32 m (parche de 160 x 160 px a 20 cm/px) con 11 variables de relieve LiDAR. El checkpoint principal `aerial_lidar_fusion` tiene 961.508 parametros y alcanza 0,918 ROC-AUC en la tarea de cable/manual evaluando siempre sobre municipios no vistos (leave-one-commune-out).

Es relevante para desarrolladores e investigadores de vision geoespacial porque publica y documenta resultados negativos utiles: la imagen RGB sola no distingue pendientes ni terrazas (AUC 0,731 y 0,517 respectivamente), por lo que se demuestra que la fusion con LiDAR es necesaria. El codigo se distribuye bajo licencia MIT y los datos de entrenamiento son de dominio publico CC0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de vision (checkpoints para imagen RGB y MLP/red sobre caracteristicas de terreno) segun la model card; tipologia exacta no disponible |
| Parametros totales | 961.508 (`aerial_lidar_fusion`); 948.132 (`aerial_rgb_only`); 9.732 (`terrain_only_13communes`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible; los pesos se publican en safetensors |
| Idiomas soportados | No disponible (el modelo no procesa texto) |
| Licencia | MIT (model card); el texto menciona datos y una parte del proyecto en dominio publico CC0 |
| Formato de pesos | safetensors (libreria declarada: PyTorch) |

Entradas por checkpoint:

| Checkpoint | Params | Entradas |
|---|---:|---|
| `aerial_lidar_fusion.safetensors` | 961.508 | Parche RGB 160 x 160 a 20 cm + 11 caracteristicas de terreno LiDAR |
| `aerial_rgb_only.safetensors` | 948.132 | Solo parche RGB 160 x 160 a 20 cm (sin LiDAR) |
| `terrain_only_13communes.safetensors` | 9.732 | Solo 11 caracteristicas LiDAR (sin fotografia aerea) |

## Arquitectura y entrenamiento

La model card describe un backbone convolucional sobre el parche aereo RGB de 160 x 160 px (32 m x 32 m de extensión) que se combina con un vector de 11 caracteristicas de relieve LiDAR, mas una red ligera (9.732 parametros) que trabaja solo con dichas caracteristicas. El detalle exacto de capas, activaciones o mecanismos de atencion no se especifica en la informacion disponible. Las predicciones incluyen clasificacion binaria de tres tareas (cable/manual, terraza, pendiente >= 30 %) y regresion de espaciado de fila en centimetros; el metodo `predict` aplica TTA x4 opcional (`tta4=True`).

El entrenamiento se hizo con datos CC0 de parcelas de la region vinicola del Moselle luxemburgues (fuentes IVV y ACT): 5.826 parches de 3.076 parcelas en 4 municipios para los modelos de imagen, y 3.886 parcelas estrictas en 13 municipios para el modelo de terreno. La evaluacion es leave-one-commune-out estricta, es decir, cada parcela de test pertenece a un municipio completamente no visto. No se indica en la documentacion disponible el numero de tokens, epocas ni si se uso ajuste por refuerzo, ya que no es un modelo de lenguaje. Como innovacion metodologica destacable, el proyecto publica tanto los aciertos como las ablaciones negativas (por ejemplo, que anadir terreno empeora la regresion de espaciado).

## Capacidades

- Clasificacion binaria de mecanizacion: distingue parcelas con cable aereo o trabajo manual frente a traccion directa de tractor.
- Clasificacion binaria de abancalamiento: indica si la ladera esta en terrazas.
- Clasificacion de pendiente fuerte: detecta pendientes >= 30 %.
- Regresion de espaciado de filas en centimetros, en el intervalo tipico de 100-300 cm.
- Fusion multimodal RGB + LiDAR (imagen aerea y relieve).
- Modo solo imagen RGB y modo solo caracteristicas LiDAR (checkpoints independientes).
- Inferencia con TTA (test-time augmentation) x4.
- Pensado para cartografia geoespacial, no para texto, codigo ni vision generalista.
- No se documenta tool calling, modo de razonamiento ni soporte multilingue: no aplica a este tipo de modelo.

## Casos de uso

- Cartografia regional de mecanizacion viticola: procesar ortofotos de 20 cm junto con modelos digitales del terreno LiDAR en cada parcela de 32 m x 32 m para obtener un mapa de parcelas que requieren cable aereo o mano de obra, con 0,918 AUC fuera de municipio, para priorizar inspecciones de campo.
- Planificacion de ventiladores de helada: identificar terrazas y laderas con pendiente >= 30 % (0,762 y 0,990 AUC respectivamente) para decidir ubicaciones de ventiladores y puntos de riesgo.
- Estimacion de costes y subvenciones: la clasificacion cable/manual permite agrupar explotaciones por intensidad de mano de obra y estimar presupuestos por municipio antes de acudir a campo.
- Triaje sobre terreno sin fotografia: el checkpoint `terrain_only_13communes` (9.732 parametros) funciona con solo las 11 variables LiDAR, util cuando no hay ortofoto disponible o se quiere un filtro rapido previo sobre miles de parcelas.
- Analisis de estructura de filas: la regresion de espaciado de filas (MAE de 8,864 cm con RGB solo) sirve para inventariar marcos de plantacion e identificar parcelas atipicas que requieran revision manual.
- Deteccion de parcelas dudosas con poca informacion: el checkpoint RGB aislado (948.132 parametros) es un baseline honesto para comprobar si una ortofoto sola basta, y su salida se puede combinar con LiDAR para confirmar pendientes.
- Pipeline de teledeteccion con TTA: integrar `predict(..., tta4=True)` en un flujo batch sobre mosaicos de ortofoto para estabilizar predicciones a costa de 4 pasadas por parche.

## Benchmarks y rendimiento

Resultados de validacion leave-one-commune-out publicados en la model card (`results/m4a_vineyard_vision_summary.csv`):

| Benchmark (n parcelas) | Modelo | MAE espaciado (cm) | Brier cable/manual | AUC cable/manual | Aciertos top 10 % | AUC terraza | AUC pendiente >= 30 % |
|---|---|---:|---:|---:|---:|---:|---:|
| 4 municipios, aerea (3.076; 204 cable/manual) | `Median_200cm` | 8,919 | 0,06246 | 0,500 | 30 / 204 | 0,500 | 0,500 |
| | `GBDT_Terrain` (solo LiDAR) | 9,253 | 0,04698 | 0,880 | 131 / 204 | 0,756 | **0,991** |
| | `M4A_Aerial_CNN_RGB_only` | **8,864** | 0,06164 | 0,731 | 55 / 204 | 0,517 | 0,688 |
| | `M4A_Aerial_LiDAR_Fusion` | 9,459 | **0,04021** | **0,918** | **149 / 204** | **0,762** | 0,990 |
| 13 municipios, terreno (3.886; 257 cable/manual) | `F116_Ridge_Logistic` | 10,531 | **0,04346** | **0,894** | **165 / 257** | 0,719 | **0,987** |
| | `GBDT_Terrain` | 9,051 | 0,04901 | 0,868 | 156 / 257 | **0,768** | 0,985 |
| | `M4A_Terrain_NN` | 9,387 | 0,04817 | 0,869 | **165 / 257** | 0,759 (mejor Brier 0,0212) | 0,986 |

La fusion RGB + LiDAR captura el 73 % de las parcelas con cable/manual dentro del 10 % de mayor probabilidad (149 de 204), frente a 55 de 204 del modelo solo RGB. No se han publicado resultados de benchmarks en la informacion disponible para otras tareas (MLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los modelos tienen entre 9.732 y 961.508 parametros, por lo que en float32 el mayor ocupa menos de 4 MB de pesos. La memoria dominante sera la de los tensores de entrada (parches RGB 3 x 160 x 160 y vectores de 11 caracteristicas), del orden de fracciones de megabyte por muestra en inferencia por lotes.
- GPU recomendadas: no se especifica ninguna en la documentacion; por tamano, cualquier GPU consumer moderna es suficiente. No hay datos de pruebas en A100, H100 ni RTX 4090.
- GPU consumer: cabe con holgura en cualquier GPU integrada o dedicada reciente, y probablemente en CPU para lotes moderados; no se proporcionan mediciones.
- Opciones de despliegue: PyTorch con el codigo MIT incluido (`modeling_vineyard_vision.py`, clase `VineyardVisionEnsemble`), pesos en safetensors. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. Se puede activar `tta4=True` para test-time augmentation, lo que multiplica aproximadamente por 4 el coste de inferencia.

## Comparativa con modelos similares

No se han descrito en la informacion disponible modelos externos comparables en la misma categoria (prediccion de estructura de vinedo a partir de RGB + LiDAR). Los unicos baselines documentados son internos al propio proyecto:

| Modelo | Params | Entradas | AUC cable/manual | AUC terraza | AUC pendiente | Licencia |
|---|---:|---|---:|---:|---:|---|
| `aerial_lidar_fusion` | 961.508 | RGB + 11 LiDAR | 0,918 | 0,762 | 0,990 | MIT |
| `aerial_rgb_only` | 948.132 | Solo RGB | 0,731 | 0,517 | 0,688 | MIT |
| `terrain_only_13communes` | 9.732 | Solo 11 LiDAR | 0,869 | 0,759 | 0,986 | MIT |
| `GBDT_Terrain` (baseline interno) | no disponible | Solo LiDAR | 0,880 | 0,756 | 0,991 | no disponible |
| `F116_Ridge_Logistic` (baseline interno) | no disponible | Solo LiDAR | 0,894 | 0,719 | 0,987 | no disponible |

## Limitaciones y advertencias

- La imagen RGB aerea por si sola no distingue pendientes ni terrazas (0,731 y 0,517 AUC): es obligatorio fusionar con LiDAR 3D para clasificar dificultad mecanica o abancalamiento.
- El espaciado de fila esta muy estandarizado en Luxemburgo (en torno a 200 cm): el modelo RGB (8,864 cm MAE) apenas supera predecir la constante de 200 cm (8,919 cm), y anadir terreno empeora el error (9,459 cm). No se debe esperar precision en regiones con marcos de plantacion de 300 cm o en bush-vine sin ajuste fino.
- Entrenado solo con vinedos del Moselle luxemburgues (IVV y ACT, CC0): no ha sido validado para elegibilidad de subvenciones agricolas ni para seguridad frente a vuelco de tractores.
- Riesgo de alucinacion en sentido estricto no aplica; el riesgo analogo es la clasificacion erronea en parcelas fuera de la distribucion de entrenamiento.
- Sesgos geoespaciales probables hacia las practicas y pendientes de la region de entrenamiento; no se documenta ninguna evaluacion en otras regiones.
- Licencia MIT para el modelo y el codigo; el texto hace referencia a licencia CC0 de dominio publico para el modelo y los datos. Verificar las condiciones de la fuente original (IVV y ACT) antes de uso comercial a gran escala.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano declarado de 0,0 GB: el modelo no cuenta con validacion de terceros.
- El pipeline de Hugging Face figura como no disponible, por lo que no hay soporte de alto nivel via `transformers`; hay que usar el codigo MIT incluido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pgodlews/neve-vineyard-vision
- Modelo de traduccion de altura de helada (`neve-frost-dual-height`): https://huggingface.co/pgodlews/neve-frost-dual-height
- Modelo de fenologia de la vid (`neve-vine-phenology`): https://huggingface.co/pgodlews/neve-vine-phenology
- Modelo de microclima con LiDAR (`neve-microclimate-lidar`): https://huggingface.co/pgodlews/neve-microclimate-lidar
- Modelo de helada nocturna (`neve-evening-frost`): https://huggingface.co/pgodlews/neve-evening-frost
- Modelo de calor/ET0 (`neve-heat-et0-drift`): https://huggingface.co/pgodlews/neve-heat (enlace truncado en la informacion proporcionada; verificar si no existe)
