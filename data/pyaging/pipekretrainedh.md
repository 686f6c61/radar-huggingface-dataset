# pyaging/pipekretrainedh

## Resumen

`pipekretrainedh` es un reloj epigenético de regresión lineal publicado por el equipo de Pipek y Csabai (2022) y distribuido a través del ecosistema pyaging. No es un modelo de lenguaje ni una red neuronal profunda: es un predictor estadístico que estima la edad cronológica de un individuo a partir de los niveles de metilación de ADN medidos con arrays de metilación (Illumina 27K, 450K y EPIC). El modelo se construye como un refit sin penalización de los 308 CpGs originales del reloj de Horvath, compartidos entre las tres plataformas.

Su relevancia es doble. Por un lado, ofrece una versión revisada y multiplataforma del reloj pan-tejido de Horvath, lo que facilita la comparabilidad entre estudios que usan distintos arrays de metilación. Por otro, su naturaleza lineal y su reducido número de predictores lo convierten en un modelo interpretable y ligero, adecuado para pipelines bioinformáticos donde la trazabilidad de los coeficientes importa tanto como la precisión.

El repositorio de Hugging Face contiene únicamente los pesos del modelo (coeficientes de regresión) en un tamaño inferior a 1 GB, con licencia MIT para el empaquetado, aunque los pesos conservan los términos de los autores originales. No se trata de un modelo generativo: no procesa texto ni imágenes, y su única salida es una estimación de edad en años.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión lineal (sin penalización) sobre 308 CpGs |
| Parametros totales | 308 coeficientes más intercepto (no disponible el recuento exacto de términos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular de 308 features) |
| Tipos de cuantizacion | No disponible (coeficientes en precisión nativa) |
| Idiomas soportados | No aplica (modelo biológico, no lingüístico) |
| Licencia | MIT para el empaquetado; pesos sujetos a los términos de los autores originales |
| Formato de pesos | No disponible (integrado en el formato de pyaging) |

## Arquitectura y entrenamiento

El modelo es una regresión lineal sin penalización ajustada sobre los 308 CpGs del reloj original de Horvath que están presentes simultáneamente en los arrays Illumina 27K, 450K y EPIC. A diferencia de otras variantes del mismo linaje, este refit no emplea validación cruzada, lo que implica que los coeficientes se estiman sobre el conjunto completo de datos disponibles sin esquema de retención. La variable objetivo es la edad cronológica en humanos (Homo sapiens), con tejido multi-tejido y datos de metilación de ADN como entrada.

No se dispone de información sobre el número de muestras de entrenamiento, la composición del dataset ni la plataforma exacta de ajuste en la documentación proporcionada. La innovación técnica principal es la armonización multiplataforma: al restringirse a CpGs compartidos entre 27K, 450K y EPIC, el modelo puede aplicarse a datos generados con cualquiera de las tres generaciones de arrays sin necesidad de imputación de probes ausentes, lo que simplifica la integración en estudios heterogéneos. No hay RLHF, DPO ni mecanismos de decodificación, al no ser un modelo generativo.

## Capacidades

- Predicción de edad cronológica a partir de perfiles de metilación de ADN en humanos.
- Funcionamiento multi-tejido: no requiere especificar el tipo de tejido de origen.
- Compatibilidad multiplataforma con arrays Illumina 27K, 450K y EPIC mediante los 308 CpGs compartidos.
- Integración directa con el ecosistema pyaging mediante `pya.pred.predict_age(adata, ["pipekretrainedh"])`.
- Interpretabilidad completa: cada predicción es una combinación lineal explícita de 308 coeficientes.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto.
- No dispone de capacidades multilingües por su naturaleza no lingüística.

## Casos de uso

