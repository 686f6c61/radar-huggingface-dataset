# pyaging/systemsagekidney

## Resumen

systemsagekidney es un reloj epigenético de envejecimiento que estima la edad biológica del sistema renal a partir de datos de metilación de ADN en sangre completa. Lo desarrolla el equipo de pyaging y se corresponde con el componente renal del score Systems Age, publicado por Sehgal, Markov, Qin y colaboradores en Nature Aging en 2025. El modelo traduce la heterogeneidad del envejecimiento fisiológico a una escala tipo edad, permitiendo cuantificar el deterioro específico del sistema renal de forma aislada.

A diferencia de los relojes epigenéticos clásicos, que ofrecen una única estimación de edad biológica global, este modelo forma parte de una batería de 11 sistemas fisiológicos evaluados con un único test de metilación sanguínea. El componente renal se entrena con biomarcadores del sistema renal y con información de mortalidad, lo que lo vincula directamente a desenlaces clínicos relevantes.

Técnicamente no es un modelo de lenguaje ni una red neuronal: se trata de un pipeline de análisis de componentes principales (PCA) seguido de regresión elastic net sobre datos de metilación. Su relevancia actual reside en la creciente demanda de biomarcadores de envejecimiento específicos por órgano para investigación traslacional y estudios longitudinales de salud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PCA + regresion elastic net |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de metilacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es modelo de lenguaje) |
| Licencia | MIT para el codigo de pyaging; pesos restringidos a uso en investigacion bajo los terminos de los autores originales |
| Formato de pesos | no disponible (integrado en la libreria pyaging; repositorio de 8,1 GB) |

## Arquitectura y entrenamiento

El modelo sigue un enfoque de aprendizaje estadistico clasico en dos etapas: primero reduce la dimensionalidad de las señales de metilacion de ADN mediante analisis de componentes principales (PCA), y despues aplica una regresion elastic net sobre esas componentes para predecir la edad biologica del sistema renal en una escala tipo edad. Este esquema es habitual en relojes epigenéticos porque maneja bien la alta colinealidad entre sitios CpG y produce modelos interpretables y estables.

El entrenamiento combina biomarcadores del sistema renal con información de mortalidad, siguiendo la metodologia del score Systems Age descrita en la publicacion de Nature Aging (2025). El modelo esta diseñado para datos de metilacion de sangre completa en Homo sapiens. No se dispone en la informacion proporcionada del numero exacto de muestras, de los CpG seleccionados ni de los hiperparametros concretos del PCA y de la elastic net.

## Capacidades

- Prediccion de edad biologica del sistema renal a partir de metilacion de ADN en sangre completa.
- Salida en escala tipo edad, comparable con la edad cronologica del individuo.
- Integracion con la libreria pyaging mediante una unica llamada a `pya.pred.predict_age`.
- Uso conjunto con los otros 10 componentes del score Systems Age para perfilar la heterogeneidad del envejecimiento por sistema fisiologico.
- Aplicable a estudios de mortalidad y de envejecimiento poblacional en investigacion.
- No soporta tool calling, agentes, generacion de texto ni capacidades multimodales; no es un modelo de lenguaje.

## Casos de uso

- Estudios longitudinales de envejecimiento renal: aplicar el modelo a cohortes con metilacion sanguinea repetida en el tiempo para estimar la aceleracion o deceleracion de la edad renal biologica y correlacionarla con desenlaces clinicos.
- Investigacion traslacional en enfermedad renal cronica: comparar la edad renal epigenetica entre casos y controles para identificar senescencia acelerada asociada a la patologia.
- Analisis de heterogeneidad del envejecimiento: combinar este componente con los otros 10 sistemas del score Systems Age para caracterizar perfiles de envejecimiento organo-especificos en una misma muestra.
- Estudios de intervencion: evaluar si una intervencion (dieta, ejercicio, farmacos) modifica la edad renal biologica estimada antes y despues del tratamiento.
- Farmacogenomica y descubrimiento de biomarcadores: usar la prediccion como variable respuesta en modelos que busquen marcadores epigeneticos asociados a funcion renal.
- Analisis secundario de biobancos: aplicar el reloj a datos de metilacion de sangre ya disponibles (por ejemplo, cohorts tipo UK Biobank) para generar una nueva variable de edad renal sin coste experimental adicional.
- Control de calidad en pipelines de relojes epigeneticos: utilizar pyaging para ejecutar este y otros relojes de forma estandarizada y reproducible sobre el mismo objeto AnnData.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo es un pipeline de PCA y elastic net, por lo que no requiere GPU; se ejecuta en CPU convencional.
- Memoria: el repositorio ocupa 8,1 GB, pero el modelo cargado en memoria es ligero comparado con redes neuronales; el consumo principal proviene de la matriz de metilacion de entrada.
- GPU recomendadas: no aplica; no se requiere aceleracion por GPU para la inferencia.
- Cabe en cualquier equipo de consumo: si, siempre que se disponga de RAM suficiente para la matriz de metilacion y el entorno Python.
- Opciones de despliegue: libreria pyaging sobre Python (entorno AnnData/Scanpy); no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Predictor | Contexto de aplicacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| systemsagekidney | PCA + elastic net | Edad biologica del sistema renal | Metilacion de sangre completa | Pesos restringidos a investigacion | Hugging Face (pyaging) |
| Relojes epigeneticos clasicos (p. ej. Horvath, Hannum) | Regresion penalizada sobre CpG | Edad biologica global | Metilacion en multiples tejidos | Variable segun publicacion | Implementaciones en pyaging y otras librerias |
| Otros componentes Systems Age (11 sistemas) | PCA + elastic net | Edad biologica por sistema fisiologico | Metilacion de sangre completa | Pesos restringidos a investigacion | Hugging Face (pyaging) |

No se dispone en la informacion proporcionada de cifras de rendimiento comparativas entre estos modelos.

## Limitaciones y advertencias

- Restriccion de uso: los pesos conservan los terminos de los autores originales y estan limitados a uso en investigacion; la licencia MIT de pyaging no relicencia los pesos. No se autoriza explicitamente el uso comercial.
- Especificidad de tejido: el modelo esta entrenado para sangre completa; su aplicacion a otros tejidos o tipos celulares no esta validada.
- Especificidad de especie: solo Homo sapiens.
- Dependencia de la plataforma de metilacion: los relojes epigeneticos son sensibles al array y al preprocesado utilizado; diferencias en la normalizacion pueden alterar las predicciones.
- Riesgo de mala calibracion fuera de la poblacion de entrenamiento: no se dispone de informacion sobre la composicion demografica de la cohorte, por lo que la extrapolacion a otras poblaciones debe validarse.
- Interpretacion clinica: la salida es una estimacion de investigacion en escala tipo edad; no es un diagnostico ni un biomarcador validado para decision clinica.
- Sin datos de benchmarks ni de validacion externa en la informacion disponible.
- Numero de descargas muy bajo (42) y ausencia de likes, lo que sugiere escasa validacion por parte de la comunidad hasta la fecha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/systemsagekidney
- Catalogo de relojes pyaging: https://pyaging.readthedocs.io
- Publicacion: Sehgal, R., Markov, Y., Qin, C., et al. (2025). Systems Age: a single blood methylation test to quantify aging heterogeneity across 11 physiological systems. Nature Aging, 5, 1880-1896. https://doi.org/10.1038/s43587-025-00958-3
