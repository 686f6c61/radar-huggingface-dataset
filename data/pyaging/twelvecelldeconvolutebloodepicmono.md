# pyaging/twelvecelldeconvolutebloodepicmono

## Resumen

`twelvecelldeconvolutebloodepicmono` es un modelo de deconvolucion celular basado en referencias, publicado por el proyecto pyaging, que estima la proporcion de monocitos en sangre periferica a partir de datos de metilacion de ADN obtenidos con arrays EPIC (Illumina MethylationEPIC). No es un modelo de lenguaje ni una red neuronal generativa: es un estimador estadistico de mezclas celulares, derivado del trabajo de Salas et al. (2022) sobre deconvolucion inmunitaria de alta resolucion, empaquetado como artefacto consumible desde la libreria pyaging.

El modelo resuelve un problema concreto de la investigacion en envejecimiento y epigenetica: separar la senal de metilacion de un tejido heterogeneo (sangre completa) en las proporciones de sus subtipos leucocitarios, en este caso unicamente monocitos. La estimacion de composicion celular es un paso previo habitual en los relojes epigeneticos, ya que las variaciones en la mezcla de leucocitos confunden la senal de edad biologica.

Es relevante por su trazabilidad metodologica: la model card documenta de forma explicita una discrepancia entre la libreria publicada (EPIC IDOL-Ext, 1.200 CpGs seleccionados para optimizar la recuperacion de proporciones conocidas en mezclas artificiales) y la implementacion que hereda pyaging desde Biolearn, con 240 CpGs no documentados y que no son un subconjunto de los 1.200 originales. Esa transparencia sobre la procedencia de las caracteristicas es el principal valor tecnico de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Deconvolucion restringida basada en referencias (regresion sobre firmas de metilacion de referencia, no red neuronal) |
| Parametros totales | No disponible (el artefacto son coeficientes y una lista de CpGs, no pesos densos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada: vector de valores beta de metilacion por muestra) |
| Tipos de cuantizacion | No aplica; los valores beta son continuos en el rango [0, 1] |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | MIT para el empaquetado pyaging; los pesos conservan los terminos de los autores originales y la licencia de pyaging no los relicencia |
| Formato de pesos | No disponible (artefacto cargado via `pyaging`; el repo ocupa 0.0 GB) |

## Arquitectura y entrenamiento

El metodo subyacente es una deconvolucion celular con restricciones: se parte de una libreria de referencia de perfiles de metilacion especificos de cada subtipo leucocitario y se resuelve, para cada muestra, un sistema de mezcla en el que las proporciones deben ser no negativas y sumar uno. La salida es una unica proporcion escalar (monocitos) sobre el total de leucocitos.

La libreria de referencia publicada por Salas et al. (2022), denominada EPIC IDOL-Ext, emplea 1.200 CpGs seleccionados para optimizar la recuperacion de proporciones conocidas en mezclas artificiales. La implementacion de pyaging, en cambio, hereda de Biolearn una sustitucion de 240 CpGs sin documentar, cuyas filas corresponden de forma reproducible a 10 contrastes positivos y 10 negativos de maxima diferencia de metilacion celula-frente-al-resto por subtipo, y que no constituyen un subconjunto de los 1.200 sondas publicados. Esta diferencia es la innovacion (y el caveat) tecnico central del artefacto: no hay evidencia publicada en la informacion disponible sobre el impacto de ese cambio en la precision de la estimacion.

No se dispone de informacion sobre el numero de muestras de entrenamiento, la composicion exacta del dataset ni si hubo ajuste posterior; la model card solo declara especie (Homo sapiens), tejido (leucocitos de sangre purificados), tipo de dato (metilacion de ADN) y ano (2022).

## Capacidades

- Estimacion de la proporcion de monocitos en muestras de sangre periferica perfiladas con arrays EPIC.
- Entrada basada en valores beta de metilacion de ADN, no en texto ni imagenes.
- Integracion nativa con el ecosistema pyaging mediante `pya.pred.predict_age(adata, ["twelvecelldeconvolutebloodepicmono"])`.
- Operacion sobre objetos AnnData, lo que permite encadenarlo con otros relojes epigeneticos del catalogo pyaging en un mismo pipeline.
- Soporte de datos de metilacion derivados de leucocitos purificados, segun la declaracion de tejido del autor.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni capacidades multilingues.

