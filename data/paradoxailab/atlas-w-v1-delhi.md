# paradoxailab/atlas-w-v1-delhi

## Resumen

Atlas-W v1 (Delhi) es un modelo de predicción de series temporales desarrollado por ParadoxAI Lab (Aditya Kumar y Anupam Singh) dentro de su serie Paradox World Model, concretamente la entrada número 45 de la serie y el modelo 42 de 56 publicados. Su tarea es predecir las próximas 24 horas de concentración de PM2.5 en estaciones de monitorización de calidad del aire de Delhi (India), a partir de datos horarios de la red CPCB de 39 estaciones de monitorización continua.

El modelo es extremadamente pequeño: 14.043 parámetros por checkpoint, con dos checkpoints (B y C) almacenados en un único fichero de 149.267 bytes. No es un modelo de lenguaje ni un transformer de gran escala, sino un modelo específico de forecasting espacio-temporal entrenado sobre datos de calidad del aire de OpenCity. Su relevancia radica en su carácter operativo y reproducible: pesos abiertos, licencia Apache-2.0, código de arquitectura público y trazabilidad completa de la ejecución de entrenamiento.

La versión se entrenó el 13 de noviembre de 2026 (ejecución Kaggle `atlasw-v13-s320`) y se publicó el 17 de noviembre de 2026. El modelo se distribuye como fichero PyTorch (`.pt`) con metadatos, pesos y resultados de la ejecución embebidos en el propio checkpoint.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (código en repositorio GitHub del autor) |
| Parámetros totales | 14.043 por checkpoint |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo numérico de series temporales) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`, 149.267 bytes, SHA-256 `fc0522481c4cf26a06c5b5724434eacbeb3ac0391dea8aca7fdc7aa1be364724`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura en detalle; indica que el código de arquitectura de esta versión está en el repositorio de GitHub `paradoxailab/paradox-world-model` y que la configuración de entrenamiento se almacena dentro del propio fichero de checkpoint en la clave `ck['cfg']`. El modelo se etiqueta como "spatiotemporal" y "forecasting", con tarea de predicción de las próximas 24 horas de PM2.5 en estaciones de monitorización.

Los datos de entrenamiento provienen de la red CPCB de Delhi (39 estaciones de monitorización continua de calidad del aire) a través del conjunto "Delhi Hourly Air Quality Reports" de OpenCity. La versión corresponde a la receta "v1.3" y se entrenó el 13 de noviembre de 2026 en una ejecución de Kaggle (`atlasw-v13-s320`). Los checkpoints B y C incluidos en el fichero son idénticos según la model card. Los datos de entrenamiento no se distribuyen; sus fuentes y términos se documentan en `DATA_SOURCES.md` del repositorio.

## Capacidades

- Predicción de series temporales espacio-temporales: genera las próximas 24 horas de concentración de PM2.5 para estaciones de la red CPCB de Delhi.
- Modelo numérico de forecasting, no de lenguaje: no genera texto, código ni razonamiento simbólico.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe ni multimodal (visión, audio).
- Checkpoint autocontenido: incluye metadatos (`meta`), pesos (`weights`), configuración (`cfg`) y resultados registrados (`results`) en el propio `.pt`, lo que permite inspeccionar la ejecución sin dependencias externas.
- Carga directa con `torch.load` y `huggingface_hub.hf_hub_download`, sin necesidad de librerías de modelado adicionales.

## Casos de uso

- Predicción operativa de calidad del aire en Delhi: el modelo genera las próximas 24 horas de PM2.5 por estación, lo que permite a gestores ambientales y ciudadanos anticipar episodios de contaminación con un horizonte diario.
- Sistemas de alerta temprana: integrar la predicción en un pipeline que dispare avisos cuando la concentración prevista supere umbrales regulatorios, usando los 39 puntos de monitorización como fuente de entrada.
- Planificación de salud pública: alimentar cuadros de mando de exposición poblacional con previsiones por estación para orientar recomendaciones sanitarias en zonas concretas de Delhi.
- Investigación en modelos espacio-temporales: el modelo sirve como referencia reproducible y de bajo coste computacional para comparar técnicas de forecasting sobre la misma serie de datos abiertos.
- Benchmarking de la serie Paradox World Model: permite contrastar la versión v1.3 frente a las versiones previas (#44 pre-training) y a la comparación operativa (#46 Atlas-Delhi I1).
- Validación de pipelines de datos abiertos: al incluir configuración, pesos y resultados en un único fichero de 149 KB, es adecuado para pruebas de integración de sistemas de monitorización y reproducibilidad de experimentos.
- Educación y demostraciones: su tamaño mínimo permite ejecutarlo en CPU y explicar conceptos de forecasting espacio-temporal sin infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a "League v2.0 (Atlas-W day 2 results)" para los resultados registrados, pero no incluye cifras en el texto proporcionado; los resultados de la ejecución se almacenan dentro del fichero en la clave `ck['results']`.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB de pesos (14.043 parámetros por checkpoint, fichero de 149.267 bytes); cabe holgadamente en CPU y en cualquier GPU.
- GPU recomendadas: no se requiere GPU; el propio ejemplo de carga usa `map_location="cpu"`.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y en CPU sin problemas.
- Opciones de despliegue: carga directa con PyTorch (`torch.load`) y `huggingface_hub`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo numérico de este tipo).
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo se espera latencia despreciable, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlas-W v1 (Delhi) | 14.043 por checkpoint | no disponible | Forecasting PM2.5 24 h, Delhi | Apache-2.0 | Hugging Face + GitHub |
| Atlas-W v1 (pre-training) (#44) | no disponible | no disponible | Pre-entrenamiento de la serie Atlas-W | Apache-2.0 (según serie) | Hugging Face |
| Atlas-Delhi I1 (#46) | no disponible | no disponible | Comparación operativa | Apache-2.0 (según serie) | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada; la comparativa se limita a la serie del mismo autor.

## Limitaciones y advertencias

- Ámbito geográfico y temporal muy restringido: solo Delhi y solo PM2.5 a 24 horas; no es extrapolable a otros contaminantes, regiones ni horizontes sin reentrenamiento.
- Tamaño mínimo (14.043 parámetros): la capacidad expresiva es muy limitada; no debe esperarse un rendimiento comparable al de modelos de forecasting de mayor escala.
- Los checkpoints B y C del fichero son idénticos según la model card, por lo que no aportan diversidad de ensemble.
- Los datos de entrenamiento no se distribuyen; la reproducibilidad depende de las fuentes externas de OpenCity y de sus términos.
- No hay resultados de benchmarks publicados en la información disponible; el rendimiento debe verificarse contra `ck['results']` y la documentación del repositorio.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque el modelo no es de lenguaje; el riesgo principal es de calibración y deriva sobre datos de calidad del aire.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías; conviene revisar los términos de las fuentes de datos (CPCB/OpenCity) para uso operativo.
- La model card no detalla la arquitectura ni la configuración de entrenamiento en el texto; es necesario consultar el repositorio de GitHub y la clave `cfg` del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/atlas-w-v1-delhi
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Registro Atlas: https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/README.md
- Índice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citación: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Modelo anterior (#44): https://huggingface.co/PARADOXAIlabs/atlas-w-v1-pretrain
- Modelo siguiente (#46): https://huggingface.co/PARADOXAIlabs/atlas-delhi-i1
- Serie completa: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio del autor: https://paradoxailab.com
