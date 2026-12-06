# pyaging/petkovich

## Resumen

El modelo `pyaging/petkovich` es un reloj epigenético de envejecimiento para sangre completa de ratón (*Mus musculus*), publicado originalmente por Petkovich et al. en *Cell Metabolism* en 2017 y empaquetado para su uso dentro de la librería `pyaging`. Predice edad cronológica a partir de perfiles de metilación de ADN obtenidos mediante secuenciación bisulfito de representación reducida (RRBS), y se ha utilizado para demostrar que intervenciones que prolongan la vida, como la restricción calórica o el enanismo, ralentizan la edad biológica estimada.

No se trata de un modelo de lenguaje ni de una red neuronal profunda: es un modelo de regresión elastic net entrenado sobre un conjunto reducido de CpGs, lo que lo hace extremadamente ligero (el repositorio ocupa 0,0 GB) y apto para ejecutarse en CPU. Su relevancia actual radica en la reproducibilidad de relojes epigenéticos en modelos animales y en la estandarización que ofrece `pyaging` como catálogo unificado de relojes de envejecimiento.

El modelo está orientado a investigación biológica y análisis bioinformático, no a generación de texto ni a tareas de NLP. Su licencia es MIT, aunque los pesos conservan los términos de los autores originales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Regresión elastic net (modelo lineal regularizado) |
| Parámetros totales | No disponible (modelo lineal disperso; el tamaño del repositorio es 0,0 GB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantización | No disponible (no aplica a modelos lineales) |
| Idiomas soportados | No aplica (entrada: datos de metilación de ADN) |
| Licencia | MIT (los pesos conservan los términos de los autores originales) |
| Formato de pesos | No disponible (empaquetado para la librería `pyaging`) |

## Arquitectura y entrenamiento

El modelo es un reloj epigenético basado en regresión elastic net, una combinación de regularización L1 y L2 sobre un conjunto de CpGs seleccionados a partir de datos de RRBS de sangre completa de ratón. El objetivo de predicción es la edad cronológica, y el modelo se construyó en el trabajo de Petkovich et al. (2017) sobre el envejecimiento y las intervenciones de longevidad en ratones.

La model card no detalla el número de CpGs incluidos, el número de muestras de entrenamiento ni la composición exacta del conjunto de datos. Tampoco se documenta el uso de validación cruzada, ajuste de hiperparámetros ni técnicas de calibración adicionales. La innovación principal del trabajo original es la demostración de que el reloj estima edad biológica y responde a intervenciones que modifican la longevidad, como la restricción calórica y el enanismo.

## Capacidades

- Predicción de edad cronológica a partir de datos de metilación de ADN de sangre completa de ratón.
- Estimación de edad biológica, con sensibilidad documentada a intervenciones de longevidad (restricción calórica, enanismo).
- Integración con la librería `pyaging` mediante `pya.pred.predict_age(adata, ["petkovich"])`.
- Entrada basada en objetos `AnnData` con matrices de metilación.
- Ejecución ligera en CPU, sin requisitos de GPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de pensamiento, visión ni audio.

## Casos de uso

- Investigación en envejecimiento en modelos murinos: estimar la edad biológica de cohortes de ratones a partir de perfiles de metilación de sangre y comparar con la edad cronológica para detectar aceleración o desaceleración del envejecimiento.
- Evaluación de intervenciones de longevidad: cuantificar el efecto de restricción calórica, mutaciones de enanismo u otras manipulaciones sobre la edad epigenética estimada en estudios preclínicos.
- Reproducibilidad de estudios publicados: reutilizar el reloj original de Petkovich et al. (2017) dentro de `pyaging` para replicar análisis previos sin reimplementar el modelo.
- Análisis comparativo de relojes epigenéticos: ejecutar varios relojes del catálogo de `pyaging` sobre el mismo conjunto de datos para estudiar la concordancia entre estimadores.
- Filtrado y control de calidad en biobancos de datos murinos: detectar muestras con edades epigenéticas anómalas que puedan indicar problemas técnicos o biológicos.
- Docencia y formación en bioinformática del envejecimiento: ejemplo práctico y ligero de aplicación de regresión regularizada a datos ómicos, ejecutable en portátil sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo es lineal y se ejecuta en CPU.
- GPU recomendadas: ninguna; no requiere aceleración por hardware.
- Cabe en cualquier GPU de consumo y también en entornos sin GPU.
- Opciones de despliegue: librería `pyaging` en Python, con entrada en objetos `AnnData`.
- Latencia y throughput: no disponibles; al ser un modelo lineal sobre un número reducido de CpGs, la inferencia es de milisegundos por muestra en CPU convencional.

## Comparativa con modelos similares

| Modelo | Especie / tejido | Tipo | Año | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| petkovich | Ratón / sangre completa | Elastic net sobre RRBS | 2017 | MIT (pesos con términos de los autores) | Hugging Face, vía `pyaging` |
| Otros relojes del catálogo `pyaging` | Variable | Variable | Variable | Variable | Catálogo `pyaging` |
| Relojes epigenéticos humanos (p. ej. Horvath, Hannum) | Humano / múltiples tejidos | Elastic net | 2013 | Términos de los autores | Publicaciones y repositorios originales |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de ratón y de sangre completa; no es trasladable directamente a humanos ni a otros tejidos sin validación.
- Requiere datos de metilación de ADN obtenidos por RRBS; no acepta otras modalidades de entrada.
- El número de CpGs y el rendimiento exacto del modelo no se detallan en la model card.
- Riesgo de estimaciones sesgadas si la plataforma de secuenciación o el preprocesamiento difieren de los del entrenamiento original.
- Los pesos conservan los términos de los autores originales; la licencia MIT de `pyaging` no los relicencia, por lo que el uso comercial debe revisarse con la publicación original.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta agentes ni tool calling.
- La model card no documenta sesgos poblacionales ni limitaciones de calibración entre cepas de ratón.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/petkovich
- Catálogo de relojes de `pyaging`: https://pyaging.readthedocs.io
- Publicación original: https://doi.org/10.1016/j.cmet.2017.03.016
