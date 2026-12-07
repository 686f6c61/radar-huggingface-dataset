# pyaging/twelvecelldeconvolutebloodepicbas

## Resumen

`twelvecelldeconvolutebloodepicbas` es un modelo de deconvolución celular basado en referencias que estima la proporción de basófilos en sangre periférica a partir de datos de metilación de ADN obtenidos con arrays EPIC. Lo desarrolla el equipo de pyaging (autor del repositorio en Hugging Face) a partir del trabajo publicado por Salas, Zhang, Koestler et al. en *Nature Communications* en 2022 sobre deconvolución de alta resolución del perfil inmunitario mediante metilación.

No es un modelo de lenguaje ni una red neuronal generativa: es un modelo estadístico de deconvolución restringida que, dada una matriz de valores beta de metilación, devuelve la fracción estimada de basófilos. Se distribuye como artefacto compatible con la librería `pyaging`, que agrupa relojes epigenéticos y estimadores biológicos bajo una misma interfaz de predicción.

Su relevancia es acotada pero específica: cubre la necesidad de perfilar subpoblaciones leucocitarias raras (los basófilos representan típicamente menos del 1 % de los leucocitos circulantes) a partir de datos de metilación ya existentes, sin citometría de flujo adicional. El repositorio es pequeño (0,0 GB), con 59 descargas y sin likes, lo que refleja un uso de nicho dentro de la investigación en envejecimiento y epigenética.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Deconvolución restringida basada en referencias (constrained projection / quadratic programming sobre matriz de referencia) |
| Parametros totales | no disponible (modelo estadístico, no paramétrico en el sentido de redes neuronales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: matriz de valores beta de metilación por muestra) |
| Tipos de cuantizacion | no aplica (no hay pesos en coma flotante de red neuronal; artefacto de coeficientes) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT para el software pyaging; los pesos retienen los términos de los autores originales |
| Formato de pesos | artefacto pyaging (no safetensors ni GGUF); tamaño del repo 0,0 GB |

## Arquitectura y entrenamiento

El modelo implementa una deconvolución celular basada en referencias: se apoya en una matriz de referencia de perfiles de metilación por subtipo leucocitario y resuelve, para cada muestra, un problema de mezcla con restricciones (proporciones no negativas que suman uno). La salida de interés aquí es únicamente la fracción de basófilos.

El detalle técnico relevante es la selección de CpGs. La librería publicada EPIC IDOL-Ext empleaba 1.200 CpGs optimizados para recuperar proporciones conocidas en mezclas artificiales. La implementación de pyaging hereda en cambio la sustitución no documentada de Biolearn, de 240 CpGs, cuyas filas se componen de forma reproducible por 10 contrastes positivos y 10 negativos de máxima diferencia de metilación entre el subtipo y el resto por cada subtipo, y que no son un subconjunto de los 1.200 probes publicados. Este punto es una advertencia de reproducibilidad: los resultados pueden no coincidir exactamente con los del artículo original.

No se dispone de información sobre volumen de datos de entrenamiento, composición del dataset ni uso de técnicas de ajuste posteriores en la información proporcionada.

## Capacidades

- Estimación de la proporción de basófilos a partir de valores beta de metilación de ADN en sangre periférica (arrays EPIC).
- Especificidad de subtipo: el modelo está dedicado exclusivamente a basófilos, no devuelve el resto de poblaciones leucocitarias.
- Integración con el ecosistema pyaging: invocable mediante `pya.pred.predict_age(adata, ["twelvecelldeconvolutebloodepicbas"])` sobre objetos AnnData.
- Aplicable a datos de Homo sapiens en tejido de leucocitos de sangre purificados.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Perfilado inmunitario en cohortes epigenéticas existentes: aplicar el modelo a matrices de metilación EPIC ya generadas para obtener la fracción de basófilos sin repetir el experimento ni recurrir a citometría.
- Estudios de alergia y respuesta inflamatoria: los basófilos participan en reacciones de hipersensibilidad; el modelo permite correlacionar su proporción estimada con fenotipos clínicos en biobancos con metilación disponible.
- Ajuste de covariables en relojes epigenéticos: al estimar la composición celular, la proporción de basófilos puede emplearse como covariable para corregir estimaciones de edad epigenética en sangre.
- Control de calidad de mezclas celulares: detectar muestras con proporciones anómalas de basófilos que sugieran contaminación o un fenotipo hematológico particular.
- Investigación en envejecimiento inmunitario: comparar la fracción estimada de basófilos entre grupos de edad dentro de pipelines pyaging que ya calculan otros relojes.
- Reproducción y auditoría metodológica: al estar implementado en pyaging con la variante de 240 CpGs, sirve para estudiar la sensibilidad de los resultados de deconvolución a la elección de la librería de probes frente a la versión EPIC IDOL-Ext de 1.200 CpGs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo no requiere GPU. El artefacto ocupa 0,0 GB y la inferencia es un cálculo matricial sobre los valores beta de entrada.
- GPU recomendadas: ninguna; ejecutable en CPU.
- Cabe en cualquier equipo de consumo: el cuello de botella es la memoria RAM para cargar la matriz de metilación (típicamente cientos de miles de CpGs por muestra), no el modelo.
- Opciones de despliegue: librería `pyaging` en Python, sobre objetos AnnData del ecosistema Scanpy.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del número de muestras y del tamaño de la matriz de entrada.

## Comparativa con modelos similares

| Modelo | Predictor | CpGs de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|
| twelvecelldeconvolutebloodepicbas (pyaging) | Basófilos | 240 (variante Biolearn) | MIT (software); pesos con términos de los autores | Hugging Face, vía pyaging |
| EPIC IDOL-Ext (Salas et al., 2022) | Múltiples subtipos leucocitarios | 1.200 | Términos de los autores originales | Publicación y recursos del artículo |
| Otros estimadores de composición celular en pyaging | Según el reloj o estimador | Variable | MIT (software) | Catálogo de relojes de pyaging |

No se dispone de datos de rendimiento comparativo entre estas implementaciones en la información proporcionada.

## Limitaciones y advertencias

- Divergencia respecto a la publicación original: la implementación usa 240 CpGs de Biolearn en lugar de los 1.200 de EPIC IDOL-Ext, y no son un subconjunto de estos; los resultados pueden diferir de los del artículo de 2022.
- Modelo de un solo subtipo: solo predice basófilos, no una composición leucocitaria completa.
- Dependencia del tipo de array: diseñado para datos EPIC; su aplicación a otras plataformas de metilación no está validada en la información disponible.
- Especificidad de tejido: validado en leucocitos de sangre purificados de Homo sapiens; no se garantiza su comportamiento en otros tejidos o especies.
- Licencia: el software pyaging es MIT, pero los pesos retienen los términos de los autores originales, por lo que el uso comercial requiere revisar dichos términos.
- Riesgo de mala estimación en muestras con composición extrema o calidad de metilación degradada; no se documentan métricas de calibración ni intervalos de confianza en la información disponible.
- Sin datos publicados de benchmarks, sesgos ni validación externa en la información proporcionada.
- Advertencia de uso clínico: es una herramienta de investigación; no está validada como dispositivo diagnóstico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/twelvecelldeconvolutebloodepicbas
- Catálogo de relojes de pyaging: https://pyaging.readthedocs.io
- Artículo de referencia: Salas, L.A., Zhang, Z., Koestler, D.C. et al. *Enhanced cell deconvolution of peripheral blood using DNA methylation for high-resolution immune profiling*. Nature Communications 13, 761 (2022). https://doi.org/10.1038/s41467-021-27864-7
