# paradoxailab/pwm-w-live-v0.9

## Resumen

PWM-W v0.9 live es un modelo de predicción de series temporales espacio-temporales desarrollado por ParadoxAI Lab (Aditya Kumar y Anupam Singh) dentro de su serie Paradox World Model, concretamente la entrega número 30 de la serie y el modelo 29 de los 56 publicados. Su tarea específica es generar pronósticos en tiempo real a 24 horas para estaciones de calidad del aire y meteorología en India, empleando datos de estaciones CPCB/DPCC de Delhi (25 estaciones), estaciones sinópticas WMO del territorio indio vía NOAA ISD y partes METAR de seis aeropuertos indios, incluido Delhi Palam.

El modelo es extremadamente compacto: 985.853 parámetros, lo que lo sitúa en la categoría de modelos ligeros orientados a despliegue en entornos con recursos limitados. Se distribuye como un único fichero PyTorch de aproximadamente 4 MB con pesos, configuración de entrenamiento, metadatos y registros de resultados embebidos en el checkpoint. La versión v0.9 live representa el primer lanzamiento con pronósticos en tiempo real para India, y su relevancia radica en la combinación de tamaño reducido, licencia permisiva Apache-2.0 y un pipeline especializado en un dominio de alto impacto como la monitorización de la calidad del aire.

El modelo se publicó el 17 de noviembre de 2026 tras un entrenamiento realizado el 9 de noviembre de 2026 en Kaggle (ejecución pwm-v09-live), y su arquitectura concreta no está documentada en la model card, remitiendo al repositorio de GitHub del proyecto y al paper asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el código de arquitectura está en el repositorio de GitHub; la configuración se guarda en `ck['cfg']`) |
| Parametros totales | 985.853 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch checkpoint (`.pt`, `torch.load` con state dict) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo; únicamente indica que el código de arquitectura reside en el repositorio de GitHub de Paradox World Model y que la configuración de entrenamiento se almacena dentro del propio fichero de checkpoint bajo la clave `ck['cfg']`. El pipeline declarado es `time-series-forecasting` con etiquetas de pronóstico espacio-temporal y calidad del aire, lo que sugiere un modelo diseñado para series multivariantes con estructura espacial entre estaciones.

Los datos de entrenamiento provienen de tres fuentes: meteorología de las 25 estaciones CPCB/DPCC de Delhi, estaciones sinópticas WMO en India a través de NOAA ISD, y partes METAR de seis aeropuertos indios, incluido Delhi Palam. No se especifica el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO, algo esperable en un modelo de forecasting y no de lenguaje. Los datos de entrenamiento no se distribuyen con el modelo; sus fuentes y términos se documentan en el fichero DATA_SOURCES.md del repositorio. El entrenamiento se realizó el 9 de noviembre de 2026 en Kaggle bajo el nombre de ejecución pwm-v09-live, y el modelo se publicó el 17 de noviembre de 2026.

## Capacidades

- Pronóstico espacio-temporal a 24 horas en tiempo real para estaciones de calidad del aire y meteorología en India.
- Predicción multivariante sobre series procedentes de estaciones CPCB/DPCC, estaciones sinópticas WMO y partes METAR de aeropuertos.
- Integración con datos meteorológicos y de calidad del aire de fuentes públicas (NOAA ISD, METAR).
- Checkpoint autocontenido con metadatos, configuración de entrenamiento y registros de resultados, lo que facilita la trazabilidad y la reproducibilidad.
- Carga directa mediante `torch.load` y `huggingface_hub.hf_hub_download`.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes, coherentes con su naturaleza de modelo de forecasting.

## Casos de uso

