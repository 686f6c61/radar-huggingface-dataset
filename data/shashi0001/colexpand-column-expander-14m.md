# shashi0001/colexpand-column-expander-14m

## Resumen

colexpand-column-expander-14m es un modelo de lenguaje de 14,1 millones de parametros desarrollado por el usuario shashi0001 y publicado en Hugging Face. Se trata de un ajuste fino completo (no LoRA) del modelo base EleutherAI/pythia-14m, orientado a una tarea muy concreta: expandir nombres de columnas cripticos de bases de datos en frases legibles, de modo que `cust_nm_tx_dt` se convierta en `customer name transaction date`. No es un modelo de proposito general, sino una herramienta especializada de normalizacion de esquemas.

El modelo resuelve un problema recurrente en ingenieria de datos y catalogacion: los nombres abreviados de columnas son opacos para humanos y para sistemas de descubrimiento de datos. La propuesta del autor es usar el modelo junto a un glosario de abreviaturas conocidas: el glosario resuelve lo que ya sabe y el modelo infiere el resto. Esta pensado para sugerir nombres legibles, siempre con revision humana posterior.

Su relevancia practica deriva de su tamano minimo: unos 28 MB en 16 bits, ejecutable en CPU, lo que permite integrarlo en pipelines de catalogacion sin infraestructura GPU dedicada. La contrapartida es una calidad limitada: el propio autor reporta un exact match del 13,3 % en el conjunto de test, con resultados muy dispares segun el dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only, via EleutherAI/pythia-14m) |
| Parametros totales | 14.067.712 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (entrenado con max length 96) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; 16 bits ~28 MB, fp32 ~56 MB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia GPT-NeoX, heredado directamente de EleutherAI/pythia-14m, con 14,1 millones de parametros. El ajuste fue completo (todos los pesos), con optimizador AdamW, scheduler coseno y parada temprana sobre la perdida de validacion. La configuracion de entrenamiento fue de 3 epocas, tamano de lote 64, tasa de aprendizaje 0,0002 y longitud maxima de 96 tokens, alcanzando una mejor perdida de evaluacion de 1,8673.

Los datos de entrenamiento proceden de los splits procesados de ColexPand en formato `abbrev => phrase`: 218.691 filas de entrenamiento, 2.000 de validacion y 2.000 de test. Se complementaron con variantes sinteticas generadas a partir de frases canonicas, pares de fuentes publicas (tickers de la SEC, ROR, acronimos de O*NET, Wikidata) y pares verificados curados manualmente. Para generar variantes sinteticas se usaron sinonimos de MeSH, O*NET, HPO y openFDA; los codigos identificadores (aeropuertos, UN/LOCODE) se excluyeron del entrenamiento. El prompt es parte fija del modelo y debe respetarse exactamente: `abbr: <nombre>\nhints: <pares o none>\nfull:`.

## Capacidades

- Generacion de texto restringida a la expansion de abreviaturas de nombres de columnas en palabras en minusculas.
- Aceptacion de pistas (`hints`) en el prompt para orientar la expansion cuando se conoce el significado de algunas abreviaturas.
- Inferencia en CPU con un coste minimo de memoria (unos 28 MB en 16 bits).
- Procesamiento por lotes en GPU para mayor velocidad.
- Salida determinista con decodificacion greedy (`do_sample=False`).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: solo ingles.
- No dispone de modo de razonamiento, vision ni audio.

## Casos de uso

- Catalogacion de datos: el modelo sugiere nombres legibles para columnas cripticas al construir un catalogo de datos, y un revisor humano valida o corrige cada sugerencia antes de publicarla.
- Borrador de capa semantica: al definir un semantic layer sobre un almacen de datos, el modelo genera propuestas iniciales de nombres de negocio que luego se refinan manualmente.
- Enriquecimiento de documentacion de esquemas: integrado en un pipeline que recorre las tablas de una base de datos y anota cada columna con una descripcion legible, usando el glosario corporativo como `hints`.
- Preprocesamiento para herramientas de BI: antes de cargar un esquema en una herramienta de visualizacion, el modelo normaliza los nombres de columna para que aparezcan legibles en los informes.
- Migracion de bases de datos legacy: al mapear esquemas antiguos con abreviaturas opacas hacia un modelo de datos nuevo, el modelo propone correspondencias que el equipo de datos valida.
- Deteccion de columnas ambiguas: al procesar un esquema, el modelo puede señalar mediante sus propuestas las abreviaturas ambiguas (`tx`, `cur`, `act`) que requieren intervencion humana, ya que el autor advierte de que falla en esos casos.

## Benchmarks y rendimiento

| Conjunto de test | n | Exact match | Word accuracy |
|---|---:|---:|---:|
| valid | 2.000 | 13,9 % | 29,8 % |
| test | 2.000 | 13,3 % | 29,6 % |
| test/banking_finance | 903 | 19,6 % | 40,7 % |
| test/general_business | 665 | 0,6 % | 8,6 % |
| test/healthcare_pharma | 432 | 19,7 % | 39,1 % |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; los pesos ocupan unos 28 MB en 16 bits y unos 56 MB en fp32.
- GPU recomendadas: cualquier GPU consumer moderna sirve para lotes; el modelo esta pensado para ejecutarse en CPU.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en CPU sin requisitos especiales.
- Opciones de despliegue: transformers (libreria nativa), text-generation-inference (el repo incluye la etiqueta endpoints_compatible) y cualquier runtime compatible con safetensors.
- Latencia y throughput: no disponibles; el autor solo indica que la GPU es mas rapida para lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| colexpand-column-expander-14m | 14,1 M | no disponible (entrenado a 96) | Expansion de abreviaturas de columnas | Apache 2.0 | Hugging Face |
| EleutherAI/pythia-14m (base) | 14,1 M | 2.048 | Generacion de texto general | Apache 2.0 | Hugging Face |
| Modelos de expansion de abreviaturas de dominio general | no disponible | no disponible | Expansion de abreviaturas | no disponible | no disponible |

La comparativa con alternativas especializadas en expansion de abreviaturas no esta disponible en la informacion proporcionada. El unico punto de referencia directo es el modelo base Pythia-14m, del que este modelo hereda arquitectura y tamano pero al que supera en la tarea especifica gracias al ajuste fino supervisado.

## Limitaciones y advertencias

- Modelo muy pequeno: vocabulario limitado y sin capacidad de razonamiento; se esperan errores en palabras poco frecuentes y en abreviaturas ambiguas como `tx`, `cur` o `act`.
- Las abreviaturas sinteticas del entrenamiento no reflejan necesariamente como abrevian las personas; el autor recomienda probar sobre esquemas propios antes de confiar en el modelo.
- Exact match bajo (13,3 % en test) y rendimiento muy desigual por dominio: 0,6 % en general_business frente a 19,7 % en healthcare_pharma.
- Solo ingles; la salida es siempre en palabras en minusculas, sin puntuacion ni mayusculas.
- Riesgo de alucinacion: al ser un modelo generativo, puede producir expansiones plausibles pero incorrectas, por lo que se requiere revision humana.
- La licencia Apache 2.0 permite uso comercial, pero no se han publicado evaluaciones de sesgos ni de robustez en produccion.
- El formato de prompt es fijo y forma parte del modelo; alterarlo degrada la calidad de la salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shashi0001/colexpand-column-expander-14m
- Modelo base: https://huggingface.co/EleutherAI/pythia-14m
