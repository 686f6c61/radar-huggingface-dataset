# pyaging/pipekelasticnet

## Resumen

pipekelasticnet es un reloj epigenético de regresión elastic net para la predicción de edad cronológica en humanos, publicado en 2022 por Orsolya Anna Pipek e István Csabai (Universidad Eötvös Loránd) y distribuido a través de la librería pyaging. El modelo opera sobre datos de metilación de ADN obtenidos con arrays (Illumina 27K, 450K y EPIC) y está diseñado como una revisión multi-tejido y multiplataforma de los relojes epigenéticos clásicos, corrigiendo problemas de extrapolación y sesgo de plataforma presentes en modelos anteriores.

A diferencia de los grandes modelos de lenguaje, no se trata de una red neuronal ni de un transformer: es un modelo estadístico lineal regularizado (elastic net) que selecciona un subconjunto reducido de sondas CpG con coeficientes no nulos. En concreto, retiene 239 CpGs de todos los elegibles, lo que lo convierte en un predictor extremadamente ligero (el repositorio ocupa 0,0 GB) y computacionalmente trivial de ejecutar.

Su relevancia actual reside en el ecosistema pyaging, que estandariza la ejecución de decenas de relojes epigenéticos bajo una misma interfaz (`pya.pred.predict_age`). Para investigadores en envejecimiento, biomarcadores y epigenética, pipekelasticnet ofrece un punto de referencia robusto y reproducible para estimar edad cronológica a partir de metilación, con la ventaja de funcionar sobre múltiples plataformas de array sin reentrenamiento específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion elastic net (modelo lineal regularizado, no neuronal) |
| Parametros totales | 239 coeficientes CpG no nulos (mas intercepto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada = vector de betas de metilacion) |
| Tipos de cuantizacion | no disponible (coeficientes en precision nativa; no se documenta cuantizacion) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT (software pyaging); los pesos conservan los terminos de los autores originales |
| Formato de pesos | no disponible (integrado en el paquete pyaging; tamano de repo 0,0 GB) |

## Arquitectura y entrenamiento

El modelo es una regresion elastic net, es decir, una regresion lineal con penalizacion combinada L1 y L2. La entrada es el vector de valores beta de metilacion de ADN por sonda CpG y la salida es una edad cronologica estimada en anos. El entrenamiento se realizo sobre todos los CpGs elegibles de un conjunto multi-tejido y multiplataforma, y el procedimiento de regularizacion retuvo 239 CpGs con coeficientes no nulos, descartando el resto.

La innovacion principal, descrita en el articulo de Journal of Mathematical Chemistry (2023), es la revision del modelo multi-tejido y multi-plataforma para datos de arrays de metilacion, orientada a mejorar la generalizacion entre plataformas (27K, 450K, EPIC) y a corregir sesgos de prediccion en edades extremas. No se documenta en la informacion disponible el numero exacto de muestras de entrenamiento, la composicion del dataset ni el uso de tecnicas de validacion cruzada especificas; tampoco se menciona RLHF, DPO ni decodificacion especulativa, que no aplican a este tipo de modelo.

## Capacidades

- Prediccion de edad cronologica en Homo sapiens a partir de datos de metilacion de ADN.
- Funcionamiento multi-tejido: no requiere especificar el tejido de origen de la muestra.
- Funcionamiento multiplataforma: disenado para arrays de metilacion (Illumina 27K, 450K y EPIC segun la descripcion del modelo).
- Integracion con pyaging mediante una unica llamada: `pya.pred.predict_age(adata, ["pipekelasticnet"])`.
- Entrada basada en AnnData, lo que facilita su uso en pipelines de analisis de celula unica y bulk ya existentes en Python.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto: no es un modelo generativo.
- No dispone de modo thinking ni de capacidades multilingues.

## Casos de uso

- Estudios de envejecimiento poblacional: estimar la edad cronologica de cohortes con datos de metilacion y compararla con la edad biologica para calcular aceleracion epigenetica.
- Control de calidad en biobancos: detectar muestras con metilacion atipica comparando la edad predicha con la edad registrada del donante.
- Investigacion multi-plataforma: aplicar el mismo reloj a datos generados con arrays 27K, 450K y EPIC sin reentrenar, gracias a su diseno multiplataforma.
- Analisis multi-tejido: procesar muestras de sangre, tejido solido u otros origenes con un unico modelo, simplificando pipelines heterogeneos.
- Reproducibilidad y benchmarking: usar el modelo como referencia ligera frente a relojes mas complejos dentro del catalogo de pyaging.
- Docencia y prototipado: ejecutar un reloj epigenetico completo en entornos con recursos minimos, ya que el modelo ocupa practicamente nada y no requiere GPU.
- Integracion en pipelines bioinformaticos: incorporar la prediccion como paso adicional en flujos de preprocesamiento de metilacion basados en AnnData.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo es una regresion lineal con 239 coeficientes y se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier consumer GPU y en cualquier CPU moderna, incluso en entornos con memoria muy limitada.
- Opciones de despliegue: paquete Python pyaging sobre AnnData; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles de forma oficial; por la naturaleza del modelo (producto escalar de 239 coeficientes) la inferencia es del orden de microsegundos por muestra, aunque este dato no esta publicado.

## Comparativa con modelos similares

| Modelo | Tipo | CpGs | Tejido | Plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| pipekelasticnet | Elastic net | 239 | Multi-tejido | Multi-plataforma | MIT (software) / terminos de autores (pesos) | Hugging Face via pyaging |
| Horvath 2013 | Elastic net | 353 | Multi-tejido | 27K/450K | no disponible en la informacion | Referencia clasica |
| Hannum 2013 | Elastic net | 71 | Sangre | 450K | no disponible en la informacion | Referencia clasica |
| PhenoAge (Levine 2018) | Elastic net | 513 | Sangre | 450K/EPIC | no disponible en la informacion | Referencia clasica |

La comparativa se limita a los relojes epigeneticos mas citados de la literatura; los datos de los modelos alternativos no provienen de la informacion proporcionada y deben verificarse en sus publicaciones originales.

## Limitaciones y advertencias

- Modelo especifico de Homo sapiens: no es valido para otras especies sin reentrenamiento.
- Requiere datos de metilacion de ADN en formato compatible con arrays Illumina; no acepta otras modalidades.
- Riesgo de sesgo por plataforma y por tejido no documentado en la informacion disponible; el propio articulo aborda la correccion de sesgos, pero no se detallan metricas de error.
- La prediccion es de edad cronologica, no de edad biologica ni de riesgo de mortalidad; no debe interpretarse como biomarcador clinico validado.
- Riesgo de extrapolacion en edades extremas (ninos y edades muy avanzadas) no cuantificado en la informacion disponible.
- Licencia MIT para el software pyaging, pero los pesos conservan los terminos de los autores originales: verificar condiciones antes de uso comercial.
- No es un modelo generativo: no soporta texto, codigo, vision ni agentes; cualquier uso en esos dominios es inadecuado.
- El repositorio tiene 43 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion aun limitada.

## Enlaces

- Hugging Face: https://huggingface.co/pyaging/pipekelasticnet
- Articulo: Pipek, O. A. y Csabai, I. "A revised multi-tissue, multi-platform epigenetic clock model for methylation array data." Journal of Mathematical Chemistry 61 (2023): 376-388. https://doi.org/10.1007/s10910-022-01381-4
- Catalogo de relojes pyaging: https://pyaging.readthedocs.io
