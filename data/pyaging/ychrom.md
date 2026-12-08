# pyaging/ychrom

## Resumen

El modelo `ychrom` es un clasificador basado en el primer componente principal del cromosoma Y, publicado por el proyecto pyaging en Hugging Face. No es un modelo de lenguaje ni una red neuronal profunda: es un artefacto de análisis de componentes principales (PCA) entrenado sobre datos de metilación de ADN en sangre completa para inferir la presencia del cromosoma Y. Se utiliza junto con una puntuación equivalente del cromosoma X para clasificar muestras como 46,XX, 46,XY, 45,X (síndrome de Turner) y 47,XXY (síndrome de Klinefelter).

El modelo procede del trabajo de Wang et al. publicado en BMC Genomics en 2021, titulado "DNA methylation-based sex classifier to predict sex and identify sex chromosome aneuploidy". La selección de características y el PCA se realizaron con datos de arrays Illumina 450K de individuos de 18 años en sangre completa, y la validación se llevó a cabo con datos EPIC. El repositorio ocupa 0,1 GB y está integrado en la librería pyaging, que agrupa relojes epigenéticos y clasificadores biológicos bajo una interfaz común.

Su relevancia es acotada pero específica: permite control de calidad de muestras y detección de aneuploidías de cromosomas sexuales en estudios de epigenética, un paso habitual antes de aplicar relojes de envejecimiento o análisis de metilación diferencial. La licencia del software es MIT, aunque los pesos retienen los términos de los autores originales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Análisis de componentes principales (PCA) sobre datos de metilación de ADN |
| Parametros totales | no disponible (artefacto PCA, no red neuronal) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no aplica (entrada numérica de metilación) |
| Licencia | MIT para el software; pesos sujetos a los términos de los autores originales |
| Formato de pesos | no disponible (artefacto cargado por la librería pyaging) |

## Arquitectura y entrenamiento

El modelo no emplea una arquitectura de transformer ni de red neuronal. Se trata de un pipeline clásico de aprendizaje no supervisado: cribado de características (feature screening) sobre datos de metilación de ADN de arrays Illumina 450K, seguido de PCA para extraer el primer componente principal asociado al cromosoma Y. La puntuación resultante se combina con la puntuación del cromosoma X para inferir el sexo cromosómico y detectar aneuploidías.

Los datos de entrenamiento provienen de sangre completa de individuos de 18 años medidos con 450K; la validación se realizó con datos del array EPIC, de mayor densidad de sondas. No se dispone de información sobre el número exacto de muestras, la composición del dataset ni si se aplicaron técnicas de regularización o selección adicionales más allá del cribado de características y el PCA. La innovación principal es la combinación de dos puntuaciones (X e Y) para clasificar no solo el sexo binario sino también estados aneuploides como 45,X y 47,XXY.

## Capacidades

- Inferencia de presencia del cromosoma Y a partir de perfiles de metilación de ADN.
- Clasificación de muestras en 46,XX, 46,XY, 45,X y 47,XXY combinado con la puntuación del cromosoma X.
- Integración con la librería pyaging mediante `pya.pred.predict_age(adata, ["ychrom"])`.
- Específico para Homo sapiens y tejido de sangre completa.
- Entrada basada en datos de metilación de arrays (450K para entrenamiento, EPIC para validación).
- No soporta tool calling, agentes, generación de texto, visión ni capacidades multilingües.

## Casos de uso

- Control de calidad en estudios de epigenética: antes de aplicar relojes de envejecimiento, el modelo permite verificar que la muestra corresponde al sexo declarado y detectar posibles errores de etiquetado o intercambio de muestras.
- Detección de aneuploidías de cromosomas sexuales: la combinación con la puntuación X permite identificar casos de 45,X o 47,XXY en cohortes de investigación sin necesidad de cariotipado adicional.
- Filtrado previo en análisis de metilación diferencial: descartar o estratificar muestras con cariotipo atípico que podrían introducir sesgos en comparaciones entre grupos.
- Armonización de metadatos en biobancos: inferir el sexo cromosómico cuando la información clínica está incompleta o es inconsistente.
- Validación cruzada de plataformas: al haber sido entrenado con 450K y validado con EPIC, sirve para comprobar la consistencia de datos provenientes de distintas versiones de arrays.
- Investigación en envejecimiento: como paso de preprocesamiento dentro de pipelines de pyaging que aplican relojes epigenéticos, garantizando que la covariable de sexo es correcta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el artefacto es un modelo PCA de tamaño reducido (repositorio de 0,1 GB) que se ejecuta en CPU.
- GPU recomendadas: no necesarias; cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo consumer: el cuello de botella es la memoria RAM para cargar la matriz de metilación, no el modelo.
- Opciones de despliegue: librería pyaging sobre Python, con AnnData como estructura de datos de entrada.
- Latencia y throughput: no disponibles; dependen del tamaño de la matriz de metilación y del preprocesado, no del modelo en sí.

## Comparativa con modelos similares

| Modelo | Tipo | Predictor | Tejido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ychrom (pyaging) | PCA | Presencia de cromosoma Y | Sangre completa | MIT (software) | Hugging Face / pyaging |
| Relojes epigenéticos pyaging (p. ej. Horvath, Hannum) | Regresión/PCA | Edad epigenética | Múltiples | Variable por modelo | pyaging Clock Catalogue |
| Clasificadores de sexo basados en metilación (Wang et al. 2021) | PCA combinado X/Y | Sexo y aneuploidía | Sangre completa | Términos de los autores | Publicación original |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con sangre completa; su aplicación a otros tejidos no está validada.
- Desarrollado con datos de individuos de 18 años; el rendimiento en otros rangos de edad es desconocido.
- No es un modelo de lenguaje: no genera texto ni procesa lenguaje natural.
- Riesgo de clasificación errónea en muestras con mosaicismo, contaminación o baja calidad de metilación.
- La licencia MIT cubre el software, pero los pesos retienen los términos de los autores originales; verificar condiciones para uso comercial.
- No se han publicado métricas de sensibilidad y especificidad en la información disponible, por lo que no puede evaluarse su fiabilidad cuantitativa.
- Requiere preprocesado específico de datos de metilación (normalización, selección de sondas) compatible con el pipeline de pyaging.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/ychrom
- Catálogo de relojes pyaging: https://pyaging.readthedocs.io
- Publicación original: Wang, Y. et al. DNA methylation-based sex classifier to predict sex and identify sex chromosome aneuploidy. BMC Genomics 22, 484 (2021). https://doi.org/10.1186/s12864-021-07675-2
