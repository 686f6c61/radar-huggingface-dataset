# shashi0001/colexpand-2.0b

## Resumen

colexpand-2.0b es un modelo de lenguaje especializado en una tarea muy concreta: expandir nombres de columnas de bases de datos cripticos o abreviados a nombres legibles en ingles. Por ejemplo, transforma `cust_nm_tx_dt` en `customer name transaction date`. Lo desarrolla el usuario shashi0001 y parte de Qwen/Qwen3-1.7B-Base, sobre el que se aplico un ajuste fino con LoRA (rango 16) cuyos pesos se fusionaron en el modelo final.

El modelo resuelve un problema recurrente en ingenieria de datos y catalogacion: los esquemas legacy llenos de abreviaturas opacas que dificultan la construccion de una capa semantica o la documentacion de un data warehouse. Su enfoque es hibrido: se apoya en un glosario o lexico de abreviaturas conocidas y el modelo adivina el resto, por lo que funciona mejor acompanado de un diccionario de referencia.

Con 1.720.574.976 parametros (aproximadamente 1,7B, pese al "2.0b" del nombre), es un modelo pequeno y ligero pensado para ejecutarse en una sola GPU. La licencia es Apache 2.0 y el unico idioma declarado es el ingles. Su relevancia es acotada pero clara: es una herramienta de nicho para pipelines de documentacion de datos, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-1.7B-Base) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card menciona uso en float16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3-1.7B-Base. Sobre esa base se aplico un ajuste fino con LoRA de rango 16, cuyos pesos se fusionaron posteriormente en los pesos completos, de modo que el artefacto publicado es un modelo denso estandar cargable con `AutoModelForCausalLM`. La model card indica que el entrenamiento fue finalmente un ajuste completo de todos los pesos con AdamW, learning rate 0,0002, schedule coseno y parada temprana sobre la perdida de validacion (35,5 minutos, maximo 6 epocas, mejor perdida de validacion 1,4029).

Los datos de entrenamiento son sinteticos: nombres de columna legibles se abreviaron mediante diccionario, truncamiento y eliminacion de vocales, se renderizaron en siete estilos de nomenclatura y se les asignaron pistas aleatorias. Ademas se recolectaron nombres de columna de las sentencias CREATE TABLE del dataset b-mc2/sql-create-context (CC BY 4.0). El autor aporta 5 nombres legibles y 22 pares reales para entrenamiento, con 5 pares reales reservados para test. No se usaron esquemas propietarios. El prompt de inferencia forma parte del modelo y debe respetarse literalmente: `abbr: <nombre>\nhints: <pares o none>\nfull:`.

## Capacidades

- Expansion de abreviaturas de nombres de columna a palabras legibles en ingles, siempre en minusculas.
- Aceptacion de pistas (hints) que orientan la expansion de abreviaturas ambiguas.
- Generacion de texto corto y determinista (en la practica se usa con `do_sample=False`).
- Integracion con un matcher de lexico (`lexicon.json.gz`, 4.657 palabras) para resolver lo conocido y delegar en el modelo solo lo desconocido.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento.
- No tiene capacidades de vision ni audio.
- Multilingue: no, solo ingles.

## Casos de uso

- Catalogacion de datos: al ingerir un esquema legacy, el modelo propone nombres legibles para cada columna critica, que un humano revisa antes de publicar el catalogo.
- Redaccion de una capa semantica: genera descripciones iniciales de columnas para herramientas de BI, reduciendo el trabajo manual de documentacion.
- Migracion de bases de datos: al mapear un esquema antiguo a uno nuevo, sugiere nombres destino coherentes a partir de los abreviados de origen.
- Generacion de documentacion tecnica: produce borradores de comentarios de columna para DDL y fichas de tabla en ingles.
- Preprocesado en pipelines ETL: como paso previo a la normalizacion de nombres, expande tokens cripticos para facilitar reglas de transformacion posteriores.
- Asistencia en revision de codigo SQL: dado un CREATE TABLE, ayuda a un revisor a entender columnas opacas antes de aprobar un cambio.
- Enriquecimiento de glosarios: combinado con el matcher de lexico, cubre las abreviaturas que el diccionario no resuelve, dejando al modelo solo los casos residuales.

## Benchmarks y rendimiento

