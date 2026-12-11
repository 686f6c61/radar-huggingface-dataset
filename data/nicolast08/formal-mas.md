# NicolasT08/formal-mas

## Resumen

formal-mas es un sistema multiagente de generacion aumentada por recuperacion (RAG) disenado para resolver problemas de matematicas de estilo olimpiada mediante cadenas de razonamiento, recuperacion de lemas de Mathlib y verificacion formal en Lean 4. No es un modelo de lenguaje en sentido estricto, sino un pipeline orquestado de agentes (planificador, recuperador, generador, autoformalizador, verificador y critico) que coordina llamadas a modelos externos con herramientas deterministas. Lo desarrollan Andres Felipe Mongui Torres y Nicolas Samuel Tinjaca Topia como proyecto final del curso de Inteligencia Artificial de la UPTC Sogamoso, y se publica bajo licencia MIT.

El sistema aborda un problema concreto: la brecha entre el razonamiento informal en lenguaje natural y la prueba formal verificable. Para ello, dado un teorema enunciado en Lean 4, ejecuta un bucle de pre-paso, planificacion, recuperacion de lemas, generacion de bosquejos de prueba, autoformalizacion y verificacion por el kernel de Lean. La originalidad reside en que el codigo, y nunca un LLM, construye cada enunciado y esqueleto Lean, de modo que ningun modelo puede debilitar el teorema que debe demostrar.

La relevancia actual estriba en su enfoque de verificacion determinista: un problema solo se considera resuelto si la prueba compilada no contiene `sorry` y `#print axioms` no reporta nada mas alla de `propext`, `Classical.choice` y `Quot.sound`. El sistema incluye un conjunto de evaluacion, un indice de recuperacion sobre Mathlib y un demo estatico, aunque no se distribuyen pesos de modelo en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema multiagente orquestado (planificador, recuperador, generador, autoformalizador, verificador, critico) sobre un grafo compilado; no es un modelo neuronal unico |
| Parametros totales | no disponible (el sistema no publica pesos propios; delega la generacion en modelos externos no especificados en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la documentacion y el demo estan en espanol e ingles) |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio contiene codigo, no pesos; el indice de recuperacion se distribuye como dataset aparte) |

## Arquitectura y entrenamiento

El sistema implementa un bucle `PRE-PASS → PLAN → RETRIEVE → GENERATE → FORMALIZE → VERIFY → ASSEMBLE → DONE | FAIL` con un critico que puede reintentar, replanificar o abandonar. El pre-paso prueba una lista fija de tacticas estandar sin llamada al LLM. El planificador propone subobjetivos, pero el codigo construye cada enunciado y esqueleto Lean. El recuperador devuelve los k = 16 lemas de Mathlib mas utiles por subobjetivo, combinando BM25 (sobre nombre, firma y docstring) con embeddings densos de `intfloat/e5-base-v2` y busqueda coseno exacta con FAISS, fusionados mediante reciprocal rank fusion (constante 60). El generador escribe N = 3 bosquejos de prueba por subobjetivo y vota la estrategia (self-consistency); el autoformalizador convierte el bosquejo ganador en tacticas Lean. El verificador es determinista y solo el kernel de Lean decide. El critico clasifica cada fallo con reglas fijas y aplica una politica determinista bajo un presupuesto duro de b_max = 40 llamadas al LLM por problema.

El corpus de recuperacion se extrae del entorno Lean elaborado tras `import Mathlib`, con 212 879 teoremas publicos no obsoletos, incluyendo variantes `@[to_additive]` y `@[to_dual]`. La evaluacion del recuperador se realizo sobre un conjunto de referencia de 200 teoremas de Mathlib (algebra, teoria de numeros, combinatoria), con lemas oro leidos de sus terminos de prueba compilados, divididos en 134 de desarrollo y 66 de test. No se especifica en la informacion proporcionada que modelos de lenguaje subyacentes se usan para generacion ni si hubo entrenamiento o ajuste fino propio.

## Capacidades

- Resolucion de problemas de matematicas de estilo olimpiada mediante cadenas de razonamiento y planificacion de subobjetivos.
- Recuperacion aumentada sobre Mathlib con busqueda hibrida (BM25 + embeddings densos E5 + RRF) y reescritura de consultas genericas.
- Autoformalizacion de bosquejos de prueba en tacticas Lean 4.
- Verificacion formal determinista: comprobacion de compilacion, ausencia de `sorry` y auditoria de axiomas con `#print axioms`.
- Reparacion de errores de identificador desconocido mediante `suggest_names` (por ejemplo, `nat.succ_le_iff` → `Nat.succ_le_iff`).
- Clasificacion de fallos y politica de reintento/replanificacion con presupuesto acotado de llamadas al LLM.
- Modo de ablacion con cinco configuraciones (C1–C5) que comparten un unico grafo compilado y difieren solo por flags.
- Tolerancia a degradacion: el recuperador nunca lanza excepciones; sin torch, FAISS o indice denso cae a BM25, y sin indice lexico devuelve lista vacia, registrando cada degradacion como evento JSON.
- No se documentan capacidades de vision, audio, tool calling generico ni agentes multi-paso fuera del bucle de prueba descrito.

## Casos de uso

