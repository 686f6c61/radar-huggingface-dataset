# paradoxailab/pwm-w-weather-v0.8-cpcb

## Resumen

PWM-W Weather v0.8 es un modelo de predicción meteorológica espacio-temporal desarrollado por ParadoxAI Lab dentro de su serie Paradox World Model (modelo número 27 de 56 publicados). Su tarea concreta es predecir las próximas 24 horas de temperatura, humedad y viento a partir de observaciones de estaciones meteorológicas, con foco en la India: estaciones del CPCB/DPCC en Delhi (25 estaciones) y estaciones sinópticas WMO del resto del país procedentes de NOAA ISD.

Con apenas 985.853 parámetros, el modelo se posiciona como una alternativa ligera y entrenable en hardware modesto frente a los grandes modelos fundacionales de predicción meteorológica. En su validación registrada obtiene 0,4678, descrito por los autores como 6,4 sigma mejor que la línea base P0, aunque el viento sigue por detrás de los modelos de referencia.

La versión v0.8 introduce un codificador de 14 días y promediado de pesos (weight averaging) respecto a la v0.6 anterior. Se distribuye bajo licencia Apache 2.0 en formato PyTorch, con el código de arquitectura en un repositorio de GitHub separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (codigo en repositorio GitHub del autor; configuracion en `ck['cfg']`) |
| Parametros totales | 985.853 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (codificador de 14 dias segun la model card) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch float, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no aplica (modelo de series temporales, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch checkpoint (`.pt`, 4.172.677 bytes) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo; indica únicamente que el código está en el repositorio de GitHub `paradoxailab/paradox-world-model` (rama `delhi-v0.8`) y que la configuración de entrenamiento se almacena en el propio checkpoint bajo la clave `cfg`. El modelo cuenta con 985.853 parámetros y un codificador con ventana de 14 días, según el apartado de cambios de la versión.

Los datos de entrenamiento son meteorología de estaciones CPCB/DPCC de Delhi (25 estaciones) y estaciones sinópticas WMO de la India procedentes de NOAA ISD. Los datos no se distribuyen con el modelo; sus fuentes y términos están en `DATA_SOURCES.md` del repositorio. El entrenamiento se realizó el 8 de noviembre de 2026 en un kernel de Kaggle (`pwm-weather-v08-cpcb`). No se documenta el número de tokens ni la composición exacta del dataset, ni si hubo técnicas de ajuste como RLHF o DPO (no aplicables a este tipo de modelo). La innovación principal de esta versión es el promediado de pesos junto al codificador de 14 días.

## Capacidades

- Predicción de series temporales meteorológicas: próximas 24 horas de temperatura, humedad y viento.
- Modelado espacio-temporal sobre redes de estaciones (25 estaciones CPCB/DPCC en Delhi y estaciones WMO en India).
- Ventana de entrada ampliada a 14 días mediante codificador.
- Inferencia en CPU o GPU con PyTorch (`torch.load` con `map_location="cpu"`).
- Metadatos y resultados de entrenamiento embebidos en el checkpoint (`meta`, `weights`, `results`, `cfg`).
- No soporta generación de texto, código, visión, tool calling ni capacidades de agente: es un modelo numérico de pronóstico, no un modelo de lenguaje.

## Casos de uso

- Pronóstico operativo local en Delhi: el modelo predice temperatura, humedad y viento a 24 horas usando las 25 estaciones CPCB/DPCC, útil para sistemas de alerta temprana de calidad del aire y confort térmico en la ciudad.
- Relleno de huecos en series de estaciones: al trabajar sobre redes de estaciones, puede usarse para imputar observaciones faltantes en estaciones WMO o CPCB con datos de estaciones vecinas.
- Integración en pipelines de investigación meteorológica: su tamaño (menos de 1 millón de parámetros) permite entrenarlo y evaluarlo en Kaggle o en una GPU de consumo, lo que facilita experimentación académica reproducible.
- Línea base para comparación de modelos fundacionales: los autores lo posicionan frente a modelos fundacionales de predicción meteorológica, por lo que sirve como referencia ligera en estudios comparativos.
- Sistemas de decisión agrícola en la India: pronósticos de humedad y temperatura a 24 horas para planificación de riego o protección de cultivos en zonas con estaciones WMO cercanas.
- Prototipado de gemelos digitales meteorológicos: al ser un "world model" con código abierto y checkpoint pequeño, encaja en prototipos de simulación espacio-temporal de bajo coste.
- Evaluación de metodologías de promediado de pesos: la v0.8 documenta weight averaging como cambio principal, por lo que es un caso de estudio reproducible para técnicas de ensamblado de pesos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validacion (v0.8) | 0,4678 |
| Comparacion con linea base P0 | 6,4 sigma mejor |
| Comparacion con modelos fundacionales | tres perdidas convertidas en empates; el viento sigue por detras |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; estos no aplican a un modelo de series temporales. La unica metrica reportada es la validacion interna de 0,4678 registrada por los autores.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint pesa 4,17 MB en disco y el modelo tiene 985.853 parámetros, por lo que cabe holgadamente en cualquier GPU y en CPU.
- GPU recomendadas: no se requieren GPU dedicadas; cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU es suficiente. El entrenamiento se realizó en Kaggle, lo que sugiere que una GPU de consumo o la GPU gratuita de Kaggle basta.
- Cabe en consumer GPU: sí, en cualquier modelo actual y en hardware embebido.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` + `hf_hub_download`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PWM-W Weather v0.8 | 985.853 | Codificador de 14 dias | Validacion 0,4678 | Apache 2.0 | Hugging Face + GitHub |
| PWM-W Weather v0.6 (#26) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| PWM-X v0.9 (#29) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Modelos fundacionales de prediccion meteorologica | no disponible | no disponible | El viento sigue por detras segun los autores | no disponible | no disponible |

La comparativa se limita a los modelos de la propia serie Paradox World Model, ya que la información proporcionada no incluye datos de modelos externos comparables (por ejemplo, GraphCast, Pangu-Weather o FourCastNet). Los autores mencionan comparaciones con "modelos fundacionales" sin nombrarlos ni dar cifras concretas.

## Limitaciones y advertencias

- El viento sigue por detrás de los modelos de referencia según la propia model card; no es fiable como única fuente para predicción de viento.
- Cobertura geográfica restringida a la India: 25 estaciones CPCB/DPCC en Delhi y estaciones WMO de NOAA ISD; no hay evidencia de generalización fuera de esa región.
- La arquitectura no está documentada en la model card; depende del repositorio de GitHub para reproducir la inferencia.
- Los datos de entrenamiento no se distribuyen; la reproducibilidad completa depende de las fuentes externas (CPCB/DPCC y NOAA ISD) y sus términos.
- Metodología de evaluación interna (validación 0,4678, sigma frente a P0) sin definición pública de la métrica ni del conjunto de validación en la información disponible.
- Modelo con 0 descargas y 0 likes en Hugging Face en el momento de la consulta: sin validación comunitaria independiente.
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo numérico de pronóstico no debe usarse como sistema de alerta crítica sin validación adicional.
- No es un modelo de lenguaje: no soporta texto, código, tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/pwm-w-weather-v0.8-cpcb
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- README de la rama delhi-v0.8: https://github.com/paradoxailab/paradox-world-model/blob/delhi-v0.8/README.md
- Índice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citación: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Versión anterior (#26 PWM-W Weather v0.6): https://huggingface.co/PARADOXAIlabs/pwm-w-weather-v0.6-cpcb
- Versión siguiente (#29 PWM-X v0.9): https://huggingface.co/PARADOXAIlabs/pwm-x-cpcb
- Todos los modelos de la serie: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio del autor: https://paradoxailab.com
