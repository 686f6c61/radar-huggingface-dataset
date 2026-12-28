# vdrivelab/tabvd-small-v0.3b

## Resumen

TabVD-Small-v0.3b es un modelo fundacional tabular de aprendizaje en contexto (in-context learning) desarrollado por VDrive Lab, firmado por Kien Tran, Linh Le, Phong Vo, An Pham y Duc Nguyen. Predice filas de una tabla a partir de un conjunto de filas etiquetadas de la misma tabla: las filas etiquetadas se pasan a la red como contexto junto con las filas a predecir, sin entrenamiento ni ajuste fino sobre los datos del usuario.

Con 27,5 millones de parámetros, una única red resuelve dos tareas: clasificación con hasta 32 clases y regresión mediante 999 cuantiles de la distribución predictiva. La arquitectura es un transformer tabular basado en el tronco de Kumo Tabular en su tamaño pequeño, con atención normalizada QK sobre columnas y filas y atención inducida sobre las filas de contexto. Es el primer modelo publicado de la familia TabVD.

Es relevante porque propone un flujo de trabajo alternativo para datos tabulares: en lugar de entrenar un modelo por tabla, se reutiliza una red fija y se aportan ejemplos etiquetados en tiempo de inferencia. La licencia restringe su uso a investigación, docencia, pruebas, evaluación y benchmarking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tabular (`tabvd_v0_3b`), tronco compartido con atención QK-normalizada sobre columnas y filas y atención inducida sobre filas de contexto |
| Parametros totales | 27.463.376 (archivo con 27.463.488 valores: 332 tensores float32 y una constante compartida de 16 valores almacenada 8 veces) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el contexto lo forman las filas etiquetadas pasadas en `fit`) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en float32 y la inferencia usa autocast bfloat16 en CUDA y float32 en CPU |
| Idiomas soportados | No aplica (modelo tabular, no de texto); no disponibles |
| Licencia | `tabvd-small-v0.3b-model-weights-license` (campo `license: other`); uso permitido para investigación, docencia, pruebas, evaluación y benchmarking, no para uso comercial ni en producción sin acuerdo separado |
| Formato de pesos | safetensors (`tabvd-small-v0.3b.safetensors`, 109.893.792 bytes, SHA-256 `72bd7a703003d61ba149d593560b685613dd169ef936b6db87e14f706b505050`) |

## Arquitectura y entrenamiento

La red parte del transformer tabular de NVIDIA `structured-data-models` (Kumo Tabular) en su tamaño pequeño: utiliza atención con normalización QK sobre las columnas y las filas de la tabla y atención inducida sobre las filas de contexto. Un único tronco es compartido por las dos tareas, con una lectura por atención sobre las etiquetas de las filas de contexto: identificadores de clase para clasificación y 100 bins de los objetivos de contexto para regresión. La lectura se basa en el decodificador de muchas clases de TabPFN-3.5. No se usan los pesos publicados de Kumo Tabular.

El entrenamiento se realizó sobre tablas sintéticas. La model card no detalla el número de tokens, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO (no disponibles). La inferencia por defecto replica la receta de Kumo Tabular de `structured-data-models`: un ensamble de 8 miembros ejecutados secuencialmente, lo que multiplica por 8 el coste de una pasada simple; con `recipe=None` se realiza una única pasada sobre las características crudas.

## Capacidades

- Clasificación tabular con hasta 32 clases, devolviendo probabilidades por clase (`predict_proba`).
- Regresión tabular con 999 cuantiles de la distribución predictiva (`predict_quantiles`); `predict` devuelve la media.
- Aprendizaje en contexto: no requiere entrenamiento ni ajuste fino sobre los datos del usuario; `fit` almacena las filas etiquetadas como contexto y la red ejecuta la predicción en `predict`.
- Soporte de columnas numéricas y categóricas (estas como códigos enteros no negativos mediante `cat_idx`), y de valores faltantes representados como NaN.
- Tronco único compartido para clasificación y regresión.
- No soporta texto libre, fechas ni imágenes: estas columnas deben codificarse previamente.

## Casos de uso