## Casos de uso

- Correccion de confusores en relojes epigeneticos: estimar la fraccion de monocitos de cada muestra antes de ajustar un reloj de edad, y usarla como covariable para evitar que la heterogeneidad celular infle o enmascare la senal de edad biologica.
- Estudios de inmunosenescencia: cuantificar el desplazamiento de la proporcion de monocitos en cohortes longitudinales y correlacionarlo con fenotipos de envejecimiento, dado que el modelo devuelve una unica proporcion interpretable.
- Control de calidad de cohortes: detectar muestras con composicion leucocitaria atipica (por ejemplo, fracciones de monocitos fuera del rango esperado en sangre periferica) que puedan indicar problemas de purificacion o de hibridacion del array.
- Analisis de datos publicos de metilacion: aplicar el estimador sobre series depositadas en GEO o ArrayExpress que usen plataforma EPIC, sin necesidad de reentrenar, al estar empaquetado como artefacto de pyaging.
- Reproducibilidad de pipelines Biolearn: al heredar exactamente la sustitucion de 240 CpGs de Biolearn, permite replicar resultados de pipelines existentes construidos sobre esa libreria y auditar diferencias frente a la version publicada de 1.200 CpGs.
- Docencia y validacion metodologica: usar el contraste entre las dos librerias de CpGs como caso de estudio de sensibilidad de la deconvolucion a la seleccion de caracteristicas en cursos de bioinformatica epigenetica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de correlacion con proporciones reales, error absoluto medio ni comparaciones frente a la libreria IDOL-Ext de 1.200 CpGs.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; la inferencia es una operacion matricial de baja dimension sobre un vector de valores beta, ejecutable en CPU.
- GPU recomendadas: no se requieren. Cualquier CPU moderna es suficiente; una GPU solo tendria sentido si se procesan lotes muy grandes de muestras dentro de un pipeline mayor.
- Cabe en GPU consumer: si, aunque es innecesario; el cuello de botella es la carga y el preprocesado de los datos de metilacion, no el modelo.
- Opciones de despliegue: libreria `pyaging` sobre Python con objetos AnnData; no aplican vLLM, llama.cpp, Ollama ni TGI, que estan disenados para modelos generativos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Predictor | CpGs | Licencia | Disponibilidad |
|---|---|---|---|---|
| twelvecelldeconvolutebloodepicmono (pyaging) | Proporcion de monocitos | 240 (herencia Biolearn, no documentados) | MIT en el empaquetado; pesos con terminos de los autores | Hugging Face, via pyaging |
| EPIC IDOL-Ext (Salas et al., 2022) | Proporciones de multiples subtipos leucocitarios | 1.200 (seleccion documentada) | Terminos de los autores originales | Publicacion y recursos del paper |
| Relojes epigeneticos de composicion celular en Biolearn | Proporciones celulares | Variable | Segun implementacion | Libreria Biolearn |

La comparativa directa con otros estimadores de composicion celular (por ejemplo, variantes de CIBERSORT o HEpiDISH) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo predice monocitos; no devuelve el resto de subtipos leucocitarios, por lo que no sustituye a una deconvolucion completa.
- La lista de 240 CpGs heredada de Biolearn no esta documentada y no es un subconjunto de las 1.200 sondas publicadas por los autores, lo que impide asumir equivalencia con los resultados del paper original.
- No hay metricas publicadas de precision, sesgo ni calibracion para esta implementacion concreta.
- Declarado para leucocitos de sangre purificados; su aplicacion a sangre completa sin correccion o a otros tejidos no esta validada en la informacion disponible.
- Dependiente de la plataforma EPIC; el uso con arrays 450K u otras tecnologias requeriria verificacion no documentada.
- La licencia MIT cubre el software pyaging, no los pesos, que retienen los terminos de los autores originales; conviene revisar esos terminos antes de un uso comercial.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero existe riesgo de extrapolacion silenciosa si se aplica a distribuciones celulares fuera del dominio de referencia.
- Ausencia de pipeline declarado en Hugging Face y cero likes, con 56 descargas: senal de adopcion muy baja y escasa validacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/twelvecelldeconvolutebloodepicmono
- Catalogo de relojes pyaging: https://pyaging.readthedocs.io
- Paper de referencia (Salas et al., 2022, Nature Communications): https://doi.org/10.1038/s41467-021-27864-7
