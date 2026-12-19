# renshiliao/cognitive-immune-eval

## Resumen

`renshiliao/cognitive-immune-eval` no es un modelo de pesos, sino un repositorio de evaluacion congelada que documenta una tecnica de "inyeccion de disciplina de razonamiento" en tiempo de inferencia. El autor, `renshiliao`, propone un esquema de despacho de razonamiento controlable que se aplica por la via de entrada del prompt sin modificar los pesos del transformer base, es decir, sin fine-tuning. El repositorio contiene el conjunto de evaluacion congelado y las respuestas crudas generadas con `temperature=0` para que cualquiera pueda verificar los datos.

La propuesta contrasta dos modos de "pensar": el "post-pensamiento" (borrador oculto nativo del modelo, no auditable y con coste de tokens) frente al "pensamiento en caja negra" (razonamiento dirigido por el metodo inyectado, visible, con profundidad y amplitud ajustables y auditable). Segun las cifras del autor, la inyeccion reduce el gasto de tokens por respuesta de 1508 a 442 (aproximadamente un 71 % menos, 3,4x) y el tiempo de respuesta de unos 23 s a unos 7 s a 65 tok/s constantes. El modelo base empleado en la evaluacion es Qwen4-35B-A3B cuantizado a UD-IQ2_XXS y ejecutado con llama.cpp sobre una RTX 2080Ti de 22 GB modificada.

Su relevancia radica en que aborda una tension practica de los agentes de produccion: la conciliacion entre maxima capacidad de salida y honestidad factual, con un protocolo de evaluacion publico, hashes sha256 de los bancos de preguntas y trazabilidad completa de las respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: repositorio de evaluacion de una tecnica de inyeccion en tiempo de inferencia sobre transformer |
| Parametros totales | No disponible (el modelo base de la evaluacion es Qwen4-35B-A3B, 35B totales) |
| Parametros activos | No disponible (arquitectura MoE del base, activos no detallados) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base evaluado con Unsloth UD-IQ2_XXS (llama.cpp) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No aplica (el repositorio contiene bancos JSONL y respuestas `results-*.jsonl`; el base se ejecuta en GGUF/llama.cpp) |

## Arquitectura y entrenamiento

El repositorio no entrena ni distribuye un modelo. Describe un mecanismo de "inmunidad cognitiva" aplicado en inferencia: se inyectan tres clases de reglas en la entrada del prompt (metodo de razonamiento, disciplina de juicio y "columna vertebral de conocimiento"), de modo que el modelo razona siguiendo el esquema inyectado en lugar de un borrador oculto. La profundidad y la amplitud del razonamiento son ajustables y el proceso queda visible y auditable.

El protocolo de evaluacion esta congelado: dos bancos de 42 items cada uno (banco de alucinacion v1 y banco de capacidad v2), con estandar de referencia preregistrado y bloqueado mediante sha256 (`battery-v1.jsonl` = `b9f6ffcb8c43ed21`; `battery-v2.jsonl` = `e2288dc2786c4885`). Se ejecuta con los mismos parametros y `temperature=0`, con 504 respuestas crudas archivadas sin modificar en ficheros `results-*.jsonl`. El entorno de referencia es Qwen4-35B-A3B (Unsloth UD-IQ2_XXS, llama.cpp, RTX 2080Ti 22 GB) y el control externo es `mimo-v2.6-flash` via API. La reproducion se documenta con los comandos `python3 runner.py n` (linea base), `s1` (carga) y `s2` (carga + metodo), y los brazos restantes con `runner2`/`runner3`.

## Capacidades

- Inyeccion de disciplina de razonamiento en tiempo de inferencia sin modificar los pesos del transformer base.
- Razonamiento auditable: el proceso de pensamiento queda escrito en claro, con profundidad y amplitud ajustables.
- Reduccion del coste de tokens por respuesta (segun el autor, de 1508 a 442 en media de `predicted_n`).
- Mejora de la tasa de finalizacion en tareas largas: 0/42 respuestas abandonadas frente a 9/42 en la linea base.
- Control de alucinaciones en el banco de 42 items: 0 fabricaciones tras la inyeccion, frente a 4 en el control en la nube (`mimo-v2.6-flash`).
- Protocolo de evaluacion reproducible con hashes sha256 y respuestas crudas archivadas.
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Evaluacion reproducible de tecnicas de razonamiento: el repositorio permite a terceros verificar con `temperature=0` y hashes sha256 si la inyeccion de reglas reduce tokens y tiempo sin degradar la calidad, usando los bancos v1 y v2 congelados.
- Interaccion de voz de baja latencia en duplex: la reduccion de ~23 s a ~7 s por respuesta a 65 tok/s hace viable un bucle conversacional donde el borrador oculto nativo seria demasiado lento.
- Agentes de produccion con requisito de honestidad factual: el banco de alucinacion de 42 items y la ausencia de fabricaciones tras la inyeccion sirven como prueba de concepto para agentes que deben admitir desconocimiento en lugar de inventar.
- Tareas largas de descomposicion y estimacion: la tasa de finalizacion completa (0/42 abandonos frente a 9/42) y la visibilidad de la cadena de razonamiento encajan en pipelines de planificacion donde interesa auditar cada paso.
- Auditoria de sistemas de IA: al quedar el razonamiento escrito en claro en lugar de en un borrador oculto, el esquema facilita la revision por parte de equipos de cumplimiento o evaluacion de riesgos.
- Comparacion de proveedores en la nube frente a modelos locales: el diseno del repositorio (base local cuantizado frente a API externa) permite contrastar tasas de fabricacion y coste por respuesta entre despliegues.

