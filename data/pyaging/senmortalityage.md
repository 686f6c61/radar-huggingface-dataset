# pyaging/senmortalityage

## Resumen

senmortalityage es un reloj epigenético de mortalidad desarrollado por el equipo de pyaging (Kasamoto, Gibson, Moqri, Smith y Higgins-Chen) y publicado en Aging Cell en 2026. No es un modelo de lenguaje ni una red neuronal: se trata de un modelo de regresión de Cox con penalización elastic net entrenado sobre datos de metilación de ADN en sangre completa de la cohorte Framingham Heart Study. Su objetivo es predecir el riesgo de mortalidad a partir del perfil de metilación de un individuo.

La particularidad del modelo es que restringe sus predictores a CpGs que muestran concordancia direccional entre senescencia celular, edad cronológica y mortalidad. Es decir, solo incorpora posiciones del genoma cuya dirección de cambio (hiper o hipometilación) es consistente en los tres ejes, lo que lo vincula explícitamente con el estudio de la senescencia celular y no solo con el envejecimiento cronológico. Esto lo hace relevante para investigación traslacional en senolíticos: el paper asociado concluye que las firmas de metilación de senescencia no se revierten con tratamiento senolítico.

El modelo se distribuye a través de la librería pyaging, que actúa como catálogo unificado de relojes epigenéticos, y su uso se reduce a una llamada a `pya.pred.predict_age()`. El repositorio es de tamaño mínimo (0.0 GB), lo que es coherente con un modelo lineal disperso de coeficientes más que con pesos de red neuronal.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión de Cox con penalización elastic net (modelo lineal) |
| Parametros totales | no disponible (coeficientes dispersos sobre CpGs seleccionados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: matriz de metilación de ADN por muestra) |
| Tipos de cuantizacion | no aplica (coeficientes en coma flotante estándar) |
| Idiomas soportados | no aplica (no procesa texto) |
| Licencia | MIT (el software; los pesos conservan los términos de los autores originales) |
| Formato de pesos | no disponible (empaquetado para la librería pyaging) |

## Arquitectura y entrenamiento

El modelo es un predictor lineal de riesgo de mortalidad basado en regresión de Cox con regularización elastic net. La entrada es un vector de valores de metilación (beta values) correspondientes a un conjunto seleccionado de CpGs en sangre completa. La selección de CpGs no es arbitraria: se restringe a aquellas posiciones que muestran concordancia direccional entre senescencia celular, edad y mortalidad, lo que reduce el espacio de features y sesga el modelo hacia señales biológicamente interpretables.

El entrenamiento se realizó en la cohorte Framingham Heart Study, un estudio longitudinal de referencia en epidemiología cardiovascular. No se dispone de información sobre el número exacto de muestras, el número final de CpGs retenidos, los hiperparámetros de la elastic net (proporción L1/L2) ni el esquema de validación empleado. El paper asociado (Aging Cell, 2026) es la fuente primaria para esos detalles.

La innovación técnica principal no está en el algoritmo —la regresión de Cox penalizada es una técnica establecida en epigenética— sino en el filtrado biológico previo de features por concordancia direccional con senescencia, y en la demostración de que las firmas resultantes no se revierten con senolíticos.

## Capacidades

