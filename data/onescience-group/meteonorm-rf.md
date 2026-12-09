# OneScience-Group/MeteoNorm-RF

## Resumen

MeteoNorm-RF es una reproduccion de ingenieria del metodo de normalizacion meteorologica basado en random forests descrito en el articulo "Assessing the impact of clean air action on air quality trends in Beijing using a machine learning technique" (Atmospheric Chemistry and Physics, 2019), desarrollado originalmente por equipos de la University of Birmingham, la Chinese Academy of Sciences e instituciones colaboradoras. El modelo separa el efecto de la meteorologia de las tendencias de emisiones a largo plazo en la contaminacion atmosferica de Pekin, permitiendo evaluar el impacto real de las politicas de aire limpio.

Tecnicamente no es un modelo de lenguaje ni una red neuronal profunda: es un ensemble de random forests con seis salidas (una por contaminante) que estima concentraciones normalizadas meteorologicamente mediante remuestreo de condiciones meteorologicas dentro de horas coincidentes y ventanas estacionales cercanas. Trabaja con datos horarios de seis contaminantes en 12 estaciones de monitorizacion nacional de Pekin, junto con meteorologia aeroportuaria, y se complementa con analisis de tendencias Theil-Sen.

Su relevancia actual es metodologica y de reproducibilidad: el repositorio de OneScience-Group empaqueta el pipeline completo (generacion de datos sinteticos, entrenamiento, inferencia, evaluacion con metricas especificas de calidad del aire y visualizacion) sobre PyTorch, con soporte para GPU y DCU, y una licencia Apache 2.0 que facilita su reutilizacion en validacion de ingenieria y docencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random forest (ensemble de arboles de decision) con seis salidas, una por contaminante |
| Parametros totales | no disponible (no se especifica numero de arboles ni profundidad; el entrenamiento por defecto usa 12 arboles en lugar de los cientos del articulo) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; entrada tabular horaria con 21 caracteristicas) |
| Tipos de cuantizacion | no disponible (no aplica a random forests; el checkpoint se guarda como `.pkl`) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 (codigo); el articulo original esta bajo CC BY 4.0 |
| Formato de pesos | checkpoint pickle (`result/checkpoints/meteonorm_rf.pkl`); no se distribuyen pesos preentrenados |

## Arquitectura y entrenamiento

El modelo es un random forest multi-salida que predice concentraciones horarias de seis contaminantes a partir de 21 caracteristicas temporales, meteorologicas y de estacion. La innovacion central no esta en la arquitectura del aprendiz, sino en el procedimiento de normalizacion meteorologica: tras ajustar el bosque, se remuestrean las condiciones meteorologicas dentro de horas coincidentes y ventanas estacionales cercanas para generar ensembles de prediccion con meteorologia "normalizada", aislando asi la senal de emisiones de la variabilidad meteorologica. Sobre esas concentraciones normalizadas se aplica un analisis de tendencia Theil-Sen robusto.

El repositorio no incluye los datos reales del articulo: se distribuye un conjunto sintetico de validacion de ingenieria con 12 estaciones, seis contaminantes, 21 caracteristicas y frecuencia horaria, pero con el periodo reducido a 30 dias, preservando la estructura de emisiones, trafico, meteorologia y estaciones. El entrenamiento usa una particion fija 70/30 y soporta paralelismo de arboles a nivel de proceso, incluyendo ejecucion distribuida con `torchrun` en 8 procesos. No se documenta el numero de tokens ni composicion de dataset en el sentido de modelos generativos, ni fases de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Prediccion de concentraciones horarias de seis contaminantes atmosfericos a partir de variables temporales, meteorologicas y de estacion.
- Normalizacion meteorologica mediante remuestreo de condiciones climaticas en horas coincidentes y ventanas estacionales.
- Analisis de tendencias a largo plazo con el estimador robusto Theil-Sen para los seis contaminantes.
- Preservacion de diferencias estacionales, diurnas y entre estaciones en las predicciones normalizadas.
- Evaluacion con metricas especificas de calidad del aire: RMSE, R², FAC2, MB, MGE, NMB, NMGE, COE e IOA.
- Generacion de visualizaciones comparativas entre habilidad predictiva y tendencias normalizadas.
- Entrenamiento distribuido multi-GPU y multi-DCU mediante `torchrun`.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo thinking: no es un modelo generativo.

## Casos de uso

