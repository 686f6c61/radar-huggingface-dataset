# RhizomeResearch/tabpfn-v3-regressor-default

## Resumen

TabPFN-3 es un modelo fundacional para datos tabulares desarrollado por Prior Labs. A diferencia de los modelos de lenguaje, resuelve tareas de clasificación y regresión sobre una tabla nueva mediante aprendizaje en contexto (in-context learning): recibe el conjunto de entrenamiento como parte de la entrada y produce predicciones en un único pase hacia delante, sin necesidad de entrenamiento por gradiente. Está basado en un transformer y se distribuye como pesos preentrenados que se aplican directamente sobre los datos del usuario.

Esta ficha concreta, `RhizomeResearch/tabpfn-v3-regressor-default`, es una conversión independiente de los pesos oficiales de TabPFN-3 (`Prior-Labs/tabpfn_3`) al formato JAX/Equinox de la librería Meristax. Contiene la variante de regresión por defecto, con 58.274.936 parámetros y un peso de repositorio de 0,2 GB. No es un lanzamiento oficial de los autores originales y mantiene la licencia upstream TabPFN-3 v1.0.

Su relevancia radica en que permite usar TabPFN-3 dentro del ecosistema JAX, con pesos en safetensors y verificación SHA-256, lo que facilita integrarlo en pipelines de aprendizaje automático tabular sin depender del stack de PyTorch del proyecto original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para datos tabulares (TabPFN-3), aprendizaje en contexto |
| Parametros totales | 58.274.936 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo tabular, no lingüístico) |
| Licencia | TabPFN-3 License v1.0 (`tabpfn-3-license-v1.0`) |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

El modelo es un transformer diseñado específicamente para datos tabulares. Su funcionamiento se basa en el aprendizaje en contexto: el conjunto de entrenamiento (filas con características y etiquetas) se pasa como contexto de entrada y el modelo infiere la predicción para nuevas filas en un solo pase hacia delante, sin ajuste de parámetros. La variante incluida aquí es la de regresión por defecto; el proyecto upstream TabPFN-3 incluye además variantes para clasificación binaria, multiclase, datos fuera de distribución, tablas de tamaño medio y series temporales.

Los pesos de este repositorio se obtuvieron convirtiendo el checkpoint `tabpfn-v3-regressor-v3_default.ckpt` de `Prior-Labs/tabpfn_3` desde un archivo de Equimo 1.1.1-a6 (SHA-256 `50b0829b8db639652198b99abac6b238c806478544ba4d1b45d86e7d516a9222`) al layout de parámetros JAX/Equinox de Meristax, almacenado en safetensors. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada. El informe técnico de referencia es el arXiv 2605.13986.

## Capacidades

- Regresión sobre datos tabulares mediante aprendizaje en contexto, sin entrenamiento por gradiente.
- Predicción en un único pase hacia delante sobre tablas nuevas.
- Procesamiento de un ejemplo no batcheado por llamada; el batching se realiza con `jax.vmap`.
- Carga de pesos con verificación SHA-256 de cada archivo descargado.
- Selección de precisión y dispositivo en la carga mediante los argumentos `dtype=` y `device=`.
- Integración con el ecosistema JAX/Equinox a través de la librería Meristax.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo, al tratarse de un modelo tabular.

## Casos de uso

- Predicción de precios o valoraciones: dado un conjunto histórico de inmuebles con características y precio, el modelo estima el valor de nuevas propiedades en un solo pase, sin reentrenar.
- Modelado de riesgo crediticio: con datos históricos de solicitudes y su resultado, se estima la probabilidad o el importe de impago para nuevas solicitudes, aprovechando el aprendizaje en contexto para adaptarse a cada cartera.
- Previsión de demanda: usando series históricas de ventas y variables explicativas, se generan estimaciones de demanda futura sin ajustar parámetros.
- Análisis científico con datos tabulares: estimación de variables continuas (por ejemplo, propiedades fisicoquímicas) a partir de mediciones experimentales, útil en entornos de investigación con datasets pequeños.
- Baselines rápidos en competiciones y prototipado: sirve como referencia fuerte de regresión tabular antes de invertir en modelos específicos, al no requerir entrenamiento.
- Integración en pipelines JAX: al cargarse como módulo Equinox, puede combinarse con otras etapas del ecosistema JAX para preprocesado y evaluación dentro de un mismo grafo computacional.
- Evaluación de modelos tabulares: útil para comparar el rendimiento de aproximaciones propias frente a un modelo fundacional preentrenado en tareas de regresión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 58,3 millones de parámetros, los pesos ocupan aproximadamente 233 MB en precisión de 32 bits; en float16 o bfloat16 se reduce a unos 117 MB, más el espacio para el contexto de la tabla de entrada.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre; no requiere aceleradores de gama alta como A100 o H100 para la variante de regresión por defecto.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (por ejemplo, RTX 3060 en adelante) e incluso en CPU para tablas pequeñas.
- Opciones de despliegue: la librería Meristax (JAX/Equinox) es la vía documentada; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tabpfn-v3-regressor-default (esta ficha) | 58,3 M | no disponible | Regresión tabular | TabPFN-3 v1.0 | Hugging Face (Meristax) |
| Prior-Labs/tabpfn_3 (upstream) | no disponible | no disponible | Clasificación y regresión tabular | TabPFN-3 v1.0 | Hugging Face |
| Modelos tabulares clásicos (p. ej. gradient boosting) | no aplica | no aplica | Regresión tabular | variable | Amplia |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Modelo tabular: no procesa texto, imágenes ni audio, y no soporta conversación ni instrucciones en lenguaje natural.
- Solo regresión: esta variante concreta no cubre clasificación; para ello existen otras variantes del proyecto upstream.
- Entrada no batcheada: la API de Meristax procesa un ejemplo por llamada; el batching debe gestionarse con `jax.vmap`.
- Licencia restrictiva: se rige por la TabPFN-3 License v1.0, no por las licencias MIT o Apache-2.0 de Meristax; es necesario revisar los términos actuales antes de un uso comercial, ya que pueden cambiar upstream.
- Conversión no oficial: este repositorio es una conversión independiente y no cuenta con el respaldo de los autores originales.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; como todo modelo estadístico, sus predicciones dependen de la calidad y representatividad de los datos de contexto.
- Sin datos de benchmarks ni de límites de contexto publicados, por lo que el rendimiento en producción debe validarse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RhizomeResearch/tabpfn-v3-regressor-default
- Modelo upstream: https://huggingface.co/Prior-Labs/tabpfn_3
- Repositorio TabPFN: https://github.com/PriorLabs/TabPFN
- Librería Meristax: https://github.com/RhizomeResearch/meristax
- Informe técnico (arXiv): https://arxiv.org/abs/2605.13986
- Licencia upstream: https://huggingface.co/Prior-Labs/tabpfn_3/blob/main/LICENSE
- Repositorio Equimo: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
