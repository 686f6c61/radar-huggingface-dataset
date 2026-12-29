# pgodlews/neve-european-frost

## Resumen

Neve European Frost es un paquete de cuatro ensambles de redes neuronales denominados PhysicsGuidedFrostNet, publicados por el usuario pgodlews dentro del proyecto Neve Agro. El modelo estima la temperatura mínima nocturna a 2 metros y la probabilidad de temperatura estrictamente bajo cero en seis lecturas horarias (01 a 06 UTC) para estaciones meteorológicas europeas, con el objetivo de estudiar la transferencia de modelos de helada entre redes de estaciones de Alemania, Suiza, Inglaterra, Austria, Francia y Tirol del Sur.

Cada variante es un ensamble de tres miembros entrenado con datos de 2020-21 y seleccionado con datos de 2022, cubriendo 441 estaciones con pesos iguales por estación. Las variantes comparan el uso de una rejilla meteorológica agrupada frente a la incorporación de lecturas locales de estación (15, 18 y 21 UTC) y de descriptores climáticos físicos (distancia a la costa y cuatro resúmenes climáticos de 2000-19).

Su relevancia radica en que cuantifica el valor marginal de los descriptores climáticos físicos en la predicción de heladas: reducen el error absoluto medio de 1,770 °C a 1,471 °C cuando solo hay rejilla, pero la mejora desaparece (0,002 °C) cuando se dispone de lecturas locales de estación. Es un modelo de investigación retrospectiva, no un sistema operativo de alerta agrícola.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PhysicsGuidedFrostNet (ensambles de redes neuronales guiadas por fisica, 3 miembros por checkpoint) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de campos meteorologicos, no secuencia de texto) |
| Tipos de cuantizacion | no disponible (pesos SafeTensors en precision de entrenamiento; inferencia en CPU) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | cc-by-4.0 |
| Formato de pesos | SafeTensors (4 checkpoints: transfer_none_grid21, transfer_physical_grid21, transfer_none_local21, transfer_physical_local21) |

## Arquitectura y entrenamiento

PhysicsGuidedFrostNet es una red neuronal con restricciones o descriptores físicos que opera sobre entradas tabulares. Las cuatro variantes se diferencian por las entradas disponibles: la rejilla meteorológica agrupada como línea base, la adición de distancia a la costa y cuatro resúmenes climáticos 2000-19 (season_range, spring_min, spring_range, solar_april), y la adición de temperaturas locales de estación a 15, 18 y 21 UTC. Las entradas meteorológicas, de estación, temporada y elevación están siempre presentes; el modo local añade las tres lecturas horarias y el modo físico añade los descriptores climáticos.

El entrenamiento utilizó 2020-21 con selección de modelo en 2022 sobre las mismas localizaciones, con peso total igual por estación. No se informa del número de tokens ni de datos (no aplica) ni del uso de RLHF/DPO (no aplica). La innovación metodológica principal es el diseño experimental controlado que aísla la contribución de los descriptores climáticos frente a las lecturas locales, con controles lineales emparejados y evaluaciones en años posteriores (2023-25) y en retenciones por país completo.

## Capacidades

- Predicción de temperatura mínima a 2 metros (mu) en °C para la noche siguiente.
- Estimación de probabilidad de temperatura estrictamente subcero (prob) en las seis lecturas de 01 a 06 UTC.
- Inferencia en CPU sin GPU, con Python 3.11 o superior y ejecución offline tras la instalación.
- Cuatro modos de entrada combinables: rejilla sola, rejilla con clima, rejilla con estación local, y rejilla con estación local y clima.
- Verificación de integridad de pesos mediante la función verify_weights y hashes SHA-256 publicados.
- No soporta generación de texto, razonamiento, código, visión, tool calling ni agentes: es un modelo numérico de dominio específico.

## Casos de uso

- Investigación agrometeorológica: comparar el valor predictivo de descriptores climáticos frente a lecturas locales de estación en redes europeas, usando el diseño de cuatro variantes ya entrenadas y los conjuntos de benchmarks publicados.
- Estudio de transferencia entre países: evaluar cómo generaliza el modelo de rejilla física en retenciones por país completo (por ejemplo, el control lineal emparejado con 2.474 eventos capturados frente a 2.443 del modelo neuronal en 3.935 alertas anuales).
- Desarrollo de sistemas de alerta temprana de heladas en entornos con datos escasos: en estaciones donde solo hay rejilla meteorológica, el modo físico reduce el error de 1,770 °C a 1,471 °C, lo que justifica su uso como línea base antes de desplegar sensores locales.
- Validación de modelos operativos: usar los ensambles como referencia retrospectiva para calibrar umbrales de alerta (prob de subcero) antes de evaluar con datos en tiempo real.
- Análisis de sesgo de reanálisis: los archivos de benchmarks (cross_border, regional, contrasts, atlantic) permiten estudiar el retraso de la reanálisis frente a la disponibilidad de datos en vivo.
- Docencia y reproducibilidad en ciencia del clima: el paquete incluye código de inferencia, datos sintéticos de ejemplo y wheel completo en GitHub, lo que facilita reproducir los experimentos en un entorno virtual limpio.

## Benchmarks y rendimiento

Evaluación en años posteriores (2023-25), error absoluto medio en °C, promediado por igual entre seis redes de estaciones (78.564 mañanas, 4.244 eventos):

| Error absoluto medio (°C) | Linea base | Con clima |
|---|---:|---:|
| Rejilla meteorologica | 1,770 | 1,471 |
| Rejilla + estacion local | 1,292 | 1,290 |

