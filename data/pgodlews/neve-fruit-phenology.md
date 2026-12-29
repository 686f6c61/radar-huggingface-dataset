# pgodlews/neve-fruit-phenology

## Resumen
FruitPhenoNet es un conjunto de modelos neuronales ligeros desarrollado por Piotr Godlewski dentro del proyecto Névé Agro, diseñado para estimar la fecha de floración de manzanos y perales (primera flor y plena floración) a partir de series diarias de temperaturas mínimas y máximas. El modelo aprende la relación entre el frío invernal acumulado (chilling) y el calor primaveral (forcing) y la fenología observada, combinando registros del servicio meteorológico alemán (DWD) y del suizo (MeteoSwiss) con temperaturas de reanálisis ERA5-Land ajustadas por altitud.

La relevancia actual reside en que ofrece una alternativa neuronal a los clásicos modelos de grados-día, con dos ensembles de cinco miembros cada uno que cubren escenarios de datos completos desde enero o con ausencia de enero y febrero (inicio en marzo). El repositorio publicado expone únicamente la función de floración y la verificación de pesos, con inferencia offline en CPU sobre Python 3.11+.

El modelo no es un LLM: no genera texto ni código, no soporta tool calling ni capacidades multilingües. Es un modelo predictivo de series temporales climáticas orientado a investigación medioambiental y agronómica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ensemble neuronal (FruitPhenoNet); tipo exacto de red no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | Serie de hasta 211 días de temperaturas diarias desde el 1 de enero |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (entrada numérica, sin texto) |
| Licencia | CC BY 4.0 para pesos, escaladores y resultados; MIT para código y documentación |
| Formato de pesos | SafeTensors (2 ensembles de 5 miembros cada uno) |

## Arquitectura y entrenamiento
FruitPhenoNet se distribuye como dos ensembles de cinco miembros cada uno: `fruit_pheno_pooled_de_ch` (historial completo de temperaturas desde enero) y `fruit_pheno_marstart_de_ch` (para secuencias en las que faltan enero y febrero). El entrenamiento empareja observaciones fenológicas de DWD (Alemania) y MeteoSwiss (Suiza) con temperaturas diarias de ERA5-Land ajustadas por elevación. El ajuste utilizó registros hasta 2008 y la validación cubrió 2009–2010.

El modelo de enero incluye secuencias suizas sin invierno, ponderadas por un factor de tres. El modelo de marzo enmascara el invierno en ambas redes y pondera las muestras suizas por un factor de cinco. La entrada consiste en temperaturas mínimas y máximas en grados Celsius desde el 1 de enero (hasta 211 días); en el modo `march_start=True` se deben suministrar 59 o 60 NaN iniciales correspondientes a enero y febrero. La salida es una curva de probabilidad acumulada por día, de la que se deriva la fecha mediana cuando la curva alcanza 0,5.

## Capacidades
- Predicción de la fecha de primera flor (fase 5) y de plena floración (fase 6) para manzano y peral.
- Generación de curvas de probabilidad acumulada diarias a partir de series de temperatura mínima y máxima.
- Manejo de series incompletas con inicio en marzo mediante enmascaramiento de los dos primeros meses.
- Inferencia en CPU sin dependencias de red una vez instalado el paquete.
- Verificación de integridad de pesos mediante la función `verify_weights`.
- No soporta generación de texto, razonamiento, código, visión, audio, tool calling ni agentes.

## Casos de uso
- Planificación de polinización en explotaciones manzaneras: el modelo estima la fecha mediana de primera flor a partir de las temperaturas diarias de la campaña, permitiendo coordinar la colocación de colmenas con antelación.
- Monitorización fenológica en investigación climática: la curva de probabilidad acumulada permite comparar la evolución de la floración entre años y localidades con series de reanálisis ERA5-Land.
- Evaluación retrospectiva de impacto del cambio climático: con series históricas de temperatura se pueden reconstruir fechas de floración pasadas y analizar desplazamientos temporales en manzano y peral.
- Estudios de adaptación local: el modelo permite cuantificar cuánto aporta el historial fenológico local frente a una línea base de grados-día, útil en trabajos comparativos entre regiones alemanas y suizas.
- Análisis de escenarios con datos incompletos: el modo de inicio en marzo permite trabajar con estaciones o series que no registraron temperaturas invernales, ampliando la cobertura geográfica del análisis.
- Docencia y prototipado agronómico: el ejemplo `demo.py` con datos sintéticos permite reproducir el flujo completo de inferencia en un entorno virtual sin GPU.
- Integración en pipelines de investigación: al exponer la función `flowering` con entradas NumPy, puede integrarse en scripts de análisis o notebooks para procesar lotes de series de temperatura.

## Benchmarks y rendimiento
Evaluación con fechas de fase alemanas con adaptación local histórica, 2020–25. La evaluación pareada cubrió 559 años-sitio de manzano y 359 de peral.

| Error absoluto medio (días) | Línea base de calor | Neuronal + historial local |
|---|---:|---:|
| Manzano · primera flor | 4,707 | 3,441 |
| Peral · floración al 50 % | 4,922 | 3,265 |

