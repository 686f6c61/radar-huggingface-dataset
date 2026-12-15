# paradoxailab/pwm-dyn-v0.6-pems04

## Resumen

PWM-Dyn v0.6 (variante PEMS04) es un modelo de predicción de series temporales espacio-temporales desarrollado por ParadoxAI Lab dentro de su serie Paradox World Model, concretamente el modelo número 8 de los 56 publicados de una serie numerada del 01 al 59. Su tarea concreta es predecir los siguientes 12 pasos de tráfico a partir de datos de sensores, entrenado sobre el conjunto PEMS04 (Caltrans PeMS Distrito 4, área de la bahía de San Francisco, 307 sensores, enero-febrero de 2018).

Se trata de un modelo muy compacto, con 334.436 parámetros, distribuido como un único checkpoint de PyTorch de 1,37 MB. Su relevancia radica en que, según los resultados registrados por el autor, supera a líneas base clásicas de forecasting espacio-temporal (STID, Graph WaveNet, STAEformer) en PEMS04, PEMS07, METR-LA y PEMS-BAY, y mejora a la versión v0.3 tras eliminar la entrada de climatología que lastraba a la v0.4.

La publicación es reciente (noviembre de 2026) y el repositorio no registra descargas ni likes en el momento de la consulta, por lo que se trata de un modelo de nicho, orientado a investigación y evaluación reproducible más que a despliegue masivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de forecasting espacio-temporal; código en repositorio GitHub del autor) |
| Parametros totales | 334.436 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de predicción de 12 pasos) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precisión original) |
| Idiomas soportados | no disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch state dict (.pt, 1.368.193 bytes, SHA-256 `5fabdb3c302af258bf75ba2d6e2e71e4df1db7be62051ef7092aed65232b6222`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna: indica únicamente que el código de la arquitectura de esta versión está en el repositorio GitHub del proyecto (`paradoxailab/paradox-world-model`) y que la configuración de entrenamiento está embebida en el propio checkpoint bajo la clave `cfg`. El modelo pertenece a la familia PWM-Dyn, etiquetada como forecasting espacio-temporal, y opera sobre grafos de sensores de tráfico (307 sensores en PEMS04).

El entrenamiento se realizó el 3 de noviembre de 2026 en un notebook de Kaggle (identificador `d0ba070ac4`, versión 365009705, fechas 2-3 de noviembre de 2026), y el modelo se publicó el 17 de noviembre de 2026. El cambio principal respecto a versiones anteriores es la eliminación de la entrada de climatología, que según el autor era la causa del empeoramiento en la v0.4. No se especifican el número de tokens, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO (no aplicables en un modelo numérico de este tipo). Los datos de entrenamiento no se incluyen en el repositorio; sus fuentes y términos figuran en `DATA_SOURCES.md` del proyecto.

## Capacidades

- Predicción de los siguientes 12 pasos de tráfico a partir de observaciones históricas de una red de 307 sensores.
- Modelado espacio-temporal sobre grafos de sensores (familia PWM-Dyn).
- Evaluación reproducible: el checkpoint incluye metadatos (`meta`), pesos (`weights`), resultados registrados (`results`) y configuración (`cfg`).
- Entrenamiento con múltiples semillas: el archivo corresponde a la semilla 100 de un ensemble de 3 semillas (100-102).
- No dispone de generación de texto, razonamiento lingüístico, código, visión, tool calling, capacidades de agente ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Predicción de congestión en redes viarias: el modelo anticipa 12 pasos de tráfico sobre los 307 sensores de PEMS04, adecuado para sistemas de gestión de tráfico que necesitan previsiones a corto plazo en el área de la bahía de San Francisco.
- Evaluación de líneas base en investigación: al ser un modelo de 334.436 parámetros con resultados registrados frente a STID, Graph WaveNet y STAEformer, sirve como referencia reproducible en experimentos de forecasting espacio-temporal.
- Sistemas de alerta temprana de incidentes: la predicción a 12 pasos permite detectar desviaciones respecto a la evolución esperada del flujo en sensores concretos.
- Optimización de semáforos y señalización: las previsiones a corto plazo pueden alimentar políticas de temporización adaptativa en corredores monitorizados.
- Planificación de rutas dinámica: integrado en un motor de enrutamiento, aporta estimaciones de tiempo de viaje a horizonte corto en la red de sensores.
- Reproducción de experimentos académicos: el checkpoint incluye resultados y logs de ejecución, lo que facilita la verificación independiente de las cifras reportadas.
- Prototipado en entornos con recursos limitados: su tamaño (1,37 MB) permite ejecutarlo en CPU o en GPUs de gama baja para pruebas rápidas.

## Benchmarks y rendimiento

El único dato de rendimiento registrado en la información disponible es el siguiente:

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| ParadoxBench-1.1 Track A (test) | MAE | 18.46 | Ensemble de 3 semillas (100-102); este archivo es la semilla 100 |

La model card afirma que el modelo supera a v0.3 en PEMS08 y PEMS04, y que es el mejor en PEMS04, PEMS07, METR-LA y PEMS-BAY frente a re-ejecuciones de STID, Graph WaveNet y STAEformer. No se publican en la información disponible las cifras concretas de esas comparaciones ni resultados de otros benchmarks estándar (MMLU, HumanEval, GSM8K, etc., no aplicables a este tipo de modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint ocupa 1,37 MB y el modelo tiene 334.436 parámetros, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con PyTorch disponible es suficiente (A100, H100, RTX 4090 o inferiores).
- Cabe en GPU consumer: sí, en todas las gamas actuales y en hardware integrado.
- Opciones de despliegue: carga directa con `torch.load` desde `huggingface_hub`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este formato).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PWM-Dyn v0.6 PEMS04 | 334.436 | 12 pasos de predicción | MAE 18.46 en ParadoxBench-1.1 Track A (ensemble 3 semillas) | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| STID | no disponible | no disponible | Superado por PWM-Dyn v0.6 según el autor (sin cifras) | no disponible | re-ejecución del autor |
| Graph WaveNet | no disponible | no disponible | Superado por PWM-Dyn v0.6 según el autor (sin cifras) | no disponible | re-ejecución del autor |
| STAEformer | no disponible | no disponible | Superado por PWM-Dyn v0.6 según el autor (sin cifras) | no disponible | re-ejecución del autor |

No se dispone de cifras detalladas de los modelos comparables en la información proporcionada; las afirmaciones de superioridad proceden exclusivamente de la model card del autor.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo se entrena con datos de una única región (bahía de San Francisco, enero-febrero de 2018), por lo que su generalización a otras redes o periodos no está documentada.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero las predicciones fuera de la distribución de entrenamiento pueden ser poco fiables.
- Limitaciones de contexto o idioma: el horizonte de predicción es de 12 pasos; no se documenta soporte para horizontes mayores ni para otras variables distintas del tráfico.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución; los datos de entrenamiento no se distribuyen y sus términos están en `DATA_SOURCES.md`.
- Caveat para producción: el repositorio registra 0 descargas y 0 likes, y el autor indica que el estado es "reported" (resultados reportados, no verificados de forma independiente). La arquitectura no está descrita en la model card, solo en el repositorio GitHub. La carga requiere `weights_only=False` en `torch.load`, lo que implica ejecutar código potencialmente no seguro si el archivo no es de confianza.
- La model card incluye una ruta de carga con el identificador `PARADOXAIlabs/pwm-dyn-v0.6-pems04`, mientras que el ID del repositorio consultado es `paradoxailab/pwm-dyn-v0.6-pems04`; conviene verificar la ruta correcta antes de usarla.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/pwm-dyn-v0.6-pems04
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Resultados: https://github.com/paradoxailab/paradox-world-model/blob/main/RESULTS.md
- Conferencia v0.6: https://github.com/paradoxailab/paradox-world-model/blob/main/v0.6-conference/README.md
- Índice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citación: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Modelo anterior (#07, PEMS08): https://huggingface.co/PARADOXAIlabs/pwm-dyn-v0.6-pems08
- Modelo siguiente (#09, PEMS03): https://huggingface.co/PARADOXAIlabs/pwm-dyn-v0.6-pems03
- Serie completa: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio del autor: https://paradoxailab.com