- Predicción de riesgo de mortalidad a partir de perfiles de metilación de ADN en sangre completa.
- Estimación de una firma epigenética de senescencia celular, al restringir los CpGs a los concordantes con senescencia, edad y mortalidad.
- Integración nativa con el ecosistema pyaging: carga del modelo y predicción en una sola llamada.
- Aplicable a datos de metilación de Homo sapiens en tejido de sangre completa.
- No genera texto, no razona, no ejecuta código, no procesa imágenes ni audio.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa lenguaje).
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Estudios longitudinales de envejecimiento: aplicar el reloj a cohortes con metilación repetida en el tiempo para estimar cómo evoluciona el riesgo de mortalidad asociado a senescencia y compararlo con relojes cronológicos como Horvath o Hannum.
- Evaluación de intervenciones senolíticas: el paper asociado concluye que las firmas de senescencia no se revierten con senolíticos; este modelo sirve como endpoint molecular en ensayos que midan si una intervención modifica el riesgo epigenético de mortalidad.
- Estratificación de riesgo en biobancos: aplicar el predictor a muestras de sangre completa ya existentes en biobancos con metilación (por ejemplo, UK Biobank) para enriquecer análisis de supervivencia con una covariable epigenética.
- Investigación en biomarcadores de envejecimiento: comparar la señal de senmortalityage con otros relojes de pyaging para separar el componente de senescencia del componente puramente cronológico.
- Control de calidad en pipelines epigenéticos: usar la predicción como sanity check de normalización y preprocesado, ya que un valor atípico puede indicar problemas en el procesamiento de los beta values.
- Docencia y reproducibilidad: al ser un modelo lineal disperso empaquetado en pyaging, es adecuado para enseñar relojes epigenéticos y para reproducir el análisis del paper con una única llamada de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de discriminación (C-index), calibración ni comparación numérica con otros relojes de mortalidad. El paper citado (doi:10.1111/acel.70430) es la fuente donde deben consultarse.

## Requisitos de hardware

- VRAM: no aplica; el modelo es lineal y se ejecuta en CPU.
- GPU recomendadas: ninguna necesaria. Cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0.0 GB y los coeficientes son un vector disperso.
- Despliegue: mediante la librería pyaging (`pya.pred.predict_age(adata, ["senmortalityage"])`) sobre un objeto AnnData con los beta values.
- Latencia y throughput: no disponibles de forma explícita, pero al tratarse de un producto escalar sobre un conjunto reducido de CpGs, la inferencia es del orden de milisegundos por muestra en CPU.
- El cuello de botella real no es el modelo sino el preprocesado de los datos de metilación (normalización, imputación, alineación de sondas).

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Predice | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| senmortalityage | Cox elastic net | Metilación, sangre completa | Riesgo de mortalidad | MIT (software) | pyaging |
| Relojes de mortalidad tipo GrimAge | Predictor epigenético de mortalidad | Metilación, sangre | Riesgo de mortalidad | según autor | paquetes R/Python específicos |
| Relojes de edad cronológica (Horvath, Hannum) | Regresión penalizada | Metilación, multi-tejido | Edad cronológica | según autor | múltiples implementaciones |
| Relojes de senescencia (otros) | Variable | Metilación | Senescencia | según autor | no disponible |

No se dispone de datos numéricos comparativos (C-index, MAD, correlación) en la información proporcionada, por lo que la comparación se limita a categoría y tipo de modelo.

## Limitaciones y advertencias

- Entrenado exclusivamente en sangre completa; no se garantiza su validez en otros tejidos.
- Entrenado en la cohorte Framingham Heart Study, de composición demográfica específica; el rendimiento en poblaciones no representadas puede degradarse.
- Es un modelo lineal: no captura interacciones no lineales entre CpGs.
- Riesgo de sobreajuste a la cohorte de entrenamiento si el número de eventos es limitado; no se dispone de métricas de validación externa en la información disponible.
- No es un dispositivo médico ni una herramienta de diagnóstico; predice riesgo poblacional, no mortalidad individual.
- La licencia MIT cubre el software de pyaging, pero los pesos conservan los términos de los autores originales; verificar condiciones antes de uso comercial.
- La reproducibilidad depende de un preprocesado de metilación consistente con el usado en el entrenamiento; desviaciones en normalización pueden invalidar la predicción.
- No debe interpretarse como evidencia de que una intervención senolítica modifique el riesgo de mortalidad: el paper asociado indica lo contrario para las firmas de senescencia evaluadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/senmortalityage
- Catálogo de relojes pyaging: https://pyaging.readthedocs.io
- Paper: Kasamoto, K., Gibson, J., Moqri, M., Smith, R. & Higgins-Chen, A.T. DNA methylation signatures of cellular senescence are not reversed by senolytic treatment. Aging Cell 25, e70430 (2026). https://doi.org/10.1111/acel.70430
