# Sentovara/SmolLM3-3B-addon-pack-v2

## Resumen

SmolLM3-3B-addon-pack-v2 es un paquete de adaptadores LoRA y pequenos programas herramienta que se montan sobre el modelo base SmolLM3-3B de HuggingFaceTB, cuyos pesos permanecen inalterados. Lo desarrolla Sentovara (Jonathan Harriss) como parte de las experimentos SA-001 a SA-006 (noviembre de 2026). No es un modelo nuevo: es un sistema de enrutamiento que, para cada peticion, selecciona uno de diez adaptadores especializados (sql, units, intent, welsh, json, tool, calc, chem, tax, none) o marca la peticion como `gap` si ninguna habilidad disponible la cubre.

La version 2 anade tres piezas: un adaptador de balanceo de ecuaciones quimicas, un adaptador de fiscalidad del Reino Unido que delega los calculos en herramientas Python con una tabla de tipos (`tax_rates.json`, ejercicio 2026/27) y un registro de carencias (`gap_log.py`) que clasifica las peticiones no cubiertas para priorizar el siguiente adaptador. El paquete ocupa 1,1 GB e incluye el runner (`run.py`), la logica de formato del router y las herramientas en Python puro.

Su relevancia es metodologica: demuestra como extender un modelo de 3B con adaptadores pequenos y herramientas deterministas para obtener mejoras medidas en tareas acotadas, sin reentrenar el modelo base ni afirmar mejoras generales. El autor explicita que las puntuaciones marcadas como "model + tool" incluyen calculo externo y no son comparables con resultados solo del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (SmolLM3-3B, sin fusionar); enrutador + adaptadores + herramientas Python |
| Parametros totales | no disponible (el paquete pesa 1,1 GB; el base SmolLM3-3B tiene 3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base SmolLM3-3B; no especificada en la informacion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el base admite las cuantizaciones habituales de SmolLM3-3B) |
| Idiomas soportados | en, cy (galés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores LoRA); herramientas en Python |

## Arquitectura y entrenamiento

El sistema no modifica los pesos de SmolLM3-3B. Sobre el modelo base se apilan adaptadores LoRA independientes, cada uno entrenado para una habilidad concreta: SQL texto-a-SQLite (Gretel sintetico, Apache 2.0), conversiones de unidades (generadas por el autor), intencion bancaria con 77 etiquetas (Banking77, CC BY 4.0), traduccion ingles-galés (Cofnod y Cynulliad, Open Government Licence), tool calling general (Hermes function-calling v1 + Glaive function-calling v2, Apache 2.0), calculo con herramientas para Sudoku, aritmetica de numeros grandes, fechas y decodificacion Caesar/base64 (generadas y verificadas), balanceo quimico (5.000 ecuaciones generadas, cada respuesta validada por un solver exacto) y fiscalidad britanica (5.000 preguntas generadas, respuestas producidas por las propias herramientas fiscales).

El enrutador es un adaptador entrenado con 11.100 peticiones etiquetadas que elige entre once salidas. Las herramientas (`tools.py`, `tax_tools.py`) son Python puro sin aprendizaje: hacen los calculos a partir de `tax_rates.json`, de modo que un cambio presupuestario se resuelve editando el fichero, no reentrenando. El runner (`run.py`) orquesta el flujo enrutador, adaptador y herramientas. No se documentan en la informacion proporcionada detalles sobre RLHF, DPO ni el volumen total de tokens de entrenamiento del base.

## Capacidades

