# pyaging/pipekfilteredh

## Resumen

`pyaging/pipekfilteredh` es un reloj epigenético de regresión elastic net para predecir edad cronológica en humanos a partir de datos de metilación de ADN. No es un modelo de lenguaje ni una red neuronal: es un modelo estadístico lineal regularizado, empaquetado para su uso dentro de la librería `pyaging`, que actúa como catálogo y motor de ejecución de relojes epigenéticos. Lo desarrolla el equipo de `pyaging` a partir del trabajo publicado por Pipek y Csabai (2023), que revisa el reloj multi-tejido y multi-plataforma original de Horvath.

La variante `pipekfilteredh` es un refit penalizado restringido a los 308 CpGs originales del reloj de Horvath que solapan con el conjunto de sondas del estudio; de ellos, 272 CpGs conservan coeficientes distintos de cero. El resultado es un modelo más compacto y estable que el reloj de partida, pensado para arrays de metilación heterogéneos y para su integración en pipelines de análisis de envejecimiento.

Su relevancia es acotada pero específica: cubre la necesidad de un reloj epigenético reproducible, con licencia MIT en el código de empaquetado y ejecutable con una sola llamada dentro del ecosistema `pyaging`. El repositorio es de tamaño despreciable (0,0 GB), coherente con un modelo de coeficientes lineales, y acumula 39 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión elastic net (modelo lineal penalizado) |
| Parametros totales | 272 CpGs con coeficiente distinto de cero (más intercepto); recuento exacto de parámetros no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de metilación, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (coeficientes de precisión estándar; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo biológico, sin procesamiento de lenguaje) |
| Licencia | MIT (software de empaquetado; los pesos conservan los términos de los autores originales) |
| Formato de pesos | no disponible (artefacto cargado por la librería `pyaging`; el repo no detalla safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es una regresión elastic net, es decir, una regresión lineal con penalización combinada L1/L2, entrenada para predecir edad cronológica a partir de valores de metilación en sitios CpG. La particularidad de esta variante es el filtrado previo: se parte de los 308 CpGs del reloj multi-tejido de Horvath que coinciden con el conjunto de sondas del estudio de Pipek y Csabai, y se aplica un refit penalizado sobre ese subconjunto, reteniendo 272 CpGs con coeficientes no nulos. Esto reduce la dimensionalidad y mitiga problemas de inestabilidad en la selección de variables.

No se dispone de información sobre el número de muestras de entrenamiento, la composición del dataset, la plataforma de arrays empleada ni el esquema de validación. La model card tampoco documenta procesos de calibración, corrección por tipo de tejido ni ajustes por lotes. El año de referencia del modelo es 2022, con publicación asociada en 2023.

## Capacidades

- Predicción de edad cronológica en Homo sapiens a partir de datos de metilación de ADN.
- Funcionamiento multi-tejido: el modelo está diseñado para aplicarse sobre muestras de distintos tejidos, heredando esa propiedad del reloj de Horvath.
- Compatibilidad multi-plataforma con arrays de metilación, según el título del artículo de referencia.
- Integración directa con `pyaging` mediante `pya.pred.predict_age(adata, ["pipekfilteredh"])`.
- Entrada basada en objetos `AnnData`, lo que facilita su encadenamiento con flujos de análisis single-cell y bulk en Python.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto: no es un modelo generativo.
- No dispone de capacidades multilingües ni de modo de razonamiento extendido.

## Casos de uso

- Estudios de envejecimiento poblacional: aplicar el reloj sobre cohortes con datos de metilación de arrays para estimar edad cronológica y calcular aceleración de edad (diferencia entre edad predicha y real) como biomarcador.
- Análisis multi-tejido: al derivar del reloj de Horvath, permite procesar muestras de sangre, tejido sólido u otros orígenes dentro de un mismo estudio sin reentrenar, siempre que las sondas requeridas estén presentes.
- Armonización de datasets heterogéneos: su carácter filtrado y penalizado lo hace adecuado para cohorts procesadas en distintas plataformas de array, reduciendo la sensibilidad a ruido en CpGs inestables.
- Control de calidad en biobancos: estimar edad epigenética como verificación cruzada de la anotación clínica y detectar muestras mal etiquetadas o intercambiadas.
- Investigación en biomarcadores de longevidad: usar la aceleración de edad como variable respuesta en estudios de intervención (dieta, ejercicio, fármacos) con cohorts de tamaño moderado.
- Reproducibilidad metodológica: al estar empaquetado en `pyaging`, permite replicar el análisis de Pipek y Csabai con una llamada, útil en revisiones sistemáticas y comparativas de relojes epigenéticos.
- Docencia y prototipado: modelo ligero y de ejecución inmediata para ilustrar el funcionamiento de un reloj epigenético sin infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de error (MAE, correlación de Pearson, R²) ni comparaciones cuantitativas con el reloj de Horvath original u otros relojes.

## Requisitos de hardware

- VRAM: no aplica; el modelo es una regresión lineal y se ejecuta en CPU.
- GPU recomendadas: ninguna. No requiere aceleración por hardware.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0,0 GB y el coste computacional es el de una multiplicación matriz-vector sobre 272 características.
- Opciones de despliegue: librería `pyaging` en Python, con entrada en `AnnData`; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos generativos.
- Latencia y throughput: no documentados; por la naturaleza del modelo, la inferencia es del orden de microsegundos a milisegundos por muestra, dominada por la carga de datos y el preprocesado de metilación.
- Cuello de botella real: el preprocesado de los arrays de metilación (normalización, mapeo de sondas, imputación de faltantes), no el cálculo del modelo.

## Comparativa con modelos similares

| Modelo | Tipo | CpGs | Tejidos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pipekfilteredh | Elastic net filtrado | 272 (de 308) | Multi-tejido | MIT (empaquetado) | Hugging Face, vía pyaging |
| Reloj de Horvath (2013) | Elastic net | 353 | Multi-tejido | Términos de los autores originales | Ampliamente reimplementado |
| Reloj de Hannum (2013) | Elastic net | 71 | Sangre | Términos de los autores originales | Ampliamente reimplementado |
| PhenoAge (Levine, 2018) | Elastic net | 513 | Sangre | Términos de los autores originales | Disponible en paquetes de relojes |

No se dispone de datos de rendimiento comparado (MAE, correlación) entre estas alternativas en la información proporcionada, por lo que la comparativa se limita a características estructurales.

## Limitaciones y advertencias

- Modelo biológico, no generativo: no debe evaluarse con criterios de LLM (contexto, benchmarks de razonamiento, tool calling).
- Predice edad cronológica, no edad biológica; la interpretación de la aceleración de edad requiere supuestos adicionales no documentados en la model card.
- No se documentan métricas de error ni validación externa, lo que impide estimar su precisión real frente al reloj de Horvath original.
- Dependencia estricta del conjunto de sondas: solo es aplicable si las 272 CpGs retenidas están presentes y correctamente normalizadas en los datos de entrada.
- Riesgo de sesgo poblacional: no se especifica la composición étnica, de edad ni de sexo de la cohorte de entrenamiento; los relojes epigenéticos suelen degradarse fuera de la distribución de entrenamiento.
- Licencia MIT aplica al software de empaquetado, pero los pesos conservan los términos de los autores originales; conviene revisar la publicación de Journal of Mathematical Chemistry antes de uso comercial.
- Sin soporte multilingüe ni procesamiento de texto: cualquier uso en pipelines de NLP es un error de categoría.
- Repositorio con 39 descargas y 0 likes: ecosistema pequeño, con menor probabilidad de validación independiente y de reporte de errores.
- No se documentan mecanismos de corrección por lote, tipo de array ni edad de referencia, factores críticos en la reproducibilidad de relojes epigenéticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/pipekfilteredh
- Catálogo de relojes de pyaging: https://pyaging.readthedocs.io
- Artículo de referencia (DOI): https://doi.org/10.1007/s10910-022-01381-4
- Cita: Pipek, Orsolya Anna, and István Csabai. "A revised multi-tissue, multi-platform epigenetic clock model for methylation array data." Journal of Mathematical Chemistry 61 (2023): 376–388.