- Estudios de envejecimiento poblacional: el modelo permite estimar la edad epigenética en cohortes con datos de 450K o EPIC sin necesidad de reprocesar los arrays, gracias a la restricción a CpGs compartidos entre plataformas.
- Análisis de aceleración de la edad: al comparar la edad predicha con la cronológica se puede calcular la edad epigenética acelerada, un biomarcador utilizado en estudios de mortalidad y morbilidad.
- Armonización de datos multi-cohorte: en metaanálisis que combinan muestras de 27K, 450K y EPIC, este reloj evita la pérdida de CpGs por plataforma y reduce el sesgo técnico entre arrays.
- Control de calidad en pipelines de metilación: la predicción lineal sirve como referencia rápida para detectar muestras anómalas o mal normalizadas antes de análisis más costosos.
- Docencia y validación metodológica: su simplicidad y su carácter interpretable lo hacen útil para ilustrar el funcionamiento de los relojes epigenéticos y comparar variantes de refit con y sin validación cruzada.
- Reproducibilidad de estudios previos: al ser un refit de los 308 CpGs de Horvath, permite replicar análisis publicados que emplean el reloj original bajo una formulación revisada y sin penalización.
- Integración en flujos clínicos de investigación: como paso previo en estudios de envejecimiento, antes de aplicar modelos más complejos o de mayor dimensionalidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo es una regresión lineal con 308 coeficientes y no requiere GPU.
- GPU recomendadas: ninguna; la inferencia es trivial en CPU.
- Cabe en cualquier consumer GPU y en cualquier CPU moderna; el cuello de botella es la carga y normalización de los datos de metilación, no el modelo.
- Opciones de despliegue: pyaging (interfaz nativa), scripts de Python con NumPy o scikit-learn para aplicar los coeficientes manualmente.
- Latencia y throughput: no disponibles de forma oficial; por la naturaleza del modelo, la predicción por muestra es prácticamente instantánea una vez cargados los datos, y el coste dominante es el preprocesado del array.

## Comparativa con modelos similares

| Modelo | Tipo | CpGs | Plataformas | Validación | Licencia |
|---|---|---|---|---|---|
| pipekretrainedh | Regresión lineal sin penalización | 308 | 27K, 450K, EPIC | Sin validación cruzada | MIT (empaquetado) |
| Horvath (2013) | Regresión penalizada (elastic net) | 353 | 27K, 450K | Validación cruzada | Términos de los autores |
| Otras variantes Pipek | Regresión con refit | 308 | 27K, 450K, EPIC | Con validación cruzada | Términos de los autores |

La comparación con el reloj original de Horvath es directa: este modelo reduce el número de CpGs de 353 a 308 al restringirse a los compartidos entre tres plataformas, a costa de renunciar a la validación cruzada. Frente a las otras variantes del linaje Pipek, la diferencia clave es el esquema de ajuste, no la arquitectura. No se dispone de datos de rendimiento comparativo (MAE, correlación) en la información proporcionada.

## Limitaciones y advertencias

- La ausencia de validación cruzada en el refit puede inflar el rendimiento aparente sobre los datos de ajuste y reducir la generalización a cohortes nuevas.
- Los pesos conservan los términos de los autores originales; la licencia MIT del repositorio no relicencia los coeficientes, por lo que el uso comercial de los pesos debe verificarse con los términos originales.
- El modelo predice edad cronológica, no edad biológica ni riesgo de enfermedad; interpretar la salida como biomarcador clínico requiere validación adicional.
- Está restringido a Homo sapiens y a datos de metilación de arrays Illumina; no es aplicable a otras especies ni a secuenciación de bisulfito completa sin adaptación.
- La dependencia de exactamente 308 CpGs implica que muestras con probes faltantes o mal normalizadas pueden degradar la predicción sin aviso explícito.
- No se dispone de información sobre sesgos poblacionales, composición étnica del dataset de entrenamiento ni análisis de calibración por grupos de edad.
- No es un modelo de lenguaje: no procesa texto, no responde preguntas y no debe evaluarse con benchmarks de NLP.
- El reducido número de descargas (35) y la ausencia de likes sugieren una validación comunitaria limitada; conviene contrastar resultados con el reloj de Horvath original.

## Enlaces

- Hugging Face: https://huggingface.co/pyaging/pipekretrainedh
- Catálogo de relojes pyaging: https://pyaging.readthedocs.io
- Artículo de referencia: Pipek, O. A., y Csabai, I. "A revised multi-tissue, multi-platform epigenetic clock model for methylation array data." Journal of Mathematical Chemistry 61 (2023): 376–388. https://doi.org/10.1007/s10910-022-01381-4