- Enrutamiento de peticiones entre diez adaptadores especializados y las salidas `none` y `gap`.
- Traduccion de texto a SQL (SQLite) para consultas en ingles.
- Conversiones de unidades devolviendo solo el numero.
- Clasificacion de intencion de cliente bancario con 77 etiquetas.
- Traduccion ingles-galés.
- Tool calling y function calling general.
- Calculo asistido por herramientas: Sudoku, aritmetica de numeros grandes, aritmetica de fechas, decodificacion Caesar y base64.
- Balanceo de ecuaciones quimicas.
- Fiscalidad del Reino Unido: IVA, stamp duty (Inglaterra e Irlanda del Norte), impuesto sobre la renta (Inglaterra, Gales e Irlanda del Norte), National Insurance, impuesto de sociedades y consulta de tipos.
- Registro de carencias: detecta peticiones sin habilidad cubierta, responde `gap`, deja que el modelo base conteste y registra la peticion con un tema corto; `python gap_log.py report` clasifica los temas.
- No incluye vision, audio ni modo de razonamiento extendido propio.

## Casos de uso

- Atencion al cliente bancaria: el adaptador `intent` clasifica la consulta en una de 77 categorias (91,0% en el split de test de Banking77 frente al 33,5% del modelo base), lo que permite enrutar tickets a colas especializadas.
- Traduccion al galés en administraciones y medios: el adaptador `welsh` alcanza 57,9 chrF frente a 12,4 del base (copiar el ingles puntua 19), util para senalizacion y contenidos bilingues en Gales.
- Consultas fiscales internas: el adaptador `tax` elige la herramienta y los numeros correctos en el 100% de los 300 casos de prueba, con los calculos hechos por `tax_tools.py` sobre `tax_rates.json`; adecuado para asistentes de contabilidad que deban actualizar tipos sin reentrenar.
- Educacion quimica: el adaptador `chem` balancea ecuaciones con un 63,3% de acierto en 300 preguntas sobre 66 reacciones no vistas (29,0% del base), util como ayuda en plataformas de ejercicios con verificacion posterior.
- Automatizacion de consultas de datos: el adaptador `sql` convierte preguntas en ingles a consultas SQLite con un 72,0% de coincidencia en el resultado frente al 63,0% del base, integrable en asistentes de analitica interna.
- Verificacion determinista de calculos: los adaptadores `calc` resuelven Sudoku (99,3%), aritmetica de numeros grandes (100%), fechas (100%) y decodificacion Caesar/base64 (99,3%) con resultado de herramienta, apropiado para pipelines donde la exactitud numerica es critica.
- Descubrimiento de carencias de producto: `gap_log.py` procesa peticiones reales (en 3.000 de WildChat-1M marco 1.008 como gaps) y clasifica los temas (ficcion, literatura, informatica, historia, ciencia), lo que sirve para planificar el siguiente adaptador segun la demanda.

## Benchmarks y rendimiento

Resultados de los conjuntos de test propios del autor (no son resultados de leaderboard):

| Prueba | SmolLM3-3B base | Con el adaptador |
|---|---|---|
| Balanceo de ecuaciones quimicas (300 preguntas, 66 reacciones no vistas) | 29,0% (87/300) | 63,3% (190/300) |
| Fiscalidad UK, tal como se probo (300 preguntas) | 27,7% (83/300) | 50,3% (151/300), model + tool |
| Fiscalidad UK, herramienta y numeros correctos | no disponible | 100% (300/300) |
| Sudoku (model + tool) | 0% | 99,3% |
| Aritmetica de numeros grandes (model + tool) | 0,3% | 100% |
| Aritmetica de fechas (model + tool) | 5,3% | 100% |
| Decodificacion Caesar/base64 (model + tool) | 0% | 99,3% |
| Intencion de cliente (Banking77 test) | 33,5% | 91,0% |
| Conversiones de unidades | 0,7% | 91,3% |
| Ingles a galés (chrF; copiar el ingles puntua 19) | 12,4 | 57,9 |
| Ingles a SQL (coincidencia del resultado) | 63,0% | 72,0% |
| Tool calling (comprobador propio estilo BFCL, no oficial) | 70,4% | 71,3% |

Enrutador v2:

