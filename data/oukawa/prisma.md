# oukawa/PRISMA

## Resumen

PRISMA es un conjunto de modelos de regresión tabular basados en Random Forest, entrenados con scikit-learn, que predicen tasas de ingresos hospitalarios por enfermedades respiratorias en las ciudades brasileñas de Curitiba y Araucária. Lo desarrolla Gabriel Yoshikazu Oukawa y colaboradores (Mollinedo, Krecl, Wright y Targino) como material reproducible del artículo *Environmental and socioeconomic predictors of respiratory hospital admissions: An explainable machine learning approach*, publicado en *Urban Climate* (volumen 71, 2027, DOI 10.1016/j.uclim.2026.103277).

El modelo resuelve un problema de salud pública: cuantificar cómo variables ambientales (calidad del aire, meteorología, índices climáticos, tendencia y estacionalidad) y socioeconómicas (censo, renta, PIB, densidad de población, red viaria, zonas climáticas locales) se relacionan con los ingresos por infecciones respiratorias de vías bajas (LRI), enfermedades respiratorias crónicas (CRD) y otras afecciones respiratorias, desglosados en cuatro grupos de edad (General, 0-4 años, 5-59 años y 60 o más).

Es relevante por su enfoque explícito de IA explicable: cada modelo se acompaña de análisis SHAP que describen la dirección e importancia de cada predictor. No es un modelo de lenguaje ni una red neuronal: es un conjunto de bosques aleatorios con 24 predictores (modelos temporales) o 27 predictores (modelos espaciales), empaquetados como ficheros `.pkl` y cuadernos Jupyter reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest (RandomForestRegressor de scikit-learn), modelos temporales y espaciales |
| Parametros totales | No disponible (conjunto de árboles de decisión; no se publica nº de árboles ni profundidad) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular; 24 predictores en temporal y 27 en espacial) |
| Tipos de cuantizacion | No aplica (ficheros pickle de scikit-learn) |
| Idiomas soportados | No disponible (etiquetas numéricas de variables geográficas y sanitarias, sin procesamiento de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | `.pkl` (joblib/sklearn) |

## Arquitectura y entrenamiento

La arquitectura es un Random Forest de regresión por cada combinación de enfermedad (LRI, CRD, Other) y grupo de edad (General, G1: 4 años y menos; G2: 5-59 años; G3: 60 años y más). Existen dos familias: los modelos temporales predicen tasas semanales de ingresos por millón de habitantes de toda la ciudad a partir de 24 predictores (calidad del aire, meteorología, índices climáticos, tendencia y estación); los modelos espaciales predicen ingresos acumulados 2003-2017 sobre una cuadrícula de 1 km a partir de 27 predictores socioeconómicos, densidad de población, densidad de carreteras y zonas climáticas locales.

El entrenamiento emplea validación cruzada bloqueada (temporal y espacialmente), pruebas con búfer, modelos anidados con retardos, búsqueda en rejilla de hiperparámetros y modelos finales. Los cuadernos incluidos documentan el pipeline completo: procesamiento de datos, entrenamiento y validación, y explicabilidad. No hay RLHF ni DPO: es un modelo supervisado clásico con regularización por ensamblado.

## Capacidades

- Regresión tabular: predicción de tasas de ingresos hospitalarios por millón de habitantes (semanales en el modelo temporal, acumuladas 2003-2017 en el espacial).
- Desglose por enfermedad: LRI, CRD y Other.
- Desglose por grupo de edad: General, G1 (0-4), G2 (5-59) y G3 (60 o más).
- Explicabilidad con SHAP: valores SHAP, importancia con dirección y gráficos de dependencia.
- Análisis de predictores ambientales (calidad del aire, meteorología, índices climáticos) y socioeconómicos (censo, renta, PIB, densidad, red viaria, LCZ).
- No soporta tool calling, función calling, agentes, capacidades multilingües ni generación de texto: es un modelo numérico tabular.

## Casos de uso

- Vigilancia epidemiológica semanal: usar los modelos temporales para estimar tasas esperadas de ingresos respiratorios por grupo de edad a partir de datos de calidad del aire y meteorología, y detectar desviaciones en salud pública.
- Planificación de recursos hospitalarios: anticipar picos de demanda por LRI en niños (G1) o por CRD en mayores (G3) con una semana de antelación para dimensionar camas y personal.
- Evaluación de políticas de calidad del aire: cuantificar con SHAP la contribución relativa de contaminantes y variables climáticas a los ingresos y simular escenarios de reducción de emisiones.
- Análisis de desigualdades socioeconómicas: los modelos espaciales permiten identificar zonas de 1 km con mayor riesgo asociado a renta, densidad de población, PIB y red viaria.
- Reproducibilidad académica: los cuadernos y ficheros `.pkl` permiten replicar validaciones bloqueadas, búsqueda en rejilla y análisis SHAP del artículo en *Urban Climate*.
- Transferencia metodológica a otras ciudades: reutilizar el pipeline de procesamiento de datos y el esquema de validación espacial y temporal para construir modelos análogos en otros municipios con datos de DataSUS, IBGE y OpenStreetMap.
- Apoyo a estudios de cambio climático: los índices climáticos y las LCZ como predictores permiten evaluar escenarios de estrés térmico sobre enfermedades respiratorias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- CPU: suficiente para inferencia. Son árboles de decisión de scikit-learn; la predicción de un lote de cientos de filas se completa en milisegundos en CPU moderna.
- VRAM: no aplica. No requiere GPU.
- GPU recomendadas: ninguna. La carga y predicción con joblib y scikit-learn se ejecutan en CPU.
- Memoria RAM: el repositorio ocupa 0,6 GB, dominado por los `.pkl`; con 4-8 GB de RAM se maneja el conjunto completo.
- Despliegue: directamente con Python, joblib y scikit-learn (como muestra el ejemplo de la model card); no hay soporte para vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia: no disponible en la documentación; al ser Random Forest sobre entradas tabulares pequeñas, es del orden de milisegundos por fila.

## Comparativa con modelos similares

| Modelo | Tipo | Predictores | Licencia | Explicabilidad | Disponibilidad |
|---|---|---|---|---|---|
| PRISMA (oukawa) | Random Forest (temporal y espacial) | 24 / 27 | CC BY 4.0 | SHAP incluido | Hugging Face (repo de 0,6 GB) |
| Modelos alternativos de regresión tabular para salud ambiental | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada modelos comparables publicados con el mismo alcance geográfico (Curitiba y Araucária) y metodología.

## Limitaciones y advertencias

- Los datos de entrada no se incluyen en el repositorio. Los datos de calidad del aire y meteorología no se pueden compartir por restricciones de permisos de las instituciones oficiales; solo los datos procesados podrían estar disponibles bajo petición razonable.
- Los modelos están entrenados específicamente para Curitiba y Araucária (Brasil); no son válidos en otras ciudades sin reentrenamiento.
- Los modelos espaciales predicen ingresos acumulados de 2003-2017, no tasas semanales actuales; no deben usarse como sistema de alerta en tiempo real sin recalibración.
- No hay garantía de generalización fuera de las condiciones del periodo de entrenamiento; los cambios demográficos o climáticos posteriores degradan la validez.
- Como modelo tabular basado en bosques aleatorios, no incorpora conocimiento causal; las asociaciones que captura no deben interpretarse como relaciones causa-efecto.
- La documentación no detalla métricas de rendimiento fuera de muestra en la model card; la evaluación completa debe consultarse en el artículo de *Urban Climate*.
- La licencia CC BY 4.0 permite uso comercial, pero requiere atribución; no se han documentado restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oukawa/PRISMA
- Artículo en *Urban Climate*: https://doi.org/10.1016/j.uclim.2026.103277
- Fuentes de datos citadas en la model card: DataSUS SIH, IBGE, OpenStreetMap y Kummu et al. (2025)
- Cuadernos incluidos en el repositorio: `RF_temporal_training_and_cross-validation_all_diseases_and_groups.ipynb`, `RF_spatial_training_and_cross-validation_all_diseases_and_groups.ipynb`, `RF_temporal_explainability_all_diseases_and_groups.ipynb`, `RF_spatial_explainability_all_diseases_and_groups.ipynb`, `RF_data_processing_temporal_and_spatial.ipynb`
