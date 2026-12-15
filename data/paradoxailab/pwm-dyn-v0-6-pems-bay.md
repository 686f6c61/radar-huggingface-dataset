# paradoxailab/pwm-dyn-v0.6-pems-bay

## Resumen

PWM-Dyn v0.6 (checkpoint PEMS-BAY) es un modelo de prediccion de series temporales espacio-temporales desarrollado por ParadoxAI Lab dentro de su serie Paradox World Model (modelo 12 de 56 publicados). Su tarea concreta es predecir los siguientes 12 pasos de trafico a partir de datos de 325 sensores de la red PEMS-BAY en el area de la bahia de San Francisco. Con 336.740 parametros, es un modelo muy compacto, disenado para forecasting de trafico a corto plazo mas que para generacion de texto o razonamiento general.

La version v0.6 elimina la entrada de climatologia presente en versiones anteriores (lo que la model card describe como el fallo de v0.4) y, segun los registros del autor, supera a v0.3 en PEMS08 y PEMS04, y obtiene los mejores resultados en PEMS04, PEMS07, METR-LA y PEMS-BAY frente a reejecuciones de STID, Graph WaveNet y STAEformer. El checkpoint se distribuye como un unico fichero PyTorch de 1,37 MB con pesos, configuracion y registros de resultados embebidos.