- Evaluacion de politicas de aire limpio: el modelo permite estimar cuanto de la mejora observada en la calidad del aire de Pekin se debe a reduccion real de emisiones y cuanto a cambios meteorologicos, aplicando normalizacion meteorologica y tendencias Theil-Sen sobre series historicas.
- Analisis de tendencias regulatorias: util para agencias ambientales que necesitan informes robustos de evolucion de seis contaminantes en 12 estaciones, con metricas estandarizadas (FAC2, IOA, NMB) que facilitan la comparacion entre periodos.
- Validacion de pipelines de datos ambientales: al preservar 12 estaciones, seis contaminantes, 21 caracteristicas y frecuencia horaria, sirve como banco de pruebas para verificar la integridad de nuevos datasets antes de sustituir los datos sinteticos por observaciones reales.
- Reproducibilidad cientifica: investigadores pueden reejecutar el metodo del articulo de 2019 con un pipeline empaquetado, comparando sus resultados con los publicados y adaptando hiperparametros del bosque.
- Docencia en ciencia de datos ambiental: el conjunto sintetico de 30 dias y el entrenamiento rapido permiten demostrar en clase el flujo completo de normalizacion meteorologica, metricas de calidad del aire y visualizacion sin necesidad de datos restringidos.
- Despliegue en infraestructura nacional (DCU/GPU): el soporte de DTK y `torchrun` con 8 procesos permite integrar el entrenamiento en clusters institucionales chinos ya existentes, validando paralelismo y checkpoints en produccion.
- Analisis de atribucion en estudios epidemiologicos: las concentraciones normalizadas meteorologicamente pueden alimentar modelos de exposicion que necesitan separar el efecto del clima del de las emisiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados sobre datos sinteticos validan unicamente la ingenieria y no representan el rendimiento formal del articulo; el articulo original (doi:10.5194/acp-19-11303-2019) contiene las metricas de referencia, pero no se reproducen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un random forest sobre datos tabulares, el coste es principalmente de CPU y memoria RAM, no de VRAM. El checkpoint por defecto (12 arboles) es de tamano reducido.
- GPU recomendadas: no se especifican modelos concretos; la model card recomienda GPU o DCU para entrenamiento e indica que una CPU basta para validacion de conectividad con la configuracion de muestra pequena.
- Cabe en GPU consumer: previsiblemente si, dado el caracter tabular y el reducido numero de arboles por defecto, aunque no se documenta una estimacion concreta.
- Opciones de despliegue: scripts propios (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`), `torchrun` para multi-GPU/multi-nodo, y el entorno `onescience[earth-gpu]` o `onescience[earth-dcu]`.
- DCU: requiere DTK 25.04.2 o superior (o la version recomendada por OneScience para el cluster actual).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MeteoNorm-RF (OneScience-Group) | Random forest multi-salida + normalizacion meteorologica | no disponible (12 arboles por defecto) | no aplica (entrada tabular horaria) | Apache 2.0 | Hugging Face, sin pesos preentrenados |
| Metodo original del articulo ACP 2019 | Random forest + remuestreo meteorologico | no disponible (cientos de arboles) | no aplica | CC BY 4.0 (paper) | Publicacion cientifica, sin codigo empaquetado |
| Modelos de calidad del aire basados en deep learning (p. ej. LSTM/CNN espacio-temporales) | Redes neuronales | variable, millones | variable | variable | Multiples repositorios |
| Modelos de dispersion fisica (CMAQ, CAMx) | Modelos fisico-quimicos | no aplica | no aplica | variable | Software cientifico |

La comparacion con modelos de deep learning o de dispersion fisica es solo orientativa: MeteoNorm-RF no compite en la misma categoria de rendimiento predictivo bruto, sino en capacidad de atribucion causal entre meteorologia y emisiones. No se dispone de datos numericos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; cualquier uso en ese sentido es inadecuado.
- Los datos incluidos son sinteticos y de 30 dias; los resultados obtenidos no representan observaciones oficiales ni el rendimiento del articulo. Es imprescindible sustituirlos por datos reales para cualquier conclusion cientifica.
- No se distribuyen pesos preentrenados: el articulo original no los proporciona y el repositorio no incluye nada en `weight/`. Cada usuario debe entrenar su propio bosque.
- El modelo esta especializado en Pekin (12 estaciones nacionales) y seis contaminantes; su transferencia a otras ciudades o redes de monitorizacion requiere reentrenamiento y validacion.
- El numero de arboles por defecto (12) es muy inferior al usado en el articulo (cientos), lo que reduce la estabilidad de las predicciones y de las tendencias estimadas.
- Riesgo de sobreajuste y de extrapolacion fuera del rango meteorologico observado en el remuestreo; las ventanas estacionales cercanas pueden no cubrir eventos extremos.
- Idioma de documentacion y datos: solo ingles.
- Licencia Apache 2.0 para el codigo, pero el articulo original esta bajo CC BY 4.0; citar adecuadamente ambas fuentes en trabajos derivados.
- El repositorio se declara como reproduccion independiente de ingenieria, no como version oficial de los autores del articulo.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/MeteoNorm-RF
- Articulo original: https://doi.org/10.5194/acp-19-11303-2019
- OneScience en GitHub: https://github.com/onescience-ai/OneScience
- OneSkills en GitHub: https://github.com/onescience-ai/oneskills
- OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- OneSkills en Gitee: https://gitee.com/onescience-ai/oneskills
- Entorno OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