Resultados publicados en la model card (exact match y word accuracy), comparando glosario simple, matcher de lexico, modelo solo e hibrido:

| Test set | Backend | n | Exact match | Word accuracy |
|---|---|---|---|---|
| test_seen | glossary | 360 | 27,8% | 46,2% |
| test_seen | lexicon | 360 | 61,7% | 71,0% |
| test_seen | model | 360 | 64,7% | 74,3% |
| test_seen | hybrid | 360 | 65,0% | 75,2% |
| test_seen (pattern only) | glossary | 259 | 3,5% | 28,4% |
| test_seen (pattern only) | lexicon | 259 | 55,2% | 66,1% |
| test_seen (pattern only) | model | 259 | 57,1% | 68,5% |
| test_seen (pattern only) | hybrid | 259 | 60,2% | 71,9% |
| test_unseen | glossary | 2107 | 27,9% | 52,6% |
| test_unseen | lexicon | 2107 | 48,0% | 67,0% |
| test_unseen | model | 2107 | 60,6% | 75,6% |
| test_unseen | hybrid | 2107 | 51,4% | 71,9% |
| test_unseen (pattern only) | glossary | 1545 | 5,1% | 38,3% |
| test_unseen (pattern only) | lexicon | 1545 | 37,9% | 60,7% |
| test_unseen (pattern only) | model | 1545 | 53,9% | 71,6% |
| test_unseen (pattern only) | hybrid | 1545 | 42,4% | 67,0% |
| test_real | glossary | 5 | 20,0% | 53,3% |
| test_real | lexicon | 5 | 0,0% | 43,3% |
| test_real | model | 5 | 40,0% | 60,0% |
| test_real | hybrid | 5 | 0,0% | 43,3% |

Nota del autor: los resultados de "unseen words" se obtuvieron usando una lista general de palabras inglesas en tiempo de test; sin ella, bajan. El conjunto test_real es muy pequeno (n=5), por lo que sus cifras tienen escasa significacion estadistica.

## Requisitos de hardware

- VRAM estimada: unos 4 GB en float16 (modelo de aproximadamente 1,7B parametros); en cuantizacion de 8 bits rondaria 2 GB y en 4 bits alrededor de 1,5 GB, aunque el autor no publica pesos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para float16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son validas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 8 GB o mas.
- En CPU: necesita aproximadamente el doble de RAM (unos 8 GB) y es lento, segun la model card.
- Opciones de despliegue: transformers (metodo indicado por el autor), text-generation-inference (tag presente en el repo) y endpoints compatibles; no se publican pesos GGUF, por lo que llama.cpp u Ollama requeririan conversion previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables publicados para esta tarea especifica de expansion de nombres de columna en la informacion proporcionada. Como referencia de categoria (modelos pequenos de proposito general), se puede comparar con su base:

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| colexpand-2.0b | 1,72B | no disponible | Expansion de columnas | apache-2.0 |
| Qwen/Qwen3-1.7B-Base | 1,7B | no disponible | Proposito general | no disponible en esta ficha |
| Alternativas especializadas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo muy pequeno: vocabulario limitado y sin capacidad de razonamiento; se esperan errores en palabras desconocidas y abreviaturas ambiguas como `tx`, `cur` o `act`.
- Las abreviaturas sinteticas usadas en entrenamiento no reflejan necesariamente como abrevian las personas reales; hay que probarlo sobre esquemas propios antes de confiar en el.
- Solo ingles: no procesa otros idiomas y la salida es siempre en minusculas.
- Riesgo de alucinacion: puede inventar expansiones plausibles pero incorrectas para tokens opacos.
- El conjunto de evaluacion real es minimo (5 pares), por lo que las metricas de test_real no son concluyentes.
- La calidad depende del glosario o lexico de apoyo; sin lista de palabras general, el rendimiento en palabras no vistas cae.
- Requiere respetar exactamente el formato de prompt; alterarlo degrada la salida.
- Uso previsto: sugerir nombres para revision humana, no sustituir la validacion de una persona.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del dataset b-mc2/sql-create-context (CC BY 4.0) para atribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shashi0001/colexpand-2.0b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Dataset utilizado: https://huggingface.co/datasets/b-mc2/sql-create-context