Es relevante para desarrolladores e investigadores que necesitan un baseline ligero y reproducible de forecasting espacio-temporal de trafico, con licencia Apache-2.0 y codigo de arquitectura disponible en GitHub. No es un modelo de lenguaje: no soporta generacion de texto, tool calling ni capacidades multilingues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de forecasting espacio-temporal; codigo en repositorio GitHub del autor) |
| Parametros totales | 336.740 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de entrada no especificada; horizonte de prediccion de 12 pasos) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precision nativa; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (modelo de series temporales, no de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch `.pt` (state dict dentro de un diccionario con claves `meta`, `weights`, `results`, `cfg`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna; indica que el codigo de arquitectura de esta version esta en el repositorio GitHub `paradoxailab/paradox-world-model` y que la configuracion de entrenamiento se almacena en el propio fichero bajo la clave `ck['cfg']`. El modelo pertenece a la familia PWM-Dyn y esta etiquetado como espacio-temporal (`spatiotemporal`) y de forecasting de trafico (`traffic-forecasting`). El checkpoint tiene 336.740 parametros, lo que sugiere una red pequena orientada a grafos o secuencias espacio-temporales, aunque la topologia exacta no se especifica en la informacion disponible.

El entrenamiento se realizo el 3 de noviembre de 2026 en un notebook de Kaggle (version 365009705), segun los metadatos del autor. Los datos de entrenamiento no se incluyen en el repositorio; sus fuentes y terminos se documentan en `DATA_SOURCES.md` del repositorio GitHub. El conjunto de datos es PEMS-BAY (325 sensores del area de la bahia de San Francisco). El cambio principal de v0.6 respecto a versiones previas es la eliminacion de la entrada de climatologia. No se documenta en la informacion disponible si hubo RLHF, DPO u otras tecnicas de ajuste, ni el numero de tokens o pasos de entrenamiento.

## Capacidades

- Prediccion de los siguientes 12 pasos de trafico a partir de series historicas de 325 sensores de PEMS-BAY.
- Forecasting espacio-temporal multivariante sobre redes de sensores.
- Evaluacion reproducible mediante ParadoxBench-1.1 Track A (MAE 1.52 con ensemble de 3 semillas, semillas 100-102; este fichero corresponde a la semilla 100).
- Carga directa en PyTorch con `torch.load` y acceso a metadatos, pesos, resultados y configuracion embebidos.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Prediccion de trafico a corto plazo en redes de sensores: el modelo toma el historial de los 325 sensores de PEMS-BAY y devuelve los 12 pasos siguientes, adecuado para sistemas de gestion de trafico que necesitan horizontes de minutos.
- Baseline de investigacion en forecasting espacio-temporal: al ser un modelo de 336.740 parametros con licencia Apache-2.0 y codigo publico, sirve como referencia ligera frente a STID, Graph WaveNet o STAEformer en experimentos reproducibles.
- Integracion en pipelines de evaluacion: el checkpoint incluye `results` y `cfg`, lo que facilita reproducir la evaluacion de ParadoxBench-1.1 Track A y comparar semillas (100-102) sin reentrenar.
- Prototipado en entornos con recursos limitados: el fichero de 1,37 MB y el reducido numero de parametros permiten inferencia en CPU o en GPUs consumer sin requisitos de memoria significativos.
- Sistemas de alerta temprana de congestion: la prediccion a 12 pasos puede alimentar reglas de umbral sobre velocidad o flujo por sensor para activar avisos en corredores concretos.
- Educacion y demostraciones de forecasting espacio-temporal: la carga en una sola llamada a `torch.load` y la documentacion de resultados en GitHub facilitan su uso en cursos y talleres.
- Comparacion de variantes de la serie PWM-Dyn: al existir checkpoints hermanos (v0.6 en METR-LA, v0.7 en PEMS08), permite estudiar el efecto de cambios de diseno como la eliminacion de la climatologia.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| ParadoxBench-1.1 Track A (test) | MAE | 1.52 | Ensemble de 3 semillas (100-102); este fichero es la semilla 100 |

La model card indica que v0.6 supera a v0.3 en PEMS08 y PEMS04 y obtiene los mejores resultados en PEMS04, PEMS07, METR-LA y PEMS-BAY frente a reejecuciones de STID, Graph WaveNet y STAEformer, pero no se proporcionan las cifras concretas de esas comparaciones en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 336.740 parametros el modelo cabe holgadamente en cualquier GPU consumer y en CPU. No se documenta una cifra exacta de VRAM.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer (por ejemplo, series RTX) es suficiente, y la inferencia en CPU es viable.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: carga directa en PyTorch (`torch.load` con `weights_only=False`) y uso del codigo de arquitectura del repositorio GitHub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PWM-Dyn v0.6 (PEMS-BAY) | 336.740 | Horizonte de 12 pasos | MAE 1.52 en ParadoxBench-1.1 Track A (ensemble 3 semillas) | Apache-2.0 | Hugging Face y GitHub |
| STID | no disponible | no disponible | Reejecutado por el autor; v0.6 reporta mejores resultados en PEMS-BAY | no disponible | no disponible |
| Graph WaveNet | no disponible | no disponible | Reejecutado por el autor; v0.6 reporta mejores resultados en PEMS-BAY | no disponible | no disponible |
| STAEformer | no disponible | no disponible | Reejecutado por el autor; v0.6 reporta mejores resultados en PEMS-BAY | no disponible | no disponible |

No se dispone de cifras detalladas de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especifico de un unico dataset (PEMS-BAY, 325 sensores); no hay evidencia en la informacion disponible de generalizacion a otras redes sin reentrenamiento.
- Horizonte de prediccion fijo de 12 pasos; no se documenta soporte para horizontes mayores.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento, codigo ni multilingues.
- La arquitectura no se describe en la model card; depende del codigo del repositorio GitHub para su uso.
- Los datos de entrenamiento no se incluyen; las condiciones de uso de las fuentes estan en `DATA_SOURCES.md`.
- El resultado MAE 1.52 corresponde a un ensemble de 3 semillas; el fichero publicado es solo la semilla 100, por lo que el rendimiento individual puede diferir del reportado.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta; no hay validacion externa independiente documentada.
- La carga requiere `weights_only=False` en `torch.load`, lo que implica ejecutar codigo de deserializacion no restringido; conviene verificar el SHA-256 del fichero antes de cargarlo.
- Licencia Apache-2.0: permite uso comercial con atribucion y aviso de cambios; no se documentan restricciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/pwm-dyn-v0.6-pems-bay
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Resultados: https://github.com/paradoxailab/paradox-world-model/blob/main/RESULTS.md
- Documentacion v0.6: https://github.com/paradoxailab/paradox-world-model/blob/main/v0.6-conference/README.md
- Indice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citacion: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Modelo anterior (#11, METR-LA): https://huggingface.co/PARADOXAIlabs/pwm-dyn-v0.6-metr-la
- Modelo siguiente (#13, PEMS08): https://huggingface.co/PARADOXAIlabs/pwm-dyn-v0.7-pems08
- Serie completa: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Web del autor: https://paradoxailab.com