| Prueba | Resultado |
|---|---|
| Elige el adaptador correcto (3.750 peticiones de los adaptadores v1) | 3.749/3.750 |
| Envia quimica a `chem` | 350/350 |
| Envia fiscalidad a `tax` | 300/300 |
| Peticiones cotidianas marcadas erroneamente como `gap` | 0/500 |
| Peticiones de habilidades no cubiertas marcadas como `gap` (9 habilidades, 450 peticiones) | 403/450 (89,6%) |

El autor advierte que la puntuacion de fiscalidad del 50,3% se debe a errores al copiar la cifra de la herramienta en la frase del modelo (por ejemplo, £13.793 escrito como £313.793); un cambio posterior del runner para que la respuesta sea la frase de la herramienta da 300/300 sobre las mismas ejecuciones guardadas, pero no se revalido con preguntas nuevas y no se presenta como puntuacion limpia.

## Requisitos de hardware

- El paquete ocupa 1,1 GB en disco; el modelo base SmolLM3-3B anade su propio peso.
- VRAM estimada: no disponible en la informacion proporcionada; depende de la cuantizacion del base de 3B (orientativamente, un 3B en 4 bits cabe en GPUs de consumo de 8 GB o mas, pero el autor no publica cifras).
- GPU recomendadas: no disponible.
- Despliegue: el paquete se ejecuta con `run.py` (enrutador, adaptador y herramientas); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentovara SmolLM3-3B-addon-pack-v2 | LoRA sobre base de 3B | no disponible | Enrutador + adaptadores + herramientas | apache-2.0 | Hugging Face (28 descargas) |
| HuggingFaceTB SmolLM3-3B (base) | 3B | no disponible en esta ficha | Modelo generalista | apache-2.0 | Hugging Face |
| Adaptadores LoRA especializados genericos | variable | no disponible | Una tarea por adaptador, sin enrutador | variable | Hugging Face |

La comparacion con alternativas equivalentes (packs de adaptadores con enrutador sobre un modelo pequeno) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo nuevo ni una mejora general: fuera de las habilidades cubiertas responde el modelo base sin cambios.
- Las puntuaciones marcadas como "model + tool" incluyen calculo externo y no son comparables con resultados solo del modelo.
- Todos los resultados proceden de conjuntos de test propios del autor, no de leaderboards independientes.
- La puntuacion limpia de fiscalidad es 50,3% (151/300); el 300/300 se obtuvo con un cambio de runner posterior a ver los resultados y no se revalido con preguntas nuevas.
- El adaptador JSON no esta incluido porque parte de sus datos de entrenamiento fue escrita por modelos de otras empresas; el enrutador puede elegir `json` y entonces responde el modelo base.
- El registro de carencias detecta el 89,6% de las peticiones de habilidades no cubiertas; el 10,4% restante no se marca como `gap`.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; al apoyarse en herramientas para calculos, el riesgo se concentra en la redaccion de la respuesta final (como muestra el caso de la cifra mal copiada).
- Idiomas: solo ingles y galés; no hay soporte declarado de castellano.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar las licencias de los datos de entrenamiento de cada adaptador (Banking77 CC BY 4.0, Cofnod y Cynulliad Open Government Licence, Gretel y Hermes/Glaive Apache 2.0).
- La tabla de tipos fiscales corresponde al ejercicio 2026/27 y debe actualizarse editando `tax_rates.json`; el adaptador cubre Inglaterra, Gales e Irlanda del Norte (stamp duty solo Inglaterra e Irlanda del Norte).
- Proyecto con 28 descargas y 0 likes: ecosistema y soporte comunitario minimos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sentovara/SmolLM3-3B-addon-pack-v2
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Autor: https://sentovara.com
- Dataset Banking77 (CC BY 4.0): no disponible enlace directo en la informacion
- Dataset Cofnod y Cynulliad (Open Government Licence): no disponible enlace directo en la informacion
- Dataset WildChat-1M (ODC-BY): no disponible enlace directo en la informacion
