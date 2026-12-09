# OneScience-Group/Climate2Weather

## Resumen

Climate2Weather es un modelo generativo de difusión por puntuaciones (score-based diffusion) condicionado, diseñado para transformar simulaciones climáticas de baja resolución en trayectorias meteorológicas probabilísticas de alta resolución. Lo propone la Universidad de Tubinga y el Tubinga AI Center, y se publica en *npj Climate and Atmospheric Science* (DOI 10.1038/s41612-025-01157-y). El repositorio de Hugging Face es una reproducción de ingeniería independiente de las especificaciones públicas, mantenida por OneScience-Group.

El modelo resuelve el problema del *downscaling* (reducción de escala) espacio-temporal: parte de campos de un modelo climático con rejilla de 8x8 y resolución temporal de seis horas, y genera campos de 128x128 con resolución horaria. A diferencia de los métodos deterministas, produce un conjunto (ensemble) probabilístico con dispersión positiva, lo que permite cuantificar la incertidumbre.

La relevancia actual reside en que combina asimilación de datos basada en puntuaciones con generación multivariable coherente: reduce de forma conjunta cuatro variables (viento, temperatura y presión a nivel del mar, entre otras), preservando la coherencia física entre ellas y en el tiempo. No es un modelo de lenguaje: es un modelo científico de difusión para ciencias de la Tierra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión por puntuaciones condicionada (score-based generative model), con asimilación de datos basada en puntuaciones |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentación y metadatos) |
| Licencia | Apache 2.0 (repositorio); paper original bajo CC BY 4.0 |
| Formato de pesos | no disponible; el repositorio no incluye pesos en `weight/` |
| Framework | PyTorch |
| Resolucion de entrada | 8x8 espacial, 6 horas temporal |
| Resolucion de salida | 128x128 espacial, 1 hora temporal |
| Variables | 4 (viento, temperatura, presión a nivel del mar y una cuarta variable) |
| Forma de salida del ensemble | [8, 3, 4, 128, 128] |
| Datos de entrenamiento | COSMO-REA6 reanalysis, 2006-2013 |

## Arquitectura y entrenamiento

El modelo emplea difusión por puntuaciones condicionada: se entrena minimizando un objetivo de *denoising score matching*, y en inferencia genera muestras resolviendo la ecuación diferencial estocástica inversa condicionada a los campos del modelo climático. La innovación clave es la asimilación de datos basada en puntuaciones, que permite reducir de escala de forma conjunta las cuatro variables y mantener la coherencia espacio-temporal entre ellas, algo que los enfoques variable por variable no garantizan.

El entrenamiento se realizó con la reanálisis COSMO-REA6 para el periodo 2006-2013. Un detalle metodológico importante: el modelo se condiciona a campos de modelo climático únicamente durante la inferencia, no durante el entrenamiento, lo que permite aplicarlo a salidas de modelos climáticos sin reentrenamiento específico. La implementación del repositorio de Hugging Face es una reproducción compacta e independiente; los pesos entrenados oficiales y el código de experimentos están en el repositorio de GitHub de los autores, y esta reproducción no declara compatibilidad con ellos.

## Capacidades

- Reducción de escala probabilística: genera trayectorias de alta resolución (128x128) a partir de entradas de 8x8.
- Generación de ensembles: produce 8 miembros con dispersión positiva, útil para estimar incertidumbre.
- Generación coherente: modela conjuntamente variables y tiempo, evitando inconsistencias entre campos.
- Generación multivariable: reduce de forma simultánea viento, temperatura y presión a nivel del mar (y una cuarta variable).
- Aumento de resolución temporal: pasa de seis horas a resolución horaria.
- Condicionamiento en inferencia a campos de modelos climáticos.
- Evaluación integrada: informa RMSE, dispersión (spread), PIT y diferencias temporales.
- Entrenamiento multi-GPU mediante `torchrun`.
- Ejecución en GPU, DCU o CPU (configuración de prueba en CPU).

## Casos de uso

- Estudios de impacto climático regional: generar conductores meteorológicos de escala fina (viento, temperatura, presión) para modelos de impacto agrícola, hidrológico o energético, aprovechando la coherencia multivariable del ensemble.
- Evaluación de incertidumbre en proyecciones: usar los 8 miembros del ensemble para cuantificar la dispersión de las predicciones y alimentar análisis de riesgo.
- Downscaling de salidas de modelos climáticos: aplicar el modelo condicionado a campos de un GCM o RCM para obtener campos horarios de alta resolución sin reentrenar.
- Generación de escenarios meteorológicos sintéticos: producir trayectorias plausibles y coherentes en el tiempo para pruebas de estrés de infraestructuras.
- Investigación en métodos generativos para ciencias de la Tierra: servir de base reproducible para comparar difusión frente a métodos deterministas de downscaling.
- Validación de pipelines científicos: usar los scripts de datos sintéticos, entrenamiento, inferencia y métricas para verificar flujos de trabajo antes de escalar a datos reales.
- Análisis de coherencia física: estudiar la consistencia entre variables generadas conjuntamente, un requisito en estudios de impacto que los métodos univariantes no satisfacen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluación reporta RMSE, dispersión, PIT y diferencias temporales, pero no incluye cifras numéricas ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio no publica el número de parámetros ni el consumo de memoria).
- GPU recomendadas: no disponible; la model card solo indica que se use GPU o DCU cuando esté disponible.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del modelo no se especifica.
- CPU: soporta la configuración de prueba (smoke test) por defecto.
- Despliegue: scripts propios de PyTorch (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`); entrenamiento multiproceso con `torchrun`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Resolucion entrada/salida | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Climate2Weather | Difusión por puntuaciones | 8x8/6h a 128x128/1h | Probabilístico, multivariable, coherente | Apache 2.0 (repo); CC BY 4.0 (paper) | Pesos oficiales en GitHub de los autores; este repo no incluye pesos |
| Métodos deterministas de downscaling (p. ej. interpolación o CNN supervisada) | Regresión | Variable | Determinista, univariante o multivariable sin incertidumbre | Variable | Amplia |
| Modelos de downscaling por GAN | Generativo adversario | Variable | Probabilístico, riesgo de modos colapsados | Variable | Variable |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El repositorio de Hugging Face no incluye pesos entrenados en `weight/`; para uso real hay que acudir al repositorio oficial de GitHub de los autores.
- Esta implementación es una reproducción independiente y no declara compatibilidad con los pesos ni el código oficiales.
- El modelo está entrenado con COSMO-REA6 (2006-2013) sobre una región concreta; su generalización a otras regiones o periodos no está documentada en la información disponible.
- El condicionamiento a campos de modelo climático solo se aplica en inferencia, lo que puede introducir desajustes de distribución no cuantificados.
- Riesgo de generar campos físicamente inconsistentes pese al modelado conjunto; la evaluación con PIT y dispersión es necesaria antes de usar las salidas en producción.
- Idioma y documentación limitados al inglés.
- La licencia Apache 2.0 aplica al repositorio; el paper original es CC BY 4.0 y los pesos, código y datos oficiales quedan sujetos a sus propias licencias y términos.
- No es un modelo de lenguaje: no admite tool calling, agentes ni generación de texto.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/Climate2Weather
- Paper (DOI): https://doi.org/10.1038/s41612-025-01157-y
- Código y pesos oficiales: https://github.com/schmidtjonathan/Climate2Weather
