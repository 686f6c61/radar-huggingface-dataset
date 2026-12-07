# pyaging/twelvecelldeconvolutebloodepicbmem

## Resumen

`twelvecelldeconvolutebloodepicbmem` es un modelo de deconvolución celular basado en referencias, publicado por el proyecto pyaging, que estima la proporción de células B de memoria en muestras de sangre a partir de datos de metilación de ADN obtenidos con arrays EPIC. No es un modelo de lenguaje ni una red neuronal generativa: es un estimador estadístico de mezclas (constrained deconvolution) con coeficientes fijos, empaquetado en el formato de la librería pyaging para su uso dentro de pipelines de relojes epigenéticos.

El modelo deriva del trabajo de Salas et al. (2022) en *Nature Communications*, que presentó la librería IDOL-Ext para inmunoperfilado de alta resolución mediante metilación. La implementación de pyaging, sin embargo, no usa los 1.200 CpGs publicados originalmente, sino una sustitución de 240 CpGs heredada de Biolearn y no documentada: 10 contrastes positivos y 10 negativos de máxima diferencia de metilación entre el subtipo celular y el resto, por subtipo, que no constituyen un subconjunto de los 1.200 sondas publicadas. Esta discrepancia es relevante para la reproducibilidad.

El modelo es relevante para investigadores que trabajan en inmunología y envejecimiento epigenético y necesitan descomponer la composición leucocitaria de muestras de sangre dentro de flujos de trabajo ya basados en pyaging. Su utilidad práctica es acotada: una sola salida (proporción de células B de memoria), una especie (Homo sapiens) y un tipo de tejido (leucocitos de sangre purificados).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Deconvolución restringida basada en referencias (constrained deconvolution), coeficientes fijos |
| Parametros totales | no disponible (modelo no neuronal; 240 CpGs de entrada, 1 salida) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT (software pyaging); los pesos retienen los términos de los autores originales |
| Formato de pesos | no disponible (repo de 0.0 GB; integrado en la librería pyaging) |

## Arquitectura y entrenamiento

La deconvolución restringida basada en referencias estima la fracción de un tipo celular resolviendo un sistema de ecuaciones lineales sobre valores de metilación de CpGs, con la restricción de que las proporciones estimadas sean no negativas y sumen uno. El modelo usa una matriz de referencia de 240 CpGs, seleccionados como los 10 contrastes positivos y 10 negativos de máxima diferencia entre el subtipo (células B de memoria) y el resto de tipos celulares, para cada subtipo considerado. Esta matriz proviene de la implementación de Biolearn y no está documentada en la publicación original.

No hay entrenamiento en el sentido de optimización de pesos de una red: los coeficientes se derivan de la matriz de referencia y del procedimiento de mínimos cuadrados restringidos. La publicación de referencia (Salas et al., 2022) describe la construcción de la librería IDOL-Ext con 1.200 CpGs optimizados para recuperar proporciones conocidas en mezclas artificiales; la implementación de pyaging sustituye esa selección por la de 240 CpGs, lo que puede alterar la calibración respecto a los resultados publicados.

## Capacidades

- Estimación de la proporción de células B de memoria en muestras de sangre a partir de metilación de ADN con array EPIC.
- Integración directa en el ecosistema pyaging mediante `pya.pred.predict_age(adata, ["twelvecelldeconvolutebloodepicbmem"])`.
- Salida única y acotada (fracción celular), apta para su uso como covariable en modelos de edad epigenética.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni procesamiento de texto.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Inmunoperfilado en estudios de cohortes: estimar la fracción de células B de memoria en cientos de muestras de sangre ya perfiladas con EPIC, para correlacionarla con fenotipos de envejecimiento o enfermedad.
- Corrección de composición celular en relojes epigenéticos: usar la proporción estimada como covariable para separar el efecto del envejecimiento del cambio en composición leucocitaria.
- Análisis de inmunosenescencia: comparar la fracción de células B de memoria entre grupos de edad o condiciones clínicas, dado que este subtipo varía con la edad y la exposición antigénica.
- Control de calidad de biobancos: detectar muestras con composición leucocitaria anómala antes de incluirlas en análisis downstream.
- Reproducción de pipelines Biolearn/pyaging: ejecutar el mismo estimador que usan flujos existentes para mantener consistencia en análisis ya publicados.
- Estudios de asociación de metilación (EWAS): ajustar por composición celular para reducir falsos positivos derivados de la heterogeneidad de la sangre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de error (MAE, correlación con mezclas artificiales) ni comparaciones con la implementación original de 1.200 CpGs.

## Requisitos de hardware

- No requiere GPU: la inferencia es una resolución de mínimos cuadrados restringidos sobre 240 valores por muestra.
- Ejecutable en CPU convencional; el coste dominante es la carga de la matriz de datos de metilación.
- VRAM estimada: 0 GB.
- Cabe en cualquier equipo consumer, incluidos portátiles sin GPU dedicada.
- Despliegue mediante la librería pyaging (Python) sobre objetos AnnData; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Throughput: no disponible; depende del tamaño del conjunto de muestras y de la implementación de la librería.

## Comparativa con modelos similares

| Modelo | Tipo | CpGs de entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| twelvecelldeconvolutebloodepicbmem (pyaging) | Deconvolución restringida | 240 (Biolearn) | Proporción de células B de memoria | MIT (software); pesos con términos de los autores | Hugging Face, librería pyaging |
| IDOL-Ext (Salas et al., 2022) | Deconvolución con referencias | 1.200 | Proporciones de múltiples subtipos leucocitarios | Términos de los autores originales | Publicación y recursos del autor |
| Implementación Biolearn equivalente | Deconvolución restringida | 240 | Proporción de células B de memoria | Según Biolearn | Librería Biolearn |

La diferencia principal frente a IDOL-Ext es la matriz de referencia: 240 CpGs no documentados frente a 1.200 CpGs optimizados y publicados. Frente a la implementación de Biolearn, el modelo de pyaging es funcionalmente equivalente, con el mismo conjunto de sondas.

## Limitaciones y advertencias

- La matriz de 240 CpGs no está documentada en la publicación original y no es un subconjunto de los 1.200 CpGs publicados; los resultados pueden no ser comparables con los de IDOL-Ext.
- Específico de Homo sapiens y de leucocitos de sangre purificados; no es aplicable a otros tejidos ni especies.
- Requiere datos de metilación en array EPIC; no acepta otras plataformas sin verificación previa de las sondas.
- Salida única: no proporciona el resto de subtipos leucocitarios que sí ofrece la librería completa.
- Riesgo de estimaciones sesgadas en muestras con composición celular extrema o con calidad de metilación deficiente.
- La licencia MIT cubre el software pyaging, pero los pesos retienen los términos de los autores originales; verificar condiciones para uso comercial.
- Sin métricas de validación publicadas en la model card; se recomienda validar contra mezclas artificiales o citometría antes de usar en producción.
- El repositorio tiene 0.0 GB y 57 descargas: ecosistema muy pequeño, con soporte comunitario limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/twelvecelldeconvolutebloodepicbmem
- Catálogo de relojes pyaging: https://pyaging.readthedocs.io
- Publicación de referencia: https://doi.org/10.1038/s41467-021-27864-7
- Artículo en Nature Communications: Salas, L.A., Zhang, Z., Koestler, D.C. et al. *Enhanced cell deconvolution of peripheral blood using DNA methylation for high-resolution immune profiling*. Nature Communications 13, 761 (2022).
