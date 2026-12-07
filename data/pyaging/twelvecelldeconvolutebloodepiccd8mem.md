# pyaging/twelvecelldeconvolutebloodepiccd8mem

## Resumen

`twelvecelldeconvolutebloodepiccd8mem` es un componente de deconvolucion celular publicado dentro del ecosistema pyaging, una libreria de relojes epigeneticos y predictores biologicos. No es un modelo de lenguaje: es un modelo de deconvolucion restringida basada en referencias que estima la proporcion de linfocitos T CD8+ de memoria en sangre a partir de datos de metilacion de ADN obtenidos con arrays EPIC (Illumina). El modelo procede del trabajo de Salas, Zhang, Koestler y colaboradores publicado en Nature Communications en 2022 sobre deconvolucion de alta resolucion de tipos celulares en sangre periferica.

El modelo es relevante para investigadores que trabajan en inmunologia y envejecimiento porque permite descomponer una muestra de sangre completa en proporciones de subtipos inmunitarios sin necesidad de citometria de flujo. Se integra en pipelines de relojes epigeneticos, donde la composicion celular es un factor de confusion importante que debe corregirse o cuantificarse. La implementacion de pyaging es un artefacto pequeno (repo de 0.0 GB) que contiene los coeficientes de regresion y la logica de prediccion, no un conjunto de pesos neuronales.

Un detalle tecnico importante: la libreria original EPIC IDOL-Ext publicada usaba 1200 CpGs optimizados para recuperar proporciones conocidas en mezclas artificiales, mientras que pyaging hereda la sustitucion no documentada de Biolearn de 240 CpGs, cuyas filas comprenden 10 contrastes positivos y 10 negativos de metilacion maxima celula-frente-a-resto por subtipo y no son un subconjunto de los 1200 sondas publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Deconvolucion restringida basada en referencias (regresion con restricciones sobre coeficientes) |
| Parametros totales | No disponible (conjunto de coeficientes, no red neuronal) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de secuencia) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | MIT para el software pyaging; los pesos retienen los terminos de los autores originales |
| Formato de pesos | No disponible (artefacto de la libreria pyaging) |

## Arquitectura y entrenamiento

El modelo implementa una deconvolucion celular restringida basada en referencias. La entrada es un vector de valores de metilacion beta en sondas CpG medidas con el array EPIC; la salida es la proporcion estimada de linfocitos T CD8+ de memoria. La restriccion principal es que las proporciones estimadas deben ser no negativas y sumar uno (simplex constraint), lo que se resuelve mediante minimos cuadrados restringidos o programacion cuadratica segun la implementacion.

El entrenamiento se basa en una libreria de referencia de perfiles de metilacion especificos de cada tipo celular. La version publicada por Salas et al. (2022) selecciono 1200 CpGs optimizados para maximizar la recuperacion de proporciones conocidas en mezclas artificiales. La version que distribuye pyaging, sin embargo, usa la sustitucion de Biolearn de 240 CpGs (10 contrastes positivos y 10 negativos de metilacion maxima por subtipo), que no es un subconjunto de las 1200 sondas originales. Esta discrepancia es una advertencia metodologica relevante para la reproducibilidad.

## Capacidades

- Estimacion de la proporcion de linfocitos T CD8+ de memoria en sangre periferica a partir de metilacion de ADN con array EPIC.
- Especifico de Homo sapiens y de tejido de leucocitos de sangre purificados.
- Integracion directa con el ecosistema pyaging mediante `pya.pred.predict_age(adata, ["twelvecelldeconvolutebloodepiccd8mem"])`.
- Operacion sobre objetos AnnData, lo que facilita su uso en pipelines de analisis single-cell y bulk.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No procesa vision, audio ni texto.

## Casos de uso

- Correccion de composicion celular en estudios de reloj epigenetico: la proporcion de CD8+ de memoria se usa como covariable para separar el envejecimiento biologico del cambio en composicion inmunitaria.
- Inmunologia de poblaciones: estimar el porcentaje de CD8+ de memoria en cohortes grandes con datos de metilacion ya existentes, sin coste de citometria.
- Estudios de inmunosenescencia: cuantificar la expansion de memoria CD8+ asociada a la edad en biobancos con arrays EPIC.
- Control de calidad en experimentos de metilacion: detectar muestras con composicion celular atipica que podrian sesgar otros analisis.
- Analisis de asociacion entre composicion inmunitaria y fenotipos clinicos (por ejemplo, respuesta a vacunas o enfermedades autoinmunes) usando datos de metilacion retrospectivos.
- Reproduccion de analisis publicados: reimplementar el pipeline de Salas et al. (2022) dentro de pyaging para comparar resultados con la version original de 1200 CpGs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: la inferencia es una resolucion de minimos cuadrados restringidos sobre un vector de metilacion, ejecutable en CPU.
- VRAM estimada: 0 GB (no aplica).
- GPU recomendadas: no aplica.
- Cabe en cualquier consumer GPU y en CPU; el cuello de botella es la carga de la matriz de metilacion, no el modelo.
- Opciones de despliegue: Python con pyaging y AnnData; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza del calculo, se espera del orden de milisegundos por muestra en CPU, aunque no se confirma con datos.

## Comparativa con modelos similares

| Modelo | Predictor | CpGs | Licencia | Disponibilidad |
|---|---|---|---|---|
| twelvecelldeconvolutebloodepiccd8mem (pyaging) | CD8+ de memoria | 240 (sustitucion Biolearn) | MIT software; pesos con terminos de autores | Hugging Face, 58 descargas |
| EPIC IDOL-Ext (Salas et al., 2022) | Multiples subtipos inmunitarios | 1200 | Terminos de los autores | Publicacion y libreria original |
| Biolearn (implementacion heredada) | Multiples subtipos | 240 | No disponible | Libreria Biolearn |

No se dispone de datos de rendimiento comparativo entre estas implementaciones en la informacion proporcionada.

## Limitaciones y advertencias

- La implementacion de pyaging usa 240 CpGs de Biolearn en lugar de los 1200 CpGs publicados por Salas et al.; los resultados pueden no ser directamente comparables con la publicacion original.
- El modelo solo predice CD8+ de memoria; no descompone el resto de tipos celulares.
- Especifico de sangre periferica y array EPIC; no es valido para otros tejidos ni para plataformas de metilacion distintas (por ejemplo, 450K) sin validacion previa.
- La licencia MIT cubre el software pyaging, pero los pesos retienen los terminos de los autores originales; verificar antes de uso comercial.
- Riesgo de sesgo en cohortes con composicion inmunitaria extrema o muestras de baja calidad.
- No hay informacion sobre validacion en poblaciones no europeas ni sobre calibracion en distintos grupos de edad.
- Las proporciones estimadas son relativas al conjunto de tipos celulares de la referencia, no absolutas.

## Enlaces

- Hugging Face: https://huggingface.co/pyaging/twelvecelldeconvolutebloodepiccd8mem
- Catalogo de relojes pyaging: https://pyaging.readthedocs.io
- Paper de referencia: https://doi.org/10.1038/s41467-021-27864-7
