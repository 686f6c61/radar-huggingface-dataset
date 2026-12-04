# Sentovara/SmolLM3-3B-addon-pack-v3

## Resumen

Sentovara Smol add-on pack v3 es un conjunto de adaptadores LoRA, un enrutador y pequenos programas de herramientas en Python que se montan sobre SmolLM3-3B sin modificar sus pesos. Lo desarrolla Sentovara (Jonathan Harriss) y resuelve un problema concreto: dotar a un modelo pequeno de 3B de capacidades especializadas verificables (matematicas financieras, salida JSON limpia, conversion de unidades, texto a SQL, traduccion al gales, equilibrio de ecuaciones quimicas, fiscalidad del Reino Unido y tool calling general) sin reentrenar el modelo base. Para cada peticion, el enrutador elige un adaptador o ninguno, y ese adaptador responde, delegando el calculo en herramientas deterministas cuando corresponde.

La arquitectura subyacente es SmolLM3-3B, un transformer denso de 3.000 millones de parametros con contexto largo y modo de razonamiento, sobre el que se aplican adaptadores LoRA independientes. La innovacion del pack no esta en el modelo, sino en el diseno router + adaptador + herramienta: el modelo elige la herramienta y los numeros, y la herramienta hace las sumas, lo que eleva la precision en dominios acotados hasta el 100% en el conjunto de prueba de matematicas financieras. Es relevante ahora porque demuestra que un modelo de 3B, con adaptadores pequenos y herramientas, puede alcanzar fiabilidad de produccion en tareas estrechas sin necesidad de un modelo grande.

El pack es la ultima entrega para SmolLM3-3B segun su autor, que planea trasladar la misma receta a un modelo de 7B. Se distribuye con licencia Apache 2.0, ocupa 1,3 GB en el repositorio y soporta ingles y gales. Todos los resultados, salvo JSONSchemaBench, proceden de conjuntos de prueba propios del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (SmolLM3-3B) + adaptadores LoRA + enrutador + herramientas Python |
| Parametros totales | 3.000 millones (modelo base; adaptadores LoRA adicionales de bajo rango) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) y gales (cy) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA); herramientas en Python plano |

## Arquitectura y entrenamiento

El pack no modifica los pesos de SmolLM3-3B ni fusiona nada en el modelo base. Sobre el se aplican once adaptadores LoRA especializados: router, sql, units, intent, welsh, tool, calc, chem, tax, money y json. Cada adaptador se entrena con datos especificos: el de SQL con el conjunto sintetico text-to-SQL de Gretel (Apache 2.0); el de intenciones bancarias con Banking77 (CC BY 4.0, 77 etiquetas); el de traduccion al gales con Cofnod y Cynulliad en-cy (Open Government Licence); el de tool calling general con Hermes function-calling v1 y Glaive function-calling v2 (Apache 2.0); el de quimica con 5.000 ecuaciones generadas y verificadas por un solucionador exacto; el de fiscalidad con 5.000 preguntas cuyas respuestas provienen de las propias herramientas fiscales; el de matematicas financieras con 4.000 preguntas generadas mas 1.000 ejemplos generales; y el de JSON con 10.000 esquemas y respuestas generadas, cada una validada contra su esquema, mas 5.000 ejemplos generales.

El enrutador v9 se entrena con 11.800 peticiones etiquetadas y elige entre doce salidas: sql, units, intent, welsh, json, tool, calc, chem, tax, money, none o gap. La innovacion tecnica clave es la separacion entre razonamiento y calculo: en los adaptadores calc, chem, tax y money el modelo solo selecciona la herramienta y extrae los numeros, mientras que el calculo lo realiza codigo Python determinista (tools.py, tax_tools.py, money_tools.py, con las tasas fiscales del Reino Unido 2026/27 en tax_rates.json). Los ejemplos generales, consistentes en problemas de matematicas e instrucciones respondidas por el propio SmolLM3-3B, se mezclan en el entrenamiento para evitar el olvido catastrofico de otras habilidades. El pack incluye ademas gap_log.py, que registra y clasifica las peticiones que ningun adaptador cubre.

## Capacidades

- Enrutamiento automatico entre once adaptadores especializados mas las salidas none y gap.
- Conversion de texto a consultas SQLite en ingles.
- Conversion de unidades con salida solo numerica.
- Clasificacion de intenciones bancarias en 77 etiquetas.
- Traduccion de ingles a gales.
- Tool calling y function calling general.
- Llamada a herramientas para Sudoku, aritmetica de numeros grandes, fechas y decodificacion Caesar y base64.
- Equilibrado de ecuaciones quimicas.
- Fiscalidad del Reino Unido mediante herramientas dedicadas.
- Matematicas financieras: interes compuesto y ahorro con depositos mensuales, conversion entre tipos de interes nominal y efectivo, cuotas de prestamos e hipotecas, porcentajes, medias y dispersion, y correlacion.
- Generacion de JSON limpio que se ajusta a un esquema dado, sin bloques de codigo ni texto adicional.
- Registro y clasificacion de peticiones no cubiertas mediante gap_log.py.
- Capacidades multilingues limitadas a ingles y gales.

## Casos de uso

