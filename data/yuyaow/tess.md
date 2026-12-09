# yuyaow/TESS

## Resumen

TESS (From Text to Forecasts) es un modelo de prediccion de series temporales guiado por texto, desarrollado por Yuyao Wang y colaboradores (Lehui Li, Jisheng Yan, Wei Zhang, Jinliang Deng, Haoliang Sun, Zhongyi Han y Yongshun Gong), presentado como oral en ICML 2026. El modelo aborda el problema de integrar informacion textual (noticias financieras) en la prediccion numerica de series temporales, salvando la brecha de modalidad entre texto y datos numericos mediante un espacio semantico intermedio interpretable.

La innovacion central es el Temporal Evolution Semantic Space (TESS), que mapea el texto de noticias a cuatro primitivas interpretables: cambio de distribucion, volatilidad, forma y influencia temporal. Estas primitivas se usan para condicionar (steering) un predictor numerico, en lugar de concatenar embeddings de texto directamente con la serie. El pipeline emplea un LLM (Qwen3-8B) para inferir las primitivas a partir del texto y un estudiante destilado de un profesor entrenado con primitivas ground-truth.

El repositorio publica checkpoints para dos dominios (FNSPID financiero y Bitcoin) en dos variantes (primitivas hard y soft), con horizonte de prediccion de 5 pasos e historial de 5 pasos. Es relevante para investigadores que trabajen en forecasting multimodal texto-serie y en destilacion de conocimiento con LLMs como extractores de senal estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (predictor numerico condicionado por primitivas; el extractor de primitivas es Qwen3-8B) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (historial de 5 pasos, horizonte de 5 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | research-only (licencia "other") |
| Formato de pesos | safetensors (acompanado de config.json y results.json) |

## Arquitectura y entrenamiento

TESS sigue un esquema de destilacion profesor-estudiante. Primero se entrena un profesor con primitivas ground-truth (las cuatro primitivas del espacio semantico temporal). Despues, un estudiante que lee primitivas inferidas a partir de texto mediante Qwen3-8B se destila del profesor con un coeficiente `lambda_delta_distill = 0.1`. El estudiante opera en dos variantes: "hard" (primitivas discretas) y "soft" (probabilidades sobre primitivas). Los checkpoints usan semilla 42, historial de 5 pasos y horizonte de 5 pasos, y las metricas se reportan en la escala estandarizada del paper.

La innovacion tecnica es el propio espacio semantico: en lugar de fusionar texto y serie en un unico embedding, el texto se proyecta a cuatro primitivas interpretables que modulan explicitamente el comportamiento del predictor numerico. Esto aporta interpretabilidad y separa la extraccion de senal textual del modelado numerico. Los datos de entrenamiento incluyen los benchmarks FNSPID y Bitcoin (con primitivas LLM cacheadas en el dataset `yuyaow/TESS-benchmarks`); los checkpoints de Electricity y Environment estan anunciados pero aun no publicados.

## Capacidades

- Prediccion de series temporales guiada por texto de noticias (text-guided forecasting).
- Extraccion de primitivas semanticas interpretables: cambio de distribucion, volatilidad, forma e influencia temporal.
- Dos modos de condicionamiento: primitivas hard (discretas) y soft (distribuciones de probabilidad).
- Destilacion profesor-estudiante para transferir senal de primitivas ground-truth a primitivas inferidas por LLM.
- Forecasting multi-paso con historial y horizonte de 5 pasos.
- Uso de un LLM externo (Qwen3-8B) como extractor de primitivas a partir de texto.
- No se documentan capacidades de generacion de texto, codigo, vision, audio, tool calling ni agentes.

## Casos de uso

- Prediccion de precios financieros asistida por noticias: el modelo incorpora el tono y la volatilidad implicita de noticias para ajustar el pronostico de la serie, adecuado para horizontes cortos (5 pasos) en dominios como FNSPID.
- Forecasting de criptoactivos: los checkpoints de Bitcoin permiten condicionar la prediccion de precio por el flujo de noticias del sector, capturando cambios de regimen y volatilidad.
- Investigacion en forecasting multimodal: sirve como baseline reproducible para estudiar la fusion texto-serie mediante primitivas interpretables en lugar de concatenacion de embeddings.
- Analisis de sensibilidad a noticias: al exponer las cuatro primitivas, permite auditar que dimension textual (volatilidad, forma, etc.) esta influyendo en cada prediccion.
- Destilacion con LLM como extractor de estructura: el pipeline profesor-estudiante es reutilizable para otros dominios donde se quiera convertir texto no estructurado en senales numericas interpretables.
- Prototipado academico de sistemas de alerta temprana: combinando primitivas de volatilidad y cambio de distribucion para detectar regimenes anomalos en series financieras.
- Evaluacion comparativa de metodos text-guided: el dataset `TESS-benchmarks` con primitivas cacheadas facilita reproducir y comparar metodos sobre los mismos datos.

## Benchmarks y rendimiento

Resultados publicados en la model card (escala estandarizada; MSE / MAE):

| Checkpoint | Estudiante | Test MSE | Test MAE | Paper (MSE / MAE) |
|---|---|---|---|---|
| fnspid/hard | hard primitives | 0.0012 | 0.0140 | 0.0012 / 0.0147 |
| fnspid/soft | soft primitive probabilities | 0.0011 | 0.0137 | 0.0012 / 0.0147 |
| bitcoin/hard | hard primitives | 2.3819 | 1.1084 | 2.2726 / 1.1120 |
| bitcoin/soft | soft primitive probabilities | 2.3295 | 1.0976 | 2.2726 / 1.1120 |

No se han publicado en la informacion disponible resultados de benchmarks estandar de LLM (MMLU, HumanEval, GSM8K) ni comparativas con otros metodos de forecasting.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamano del predictor numerico no se documenta; el repo ocupa 0.0 GB, lo que sugiere checkpoints ligeros).
- El componente mas pesado del pipeline es el extractor de primitivas Qwen3-8B, que requiere aproximadamente 16 GB en FP16 o menos con cuantizacion (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponibles para el predictor; para Qwen3-8B, una RTX 4090 (24 GB) o A100/H100 son suficientes.
- Cabe en GPU de consumo para el predictor numerico; el LLM extractor cabe en GPUs de 24 GB en cuantizacion.
- Opciones de despliegue: carga via `safetensors` y `huggingface_hub` segun el ejemplo de la model card; el LLM extractor puede servirse con vLLM, TGI o llama.cpp (no documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparativas con otros modelos de forecasting guiado por texto ni con baselines numericos (ARIMA, PatchTST, etc.).

## Limitaciones y advertencias

- Licencia research-only: no permite uso comercial sin autorizacion explicita del autor.
- Solo se publican checkpoints para FNSPID y Bitcoin; Electricity y Environment estan anunciados pero no disponibles.
- Horizonte e historial fijos de 5 pasos: no se documenta soporte para otras longitudes.
- Las metricas estan en escala estandarizada, lo que dificulta la comparacion directa con resultados en escala original.
- Dependencia de un LLM externo (Qwen3-8B) para inferir primitivas: la calidad del forecasting queda acotada por la extraccion textual.
- Posible riesgo de sobreajuste a los dominios financieros de entrenamiento; no se documenta generalizacion a otros dominios.
- No se documentan sesgos, idiomas soportados ni comportamiento multilingue.
- No hay informacion sobre robustez ante texto ruidoso o noticias fuera de distribucion.
- Repositorio sin descargas ni likes en el momento de la consulta: ecosistema de validacion limitado.

## Enlaces

- Hugging Face: https://huggingface.co/yuyaow/TESS
- Dataset de benchmarks: https://huggingface.co/datasets/yuyaow/TESS-benchmarks
- Paper: https://arxiv.org/abs/2603.12664
- Codigo: https://github.com/olivia3395/TESS