Los descriptores climáticos reducen el error de rejilla en 0,299 °C; con lecturas locales de estación la diferencia es de 0,002 °C. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- Inferencia en CPU: el modelo está diseñado explícitamente para ejecutarse en CPU (Python 3.11+), sin necesidad de GPU.
- VRAM estimada: no disponible; al ser un modelo tabular de ensambles pequeños, la huella en memoria es reducida, pero el número exacto de parámetros no está publicado.
- GPU recomendadas: no aplica; no se requieren GPU para inferencia.
- Cabe en GPU consumer: no aplica, dado que la ejecución es en CPU.
- Opciones de despliegue: el repositorio Hugging Face expone las funciones transfer y verify_weights del paquete neve_agro; el wheel completo con la API de cuatro familias está en GitHub (release v0.2.0).
- Latencia y throughput estimados: no disponibles; el autor no publica cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (MAE °C) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neve European Frost | no disponible | no aplica | 1,770 / 1,471 (rejilla); 1,292 / 1,290 (con local) | cc-by-4.0 | Hugging Face + GitHub |
| Control lineal emparejado (referencia del propio autor) | no disponible | no aplica | 2.474 eventos capturados frente a 2.443 del modelo neuronal en 3.935 alertas anuales | no disponible | Inside GitHub benchmarks |
| Otros modelos de helada específicos para Europa | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada modelos comparables de terceros de la misma categoría; la única referencia es el control lineal emparejado que el propio autor utiliza en sus benchmarks.

## Limitaciones y advertencias

- Los experimentos son retrospectivos y orientados a investigación medioambiental; no constituyen una recomendación operativa de protección de cultivos.
- El modelo no mide daño en tejido vegetal, temperatura tisular, duración de la helada ni pérdida de rendimiento.
- La reanálisis meteorológica puede llegar demasiado tarde para decisiones en vivo; el rendimiento operativo real no está validado.
- Los errores están evaluados en localizaciones conocidas y años posteriores (2023-25) con panel cribado por completitud, lo que introduce sesgo de selección.
- En retenciones por país completo el modelo no supera al control lineal emparejado (2.443 frente a 2.474 eventos capturados), y el ranking retrospectivo requiere conocimiento previo del evento.
- Con lecturas locales de estación disponibles, los descriptores climáticos físicos no aportan mejora práctica (0,002 °C).
- Los datos de origen incluyen Met Éireann, RMI Bélgica, KNMI y Météo-France, con condiciones de atribución CC BY 4.0 y cláusulas de exención de responsabilidad del Met Éireann.
- La licencia cc-by-4.0 permite uso comercial con atribución, pero el repositorio solo expone dos funciones; la API completa requiere el wheel de GitHub.
- No hay información sobre sesgos de cobertura geográfica fuera de las 441 estaciones y los seis países/regiones cubiertos.
- No se han publicado datos de lenguas soportadas ni de sesgos lingüísticos (no aplica).
- Advertencia de seguridad del propio autor: revisar el código Python descargado antes de ejecutarlo.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/pgodlews/neve-european-frost)
- [Código fuente en GitHub (v0.2.0)](https://github.com/pgodlews/neve-agro/tree/v0.2.0)
- [Release y wheel completo](https://github.com/pgodlews/neve-agro/releases/tag/v0.2.0)
- [Colección Neve Agro en Hugging Face](https://huggingface.co/collections/pgodlews/neve-agro-6b340e627aeb7c5d8bb126fa)
- [Créditos de fuentes de datos](https://huggingface.co/pgodlews/neve-european-frost/blob/v0.2.0/DATA_SOURCES.md)
- [Documentación de entradas, unidades y fechas](https://huggingface.co/pgodlews/neve-european-frost/blob/v0.2.0/docs/INPUTS.md)
- [Hashes SHA-256 de pesos](https://huggingface.co/pgodlews/neve-european-frost/blob/v0.2.0/neve_agro/weights/sha256.json)
- [Métodos de evaluación, controles y resultados negativos](https://github.com/pgodlews/neve-agro/blob/v0.2.0/benchmarks/README.md)
- [Tablas de benchmarks: pooled](https://huggingface.co/pgodlews/neve-european-frost/blob/v0.2.0/benchmarks/pooled.csv)
- [Tablas de benchmarks: cross_border](https://huggingface.co/pgodlews/neve-european-frost/blob/v0.2.0/benchmarks/cross_border.csv)
- [Tablas de benchmarks: regional](https://huggingface.co/pgodlews/neve-european-frost/blob/v0.2.0/benchmarks/regional.csv)
- [Tablas de benchmarks: contrasts](https://huggingface.co/pgodlews/neve-european-frost/blob/v0.2.0/benchmarks/contrasts.csv)
- [Tablas de benchmarks: atlantic](https://huggingface.co/pgodlews/neve-european-frost/blob/v0.2.0/benchmarks/atlantic.csv)
- [Tablas de benchmarks: atlantic_linear](https://huggingface.co/pgodlews/neve-european-frost/blob/v0.2.0/benchmarks/atlantic_linear.csv)
- [Tablas de benchmarks: calibration](https://huggingface.co/pgodlews/neve-european-frost/blob/v0.2.0/benchmarks/calibration.csv)
- [Tablas de benchmarks: exposure](https://huggingface.co/pgodlews/neve-european-frost/blob/v0.2.0/benchmarks/exposure.csv)
- [Datos abiertos de Met Éireann](https://www.met.ie/about-us/specialised-services/open-data)
- [Licencia CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- [Condiciones de uso de datos abiertos de RMI Bélgica](https://opendata.meteo.be/termsandconditions)
