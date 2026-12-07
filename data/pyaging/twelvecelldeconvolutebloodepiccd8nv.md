# pyaging/twelvecelldeconvolutebloodepiccd8nv

## Resumen

`twelvecelldeconvolutebloodepiccd8nv` es un modelo de deconvolucion celular basada en referencias, publicado por el autor `pyaging` dentro del catalogo de relojes epigeneticos de la libreria pyaging. No es un modelo de lenguaje ni una red neuronal generativa: estima la proporcion de celulas T CD8+ naive en muestras de sangre periferica a partir de datos de metilacion de ADN obtenidos con arrays EPIC. El problema que resuelve es el de descomponer una senal de metilacion mezclada (sangre completa) en la contribucion de un subtipo celular concreto, algo relevante en inmunologia, estudios de envejecimiento y epidemiologia molecular.

El modelo se apoya en el trabajo de Salas et al. (Nature Communications, 2022) sobre deconvolucion mejorada de sangre periferica mediante metilacion de ADN. La implementacion de pyaging no reproduce exactamente la libreria publicada de 1.200 CpGs del EPIC IDOL-Ext, sino que hereda la sustitucion de 240 CpGs de Biolearn, cuyas filas corresponden a 10 contrastes positivos y 10 negativos de metilacion maxima celula-frente-a-resto por subtipo. Esa diferencia es importante para interpretar resultados y para la reproducibilidad.

El modelo es relevante para quien construye relojes epigeneticos o pipelines de inmunofenotipado con pyaging, porque se integra directamente en su API de prediccion y permite obtener proporciones celulares junto a las predicciones de edad. Su tamano de repositorio es practicamente nulo (0,0 GB), coherente con un modelo de coeficientes y no de pesos neuronales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | deconvolucion restringida basada en referencias (constrained projection / quadratic programming sobre coeficientes de referencia) |
| Parametros totales | no disponible (modelo de coeficientes, no de pesos neuronales; repositorio de 0,0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de valores beta de metilacion por CpG) |
| Tipos de cuantizacion | no aplica; los coeficientes se almacenan en el formato nativo de pyaging |
| Idiomas soportados | no aplica (no procesa texto); especie: Homo sapiens |
| Licencia | MIT para el software pyaging; los pesos retienen los terminos de los autores originales y no se relicencian |
| Formato de pesos | artefacto pyaging (coeficientes de referencia cargados via `pya.pred.predict_age`) |

## Arquitectura y entrenamiento

Se trata de un metodo de deconvolucion celular basado en referencias: dado un perfil de metilacion de una muestra mixta (sangre periferica), el modelo resuelve un problema de proyeccion restringida sobre una matriz de referencias de subtipos celulares, de modo que las proporciones estimadas sean no negativas y sumen de forma coherente. La salida concreta de este modelo es la proporcion de celulas T CD8+ naive.

La referencia utilizada en pyaging es la sustitucion de 240 CpGs procedente de Biolearn, no la libreria publicada de 1.200 CpGs del EPIC IDOL-Ext. Segun la model card, las filas de esa matriz de 240 CpGs comprenden de forma reproducible 10 contrastes positivos y 10 negativos de metilacion maxima celula-frente-a-resto por subtipo, y no son un subconjunto de los 1.200 probes publicados. No se documentan en la informacion disponible detalles sobre proceso de ajuste, funcion de perdida exacta ni validacion interna del modelo de pyaging.

## Capacidades

