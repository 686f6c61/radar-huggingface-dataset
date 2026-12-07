# pyaging/twelvecelldeconvolutebloodepiceos

## Resumen

`twelvecelldeconvolutebloodepiceos` es un modelo de deconvolucion celular basada en referencias que estima la proporcion de eosinofilos en sangre a partir de datos de metilacion de ADN obtenidos con arrays EPIC. Lo desarrolla el equipo de pyaging y se distribuye como un artefacto de su catalogo de relojes biologicos (aging clocks), reempaquetado para su uso directo desde la libreria Python pyaging. No es un modelo de lenguaje ni una red neuronal generativa: es un modelo estadistico de deconvolucion restringida que devuelve una unica proporcion celular.

El modelo se apoya en el trabajo publicado por Salas et al. (Nature Communications, 2022) sobre perfilado inmunitario de alta resolucion mediante metilacion de ADN en sangre periferica. La implementacion de pyaging no usa la libreria publicada de 1.200 CpGs de EPIC IDOL-Ext, sino una sustitucion no documentada de 240 CpGs heredada de Biolearn, compuesta por 10 contrastes positivos y 10 negativos de metilacion maxima celula-frente-al-resto por subtipo. Este detalle es relevante porque condiciona la reproducibilidad respecto al metodo original.

Su interes practico es acotado pero concreto: permite obtener una estimacion de eosinofilos dentro de pipelines de analisis epigenomico que ya usan pyaging, sin necesidad de reimplementar el algoritmo de deconvolucion. El repositorio es de 0,0 GB, con 57 descargas y ninguna interaccion social, lo que refleja un uso de nicho dentro de la comunidad de bioinformatica epigenetica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Deconvolucion restringida basada en referencias (constrained deconvolution), no neuronal |
| Parametros totales | no disponible (modelo estadistico, sin pesos neuronales) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT para el software pyaging; los pesos conservan los terminos de los autores originales |
| Formato de pesos | no disponible; artefacto consumible via libreria pyaging |
| Especie | Homo sapiens |
| Tejido | leucocitos de sangre purificados |
| Tipo de dato de entrada | metilacion de ADN (array EPIC) |
| Salida | proporcion de eosinofilos |
| Ano del metodo original | 2022 |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

El metodo subyacente es una deconvolucion celular restringida basada en referencias: dado un perfil de metilacion de una muestra de sangre completa, se descompone como combinacion lineal de perfiles de referencia de tipos celulares, imponiendo restricciones (proporciones no negativas que suman uno) para obtener estimaciones interpretables. La salida concreta de este artefacto es la proporcion de eosinofilos.

La referencia de CpGs es el punto critico. La libreria publicada EPIC IDOL-Ext selecciono 1.200 CpGs optimizados para recuperar proporciones conocidas en mezclas artificiales. La implementacion de pyaging, en cambio, hereda de Biolearn una sustitucion de 240 CpGs no documentada, cuyas filas se componen de forma reproducible por 10 contrastes positivos y 10 negativos de metilacion maxima por subtipo, y que no es un subconjunto de los 1.200 sondas publicados. No se dispone de informacion sobre el proceso de ajuste, validacion ni datos de entrenamiento adicionales en la documentacion proporcionada.

## Capacidades

