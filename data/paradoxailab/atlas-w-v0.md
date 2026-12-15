# paradoxailab/atlas-w-v0

## Resumen

Atlas-W v0 es un modelo de predicción de series temporales desarrollado por ParadoxAI Lab (Aditya Kumar y Anupam Singh) dentro de su serie Paradox World Model, concretamente el modelo número 43 de la serie y el 40 de 56 publicados. Su tarea concreta es el pronóstico de las próximas 24 horas de concentración de PM2.5 en estaciones de monitorización de la calidad del aire en Delhi (India), entrenado con datos de 39 estaciones continuas de la red CPCB recopilados a través de OpenCity.

Es un modelo extremadamente pequeño: 14.043 parámetros en un único fichero PyTorch de 144.107 bytes. No es un modelo de lenguaje ni un transformer de propósito general, sino un modelo específico de forecasting espacio-temporal con un diseño orientado a la eficiencia informacional y a la salida directa. Su relevancia radica en que, según los resultados registrados por el autor, reduce el error entre un 6 % y un 13 % respecto a su predecesor Atlas en todos los volúmenes de datos evaluados, con un coste computacional mínimo.

La versión v0 se entrenó el 13 de noviembre de 2026 en Kaggle y se publicó el 17 de noviembre de 2026 bajo licencia Apache-2.0. El repositorio de Hugging Face no contiene pesos en formato safetensors ni GGUF, sino un checkpoint `.pt` con el state dict, la configuración de entrenamiento y los registros de resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de forecasting espacio-temporal; el código de arquitectura está en el repositorio de GitHub del autor) |
| Parametros totales | 14.043 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (horizonte de predicción de 24 horas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoint PyTorch `.pt` (`43_atlas-w_v0_14k.pt`, 144.107 bytes) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de describirla como un diseño "information-efficient output-first". El modelo se entrenó para predecir las 24 horas siguientes de PM2.5 a partir de datos horarios de 39 estaciones de calidad del aire de Delhi procedentes de los informes horarios de OpenCity (red CPCB). El entrenamiento se realizó el 13 de noviembre de 2026 en un entorno Kaggle denominado `atlasw-v0`.

No se especifican el número de tokens, la composición exacta del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO (poco habituales en modelos de forecasting). La configuración de entrenamiento está almacenada en el propio fichero de checkpoint bajo la clave `ck['cfg']`, y el código de arquitectura se publica en el repositorio de GitHub del proyecto. El checkpoint incluye además metadatos (`ck['meta']`) y los registros completos de resultados (`ck['results']`).

## Capacidades

- Predicción de series temporales: pronóstico de las próximas 24 horas de concentración de PM2.5 en estaciones de monitorización.
- Modelado espacio-temporal: aprovecha la estructura de 39 estaciones de una misma red urbana (Delhi).
- Diseño "output-first": genera directamente la salida de forecasting de forma eficiente en información.
- Modelo numérico puro: no es un modelo de lenguaje, por lo que no tiene capacidades de generación de texto, código, razonamiento lingüístico, visión ni tool calling.
- Inferencia en CPU: el checkpoint se carga con `torch.load(..., map_location="cpu")`, lo que confirma que puede ejecutarse sin GPU.
- Trazabilidad de resultados: el fichero incluye los logs de entrenamiento y todos los resultados registrados, lo que facilita la auditoría.

## Casos de uso

- Pronóstico operativo de calidad del aire en Delhi: el modelo predice las próximas 24 horas de PM2.5 por estación, lo que permite a gestores ambientales emitir alertas sanitarias con un día de antelación y activar protocolos de restricción de tráfico o industria.
- Sistemas de alerta temprana para salud pública: al pronosticar episodios de contaminación elevada, los servicios sanitarios pueden anticipar picos de afecciones respiratorias y reforzar la capacidad de urgencias.
- Integración en cuadros de mando municipales: el modelo puede incrustarse en paneles de control de la administración local para visualizar predicciones horarias por estación con un coste de cómputo mínimo.
- Investigación en forecasting espacio-temporal: con solo 14.043 parámetros y un checkpoint de 144 KB, sirve como línea base ligera y reproducible para comparar metodologías de predicción de series temporales.
- Validación de pipelines de datos CPCB/OpenCity: el modelo permite comprobar de extremo a extremo la calidad y consistencia de los flujos horarios de las 39 estaciones antes de escalar a modelos mayores.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU y ocupar menos de 150 KB, puede correr en dispositivos edge o en contenedores sin GPU dentro de la infraestructura de una estación de monitorización.
- Educación y prototipado: es un ejemplo compacto y auditable de un modelo de forecasting con configuración y logs embebidos, útil para enseñar el ciclo completo de entrenamiento y evaluación.

## Benchmarks y rendimiento

El único dato de rendimiento registrado por el autor es una comparación frente a su predecesor Atlas: **6-13 % menos de error que Atlas en todos los volúmenes de datos evaluados**. No se publican métricas absolutas (RMSE, MAE, MAPE) ni comparaciones con modelos externos en la información disponible.

| Modelo | Resultado registrado |
|---|---|
| Atlas-W v0 (14.043 parámetros) | 6-13 % menos de error que Atlas en todos los volúmenes de datos |
| Atlas (versión previa) | Línea base de comparación |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; el checkpoint ocupa 144.107 bytes y el autor carga los pesos con `map_location="cpu"`.
- GPU recomendadas: no se requiere GPU. Cualquier CPU moderna es suficiente.
- Cabe en consumer GPU: sí, en cualquier GPU o incluso sin GPU.
- Opciones de despliegue: PyTorch directamente (`torch.load` sobre el `.pt`), con el código de arquitectura del repositorio de GitHub. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles. Dado el tamaño (14.043 parámetros), la inferencia en CPU debería ser del orden de milisegundos, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlas-W v0 | 14.043 | Forecasting PM2.5 Delhi | 24 h | Apache-2.0 | Hugging Face (`.pt`) |
| Atlas (predecesor de la serie) | No disponible | Forecasting PM2.5 Delhi | No disponible | No disponible | Hugging Face (serie ParadoxAI) |
| Atlas-Delhi v1.3 (#42 de la serie) | No disponible | Forecasting de calidad del aire en Delhi | No disponible | No disponible | Hugging Face |
| Atlas-W v1 (pre-training, #44) | No disponible | Forecasting (pre-entrenamiento) | No disponible | No disponible | Hugging Face |

No se dispone de comparaciones con modelos externos de forecasting espacio-temporal (por ejemplo, basados en grafos o transformers temporales) en la información proporcionada.

## Limitaciones y advertencias

- Ámbito geográfico y de dominio muy restringido: entrenado exclusivamente con 39 estaciones de Delhi; no hay evidencia de generalización a otras ciudades, países o contaminantes distintos del PM2.5.
- Sin métricas absolutas publicadas: solo se reporta una mejora relativa del 6-13 % frente a Atlas, sin RMSE, MAE ni intervalos de confianza, lo que dificulta evaluar su rendimiento real.
- Modelo en estado "reported": la model card indica `Status: reported`, sin evidencia de validación independiente ni de uso en producción.
- Riesgo de sobreajuste a la red de estaciones concreta: con 14.043 parámetros y un único dataset, la capacidad de generalización fuera de la distribución de entrenamiento es incierta.
- Sin datos de entrenamiento incluidos: los datos no se distribuyen con el modelo; solo se enlazan sus fuentes y términos en `DATA_SOURCES.md`, lo que limita la reproducibilidad completa.
- Licencia Apache-2.0: permite uso comercial y modificación, pero el modelo no incluye garantías ni soporte; el autor no ofrece SLA.
- No es un modelo de lenguaje: no debe usarse para tareas de texto, código, razonamiento o agentes; su uso fuera del forecasting de series temporales no está soportado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de usuarios muy reducido, lo que implica poca validación comunitaria.
- Idiomas no disponibles: al ser un modelo numérico, la fila de idiomas no aplica, pero se indica como "no disponible" por rigor.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/atlas-w-v0
- Repositorio GitHub del proyecto: https://github.com/paradoxailab/paradox-world-model
- Registro de la serie Atlas: https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/README.md
- Índice de la serie completa: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citación (CITATION.cff): https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Modelo anterior (#42 Atlas-Delhi v1.3): https://huggingface.co/PARADOXAIlabs/atlas-delhi-v1.3
- Modelo siguiente (#44 Atlas-W v1 pre-training): https://huggingface.co/PARADOXAIlabs/atlas-w-v1-pretrain
- Serie completa en Hugging Face: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio del laboratorio: https://paradoxailab.com
