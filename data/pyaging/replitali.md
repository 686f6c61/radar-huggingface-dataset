# pyaging/replitali

## Resumen

replitali es un modelo de regresion elastic net publicado en el ecosistema pyaging que estima la historia replicativa acumulada relativa de celulas humanas primarias cultivadas a partir de datos de metilacion del ADN. No es un modelo de lenguaje ni una red neuronal: es un reloj biologico (aging clock) que predice el numero de duplicaciones poblacionales normalizadas a partir del estado de metilacion en dominios parcialmente metilados (PMD) comunes.

El modelo fue desarrollado originalmente por Endicott, Nolte, Shen y Laird en el trabajo publicado en Nature Communications en 2022, y pyaging lo distribuye como un artefacto reproducible dentro de su catalogo de relojes epigeneticos. Su relevancia actual radica en que permite cuantificar el desgaste replicativo celular en experimentos de cultivo, un parametro clave en estudios de senescencia, reprogramacion celular e ingenieria de tejidos.

El repositorio es extremadamente ligero (0.0 GB), lo que refleja la naturaleza compacta de un modelo lineal con coeficientes sobre un subconjunto de sondas de metilacion. La prediccion se realiza en una sola llamada a `pya.pred.predict_age(adata, ["replitali"])` sobre un objeto AnnData con datos de metilacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion elastic net (modelo lineal regularizado) |
| Parametros totales | no disponible (coeficientes sobre sondas de metilacion; numero exacto no publicado en la informacion disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de metilacion, no secuencia) |
| Tipos de cuantizacion | no aplica (coeficientes en precision nativa; sin versiones GGUF/AWQ) |
| Idiomas soportados | no aplica (modelo biologico, no linguistico) |
| Licencia | MIT para el software pyaging; los pesos retienen los terminos de los autores originales |
| Formato de pesos | no disponible (artefacto cargado por la libreria pyaging; tamano de repo 0.0 GB) |

## Arquitectura y entrenamiento

replitali es un modelo de regresion elastic net, es decir, una regresion lineal con penalizacion combinada L1/L2. La entrada son valores de metilacion (probablemente beta values) en un conjunto de sondas ubicadas en dominios parcialmente metilados comunes, y la salida es una estimacion continua de la historia replicativa acumulada relativa, expresada en duplicaciones poblacionales normalizadas.

El entrenamiento se realizo sobre celulas humanas primarias cultivadas serialmente, segun el trabajo de Endicott et al. (2022), que demuestra que la division celular impulsa la perdida de metilacion en dominios de replicacion tardia. La informacion disponible no detalla el numero exacto de muestras, la composicion del dataset ni el esquema de validacion; estos datos deben consultarse en la publicacion original. No hay RLHF, DPO ni fases de ajuste por preferencias, al tratarse de un modelo supervisado clasico de regresion.

La innovacion tecnica reside en el uso de PMD como biomarcador de historia replicativa: la perdida de metilacion en estas regiones actua como un contador acumulativo de divisiones celulares, lo que permite inferir el envejecimiento replicativo in vitro sin necesidad de marcadores geneticos.

## Capacidades

- Prediccion de historia replicativa acumulada relativa a partir de datos de metilacion del ADN (Illumina arrays o secuenciacion con cobertura en PMD).
- Especifico para Homo sapiens y para celulas primarias humanas en cultivo.
- Integracion nativa con pyaging mediante `pya.pred.predict_age`.
- Incluido en el catalogo de relojes de pyaging, lo que facilita su uso combinado con otros relojes epigeneticos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues, vision, audio ni modo thinking.
- No genera texto; su unica salida es un valor numerico de historia replicativa.

## Casos de uso

- Estudios de senescencia replicativa in vitro: estimar cuantas divisiones ha acumulado una linea celular primaria a partir de su perfil de metilacion, permitiendo correlacionar el desgaste replicativo con fenotipos de senescencia.
- Control de calidad en cultivos celulares: monitorizar la historia replicativa de celulas primarias antes de experimentos para asegurar que no han alcanzado el limite de Hayflick.
- Reprogramacion celular: cuantificar la reduccion de la historia replicativa tras reprogramacion a iPSCs, evaluando si el proceso revierte el envejecimiento replicativo.
- Ingenieria de tejidos: caracterizar el estado replicativo de celulas expandidas para trasplante, donde un exceso de divisiones puede comprometer la funcionalidad.
- Investigacion en envejecimiento: comparar la historia replicativa entre donantes, tejidos o condiciones de cultivo en estudios de biologia del envejecimiento.
- Validacion de modelos epigeneticos: usar replitali como referencia en pipelines de pyaging junto a otros relojes de edad para separar edad cronologica de historia replicativa.
- Analisis retrospectivo de cohortes con datos de metilacion: aplicar el modelo a datasets publicos de celulas cultivadas para inferir el numero de pases sin necesidad de registros experimentales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de error (MAE, RMSE, correlacion) ni comparaciones cuantitativas con otros relojes; dichos datos deben consultarse en Endicott et al. (2022).

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo es una regresion lineal con coeficientes de tamano muy reducido (repo de 0.0 GB).
- GPU recomendadas: no requiere GPU; se ejecuta en CPU sin problema.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: libreria pyaging sobre Python, con AnnData como contenedor de datos; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: dominados por el preprocesado de metilacion y la carga de datos, no por el modelo; no se dispone de cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Predictor | Especie/tejido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| replitali | Elastic net | Historia replicativa | Homo sapiens, celulas primarias cultivadas | MIT (software); pesos con terminos de los autores | Hugging Face (pyaging) |
| Otros relojes de metilacion en pyaging | Regresion / modelos epigeneticos | Edad cronologica u otros fenotipos | Variable | Variable | Hugging Face (pyaging) |
| Relojes epigeneticos clasicos (p. ej. Horvath, Hannum) | Regresion penalizada | Edad cronologica | Multiples tejidos humanos | Variable | Distribuciones academicas |

La comparacion directa con relojes epigeneticos de edad no es estrictamente equivalente, ya que replitali predice historia replicativa y no edad cronologica. No se dispone de comparaciones cuantitativas publicadas en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en celulas primarias humanas cultivadas; no validado para tejidos in vivo, otras especies ni lineas celulares inmortalizadas.
- Requiere datos de metilacion en dominios parcialmente metadados (PMD) comunes; plataformas con cobertura insuficiente en esas regiones pueden degradar la prediccion.
- La salida es una historia replicativa relativa, no un conteo absoluto de divisiones; la interpretacion depende de la normalizacion usada en el entrenamiento.
- Riesgo de extrapolacion fuera del rango de duplicaciones poblacionales del dataset de entrenamiento.
- Los pesos retienen los terminos de los autores originales; la licencia MIT de pyaging no relicencia los pesos, por lo que el uso comercial debe verificarse con los terminos originales.
- Modelo de regresion lineal: no captura relaciones no lineales ni interacciones complejas entre sondas.
- No hay informacion publicada en el repositorio sobre sesgos, tasas de error o validacion externa; se recomienda consultar la publicacion antes de uso en produccion.
- No es un modelo de lenguaje: no admite prompts, texto libre ni tareas generativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/replitali
- Catalogo de relojes pyaging: https://pyaging.readthedocs.io
- Publicacion original: https://doi.org/10.1038/s41467-022-34268-8
- Endicott, J.L., Nolte, P.A., Shen, H. & Laird, P.W. Cell division drives DNA methylation loss in late-replicating domains in primary human cells. Nature Communications 13, 6659 (2022).
