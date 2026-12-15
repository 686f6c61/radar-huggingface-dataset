# paradoxailab/pwm-x-cpcb

## Resumen

PWM-X (v0.9) es un modelo de predicción de series temporales espaciotemporales desarrollado por ParadoxAI Lab (Aditya Kumar y Anupam Singh) dentro de su serie Paradox World Model, concretamente la familia PWM-W. Se trata del modelo número 29 de la serie y el 28 de los 56 publicados (con numeración de serie 01–59). Su tarea concreta es el pronóstico de las próximas 24 horas de temperatura, humedad y viento a partir de datos meteorológicos de estaciones indias.

El modelo tiene 1.260.997 parámetros, lo que lo sitúa en la categoría de modelos ultraligeros, y se distribuye como un único checkpoint de PyTorch de aproximadamente 5,6 MB. Se entrenó el 9 de noviembre de 2026 y se publicó el 17 de noviembre de 2026 bajo licencia Apache-2.0. Su relevancia radica en el estudio de umbral de datos que documenta: según el autor, hacen falta unos 24 meses de historial local para dejar de perder frente a TimesFM y Chronos, y unos 48 meses para superarlos.

El modelo es de red cruzada (cross-network) y combina datos de estaciones CPCB/DPCC de Delhi (25 estaciones), estaciones sinópticas WMO de India (NOAA ISD) y partes METAR de seis aeropuertos indios, incluido Delhi Palam. No es un modelo de lenguaje: no procesa texto ni dispone de ventana de contexto en el sentido habitual de los LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de series temporales espaciotemporales; el código de arquitectura está en el repositorio de GitHub del autor) |
| Parametros totales | 1.260.997 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (horizonte de predicción de 24 horas; no aplica ventana de contexto de LLM) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precisión nativa; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo numérico de series temporales, no multilingüe) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`, 5.589.589 bytes, SHA-256 `06708fe9c526bc40622eb5c49cc1cc5ef23e4a461af4d4aa6ddfe00486ad20b1`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de un modelo de red cruzada para pronóstico espaciotemporal y que el código de arquitectura de esta versión se encuentra en el repositorio de GitHub del autor. La configuración de entrenamiento está almacenada dentro del propio fichero de checkpoint (`ck['cfg']`). No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO, algo esperable dado que no es un modelo de lenguaje.

Los datos de entrenamiento provienen de tres fuentes: meteorología de estaciones CPCB/DPCC de Delhi (25 estaciones), estaciones sinópticas WMO de India vía NOAA ISD, y partes METAR de seis aeropuertos indios, incluido Delhi Palam. El autor documenta un estudio de umbral de datos: con aproximadamente 24 meses de historial local el modelo deja de perder frente a TimesFM y Chronos, y con unos 48 meses los supera. Los datos de entrenamiento no se incluyen en el repositorio; sus fuentes y términos están en el fichero `DATA_SOURCES.md` del repositorio de GitHub.

## Capacidades

- Pronóstico de las próximas 24 horas de temperatura, humedad y viento.
- Modelado espaciotemporal con red cruzada, combinando múltiples redes de estaciones meteorológicas.
- Predicción de series temporales sobre datos meteorológicos de India (estaciones CPCB/DPCC, WMO y METAR).
- No dispone de generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (es un modelo numérico).
- No dispone de modo de razonamiento ni etiquetas think.
- No dispone de capacidades de audio.

## Casos de uso

- Pronóstico meteorológico operativo a corto plazo en India: el modelo predice las próximas 24 horas de temperatura, humedad y viento a partir de observaciones de estaciones CPCB/DPCC, WMO y METAR, lo que permite alimentar paneles de predicción local con un checkpoint de apenas 5,6 MB.
- Monitorización de calidad del aire y meteorología urbana en Delhi: al integrar 25 estaciones CPCB/DPCC y datos del aeropuerto de Delhi Palam, puede usarse para anticipar condiciones meteorológicas que afectan a la dispersión de contaminantes en la región.
- Aviación y operaciones aeroportuarias: los partes METAR de seis aeropuertos indios permiten pronosticar viento y humedad en el entorno aeroportuario, útiles para planificación de operaciones a corto plazo.
- Investigación en modelos de series temporales: el estudio de umbral de datos (24 meses para igualar, 48 para superar a TimesFM/Chronos) lo convierte en una referencia reproducible para estudiar cuánto historial local necesita un modelo pequeño frente a modelos fundacionales de series temporales.
- Despliegue en dispositivos con recursos limitados: con 1,26 millones de parámetros y un fichero de 5,6 MB, es viable ejecutarlo en CPU o en entornos embebidos para predicción meteorológica local sin infraestructura de GPU.
- Evaluación comparativa de modelos de pronóstico: sirve como línea base ligera frente a TimesFM y Chronos en tareas de pronóstico meteorológico regional, especialmente en escenarios con historial local limitado.
- Integración en pipelines de datos meteorológicos: al cargarse como state dict de PyTorch, puede insertarse en flujos de ingesta de datos de estaciones indias para generar pronósticos automatizados a 24 horas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento documentado es cualitativo: el estudio de umbral de datos indica que con unos 24 meses de historial local el modelo deja de perder frente a TimesFM y Chronos, y con unos 48 meses los supera. No se proporcionan métricas numéricas (MAE, RMSE, etc.) ni tablas comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; con 1.260.997 parámetros y un checkpoint de 5,6 MB, el modelo cabe holgadamente en CPU y en cualquier GPU consumer.
- GPU recomendadas: no se requieren GPU dedicadas; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente, y la inferencia en CPU es viable.
- Cabe en consumer GPU: sí, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` sobre el checkpoint descargado con `huggingface_hub`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PWM-X v0.9 (este modelo) | 1.260.997 | Pronóstico a 24 h | Iguala a TimesFM/Chronos con ~24 meses de historial local; los supera con ~48 meses (según el autor) | Apache-2.0 | Hugging Face (checkpoint PyTorch) |
| TimesFM | no disponible | no disponible | Referencia comparativa citada por el autor | no disponible | no disponible |
| Chronos | no disponible | no disponible | Referencia comparativa citada por el autor | no disponible | no disponible |

