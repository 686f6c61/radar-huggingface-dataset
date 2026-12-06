# pyaging/pcdnamtl

## Resumen

pcdnamtl es un reloj epigenético (aging clock) desarrollado por el grupo de Albert T. Higgins-Chen y publicado en Nature Aging en 2022, empaquetado para su uso dentro de la librería pyaging. No es un modelo de lenguaje: es un predictor de longitud de telómeros leucocitarios (DNAmTL) a partir de datos de metilación de ADN en sangre completa de Homo sapiens. Concretamente, se trata de un proxy basado en componentes principales (PCA) entrenado para reproducir la salida del reloj DNAmTL original, devolviendo la puntuación en kilobases.

El modelo aborda un problema metodológico clásico de los relojes epigenéticos: su baja fiabilidad test-retest, especialmente en mediciones repetidas en el tiempo. La propuesta de PCA + regresión elastic net reduce la dimensionalidad de las señales de metilación antes de ajustar el predictor, lo que mitiga el ruido técnico y mejora la estabilidad de las estimaciones sin alterar la escala biológica de salida. Es relevante para investigadores que necesitan biomarcadores de envejecimiento reproducibles en ensayos clínicos y estudios longitudinales.

La ficha se basa únicamente en la información disponible en Hugging Face y en la model card; los detalles de arquitectura interna, datos de entrenamiento y benchmarks no están publicados en dicha información.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PCA + regresión elastic net |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular sobre matrices de metilación) |
| Tipos de cuantizacion | no disponible (no es un modelo de pesos neuronales) |
| Idiomas soportados | no aplica (entrada numérica de metilación de ADN) |
| Licencia | MIT (software pyaging); los pesos retienen los términos de los autores originales |
| Formato de pesos | no disponible (artefactos de pyaging; repositorio de 1,9 GB) |

## Arquitectura y entrenamiento

El modelo sigue un pipeline en dos etapas: primero aplica un análisis de componentes principales (PCA) sobre las señales de metilación de ADN para reducir dimensionalidad y filtrar ruido técnico, y después ajusta una regresión elastic net sobre las componentes seleccionadas para predecir la longitud de telómeros leucocitarios. La salida se calibra para mantenerse en la escala del reloj DNAmTL original, es decir, kilobases. La model card advierte que las desviaciones en pares de bases a nivel de figura son una conversión de escala analítica separada, no la salida del modelo.

El entrenamiento se realizó sobre datos de metilación de sangre completa en humanos, en el marco del trabajo de Higgins-Chen et al. (Nature Aging, 2022) sobre fiabilidad de relojes epigenéticos. No se especifican en la información disponible el número de muestras, la composición del dataset ni si hubo validación externa adicional. La innovación técnica principal es el uso de PCA como paso de estabilización antes de la regresión, orientado a mejorar la reproducibilidad de las puntuaciones en mediciones repetidas.

## Capacidades

- Predicción de longitud de telómeros leucocitarios (DNAmTL) en kilobases a partir de datos de metilación de ADN.
- Estimación de un biomarcador de envejecimiento en sangre completa de Homo sapiens.
- Integración directa con pyaging mediante `pya.pred.predict_age(adata, ["pcdnamtl"])` sobre objetos AnnData.
- Reproducción de la salida del reloj DNAmTL original mediante un proxy de componentes principales.
- Mayor estabilidad frente a ruido técnico que un reloj epigenético convencional, según el enfoque publicado.
- No soporta tool calling, agentes, razonamiento multi-step, visión, audio ni generación de texto.

## Casos de uso

- Estudios longitudinales de envejecimiento: el modelo permite recalcular la longitud de telómeros en varias visitas de un mismo individuo con menor variabilidad técnica, lo que facilita detectar cambios reales frente a ruido de medición.
- Ensayos clínicos con biomarcadores epigenéticos: al ser un proxy estabilizado del DNAmTL, sirve como variable de resultado secundaria en intervenciones que buscan modificar el ritmo de envejecimiento biológico.
- Análisis secundario de cohortes existentes: cualquier conjunto de datos de metilación de sangre completa en formato AnnData puede procesarse con pyaging para obtener la puntuación en kilobases sin reentrenar el modelo.
- Control de calidad de datos de metilación: comparar la puntuación pcdnamtl con la del reloj DNAmTL original ayuda a identificar muestras con ruido técnico elevado.
- Investigación en biología del envejecimiento: correlacionar la longitud de telómeros estimada con otras variables clínicas, edad cronológica o marcadores de fragilidad.
- Reproducibilidad de pipelines bioinformáticos: al estar empaquetado en pyaging con licencia MIT, se integra en flujos de análisis reproducibles y en entornos de investigación con requisitos de código abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Al no ser una red neuronal, no requiere VRAM de GPU para inferencia; el PCA y la regresión elastic net se ejecutan en CPU.
- El coste computacional depende del tamaño de la matriz de metilación (número de CpGs y muestras), no de parámetros del modelo.
- El repositorio ocupa 1,9 GB, por lo que se necesita espacio en disco suficiente para descargar los artefactos.
- Cabe en cualquier equipo de consumo; no se requiere A100, H100 ni RTX 4090.
- Despliegue mediante la librería pyaging en Python; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles; dependerán del preprocesado de metilación y del tamaño del dataset.

## Comparativa con modelos similares

| Modelo | Tipo | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| pcdnamtl (este modelo) | PCA + elastic net | Longitud de telómeros (kb) | MIT (software); pesos con términos de los autores | Hugging Face / pyaging |
| Reloj DNAmTL original (Higgins-Chen et al., 2022) | Reloj epigenético original | Longitud de telómeros (kb) | Términos de los autores originales | Publicación y recursos de los autores |
| Otros relojes de pyaging (p. ej. Horvath, Hannum) | Relojes epigenéticos | Edad epigenética | Según cada reloj | Catálogo pyaging |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Específico de Homo sapiens y de sangre completa; no es válido para otros tejidos ni especies sin validación adicional.
- Requiere datos de metilación de ADN correctamente preprocesados; errores en la normalización pueden degradar la predicción.
- La salida está en kilobases y reproduce el reloj DNAmTL original; no debe interpretarse como una medición directa de laboratorio.
- Las desviaciones en pares de bases a nivel de figura requieren una conversión de escala separada, según advierte la model card.
- Riesgo de alucinación no aplica, pero sí de extrapolación: el modelo no debe usarse fuera de la distribución de entrenamiento.
- Licencia MIT para el software pyaging, pero los pesos retienen los términos de los autores originales; verificar condiciones antes de uso comercial.
- No hay información publicada sobre sesgos poblacionales, composición del dataset de entrenamiento ni validación externa en la información disponible.
- Solo 72 descargas y 0 likes en Hugging Face; comunidad de uso muy reducida y poca validación independiente documentada.

## Enlaces

- Hugging Face: https://huggingface.co/pyaging/pcdnamtl
- Catálogo de relojes pyaging: https://pyaging.readthedocs.io
- Artículo: Higgins-Chen, A. T., et al. "A computational solution for bolstering reliability of epigenetic clocks: implications for clinical trials and longitudinal tracking." Nature Aging 2 (2022): 644–661. https://doi.org/10.1038/s43587-022-00248-2
