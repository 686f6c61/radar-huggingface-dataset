# tauseefau/alkindex-9b-GGUF

## Resumen

Alkindex 9B (GGUF) es un ajuste fino de Qwen3.5-9B, desarrollado por el usuario tauseefau, especializado en planificacion de paginas de informes de Power BI a partir de peticiones en lenguaje natural. Dado un modelo semantico (tablas, columnas y medidas), el modelo genera un plan de pagina en JSON con visuales, medidas, granularidad, filtros y top N, que la aplicacion Alkindex valida y ejecuta sobre datos propios antes de construir cualquier cosa. Tambien genera codigo DAX.

El modelo se distribuye unicamente en formato GGUF para su uso con Ollama (y, por extension, con otros motores compatibles como llama.cpp), lo que facilita su ejecucion local. Su relevancia actual radica en que aborda una tarea muy concreta dentro del ecosistema Microsoft Fabric y Power BI, con evaluaciones reproducibles sobre conjuntos de datos held-out y una licencia permisiva Apache 2.0.

El repo ocupa 17,0 GB e incluye varias versiones (v11 como principal, v8 y v9 experimental). El modelo esta orientado exclusivamente al ingles y soporta el desactivado de las etiquetas think de Qwen3.5 para evitar respuestas vacias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (ajuste fino LoRA sobre Qwen3.5-9B) |
| Parametros totales | no disponible (nombre de referencia 9B; alcance del recuento sin verificar) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la ficha; entrenamiento con secuencias de hasta 8.192 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (version principal y versiones v8/v9) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible) |

Datos adicionales: tamano del repo 17,0 GB; archivo principal `alkindex-9b-Q4_K_M.gguf` (~5,7 GB) correspondiente a la version v11; versiones adicionales v8 y v9 bajo subdirectorios.

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer de ~9B parametros, y se ajusta mediante LoRA con rango 16 y alfa 32 durante 2 epocas, con secuencias de hasta 8.192 tokens y una unica GPU alquilada. El entrenamiento se centra en tres tareas: generacion de planes de pagina para Power BI (visuales, medidas, granularidad, filtros, top N) en formato JSON validable; generacion de codigo DAX; y uso de herramientas de Microsoft Fabric (comandos `fab`/`az`).

Los datos de entrenamiento de la version v8 suman 5.555 ejemplos. Los planes de pagina fueron generados por un modelo maestro (DeepSeek v4.1 flash) sobre 21 conjuntos de datos abiertos y se conservaron solo cuando validaban sintacticamente, se ejecutaban correctamente en DuckDB y un juez automatico consideraba que respondian a la peticion. Se anadieron respuestas DAX ejecutadas sobre un modelo semantico de demostracion y filas previas de uso de herramientas de Fabric, T-SQL y DAX. Los conjuntos held-out de Ofcom y tres conjuntos sinteticos frescos nunca se usaron en entrenamiento.

La version v11 anade soporte para visuales combo, scatter, matrix y map, y asume el modelo base Qwen3.5-9B. Una innovacion practica relevante es el control del modo de razonamiento: con la plantilla integrada de Ollama, el modelo emite etiquetas think salvo que se desactive explicitamente mediante `"think": false` en `/api/chat`, `/set nothink` en `ollama run` o `"reasoning_effort": "none"` en el endpoint OpenAI-compatible `/v1/chat/completions`. Sin ello, la respuesta puede recaer en el campo de razonamiento y dejarse el contenido vacio.

## Capacidades

- Planificacion de paginas de informes de Power BI a partir de una peticion en lenguaje natural, devolviendo JSON con visuales, medidas, granularidad, filtros y top N.
- Generacion de visuales simples y avanzados: combo, scatter, matrix y map (version v11).
- Generacion de codigo DAX para medidas y consultas sobre modelos semanticos.
- Uso de herramientas de Microsoft Fabric (`fab`, `az`), documentado y evaluado en la ficha.
- Generacion de consultas T-SQL, segun el autor.
- Salida estructurada en JSON validable contra un esquema.
- Modo conversacional con soporte de multiples turnos (etiqueta conversational en el repo).
- Control explicito del modo de razonamiento (etiquetas think desactivables).
- Soporte de tool calling en el sentido de uso de herramientas CLI evaluado por el autor.
- Multilingue: limitado al ingles (tag language: en).