No se dispone de datos detallados de parámetros, contexto, licencia ni disponibilidad de TimesFM y Chronos en la información proporcionada; solo se citan como referencias frente a las que el autor mide el umbral de datos.

## Limitaciones y advertencias

- Modelo altamente especializado: solo pronostica temperatura, humedad y viento a 24 horas en el contexto de estaciones indias; no es un modelo generalista.
- Dependencia de datos locales: según el propio autor, con menos de 24 meses de historial local el modelo pierde frente a TimesFM y Chronos, lo que limita su uso en regiones o estaciones con poco historial.
- Cobertura geográfica restringida a India (estaciones CPCB/DPCC de Delhi, WMO de India y seis aeropuertos indios); su validez fuera de ese ámbito no está documentada.
- Riesgo de alucinación en el sentido de predicciones poco fiables fuera de la distribución de entrenamiento; no se documentan métricas de error que permitan acotarlo.
- Los datos de entrenamiento no se incluyen en el repositorio; sus fuentes y términos están en `DATA_SOURCES.md`, por lo que la reproducibilidad completa depende de ese repositorio.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías; no se documentan restricciones adicionales.
- El estado del modelo figura como "reported" y la versión es v0.9, lo que sugiere que no es una versión final estable.
- El repositorio en Hugging Face figura con 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es de 0,0 GB, lo que puede indicar una publicación muy reciente o incompleta.
- No se documentan sesgos conocidos ni limitaciones idiomáticas (no aplica, al ser un modelo numérico).

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/pwm-x-cpcb
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- README de la rama delhi-v0.8: https://github.com/paradoxailab/paradox-world-model/blob/delhi-v0.8/README.md
- Índice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citación: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Modelo anterior (#28 PWM-W Weather v0.8): https://huggingface.co/PARADOXAIlabs/pwm-w-weather-v0.8-cpcb
- Modelo siguiente (#30 PWM-W v0.9 live): https://huggingface.co/PARADOXAIlabs/pwm-w-live-v0.9
- Todos los modelos de la serie: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio web: https://paradoxailab.com