- Estimacion de la proporcion de celulas T CD8+ naive en muestras de sangre periferica a partir de metilacion de ADN.
- Entrada especifica para datos de arrays EPIC (EPIC-array blood methylation).
- Integracion nativa en el ecosistema pyaging mediante `pya.pred.predict_age(adata, ["twelvecelldeconvolutebloodepiccd8nv"])`.
- Uso sobre objetos AnnData, lo que permite combinarlo con otros relojes epigeneticos del catalogo.
- Aplicable a estudios de inmunofenotipado de alta resolucion en Homo sapiens, tejido de leucocitos de sangre purificados.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Inmunofenotipado en cohortes epidemiologicas: estimar la fraccion de CD8+ naive en cientos o miles de muestras de metilacion ya existentes, sin necesidad de citometria de flujo, usando la API de pyaging sobre AnnData.
- Correccion de composicion celular en estudios de asociacion epigenetica (EWAS): incluir la proporcion estimada como covariable para controlar la heterogeneidad celular de la sangre completa.
- Investigacion en envejecimiento inmunologico: comparar la proporcion de CD8+ naive entre grupos de edad o de exposicion, dado que el agotamiento del repertorio naive es un marcador del envejecimiento del sistema inmune.
- Construccion de relojes epigeneticos compuestos: combinar esta salida con otras predicciones del catalogo de pyaging para modelar edad biologica ajustada por composicion inmunitaria.
- Control de calidad de biobancos: detectar muestras con composicion leucocitaria atipica que puedan indicar problemas de purificacion o de procesamiento.
- Reproduccion y auditoria metodologica: al documentarse explicitamente la diferencia entre la referencia de 240 CpGs y los 1.200 CpGs publicados, el modelo sirve para estudiar la sensibilidad de las estimaciones a la eleccion de la libreria de referencias.
- Analisis secundario de datos publicos: reutilizar matrices de metilacion EPIC depositadas en repositorios para obtener una variable de composicion celular adicional sin coste experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de correlacion con citometria, error absoluto medio ni comparaciones cuantitativas frente a otras implementaciones de deconvolucion.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo no se ejecuta en GPU por defecto.
- GPU recomendadas: no aplica. La carga de coeficientes y la proyeccion restringida se ejecutan en CPU.
- Cabe en cualquier equipo de consumo: el repositorio ocupa 0,0 GB y el coste computacional dominante es la lectura de la matriz de metilacion y el ajuste por muestra.
- Opciones de despliegue: pyaging sobre Python con AnnData; no es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles. En la practica, el tiempo dependera del numero de muestras y de CpGs de la matriz AnnData, no del modelo en si.

## Comparativa con modelos similares

| Modelo | Enfoque | Salida | Referencia de CpGs | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| twelvecelldeconvolutebloodepiccd8nv (pyaging) | deconvolucion restringida basada en referencias | CD8+ naive | 240 CpGs (sustitucion de Biolearn) | MIT (software); pesos con terminos de los autores | Hugging Face, via pyaging |
| Implementacion original de Salas et al. 2022 (EPIC IDOL-Ext) | deconvolucion basada en referencias | Multiples subtipos leucocitarios | 1.200 CpGs publicados | Segun publicacion original | Publicacion y material suplementario |
| Biolearn (implementacion de referencia) | deconvolucion basada en referencias | Multiples subtipos leucocitarios | 240 CpGs, no documentados en origen | Segun proyecto Biolearn | Repositorio Biolearn |

No se dispone de datos de rendimiento comparado entre estas implementaciones en la informacion proporcionada.

## Limitaciones y advertencias

- La referencia de 240 CpGs de Biolearn no es un subconjunto de los 1.200 CpGs publicados por los autores originales, por lo que los resultados pueden diferir de los del metodo publicado y no son directamente equiparables.
- La model card califica esa sustitucion como "undocumented" en Biolearn, lo que limita la trazabilidad metodologica de la matriz de referencias.
- El modelo predice una unica poblacion (CD8+ naive); no sustituye a una deconvolucion completa de subtipos leucocitarios.
- Entrada restringida a metilacion de sangre periferica con arrays EPIC; no es aplicable a otros tejidos, otras plataformas de array ni a datos de RNA-seq.
- No se documentan en la informacion disponible sesgos poblacionales, de sexo o de ancestria en las estimaciones.
- Riesgo de estimaciones sesgadas si la muestra no procede de leucocitos de sangre purificados o si la calidad de la metilacion es baja.
- La licencia MIT cubre el software pyaging, pero no relicencia los pesos, que conservan los terminos de los autores originales; verificar condiciones antes de uso comercial.
- El modelo tiene un uso muy limitado (58 descargas, 0 likes) y no se han publicado validaciones independientes en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/twelvecelldeconvolutebloodepiccd8nv
- Catalogo de relojes de pyaging: https://pyaging.readthedocs.io
- Publicacion de referencia (Salas et al., Nature Communications, 2022): https://doi.org/10.1038/s41467-021-27864-7