## Casos de uso

- Generacion de borradores de paginas de Power BI: el modelo recibe el esquema de tablas, columnas y medidas y produce un plan JSON que el equipo de BI valida y ejecuta con DuckDB o con su propio motor antes de construir la pagina, reduciendo el tiempo de diseño manual.
- Generacion asistida de medidas DAX: el modelo escribe DAX para medidas y pochas de calculo, que posteriormente se validan sobre el modelo semantico de demostracion o de produccion.
- Automatizacion en pipelines de Microsoft Fabric: gracias a su capacidad de usar herramientas CLI (`fab`/`az`) y su entrenamiento especifico en consultas T-SQL, puede usarse como apoyo en tareas de definicion y documentacion de artefactos de Fabric.
- Asistencia al analista de negocio en entornos locales: al correr con Ollama en una GPU consumer de 8 GB o mas, permite que un analista diseñe planes de informe sin enviar datos sensibles a servicios en la nube.
- Validacion y control de calidad de grafos de visuales: combinado con el checker de Alkindex, el modelo sirve para comparar planes propuestos con el esquema y con los datos reales antes de construirlos.
- Prototipado rapido de informes sobre conjuntos abiertos: para pruebas tecnicas se entrenó y evaluó sobre 21 conjuntos de datos abiertos, por lo que es util para experimentar con generacion de dashboards y evaluar el rendimiento en datos de muestra.
- Educacion y formacion en BI: porque cada visual se acompaña de la pregunta en lenguaje natural que respondio, se puede usar como material de formacion para que estudiantes comparen lo pedido con lo generado.

## Benchmarks y rendimiento

Resultados de la version v11 (evaluados del 28 al 30 de diciembre de 2026, Q4_K_M, temperatura 0, en la misma version de la aplicacion Alkindex; un plan pasa si parsea, encaja en el esquema y todas sus consultas se ejecutan):

| Conjunto de prueba | Casos | 9B v11 | 9B v8 |
|---|---|---|---|
| Held-out: datos de Ofcom no vistos en entrenamiento | 99 | 88 (88,9%) | 91 (91,9%) |
| Peticiones dificiles sobre tablas enlazadas | 144 | 132 (91,7%) | 127 (88,2%) |
| Preguntas trampa (respuestas conocidas) | 49 | 48 | 48 |

Resultados de la version v8 (evaluados en una version anterior del checker, por lo que no son comparables con los de v11):

| Conjunto de prueba | Casos | 9B v8 | 9B v7 | 4B v8 |
|---|---|---|---|---|
| Held-out: datos de Ofcom no vistos | 99 | 96,0% | 80,8%* | 69,7% |
| Dificiles: peticiones mas complejas | 264 | 82,6% | 73,9% | 70,1% |
| Eval | 350 | 94,9% | 93,1%* | 92,0% |
| Fresh: tres conjuntos sinteticos nuevos | 90 | 100% | 100%* | 100% |

*Medido con la version anterior del checker.

Uso de herramientas de Fabric (30 tareas held-out, sin sesion de Fabric en la maquina, por lo que `fab`/`az` no pudieron ejecutarse y las respuestas debian basarse en la documentacion; modo de razonamiento desactivado):

| Modelo | Respondidas | Uso de herramienta | Grunded | Grunded con respuestas con comandos |
|---|---|---|---|---|
| 9B v8 | 87% | 100% | 83% | 8/9 |
| 4B v8 | 97% | 100% | 83% | 6/10 |