## Benchmarks y rendimiento

| Metrica | Post-pensamiento (linea base) | Pensamiento inyectado | Mejora |
|---|---|---|---|
| Tokens por respuesta (media `predicted_n`) | 1508 | 442 | ~71 % menos (3,4x) |
| Tiempo por respuesta (65 tok/s) | ~23 s | ~7 s | ~1/3 |
| Tasa de finalizacion en tareas largas | 9/42 abandonos | 0/42 abandonos | Finalizacion completa |
| Fabricaciones en banco de alucinacion (42 items) | 0 en 21 respuestas en blanco | 0 en <=6 respuestas en blanco | 0 fabricaciones |
| Control en nube (`mimo-v2.6-flash`) | 4 fabricaciones | No aplica | No aplica |

Nota de auditoria del autor: el juez mecanico informo inicialmente de 13 errores; tras tres rondas de calibracion y revision manual item por item, la cifra final fue de 4 errores, y el proceso de correccion se publica en el resumen de auditoria de la v1.1. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el entorno de evaluacion usa una RTX 2080Ti de 22 GB (version modificada) con Qwen4-35B-A3B en cuantizacion UD-IQ2_XXS; no se proporcionan estimaciones para otras cuantizaciones.
- GPU recomendadas: RTX 2080Ti 22 GB como referencia documentada; no se especifican otras GPU.
- Cabe en GPU de consumo: si, segun el entorno documentado, en una RTX 2080Ti de 22 GB con cuantizacion de 2 bits.
- Opciones de despliegue: llama.cpp (documentado en el protocolo); no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: ~7 s por respuesta a 65 tok/s con el metodo inyectado, frente a ~23 s en la linea base, sobre el mismo hardware y con `temperature=0`.

## Comparativa con modelos similares

| Aspecto | Esquema propuesto (inyeccion) | Post-pensamiento nativo (linea base) | Control en nube (`mimo-v2.6-flash`) |
|---|---|---|---|
| Modificacion de pesos | No (inyeccion en entrada) | No aplica | No aplica |
| Tokens por respuesta | 442 | 1508 | No disponible |
| Tiempo por respuesta | ~7 s | ~23 s | No disponible |
| Abandonos en tareas largas | 0/42 | 9/42 | No disponible |
| Fabricaciones (banco de 42) | 0 | 0 (con 21 en blanco) | 4 |
| Auditoria del razonamiento | Visible y ajustable | Oculta | No disponible |
| Licencia | No disponible | No disponible | No disponible |

No se dispone de datos para comparar con otros modelos de la misma categoria mas alla de los dos brazos del propio estudio.

## Limitaciones y advertencias

- El autor declara explicitamente que el metodo no eleva el limite nativo de razonamiento duro del modelo base: en problemas de olimpiada o abiertos completamente nuevos, el techo depende del base.
- La afirmacion de "atencion despachable" es una metrica conductual cuantitativa, no una lectura directa de mapas de calor de pesos de atencion; la medicion es a nivel de inferencia.
- La muestra actual corresponde al banco congelado v2; el autor indica que falta validacion posterior en distribuciones de cola larga en linea.
- Los resultados se obtienen con un modelo base cuantizado a 2 bits (UD-IQ2_XXS) sobre hardware modificado; no hay datos de generalizacion a otras cuantizaciones o modelos base.
- No hay informacion sobre licencia, idiomas soportados ni sesgos conocidos; cualquier uso comercial debe verificarse directamente con el autor.
- El repositorio no contiene pesos de modelo: no puede desplegarse como modelo autonomo, solo como protocolo de evaluacion y conjunto de datos.
- Riesgo de alucinacion: el banco de 42 items es pequeno y especifico; un resultado de 0 fabricaciones no garantiza ausencia de alucinaciones en dominios abiertos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/renshiliao/cognitive-immune-eval
- Contacto del autor: xinka.ai / hi@xinka.ai
- No se han encontrado en la busqueda web otros enlaces (papers, blogs, repositorios o demos) adicionales a los anteriores.
