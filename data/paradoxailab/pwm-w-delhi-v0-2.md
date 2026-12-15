# paradoxailab/pwm-w-delhi-v0.2

## Resumen

PWM-W Delhi v0.2 es un modelo de predicción de series temporales desarrollado por ParadoxAI Lab (Aditya Kumar y Anupam Singh) dentro de su serie Paradox World Model, concretamente la entrega número 20 de 56 modelos publicados. El modelo resuelve la predicción de las próximas 24 horas de concentración de PM2.5 en Delhi, operando en modo híbrido: corrige las salidas de modelos fundacionales de series temporales (Chronos-2 y TimesFM 2.5) utilizando la estructura de grafo de las estaciones de monitorización de calidad del aire.

Con 1.060.076 parámetros, es un modelo muy compacto (el checkpoint pesa aproximadamente 4,3 MB) entrenado con datos de 39 estaciones de la red CPCB de Delhi obtenidos de OpenCity y con predicciones meteorológicas día-antes de Open-Meteo. Su relevancia radica en que aborda un problema de salud pública crítico —la contaminación atmosférica en Delhi— con un enfoque de corrección residual sobre modelos fundacionales, lo que permite aprovechar el conocimiento de esos modelos sin necesidad de entrenar desde cero.

La versión 0.2 introduce contexto largo (72 horas más 14 medias diarias), predicción meteorológica con un día de antelación y el esquema híbrido sobre modelos fundacionales. El modelo se publica bajo licencia Apache-2.0 y está disponible en Hugging Face con formato de pesos PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de corrección híbrido sobre modelos fundacionales de series temporales, con estructura de grafo de estaciones) |
| Parametros totales | 1.060.076 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 72 horas de contexto histórico más 14 medias diarias; horizonte de predicción de 24 horas |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`, checkpoint de 4.315.138 bytes) |

## Arquitectura y entrenamiento

La arquitectura concreta no está detallada en la información disponible. El modelo opera como un corrector híbrido: recibe las predicciones de modelos fundacionales externos (Chronos-2 y TimesFM 2.5) y las ajusta utilizando la topología de grafo de las 39 estaciones de monitorización de calidad del aire de Delhi. Esta aproximación de corrección residual permite combinar el conocimiento general de los modelos fundacionales con la estructura espacial específica de la red de sensores.

Los datos de entrenamiento provienen de los informes horarios de calidad del aire de Delhi de OpenCity (red CPCB, 39 estaciones continuas) y de predicciones meteorológicas día-antes de Open-Meteo. El entrenamiento se realizó el 6 de noviembre de 2026 en el entorno de Kaggle `pwm-delhi-v02-pm25`, y el modelo se publicó el 17 de noviembre de 2026. La configuración de entrenamiento está almacenada en el propio checkpoint (`ck['cfg']`). No se dispone de información sobre el número total de tokens, la composición detallada del dataset ni sobre el uso de técnicas como RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Predicción de series temporales: genera las próximas 24 horas de concentración de PM2.5 para la red de estaciones de Delhi.
- Modelado espaciotemporal: incorpora la estructura de grafo de las 39 estaciones para propagar información entre ubicaciones.
- Corrección híbrida: ajusta las predicciones de Chronos-2 y TimesFM 2.5, no sustituye a esos modelos.
- Contexto extendido: ventana de 72 horas de observaciones horarias más 14 medias diarias.
- Integración meteorológica: consume predicciones meteorológicas día-antes de Open-Meteo como variable exógena.
- Horizonte de predicción: 24 horas hacia adelante.
- No dispone de capacidades de generación de texto, código, visión, tool calling, agentes ni multilingües, al no ser un modelo lingüístico.

## Casos de uso

- Gestión de calidad del aire urbano: el modelo predice los niveles de PM2.5 en Delhi con 24 horas de antelación, lo que permite a las autoridades activar protocolos de alerta sanitaria y restricciones de tráfico antes de que se produzcan episodios de contaminación aguda.
- Sistemas de alerta temprana para salud pública: integrado en paneles de vigilancia, el modelo puede disparar avisos cuando la predicción supera umbrales críticos de PM2.5, ayudando a hospitales y residencias a prepararse para picos de afecciones respiratorias.
- Planificación de actividad al aire libre: aplicaciones ciudadanas pueden usar las predicciones para recomendar ventanas horarias seguras para deporte o desplazamientos, aprovechando el horizonte de 24 horas y el contexto de 72 horas.
- Investigación en modelado espaciotemporal: el enfoque de corrección residual sobre modelos fundacionales con grafo de estaciones sirve como referencia metodológica para otros problemas de contaminación o meteorología con redes de sensores.
- Verificación y calibración de modelos fundacionales: al actuar como corrector de Chronos-2 y TimesFM 2.5, el modelo permite cuantificar el sesgo de esos modelos fundacionales en un dominio concreto y evaluar cuánto aporta la información espacial.
- Optimización de redes de monitorización: al modelar las relaciones entre las 39 estaciones, el modelo puede informar sobre qué sensores son más informativos y ayudar a priorizar el mantenimiento o la expansión de la red CPCB.
- Integración en pipelines de datos meteorológicos y ambientales: su tamaño reducido (1,06 M de parámetros, checkpoint de 4,3 MB) permite desplegarlo en entornos con recursos limitados dentro de sistemas de ingestión y predicción operativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los resultados están registrados en la rama `delhi-v0.2` del repositorio de GitHub y en el propio checkpoint (`ck['results']`), pero no se reproducen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 1.060.076 parámetros en precisión completa el modelo ocupa unos pocos megabytes, por lo que la VRAM está dominada por el contexto y las estructuras auxiliares.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere GPU de datacenter.
- Cabe en GPU consumer: sí, en cualquier GPU consumer (incluso integradas) y también en CPU.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` con `weights_only=False`) e integración en pipelines Python personalizados. No se mencionan soportes específicos para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PWM-W Delhi v0.2 | 1.060.076 | 72 h + 14 medias diarias | Predicción PM2.5 24 h (híbrido) | Apache-2.0 | Hugging Face |
| PWM-W Delhi v0.1 | No disponible | No disponible | Predicción PM2.5 Delhi | Apache-2.0 | Hugging Face |
| Chronos-2 | No disponible | No disponible | Series temporales generales | No disponible | Modelo fundacional externo |
| TimesFM 2.5 | No disponible | No disponible | Series temporales generales | No disponible | Modelo fundacional externo |