- Atencion al cliente bancaria: el adaptador intent clasifica la peticion en una de las 77 categorias de Banking77, lo que permite enrutar la consulta al departamento o flujo adecuado con una taxonomia ya validada.
- Calculo financiero en produccion: el adaptador money selecciona la herramienta y extrae los numeros de la consulta, y money_tools.py calcula intereses compuestos, cuotas de hipoteca o correlaciones con precision determinista, lo que elimina errores aritmeticos del modelo.
- Generacion de JSON para APIs: el adaptador json produce respuestas que se ajustan a un esquema dado sin necesidad de limpiar bloques de codigo, lo que simplifica la integracion en pipelines que consumen JSON estricto.
- Traduccion de documentacion al gales: el adaptador welsh, entrenado con corpus oficiales en-cy, permite localizar contenido institucional para el mercado gales.
- Generacion de consultas SQL en herramientas internas: el adaptador sql traduce lenguaje natural a SQLite para asistentes de analisis de datos o interfaces de consulta.
- Resolucion de ecuaciones quimicas en educacion o laboratorio: el adaptador chem equilibra ecuaciones con verificacion por solucionador exacto, util en plataformas docentes o de validacion de reacciones.
- Automatizacion fiscal para el Reino Unido: el adaptador tax llama a las herramientas fiscales con las tasas 2026/27 para responder consultas de calculo de impuestos.
- Asistentes con tool calling: el adaptador tool, entrenado con Hermes y Glaive, permite integrar el modelo en agentes que invocan funciones externas.

## Benchmarks y rendimiento

Matematicas financieras (300 preguntas retenidas, 50 por categoria, con enunciados y numeros no vistos en entrenamiento):

| Metrica | SmolLM3-3B solo | Solo + las mismas herramientas | Con el adaptador (modelo + herramienta) |
|---|---|---|---|
| Respuesta correcta | 15,7% (47/300) | 52,7% (158/300) | 100% (300/300) |
| Herramienta correcta con los numeros correctos | no disponible | 158/300 | 300/300 |

JSON (esquemas de prueba de JSONSchemaBench, 2.554, mas 500 esquemas nuevos del generador propio):

| Prueba | SmolLM3-3B solo | Con el adaptador |
|---|---|---|
| JSONSchemaBench: JSON limpio que se ajusta al esquema, tal cual se envia | 0% (0/2.554) | 70,9% (1.811/2.554) |
| JSONSchemaBench: se ajusta tras eliminar un bloque de codigo | 71,9% | 72,5% |
| 500 esquemas nuevos propios: JSON limpio que se ajusta | 0% | 99,6% (498/500) |

Enrutador v9 frente al enrutador del pack v2:

| Prueba | v9 (este pack) | Enrutador del pack v2 |
|---|---|---|
| Elige el adaptador correcto (3.750 peticiones de los adaptadores v1) | 3.747/3.750 | 3.749/3.750 |
| Envia preguntas de dinero a money | 300/300 | no disponible |
| Envia fiscalidad y quimica a tax y chem | 300/300 y 350/350 | igual |
| Envia peticiones de esquema JSON a json (JSONSchemaBench, esquema en formato schema) | no reejecutado | 2.554/2.554 |
| Peticiones cotidianas marcadas erroneamente como gap | 0/500 | 0/500 |
| Peticiones de habilidades no cubiertas marcadas como gap (450) | 324/450 (72,0%) | 403/450 (89,6%) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo base es de 3.000 millones de parametros y el repositorio ocupa 1,3 GB, lo que sugiere que los adaptadores son ligeros respecto al base.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: el pack incluye run.py como ejecutor propio (enrutador, adaptador y herramientas); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentovara Smol add-on pack v3 | 3B (base) + LoRA | no disponible | Enrutador + adaptadores + herramientas | Apache 2.0 | Hugging Face (24 descargas) |
| SmolLM3-3B (base) | 3B | no disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| Pack v2 del mismo autor | 3B (base) + LoRA | no disponible | Igual sin money ni json | no disponible | no disponible |
| Adaptador JSON anterior del autor | 3B (base) + LoRA | no disponible | Solo JSON | no disponible | no compartido (datos no distribuibles) |

No se dispone de datos para comparar con otros modelos de 3B de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo nuevo: los pesos de SmolLM3-3B no se modifican ni se fusionan, y fuera de las habilidades cubiertas responde el modelo base sin mejoras.
- No es un resultado de leaderboard: salvo JSONSchemaBench, todas las puntuaciones provienen de conjuntos de prueba propios del autor.
- Las puntuaciones marcadas como modelo + herramienta incluyen calculo realizado por herramientas Python, no por el modelo.
- El enrutador v9 detecta menos peticiones no cubiertas que el v2 (72,0% frente a 89,6%), lo que implica menos registros en el gap log, aunque no cambia las respuestas.
- Los 500 esquemas nuevos propios son mas faciles que los de JSONSchemaBench, por lo que el 99,6% no es directamente comparable con el 70,9%.
- Riesgo de alusionacion en las tareas no cubiertas por adaptadores, donde responde el modelo base.
- Idiomas limitados a ingles y gales; no se documenta soporte de castellano.
- El pack es la ultima entrega para SmolLM3-3B; el autor planea migrar la receta a un modelo de 7B.
- No se documentan sesgos conocidos ni restricciones adicionales de licencia comercial mas alla de Apache 2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sentovara/SmolLM3-3B-addon-pack-v3
- Modelo base SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Sitio del autor: https://sentovara.com
- Dataset JSONSchemaBench: https://huggingface.co/datasets/epfl-dlab/JSONSchemaBench