Advertencia: las barras corresponden al estudio con adaptación local y no miden el rendimiento en huertos nuevos sin historial local. La función de inferencia publicada no aplica corrección local. En una comparación separada con manzano suizo (primera flor), el modelo neuronal obtuvo 5,65 días frente a 5,07 de la línea base de calor: las ganancias no se transfirieron de forma consistente.

## Requisitos de hardware
- VRAM estimada: no disponible; la inferencia está diseñada para ejecutarse en CPU.
- GPU recomendadas: no disponibles; el autor indica explícitamente inferencia en CPU.
- Cabe en GPU consumer: sí, aunque no es necesario; el modelo está pensado para CPU.
- Opciones de despliegue: instalación del snapshot de Hugging Face con `huggingface_hub` y ejecución de `demo.py`; paquete Python `neve_agro` con función `flowering` y `verify_weights`; inferencia offline tras la instalación. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el repositorio incluye un fichero `benchmarks/timing.csv` con datos de tiempos, pero no se han reproducido en esta ficha.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la información proporcionada. La única referencia disponible es la línea base de calor (heat baseline) empleada en la evaluación del propio autor, con errores de 4,707 y 4,922 días en manzano y peral respectivamente, frente a 3,441 y 3,265 del modelo neuronal con adaptación local.

| Modelo | Parámetros | Contexto | Rendimiento (MAE, días) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FruitPhenoNet (enero) | no disponible | hasta 211 días | 3,441 (manzano, primera flor, con adaptación local) | CC BY 4.0 / MIT | Hugging Face + GitHub |
| FruitPhenoNet (marzo) | no disponible | hasta 211 días con enero-febrero enmascarados | no disponible | CC BY 4.0 / MIT | Hugging Face + GitHub |
| Línea base de calor | no aplica | no aplica | 4,707 (manzano) / 4,922 (peral) | no disponible | Referencia interna del estudio |

## Limitaciones y advertencias
- El modelo no mide daños por helada, temperatura tisular, duración de heladas ni pérdida de cosecha; no emite recomendaciones operativas de protección de cultivos.
- Las fechas de fase dependen del cultivar, del manejo agronómico y de los protocolos de observación, factores no modelados explícitamente.
- La evaluación favorable (3,441 y 3,265 días) corresponde a un estudio con adaptación local histórica; la función de inferencia publicada no aplica esa corrección local.
- En la comparación suiza de primera flor en manzano el modelo neuronal fue peor que la línea base (5,65 frente a 5,07 días), lo que indica que las ganancias no se transfieren de forma consistente entre regiones.
- El reanálisis ERA5-Land puede llegar con retraso respecto a decisiones en tiempo real, por lo que la utilidad operativa inmediata está limitada.
- Si la curva de probabilidad acumulada no alcanza 0,5, la fecha mediana queda sin resolver y debe tratarse como tal.
- Sesgos conocidos: no disponibles explícitamente; la dependencia de datos DWD y MeteoSwiss y de la ponderación de muestras suizas sugiere un sesgo hacia esas regiones.
- Restricciones de licencia: pesos, escaladores y resultados agregados bajo CC BY 4.0 con obligación de atribución y mención de modificaciones; código y documentación bajo MIT; deben conservarse los créditos y términos de los proveedores de datos, y la release excluye observaciones y mapas originales.
- Uso previsto: experimentos retrospectivos de investigación medioambiental; es necesario comprobar cobertura local, calendario y disponibilidad de sensores antes de una evaluación de campo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/pgodlews/neve-fruit-phenology
- Repositorio GitHub (etiqueta v0.2.0): https://github.com/pgodlews/neve-agro/tree/v0.2.0
- Release y wheel de Python: https://github.com/pgodlews/neve-agro/releases/tag/v0.2.0
- Colección Névé Agro: https://huggingface.co/collections/pgodlews/neve-agro-6b340e627aeb7c5d8bb126fa
- Créditos de fuentes de datos: https://huggingface.co/pgodlews/neve-fruit-phenology/blob/v0.2.0/DATA_SOURCES.md
- Unidades, fechas y campos de entrada: https://huggingface.co/pgodlews/neve-fruit-phenology/blob/v0.2.0/docs/INPUTS.md
- Hashes SHA-256 de los pesos: https://huggingface.co/pgodlews/neve-fruit-phenology/blob/v0.2.0/neve_agro/weights/sha256.json
- Métodos de evaluación y resultados negativos: https://github.com/pgodlews/neve-agro/blob/v0.2.0/benchmarks/README.md
- Tabla de fechas: https://huggingface.co/pgodlews/neve-fruit-phenology/blob/v0.2.0/benchmarks/dates.csv
- Tabla joint: https://huggingface.co/pgodlews/neve-fruit-phenology/blob/v0.2.0/benchmarks/joint.csv
- Tabla de ventanas: https://huggingface.co/pgodlews/neve-fruit-phenology/blob/v0.2.0/benchmarks/windows.csv
- Tabla de tiempos: https://huggingface.co/pgodlews/neve-fruit-phenology/blob/v0.2.0/benchmarks/timing.csv
- Licencia: https://huggingface.co/pgodlews/neve-fruit-phenology/blob/v0.2.0/LICENSE
- NOTICE: https://huggingface.co/pgodlews/neve-fruit-phenology/blob/v0.2.0/NOTICE
- Cita: https://huggingface.co/pgodlews/neve-fruit-phenology/blob/v0.2.0/CITATION.cff