Version v9 (experimental, no recomendada): held-out 88,9% frente a 96,0% de v8; dificiles 62,9% frente a 82,6%; DAX 39/98 frente a 46/98. Se conserva solo como referencia.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,7 GB en Q4_K_M (peso del archivo). Se recomienda una GPU con 8 GB o mas para una ejecucion fluida.
- GPU recomendadas: cualquiera con 8 GB o mas de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090). No se han publicado pruebas en A100 o H100 en la ficha.
- Consumo en tarjetas menores: funciona con offload a CPU, aunque con latencia alta y throughput reducido.
- Despliegue: Ollama (via `ollama pull hf.co/tauseefau/alkindex-9b-GGUF:Q4_K_M`), llama.cpp y cualquier motor compatible con GGUF. No se documenta despliegue con vLLM o TGI en la ficha.
- Ajuste de razonamiento: en Ollama, usar `/set nothink` o `"think": false`; en el endpoint OpenAI-compatible `/v1/chat/completions`, enviar `"reasoning_effort": "none"`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (held-out Ofcom) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alkindex 9B v11 | ~9B (no verificado) | no disponible | 88,9% (99 casos) | apache-2.0 | GGUF en HF, Ollama |
| Alkindex 9B v8 | ~9B (no verificado) | no disponible | 96,0% (99 casos) | apache-2.0 | GGUF en HF |
| Alkindex 4B v8 | ~4B (no verificado) | no disponible | 69,7% (99 casos) | apache-2.0 (presumible, no confirmado en la ficha) | GGUF en HF |
| Alkindex 9B v9 | ~9B (no verificado) | no disponible | 88,9% (held-out) / 62,9% dificiles | apache-2.0 | GGUF en HF (solo referencia) |
| Qwen3.5-9B (base) | ~9B | no disponible | no aplica a esta tarea sin ajuste | apache-2.0 | safetensors en HF |

No se dispone de comparativas con otros modelos especializados en Power BI o DAX publicadas en la informacion disponible.

## Limitaciones y advertencias

- El modelo planifica pero no comprueba: los planes pueden pasar el esquema y ejecutarse en los datos y, aun asi, responder a una pregunta ligeramente distinta a la solicitada. Se recomienda usarlo con un checker (como hace Alkindex) o revisar la salida manualmente.
- DAX debil en inteligencia temporal, ranking y totales acumulados: fue el area con peor rendimiento en la ultima prueba DAX publicada (v6).
- Sesgos: no se documentan; el entrenamiento se limita a datos de Ofcom, 21 conjuntos abiertos y datos sinteticos, por lo que el dominio esta muy acotado.
- Riesgo de alucinacion: el uso de herramientas de Fabric dio un 83% de grounded en la evaluacion del autor (los comandos `fab`/`az` no podian ejecutarse en el entorno de prueba), por lo que hay un margen apreciable de afirmaciones no verificadas.
- Idioma: solo ingles. No se ha evaluado en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 (permite uso comercial con atribucion); no obstante, el modelo base Qwen3.5-9B tambien es Apache 2.0 segun los tags del repo.
- Dependencia de la plantilla de Ollama: si no se desactiva el modo de razonamiento con las opciones indicadas, la respuesta puede aparecer en el campo de razonamiento y dejar el contenido vacio.
- La aplicacion Alkindex no esta publicada todavia; el modelo se distribuye con el codigo de entrenamiento y evaluacion en GitHub, lo que limita las herramientas de validacion disponibles para terceros.
- El recuento de parametros no esta verificado y no debe inferirse el consumo de VRAM a partir del nombre.
- La version principal es v11; v8 conserva ligeramente mejor resultado en el conjunto held-out, y v9 se mantiene solo como referencia (peor rendimiento global).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tauseefau/alkindex-9b-GGUF
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo hermano 4B: https://huggingface.co/tauseefau/alkindex-4b-GGUF
- Codigo de entrenamiento y evaluacion: https://github.com/tauseefau/alkindex