La comparación directa con Chronos-2 y TimesFM 2.5 no es equivalente en tarea: esos modelos son fundacionales de propósito general, mientras que PWM-W Delhi v0.2 es un corrector específico para PM2.5 en Delhi que depende de ellos. La única alternativa directamente comparable dentro de la información disponible es PWM-W Delhi v0.1, la versión anterior de la misma serie.

## Limitaciones y advertencias

- Dependencia de modelos externos: el esquema híbrido requiere las salidas de Chronos-2 y TimesFM 2.5, que no se incluyen en el repositorio; sin ellos el modelo no opera según lo previsto.
- Ámbito geográfico restringido: entrenado exclusivamente con datos de Delhi y su red CPCB de 39 estaciones; no se garantiza su validez fuera de esa ciudad.
- Horizonte limitado: solo predice 24 horas hacia adelante.
- Tamaño de muestra reducido: 1,06 M de parámetros y un único checkpoint; no se han publicado métricas de validación en la información disponible.
- Riesgo de alucinación numérica: como todo modelo de predicción, puede producir valores plausibles pero incorrectos, especialmente en episodios extremos poco representados en entrenamiento.
- Ausencia de benchmarks públicos en la información disponible: no es posible verificar el rendimiento declarado sin consultar la rama del repositorio.
- Datos de entrenamiento no incluidos: los datos fuente y sus términos están en `DATA_SOURCES.md`, pero no se distribuyen con el modelo.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar los términos de las fuentes de datos (CPCB, OpenCity, Open-Meteo) para despliegues en producción.
- Sin soporte multilingüe ni de texto: no es un modelo de lenguaje; no debe usarse para tareas de generación o comprensión de texto.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/pwm-w-delhi-v0.2
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Rama del modelo (registro y resultados): https://github.com/paradoxailab/paradox-world-model/blob/delhi-v0.2/README.md
- Índice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citación: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Versión anterior (v0.1): https://huggingface.co/PARADOXAIlabs/pwm-w-delhi-v0.1
- Versión siguiente (Weather v0.3): https://huggingface.co/PARADOXAIlabs/pwm-w-weather-v0.3-cpcb
- Serie completa: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio web: https://paradoxailab.com
