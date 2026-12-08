# pyaging/systemsagelung

## Resumen

Systemsagelung es el componente especifico del sistema pulmonar del reloj epigenetico "Systems Age", un score de edad biologica calculado sobre metilacion de ADN en sangre completa. Lo desarrolla el equipo de Sehgal, Markov, Qin y colaboradores, y se distribuye empaquetado para la libreria pyaging, que actua como catalogo y motor de inferencia de relojes epigeneticos. El modelo no es una red neuronal ni un transformer: es un pipeline clasico de analisis de componentes principales (PCA) seguido de regresion elastic net sobre caracteristicas de metilacion.

El problema que resuelve es la heterogeneidad del envejecimiento: en lugar de un unico reloj global, Systems Age descompone la edad biologica en 11 sistemas fisiologicos, y este artefacto cubre la parte pulmonar. La salida se expresa en una escala asimilable a anos de edad, lo que facilita la interpretacion clinica y epidemiologica. Es relevante para investigadores que trabajan en envejecimiento, enfermedad pulmonar cronica y biomarcadores epigeneticos, y que necesitan un componente reproducible y estandarizado dentro de un pipeline de pyaging.

El repositorio ocupa 8,1 GB y tiene un uso muy limitado en Hugging Face (43 descargas, 0 likes), lo que refleja su naturaleza de artefacto de investigacion mas que de modelo de proposito general. La licencia del codigo es MIT, pero los pesos conservan los terminos de los autores originales y estan restringidos a uso de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PCA + regresion elastic net |
| Parametros totales | no disponible (modelo lineal sobre componentes principales; numero de coeficientes no publicado en la informacion disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de valores de metilacion, no secuencias) |
| Tipos de cuantizacion | no disponible (no aplica a un modelo lineal; los pesos se almacenan en el formato nativo de pyaging) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT para el codigo; pesos restringidos a uso de investigacion bajo los terminos de los autores |
| Formato de pesos | no disponible en la informacion proporcionada; empaquetado para pyaging (repositorio de 8,1 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura en dos etapas: primero una reduccion de dimensionalidad mediante PCA sobre las betas de metilacion de ADN, y despues una regresion elastic net (combinacion de regularizacion L1 y L2) que predice la edad del sistema pulmonar. Este diseno es habitual en relojes epigeneticos porque maneja decenas o cientos de miles de CpGs con alta colinealidad y produce coeficientes dispersos e interpretables.

Segun la model card, el score se construye a partir de biomarcadores del sistema pulmonar y se entrena contra mortalidad, devolviendo la prediccion en una escala tipo edad. La especie es Homo sapiens y el tejido de entrada es sangre completa. No se especifican en la informacion disponible el numero de muestras de entrenamiento, la composicion del dataset, el numero de CpGs retenidos tras el PCA ni si hubo ajuste por covariables (edad cronologica, sexo, celularidad). Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio esquema PCA + elastic net.

## Capacidades

- Prediccion de edad biologica del sistema pulmonar a partir de datos de metilacion de ADN en sangre completa.
- Salida en escala asimilable a anos, lo que permite comparar la edad pulmonar estimada con la edad cronologica.
- Integracion directa con pyaging mediante `pya.pred.predict_age(adata, ["systemsagelung"])`.
- Forma parte de un conjunto de 11 scores de sistemas fisiologicos, lo que permite analisis de heterogeneidad del envejecimiento entre organos.
- No soporta generacion de texto, codigo, matematicas, vision ni audio.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingues: no procesa lenguaje natural.
- No dispone de modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Estudios de envejecimiento pulmonar: aplicar el score a cohortes con metilacion de sangre completa para cuantificar si la edad pulmonar estimada se desvia de la cronologica en fumadores, exposiciones ocupacionales o contaminacion atmosferica.
- Investigacion en EPOC y fibrosis pulmonar: usar el componente pulmonar de Systems Age como variable respuesta o mediadora en analisis de asociacion entre exposicion y deterioro funcional respiratorio.
- Analisis multi-sistema: combinar systemsagelung con los otros 10 componentes de Systems Age en pyaging para estudiar que organos envejecen de forma acelerada en un mismo individuo.
- Epidemiologia del envejecimiento: emplear el score como covariable o fenotipo intermedio en modelos de supervivencia, dado que el entrenamiento original incorpora informacion de mortalidad.
- Validacion y reproducibilidad metodologica: servir como referencia publica para replicar el pipeline PCA + elastic net en nuevos datasets de metilacion, comparando coeficientes y estabilidad.
- Farmacologia del envejecimiento: medir cambios en la edad pulmonar estimada antes y despues de intervenciones (cese del tabaquismo, rehabilitacion respiratoria) en ensayos pequenos con datos epigeneticos.
- Docencia y formacion en bioinformatica: ejemplo didactico de reloj epigenetico especifico de organo integrado en un ecosistema estandar como pyaging.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; es un modelo lineal ejecutado en CPU. La inferencia requiere memoria RAM proporcional a la matriz de metilacion de entrada (del orden de GB para cohortes grandes), no VRAM de GPU.
- GPU recomendadas: ninguna necesaria. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) solo aportaria ventaja si el pipeline de pyaging se acelera con frameworks que la aprovechen, algo no documentado.
- Cabe en GPU consumer: si, aunque el calculo es viable en CPU; el cuello de botella es el preprocesado de las betas de metilacion, no el modelo.
- Opciones de despliegue: pyaging como via principal; el repositorio de 8,1 GB sugiere pesos y artefactos auxiliares que se descargan desde Hugging Face. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles. Al ser PCA + elastic net, la prediccion por muestra es una operacion de producto matricial y deberia ser del orden de milisegundos una vez cargados los artefactos; el coste dominante es la carga inicial y la preparacion de datos.

