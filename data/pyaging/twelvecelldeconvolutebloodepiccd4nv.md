# pyaging/twelvecelldeconvolutebloodepiccd4nv

## Resumen

`twelvecelldeconvolutebloodepiccd4nv` es un modelo de deconvolucion celular basada en referencias para datos de metilacion de ADN, publicado dentro del ecosistema pyaging. No es un modelo de lenguaje: estima la proporcion de celulas T CD4+ naive en muestras de sangre periferica a partir de arrays EPIC de metilacion. Deriva del trabajo de Salas et al. (2022) sobre deconvolucion de alta resolucion del perfil inmunitario, y se distribuye empaquetado como un "clock" de pyaging.

El modelo implementa una deconvolucion restringida (constrained deconvolution) que devuelve una unica proporcion celular. Es relevante para investigadores en epigenetica y envejecimiento biologico porque permite descomponer la heterogeneidad celular de la sangre, un paso previo habitual en los relojes epigeneticos de edad, sin necesidad de citometria de flujo.

Un detalle tecnico importante: la libreria EPIC IDOL-Ext publicada originalmente usaba 1.200 CpGs optimizados para recuperar proporciones conocidas en mezclas artificiales, mientras que esta implementacion de pyaging hereda la sustitucion no documentada de Biolearn de 240 CpGs, cuyas filas corresponden a 10 contrastes positivos y 10 negativos de metilacion maxima celula-frente-a-resto por subtipo, y que no son un subconjunto de los 1.200 sondas publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Deconvolucion restringida basada en referencias (constrained projection / regression sobre matriz de referencias) |
| Parametros totales | no disponible (no es una red neuronal; el "modelo" es una matriz de coeficientes y un conjunto de sondas) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (no aplica; entrada numerica de metilacion) |
| Licencia | MIT (software pyaging); los pesos retienen los terminos de los autores originales |
| Formato de pesos | no disponible (artefacto empaquetado para la libreria pyaging) |

## Arquitectura y entrenamiento

El metodo es una deconvolucion celular basada en referencias: se parte de una matriz de referencias de perfiles de metilacion por tipo celular y se estima la mezcla de proporciones de una muestra problema mediante una proyeccion restringida (las proporciones deben sumar aproximadamente uno y ser no negativas). El modelo devuelve especificamente la proporcion de celulas T CD4+ naive en sangre de leucocitos purificados de Homo sapiens.

La libreria de sondas empleada es un punto critico. La publicacion original de Salas et al. (2022) describe una libreria EPIC IDOL-Ext de 1.200 CpGs seleccionados para optimizar la recuperacion de proporciones conocidas en mezclas artificiales. La implementacion de pyaging, en cambio, hereda de Biolearn una sustitucion de 240 CpGs no documentada, cuyas filas reproducen 10 contrastes positivos y 10 negativos de metilacion maxima celula-frente-a-resto por subtipo, y que no constituyen un subconjunto de las 1.200 sondas publicadas. No se dispone de informacion sobre el proceso de ajuste ni sobre metricas de validacion en la informacion proporcionada.

## Capacidades

- Estimacion de la proporcion de celulas T CD4+ naive a partir de datos de metilacion de ADN de sangre periferica en arrays EPIC.
- Integracion directa con el ecosistema pyaging mediante `pya.pred.predict_age(adata, ["twelvecelldeconvolutebloodepiccd4nv"])`.
- Trabajo sobre objetos AnnData, lo que facilita su encadenamiento con otros relojes epigeneticos y pasos de preprocesado.
- Especifico de especie humana (Homo sapiens) y de tejido de leucocitos sanguineos purificados.
- No soporta tool calling, agentes, generacion de texto ni capacidades multilingues: su entrada y salida son numericas.

## Casos de uso

- Correccion de heterogeneidad celular en relojes epigeneticos: antes de aplicar un reloj de edad sobre sangre completa, se estima la proporcion de CD4+ naive y se usa como covariable para evitar que los cambios de composicion celular confundan la senal de edad.
- Estudios de inmunosenescencia: cuantificar la depletion de celulas T naive con la edad en cohortes con metilacion de sangre periferica, sin citometria de flujo.
- Control de calidad de cohorts: detectar muestras con composicion leucocitaria atipica que puedan explicar outliers en analisis de metilacion diferencial.
- Analisis de asociacion epigenetica (EWAS): ajustar modelos por composicion celular estimada para reducir falsos positivos derivados de mezclas de tejidos.
- Reproducibilidad de pipelines: al estar empaquetado como clock de pyaging, permite fijar la version del estimador y reejecutar analisis de forma determinista.
- Docencia y prototipado en bioinformatica: ejemplo autocontenido de deconvolucion restringida sobre AnnData para cursos de analisis de metilacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No se aportan correlaciones con citometria de flujo, error absoluto medio ni comparaciones con la libreria original de 1.200 CpGs.

## Requisitos de hardware

- Inferencia en CPU: el modelo opera sobre matrices de metilacion y no requiere GPU.
- VRAM estimada: no aplica; consumo de memoria ligado al tamano del objeto AnnData (muestras x sondas).
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo consumer: si, sin requisitos graficos.
- Opciones de despliegue: Python con la libreria `pyaging` (y, por herencia, Biolearn); no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del numero de muestras y del preprocesado de metilacion.

## Comparativa con modelos similares

| Modelo | Tipo | CpGs | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| twelvecelldeconvolutebloodepiccd4nv (este) | Deconvolucion restringida, pyaging | 240 (sustitucion Biolearn) | Proporcion CD4+ naive | MIT (software); pesos con terminos de los autores | Hugging Face, via pyaging |
| EPIC IDOL-Ext (Salas et al., 2022) | Deconvolucion basada en referencias | 1.200 | Proporciones de multiples subtipos | Terminos de los autores originales | Publicacion y recursos de los autores |
| Biolearn (implementacion heredada) | Deconvolucion basada en referencias | 240 | Proporciones celulares | Segun Biolearn | Repositorio Biolearn |

La diferencia principal frente a la libreria original es el conjunto de sondas: 240 frente a 1.200, con criterio de seleccion distinto y no solapado como subconjunto. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- La libreria de 240 CpGs no es la publicada por los autores originales y no es un subconjunto de las 1.200 sondas; los resultados pueden no ser directamente comparables con estudios que usen EPIC IDOL-Ext.
- La sustitucion de sondas procede de Biolearn y aparece como no documentada, lo que dificulta la trazabilidad metodologica.
- Uso restringido a Homo sapiens y a leucocitos sanguineos purificados; no validado para otros tejidos ni especies.
- Diseñado para arrays EPIC; su comportamiento con otras plataformas de metilacion no esta descrito en la informacion disponible.
- Los pesos conservan los terminos de los autores originales; la licencia MIT de pyaging no relicencia dichos pesos, por lo que el uso comercial requiere revisar las condiciones originales.
- Riesgo de estimaciones sesgadas si la muestra presenta composiciones celulares fuera del rango de las referencias.
- Sin benchmarks publicados en la informacion disponible: no hay garantia cuantificada de precision frente a citometria de flujo.
- Modelo con muy baja adopcion (58 descargas, 0 likes) y sin pipeline declarado; conviene fijar versiones y validar localmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/twelvecelldeconvolutebloodepiccd4nv
- Catalogo de clocks de pyaging: https://pyaging.readthedocs.io
- Publicacion de referencia (Salas et al., Nature Communications, 2022): https://doi.org/10.1038/s41467-021-27864-7
