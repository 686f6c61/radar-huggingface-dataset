# zerooneresearch/predictlm-v2-base-29m

## Resumen

PredictLM v2 Base es un modelo fundacional para datos tabulares desarrollado por zerooneresearch. Resuelve un problema concreto: realizar clasificación y regresión tabular sobre tablas arbitrarias sin necesidad de entrenamiento por gradiente sobre los datos del usuario, mediante aprendizaje en contexto (in-context learning). Dado un conjunto de filas de contexto etiquetadas y unas filas de consulta, el modelo predice las etiquetas de las consultas en pasadas forward.

El modelo tiene 29.254.138 parámetros en 400 tensores float32 (formato safetensors) y se distribuye bajo licencia Apache-2.0. Es relevante porque evita el ciclo habitual de entrenamiento y ajuste de hiperparámetros en cada nuevo dataset tabular: el mismo conjunto de pesos sirve para clasificación y regresión sobre tablas distintas, lo que simplifica pipelines de AutoML y reduce el coste de adaptación.

La evaluación publicada por el autor se realizó sobre 51 datasets de TabArena-Lite (fold 0) frente a 80 métodos de comparación, con un resultado de 1468,1 Elo para el conjunto de ocho miembros y 1430,1 Elo para un único miembro. Se trata de una evaluación de desarrollo del propio autor, no de un leaderboard público independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para datos tabulares con aprendizaje en contexto (basada en TabICL, con código de preprocesado vendorizado) |
| Parametros totales | 29.254.138 (400 tensores float32 y 264 valores de buffer) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del numero de filas de contexto y consulta; el lote de consulta evaluado es de 512) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en float32; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo para datos tabulares, no procesa lenguaje natural) |
| Licencia | Apache-2.0 (código vendorizado de TabICL bajo BSD-3-Clause; código rotary bajo MIT) |
| Formato de pesos | safetensors (`weights/model.safetensors`) con `config.json`, `tensor_manifest.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que el paquete `predictlm_v2` es una capa fina sobre el código de servicio de la lectura evaluada, con el preprocesado de TabICL vendorizado. El modelo opera por aprendizaje en contexto: recibe filas de contexto etiquetadas y filas de consulta, y produce predicciones en pasadas forward sin actualizar pesos. El modo ensamblado usa `n_members=8`, donde el miembro 0 lee la tabla tal cual y los miembros 1 a 7 aplican una permutación fija de columnas (rotación de e posiciones sobre el orden aleatorio del filtro de características únicas) y, en clasificación, un desplazamiento de los índices de clase `(c + e) mod K`. Las salidas se promedian (probabilidades de clase o predicciones puntuales de regresión).

No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, dado que no es un modelo de lenguaje. La evaluación se realizó en FP32 sobre GPU CUDA (Linux aarch64, CUDA 13.0); BF16 no se probó. El autor documenta verificaciones de integridad: los tensores exportados coinciden bit a bit con el checkpoint de entrenamiento, y en CPU sobre fixtures sintéticos las salidas crudas son idénticas byte a byte a las del código de servicio evaluado.

## Capacidades

- Clasificación tabular con un máximo de 10 clases (más clases se rechazan).
- Regresión tabular sobre tablas arbitrarias.
- Aprendizaje en contexto: no requiere entrenamiento por gradiente sobre los datos del usuario.
- Modo ensamblado de 8 miembros con permutación de columnas y desplazamiento de clases para robustez.
- Preprocesado integrado: imputación de valores numéricos faltantes con medias de contexto y código −1 para categóricos faltantes o no vistos.
- Filtro de características únicas ajustado por miembro sobre sus filas de contexto.
- Ejecución en GPU CUDA o CPU, con dispositivo siempre explícito.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües: es un modelo exclusivamente tabular.

## Casos de uso

- Predicción de riesgo de crédito o impago: se pasa un histórico etiquetado como contexto y las solicitudes nuevas como consulta; el modelo devuelve probabilidades de clase sin reentrenar, adecuado para equipos que rotan modelos con frecuencia.
- Scoring de leads en marketing: clasificación binaria sobre tablas de clientes con variables numéricas y categóricas, usando el modo ensamblado de 8 miembros para reducir varianza en las predicciones.
- Estimación de precios o demanda: regresión sobre tablas de producto con contexto histórico, útil cuando se dispone de pocos datos etiquetados y no compensa entrenar un modelo dedicado.
- Baselines rápidos en AutoML: el modelo sirve como referencia inmediata en competiciones o pipelines internos antes de invertir en ingeniería de características, gracias a su funcionamiento sin ajuste.
- Detección de fraude en transacciones: clasificación sobre tablas con categorías de comercio y variables numéricas, con el filtro de características únicas por miembro para mitigar columnas ruidosas.
- Predicción de abandono de clientes (churn): clasificación con hasta 10 clases sobre datos tabulares de suscripción, integrable en un servicio Python que recibe la tabla y devuelve probabilidades.
- Validación de pipelines de datos: al no requerir entrenamiento, permite comprobar de extremo a extremo que las transformaciones de una tabla producen predicciones coherentes en cada despliegue.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| TabArena-Lite (51 datasets, fold 0), 8 miembros | 1468,1 Elo [1374,2; 1578,6] (intervalos bootstrap al 95 %) |
| TabArena-Lite (51 datasets, fold 0), 1 miembro | 1430,1 Elo [1347,6; 1518,6] (intervalos bootstrap al 95 %) |
| Campo de comparacion | 80 metodos congelados |

Los datos proceden de la evaluación de desarrollo del propio autor, en FP32 sobre CUDA. No es un resultado de leaderboard público nuevo ni una confirmación independiente sobre datos no vistos. No se publican resultados por dataset ni métricas como accuracy, F1 o RMSE en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 29,25 M de parámetros en float32 los pesos ocupan aproximadamente 117 MB, a lo que se suma el estado de preprocesado y los lotes de consulta (512 filas por lote en la evaluación).
- GPU recomendadas: la evaluación oficial se ejecutó en CUDA (Linux aarch64, CUDA 13.0); no se especifican modelos de GPU concretos.
- Cabe en GPU de consumo: por tamaño de pesos, sí es viable en cualquier GPU consumer con suficiente memoria libre para el contexto y los lotes; no se documenta una cifra de VRAM medida.
- Opciones de despliegue: paquete Python `predictlm_v2` (Python 3.11, dependencias fijadas en `requirements-lock-linux-cu130.txt`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no se publica ninguna medición de latencia en CPU ni en GPU; el autor declara explícitamente que no hay afirmación de latencia en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PredictLM v2 Base | 29,25 M | no disponible (lote de consulta 512) | Aprendizaje en contexto tabular, ensemble de 8 | Apache-2.0 | Hugging Face |
| TabICL | no disponible | no disponible | Aprendizaje en contexto tabular (código vendorizado en este paquete) | BSD-3-Clause | no disponible en la informacion |
| AutoGluon (pipeline TabArena) | no disponible | no disponible | AutoML con bagging y refit | no disponible | no disponible en la informacion |

La comparación se limita a los métodos mencionados en la documentación del autor; no se dispone de especificaciones detalladas de los alternativas en la información proporcionada.

## Limitaciones y advertencias

- Clasificación limitada a 10 clases como máximo; más clases se rechazan.
- No hay afirmación de incertidumbre calibrada en las probabilidades de salida.
- No se garantiza soporte para tamaños de tabla arbitrarios, dispositivos o agrupaciones de lotes distintos de los evaluados.
- La configuración se pasa al código de servicio mediante variables de entorno de proceso durante cada llamada: no se pueden ejecutar dos modelos concurrentemente en un mismo proceso.
- El preprocesado puede diferir de TabICL: AutoGluon puede agrupar categorías raras como faltantes, y el orden de códigos de categoría difirió del de TabICL en 13 de 31 datasets con categorías.
- Las columnas categóricas deben pasarse como dtype `category` de pandas, como en los ejemplos.
- La evaluación es interna del autor (TabArena-Lite, fold 0) y no una confirmación independiente; no se probó BF16.
- Riesgo de alucinación y sesgos: no aplica en el sentido de modelos de lenguaje, pero las predicciones pueden heredar sesgos de los datos de contexto proporcionados por el usuario.
- Restricciones de licencia: Apache-2.0 para código y pesos propios, con componentes vendorizados bajo BSD-3-Clause y MIT que deben respetarse en la redistribución.
- No hay medición de latencia en CPU; el rendimiento en producción debe validarse por el usuario.

## Enlaces

- Hugging Face: https://huggingface.co/zerooneresearch/predictlm-v2-base-29m
- Repositorio del paquete y pesos: incluido en el repositorio del modelo (`predictlm-v2-base/`, `weights/`)
- Ejemplos de uso: `predictlm-v2-base/examples/classification_example.py` y `predictlm-v2-base/examples/regression_example.py`
- Entorno evaluado: `predictlm-v2-base/requirements-lock-linux-cu130.txt`
- Licencias y procedencia: `predictlm-v2-base/LICENSE`, `predictlm-v2-base/NOTICE`, `predictlm-v2-base/PROVENANCE.txt`
- TabICL: no disponible en la informacion
- Paper o blog del modelo: no disponible en la informacion