- Evaluación rápida de modelos tabulares en investigación: con `tabvd.TabVDClassifier` o `tabvd.TabVDRegressor` se obtienen predicciones sobre una tabla sin entrenar, útil para comparar contra baselines de gradient boosting en el mismo conjunto.
- Pruebas de concepto de clasificación multiclase (hasta 32 clases): se pasan filas etiquetadas en `fit` y se obtienen probabilidades en `predict_proba` para análisis de confianza.
- Regresión con cuantiles en análisis exploratorio: `predict_quantiles` devuelve 999 cuantiles que permiten estimar intervalos de incertidumbre sobre la escala estandarizada de y y convertirlos a la escala original con `y_scale_` y `y_mean_`.
- Docencia universitaria: muestra el paradigma de aprendizaje en contexto aplicado a tablas, con requisitos ligeros (PyTorch 2.7 y un archivo de 0,1 GB).
- Benchmarking reproducible: la model card documenta la configuración de referencia (ensamble de 8 miembros) y el SHA-256 de los pesos para repetir comparaciones.
- Prototipado interno sobre tablas con valores faltantes: la red admite NaN directamente, lo que evita pipelines de imputación en fases preliminares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que el modelo fue evaluado sobre un benchmark, pero no incluye las cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan unos 0,1 GB; con 27,5 M de parámetros la memoria de trabajo depende del número de filas en contexto y del tamaño de la tabla, datos no disponibles.
- GPU recomendadas: no se especifican modelos concretos; se recomienda una GPU CUDA y la inferencia se ejecuta con autocast bfloat16.
- Ejecución en GPU de consumo: viable por tamaño (0,1 GB de pesos), pero el ensamble por defecto de 8 miembros multiplica por 8 el coste por predicción.
- CPU: soportada en float32 para tablas pequeñas.
- Despliegue: paquete `tabvd` (versión 0.2.0 o superior) con Python 3.11+ (benchmarked en 3.12), PyTorch 2.7+, `numpy`, `safetensors` y `huggingface_hub`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se indica que una predicción tarda aproximadamente 8 veces lo que una pasada simple con el ensamble por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TabVD-Small-v0.3b | 27,46 M | No disponible | No publicado | Uso no comercial sin acuerdo | Hugging Face, paquete `tabvd` |
| Kumo Tabular (NVIDIA) | No disponible | No disponible | No disponible | Apache-2.0 (según la referencia a `structured-data-models`) | `nvidia/Kumo-Tabular` |
| TabPFN (Prior Labs) | No disponible | No disponible | No disponible | No disponible | `PriorLabs/TabPFN` |
| TabICL (Soda team, Inria) | No disponible | No disponible | No disponible | No disponible | `soda-inria/tabicl` |
| TabFM (Google) | No disponible | No disponible | No disponible | No disponible | `google-research/tabfm` |

## Limitaciones y advertencias

- Licencia: no permite uso comercial ni en producción sin acuerdo separado; restringida a investigación, docencia, pruebas, evaluación y benchmarking.
- Clasificación limitada a un máximo de 32 clases.
- Regresión: no adecuada para objetivos fuera del rango de las filas etiquetadas, por ejemplo tendencias que requieran extrapolación.
- No admite texto libre, fechas ni imágenes; es necesario codificar esas columnas como números o códigos de categoría.
- Sesgos: la model card no informa ninguna evaluación de equidad ni de comportamiento bajo cambio de distribución; recomienda verificar las predicciones sobre los propios datos.
- Riesgo de alucinación en el sentido de predicciones poco fiables fuera de la distribución de las filas de contexto: sin evaluación publicada, no disponible.
- Entrenado sobre tablas sintéticas, lo que puede introducir un sesgo de dominio respecto a datos reales.
- Idiomas: no aplica al ser un modelo tabular.
- Coste de inferencia: el ensamble por defecto de 8 miembros multiplica por 8 el tiempo por predicción.

## Enlaces

- Hugging Face: https://huggingface.co/vdrivelab/tabvd-small-v0.3b
- Paquete `tabvd`: https://github.com/VDriveLab/tabvd
- structured-data-models (NVIDIA): https://github.com/NVIDIA/structured-data-models
- Kumo Tabular: https://huggingface.co/nvidia/Kumo-Tabular
- TabPFN: https://github.com/PriorLabs/TabPFN
- TabFM: https://github.com/google-research/tabfm
- TabICL: https://github.com/soda-inria/tabicl