- Asistencia a la formalizacion en Lean 4: dado un teorema con su enunciado informal, el sistema propone subobjetivos y tacticas verificables, lo que resulta util para investigadores que quieren acelerar la construccion de pruebas en Mathlib.
- Docencia de matematicas formales: el bucle con verificacion determinista permite mostrar a estudiantes por que una prueba es correcta o falla, con trazabilidad de cada paso y de los lemas recuperados.
- Evaluacion de modelos de razonamiento matematico: el conjunto de evaluacion y las cinco configuraciones C1–C5 permiten medir de forma reproducible el impacto de RAG, del critico y de la autoformalizacion sobre un benchmark comun.
- Investigacion en recuperacion de lemas: el indice sobre 212 879 teoremas y la evaluacion de Recall@k y MRR sirven como banco de pruebas para tecnicas de recuperacion aplicadas a Mathlib.
- Construccion de pipelines de prueba asistida por agentes: el grafo compilado con presupuesto de 40 llamadas por problema puede integrarse como componente de sistemas mayores que necesiten verificar conjeturas formalizadas.
- Reproduccion de experimentos academicos: los scripts `fetch_eval_sources.sh` y `build_eval_set.py` permiten reconstruir el conjunto de evaluacion y replicar las ejecuciones registradas.
- Demostracion interactiva: el Space estatico con cinco ejecuciones grabadas paso a paso sirve para divulgar el funcionamiento del sistema sin requerir Lean ni modelo en el navegador.

## Benchmarks y rendimiento

Evaluacion del recuperador sobre el conjunto de test (n = 66):

| Metodo (test, n = 66) | R@4 | R@8 | R@16 | R@32 | MRR |
|---|---|---|---|---|---|
| BM25 | 0.394 | 0.561 | 0.621 | 0.697 | 0.346 |
| e5-base (con instruccion) | 0.333 | 0.409 | 0.530 | 0.606 | 0.279 |
| RRF(BM25, e5-base) | 0.409 | 0.530 | 0.621 | 0.667 | 0.333 |
| RRF(BM25, e5-base) + consulta generica (seleccionado) | 0.409 | 0.530 | 0.621 | 0.667 | 0.322 |

No se han publicado resultados de benchmarks de resolucion de problemas (tasa de exito en PutnamBench u otros) en la informacion disponible; la model card remite a `docs/results_explained.md` y a los registros de ejecucion del dataset de evaluacion para los resultados de las configuraciones C1–C5.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el sistema delega la generacion en modelos externos cuyos requisitos no se especifican.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el sistema se ejecuta como pipeline Python con dependencias de torch y FAISS para el recuperador denso, y requiere una instalacion de Lean 4 con Mathlib para la verificacion; el recuperador puede operar solo con BM25 si faltan torch o FAISS.
- Latencia y throughput: no disponibles; el unico limite documentado es el presupuesto de b_max = 40 llamadas al LLM por problema.

## Comparativa con modelos similares

| Sistema | Enfoque | Verificacion | Recuperacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| formal-mas | Multiagente con autoformalizacion y critico | Lean 4 determinista | Mathlib hibrida (BM25 + E5 + RRF) | MIT | Codigo, indice y eval publicos; sin pesos |
| Otros sistemas de prueba formal asistida por LLM | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos sobre alternativas comparables (parametros, contexto, rendimiento o disponibilidad), por lo que la comparativa cuantitativa se indica como no disponible.

## Limitaciones y advertencias

- No se distribuyen pesos de modelo; el sistema depende de modelos de lenguaje externos no especificados, lo que condiciona su reproducibilidad exacta.
- El conjunto de evaluacion publicado sustituye el texto informal de 5 problemas de PutnamBench por una referencia por permisos de la MAA; para reproducir ejecuciones sobre ellos hay que restaurarlos desde PutnamBench (commit a635813f) con los scripts indicados.
- La evaluacion del recuperador se realizo sobre solo 66 teoremas de test, lo que limita la significacion estadistica de las diferencias entre metodos.
- El recuperador puede degradarse silenciosamente a BM25 o devolver lista vacia si faltan dependencias; aunque se registra como evento, afecta a la calidad sin fallar de forma visible.
- El presupuesto de 40 llamadas al LLM por problema acota el coste pero puede impedir resolver problemas que requieran mas reintentos.
- No se documentan sesgos, tasas de alucinacion ni cobertura multilingue; la generacion depende de los modelos externos empleados.
- La licencia MIT del codigo no cubre necesariamente los datos de terceros (Mathlib, PutnamBench, corpus de evaluacion), cuyas condiciones deben revisarse por separado.
- Uso comercial: permitido por la licencia MIT del codigo, sujeto a las licencias de las dependencias y datasets enlazados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NicolasT08/formal-mas
- Dataset de evaluacion, curacion, resultados y registros: https://huggingface.co/datasets/NicolasT08/formal-mas-eval
- Indice de recuperacion (Mathlib, vectores E5, BM25): https://huggingface.co/datasets/NicolasT08/formal-mas-index
- Demo estatico (espanol/ingles): https://huggingface.co/spaces/NicolasT08/formal-mas-demo
- Documentacion de funcionamiento: docs/how_it_works.md (en el repositorio)
- Documentacion de resultados: docs/results_explained.md (en el repositorio)
- Diagramas de arquitectura: docs/architecture.md (en el repositorio)