- Monitorización de calidad del aire en Delhi: el modelo genera pronósticos a 24 horas para las 25 estaciones CPCB/DPCC, permitiendo a autoridades ambientales anticipar episodios de contaminación y activar protocolos de alerta con un día de antelación.
- Predicción meteorológica de corto plazo en India: usando estaciones sinópticas WMO (NOAA ISD), el modelo puede alimentar paneles operativos de temperatura, viento y humedad para regiones con cobertura limitada de modelos numéricos.
- Aviación y operaciones aeroportuarias: los pronósticos derivados de partes METAR de seis aeropuertos indios, incluido Delhi Palam, permiten anticipar condiciones de visibilidad y viento relevantes para despegues y aterrizajes.
- Sistemas de alerta temprana para salud pública: al pronosticar concentraciones de contaminantes con 24 horas de antelación, el modelo sirve de base para avisos a población sensible (asma, EPOC) en zonas urbanas indias.
- Investigación en modelos del mundo (world models): al ser parte de la serie Paradox World Model, el checkpoint permite reproducir experimentos y comparar variantes (PWM-X, PWM-W v1.0) en condiciones controladas.
- Despliegue en entornos con recursos limitados: con menos de un millón de parámetros y un fichero de 4 MB, el modelo puede ejecutarse en CPU en dispositivos edge o en servidores modestos, algo inviable con modelos de forecasting basados en transformers grandes.
- Integración en pipelines de datos abiertos: su licencia Apache-2.0 y su formato PyTorch estándar facilitan incorporarlo a cuadros de mando y sistemas de ingestión que ya consuman datos de CPCB, NOAA ISD o METAR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente "live track (see paper-weather v0.9)" como referencia al resultado registrado, sin cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (985.853 parámetros, aproximadamente 4 MB de pesos); en la práctica cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se requieren GPU dedicadas; el modelo puede ejecutarse en CPU. Cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es más que suficiente.
- Cabe en GPU consumer: sí, en cualquier modelo actual y en la mayoría de sistemas embebidos.
- Opciones de despliegue: carga directa con PyTorch (`torch.load`) y `huggingface_hub`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de forecasting de este tamaño.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La serie Paradox World Model incluye variantes hermanas (PWM-X v0.9, PWM-W v1.0), pero no se han facilitado sus especificaciones para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PWM-W v0.9 live | 985.853 | no disponible | Forecasting espacio-temporal (calidad del aire, India) | Apache-2.0 | Hugging Face |
| PWM-X v0.9 (CPCB) | no disponible | no disponible | Forecasting (CPCB) | no disponible | Hugging Face |
| PWM-W v1.0 (METAR) | no disponible | no disponible | Forecasting (METAR) | no disponible | Hugging Face |

## Limitaciones y advertencias

- Cobertura geográfica restringida: el modelo está entrenado específicamente con datos de India (estaciones CPCB/DPCC de Delhi, WMO India y seis aeropuertos indios); su uso fuera de ese ámbito no está validado.
- Horizonte limitado: los pronósticos son a 24 horas; no se documenta soporte para horizontes más largos.
- Ausencia de benchmarks públicos: no hay métricas de error (MAE, RMSE) publicadas en la información disponible, lo que dificulta evaluar su precisión frente a alternativas.
- Documentación incompleta: la arquitectura, la longitud de contexto y los tipos de cuantización no están descritos en la model card y requieren consultar el repositorio de GitHub y el paper asociado.
- Riesgo de alucinación en sentido amplio: al ser un modelo de forecasting, los riesgos se traducen en predicciones sesgadas o mal calibradas si los datos de entrada difieren de la distribución de entrenamiento (por ejemplo, estaciones nuevas o condiciones meteorológicas extremas).
- Dependencia de fuentes externas: la calidad de las predicciones depende de la disponibilidad y actualización de CPCB/DPCC, NOAA ISD y METAR; una interrupción en esas fuentes degrada el servicio.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los datos de entrenamiento no se distribuyen y sus términos se documentan en DATA_SOURCES.md, por lo que conviene revisarlos antes de un despliegue comercial.
- Advertencia de producción: el estado del modelo figura como "see paper"; no hay evidencia en la información disponible de validación operativa sostenida.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/pwm-w-live-v0.9
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Rama delhi-v0.8 / README: https://github.com/paradoxailab/paradox-world-model/blob/delhi-v0.8/README.md
- Índice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citación: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Modelo anterior (PWM-X v0.9): https://huggingface.co/PARADOXAIlabs/pwm-x-cpcb
- Modelo siguiente (PWM-W v1.0): https://huggingface.co/PARADOXAIlabs/pwm-w-v1.0-metar
- Serie completa: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio del autor: https://paradoxailab.com