- Estimacion de la proporcion de eosinofilos en muestras de sangre a partir de metilacion de ADN con array EPIC.
- Integracion directa en el ecosistema pyaging mediante `pya.pred.predict_age(adata, ["twelvecelldeconvolutebloodepiceos"])`.
- Operacion sobre objetos AnnData, lo que facilita su encadenamiento con otros relojes y transformaciones del mismo pipeline.
- Salida escalar interpretable como fraccion celular, adecuada para analisis diferenciales y correlaciones.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.
- No tiene capacidades multilingues: no procesa lenguaje natural.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Perfilado inmunitario en cohortes epigenomicas: aplicar el modelo sobre matrices de metilacion EPIC ya procesadas para obtener la fraccion de eosinofilos por muestra y estudiar su variabilidad entre individuos.
- Correccion de confusión celular en estudios de relojes epigeneticos: usar la proporcion estimada como covariable para descontar el efecto de la composicion leucocitaria en estimaciones de edad biologica.
- Analisis de inflamacion y alergia: correlacionar la proporcion de eosinofilos con fenotipos clinicos en estudios de asma, rinitis o enfermedades eosinofilicas, donde este tipo celular es un biomarcador relevante.
- Control de calidad de muestras de sangre: detectar desviaciones atipicas en la composicion leucocitaria que sugieran problemas de procesamiento o poblaciones celulares aberrantes.
- Reproduccion de pipelines Biolearn existentes: al heredar la libreria de 240 CpGs de Biolearn, permite mantener la coherencia con analisis previos construidos sobre esa base.
- Docencia y prototipado en bioinformatica: ejemplo compacto de deconvolucion restringida dentro de un flujo pyaging, util para ensenar el metodo sin gestionar dependencias adicionales.
- Comparacion de metodos de deconvolucion: contrastar las estimaciones de este artefacto con las obtenidas mediante la libreria EPIC IDOL-Ext publicada de 1.200 CpGs para cuantificar el impacto de la sustitucion de sondas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: es un modelo estadistico de deconvolucion sobre un vector de metilacion, no una red neuronal.
- VRAM estimada: 0 GB; el consumo es de CPU y memoria RAM, dominado por el tamano de la matriz AnnData de entrada.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo consumer, incluidos portatiles de gama baja, siempre que la matriz de metilacion quepa en memoria.
- Opciones de despliegue: instalacion de pyaging via pip y ejecucion en Python; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del numero de muestras y del numero de CpGs de la matriz de entrada.

## Comparativa con modelos similares

| Modelo | Tipo | CpGs de referencia | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| twelvecelldeconvolutebloodepiceos (pyaging) | Deconvolucion restringida | 240 (heredadas de Biolearn) | Eosinofilos | MIT (software); pesos con terminos originales | Hugging Face, via pyaging |
| EPIC IDOL-Ext (Salas et al., 2022) | Deconvolucion restringida | 1.200 (publicadas) | Multiples tipos celulares | Terminos de los autores originales | Publicacion y recursos del estudio |
| Relojes epigeneticos de pyaging (otros artefactos) | Regresion sobre metilacion | Variable | Edad biologica u otras metricas | MIT (software) | Hugging Face, via pyaging |

La diferencia principal frente a EPIC IDOL-Ext es la libreria de sondas: 240 CpGs no documentadas frente a 1.200 publicadas y validadas sobre mezclas artificiales. No se dispone de datos de rendimiento comparativo entre ambas implementaciones en la informacion proporcionada.

## Limitaciones y advertencias

- La libreria de 240 CpGs no esta documentada y no es un subconjunto de la publicada de 1.200; los resultados pueden no ser directamente comparables con los del metodo original de Salas et al.
- El modelo estima una unica poblacion celular (eosinofilos); no proporciona un perfil inmunitario completo.
- Entrenado y validado para sangre periferica humana con leucocitos purificados y arrays EPIC; su aplicacion a otros tejidos, especies o plataformas de metilacion no esta respaldada por la documentacion.
- Riesgo de sesgo poblacional y tecnico: no se documentan caracteristicas de la cohorte de referencia ni del proceso de seleccion de contraste.
- La licencia MIT cubre el software pyaging, pero no relicencia los pesos, que conservan los terminos de los autores originales; verificar condiciones antes de uso comercial.
- Sin datos publicados de benchmarks, validacion independiente ni metricas de error en la informacion disponible.
- El modelo no procesa lenguaje natural ni admite prompts; cualquier expectativa de uso como modelo generativo es incorrecta.
- Proyecto de muy baja adopcion (57 descargas, 0 likes), sin garantias de mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/twelvecelldeconvolutebloodepiceos
- Catalogo de relojes de pyaging: https://pyaging.readthedocs.io
- Publicacion de referencia (Salas et al., Nature Communications, 2022): https://doi.org/10.1038/s41467-021-27864-7