## Comparativa con modelos similares

| Modelo | Tipo | Predictor | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| systemsagelung | PCA + elastic net | Edad del sistema pulmonar | Metilacion de ADN, sangre completa | MIT (codigo); pesos solo investigacion | Hugging Face / pyaging |
| Relojes epigeneticos clasicos (Horvath, Hannum) | Elastic net sobre CpGs | Edad cronologica global | Metilacion de ADN, multiples tejidos | Terminos de los autores originales | Distribuciones academicas y paquetes R/Python |
| PhenoAge / GrimAge | Regresion penalizada sobre CpGs y biomarcadores | Edad fenotipica / mortalidad | Metilacion de ADN y variables clinicas | Terminos de los autores originales | Distribuciones academicas |
| Otros componentes de Systems Age | PCA + elastic net | Edad de otros sistemas fisiologicos | Metilacion de ADN, sangre completa | Terminos de los autores originales | pyaging |

La comparacion con modelos de lenguaje no procede: systemsagelung no compite en tareas de generacion o razonamiento, sino en prediccion de edad biologica a partir de datos epigeneticos. Frente a los relojes globales, su ventaja es la especificidad de organo; su desventaja es que depende de la calidad y armonizacion de las betas de metilacion y de la plataforma utilizada.

## Limitaciones y advertencias

- Restriccion de uso: los pesos no se relicencian bajo MIT; quedan limitados a investigacion segun los terminos de los autores, lo que impide su uso comercial directo sin autorizacion.
- No es un dispositivo medico: la salida es una estimacion de investigacion y no debe usarse para diagnostico, pronostico individual ni decisiones clinicas.
- Dependencia de la plataforma: los relojes de metilacion son sensibles al array utilizado (por ejemplo, 450K frente a EPIC), al pipeline de normalizacion y al control de calidad; los resultados pueden no ser comparables entre laboratorios.
- Sesgo de tejido: entrenado en sangre completa; no se garantiza su validez en otros tejidos ni en poblaciones con composicion celular muy alterada (por ejemplo, leucocitosis marcada).
- Sesgo poblacional: no se documenta la diversidad ancestral de la cohorte de entrenamiento; la calibracion puede degradarse en poblaciones no representadas.
- Interpretacion limitada: la escala tipo edad no equivale a una medicion funcional respiratoria (espirometria); es un constructo estadistico derivado de metilacion y mortalidad.
- Riesgo de sobreajuste y de colinealidad residual: aunque la elastic net mitiga parte del problema, la estabilidad de los coeficientes ante nuevas cohortes no se documenta en la informacion disponible.
- Escasa validacion externa publica en el repositorio: no hay benchmarks ni metricas reportadas en la model card.
- Mantenimiento y soporte: 43 descargas y 0 likes indican una comunidad minima; la documentacion depende del proyecto pyaging y del articulo original.
- Trazabilidad: conviene citar el articulo de Nature Aging y verificar la version de los pesos, dado que el repositorio se actualizo meses despues de su creacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/systemsagelung
- Catalogo de relojes de pyaging: https://pyaging.readthedocs.io
- Articulo de referencia: https://doi.org/10.1038/s43587-025-00958-3
- Repositorio del proyecto pyaging: no disponible en la informacion proporcionada (referenciado a traves de la documentacion)
