# roccopan/quorum-ministral-3-8b-lora

## Resumen

quorum-ministral-3-8b-lora es un adaptador LoRA publicado por roccopan sobre el modelo base mlx-community/Ministral-3-8B-Instruct-2512-bf16, orientado a la traduccion de preguntas en italiano a consultas SPARQL sobre los datos abiertos de la Camara de Diputados italiana (dati.camera.it, ontologia OCD, XIX legislatura). El adaptador se distribuye en formato MLX, lo que restringe su ejecucion a equipos Mac con Apple Silicon.

Se trata de una prueba de concepto: el repositorio incluye codigo, conjunto de datos y resultados completos en el proyecto quorum. El adaptador esta entrenado sobre 65 tipos de pregunta concretos y muestra una exactitud de ejecucion del 97,4 % en diputados y proyectos de ley no vistos y del 98,9 % en preguntas nuevas de tipos conocidos, frente al 1,3 % y 1,4 % del modelo base con 3 ejemplos en el prompt.

Su relevancia actual radica en que demuestra como un LoRA de rango 16 sobre un modelo de 8B puede especializarse en text-to-SPARQL de dominio cerrado con datos sinteticos, aunque con una limitacion critica: fuera de los tipos de pregunta entrenados el rendimiento cae al 3,9 % y el modelo no ha sido entrenado para rechazar preguntas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16 en las 34 capas, escala 2.0) sobre Ministral-3-8B-Instruct (transformer decoder-only) |
| Parametros totales | no disponible (el adaptador ocupa 0.2 GB; el modelo base es de 8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el base se distribuye en bf16) |
| Idiomas soportados | italiano (it) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapters.safetensors), libreria MLX |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado a las 34 capas del modelo base Ministral-3-8B-Instruct-2512-bf16. El entrenamiento empleo 12.281 ejemplos sinteticos: consultas gold generadas a partir de plantillas fijas, todas ejecutadas contra el endpoint publico de dati.camera.it, con las preguntas reformuladas por GLM 5.3 y Mistral Large 4 para aumentar la variabilidad linguistica.

La configuracion de entrenamiento fue Adam con learning rate 1e-4 y decaimiento coseno, tamano de batch 4, 3.250 pasos (aproximadamente una epoca) y unas 10 horas de computo en un Mac con 48 GB de memoria unificada. La perdida se calculo unicamente sobre la consulta generada, no sobre el prompt. El prompt de entrenamiento incluye la fecha del dia, un detalle relevante porque las consultas pueden depender de la legislatura vigente.

## Capacidades

- Traduccion de preguntas en italiano a consultas SPARQL sobre la ontologia OCD de dati.camera.it.
- Generacion de consultas para 65 tipos de pregunta predefinidos (diputados, grupos parlamentarios, proyectos de ley, etc.).
- Ejecucion de las consultas generadas contra el endpoint publico SPARQL.
- Generacion de texto en italiano como capacidad heredada del modelo base.
- No soporta tool calling ni function calling de forma explicita.
- No soporta razonamiento multi-paso ni modo de pensamiento (thinking mode).
- No soporta vision, audio ni otras modalidades.
- No ha sido entrenado para rechazar preguntas fuera de dominio.

## Casos de uso

- Consultas parlamentarias en lenguaje natural: un periodista o ciudadano escribe "Quanti deputati ha Fratelli d'Italia?" y el adaptador genera la consulta SPARQL equivalente, que se ejecuta contra dati.camera.it para devolver el recuento real.
- Exploracion de datos abiertos por analistas no tecnicos: permite consultar la base OCD sin conocer SPARQL, siempre que la pregunta encaje en uno de los 65 tipos entrenados.
- Integracion en cuadros de mando civicos: el adaptador puede alimentar un panel que traduzca preguntas frecuentes sobre actividad parlamentaria a consultas ejecutables.
- Prototipado de asistentes de dominio cerrado: sirve como referencia para evaluar el coste y el rendimiento de un LoRA de rango 16 sobre un 8B en tareas text-to-SPARQL.
- Investigacion en text-to-SPARQL: el repositorio quorum publica dataset, codigo y resultados, lo que facilita reproducir y comparar el enfoque con otras tecnicas.
- Generacion de consultas para pipelines de analisis legislativo: las consultas generadas pueden encadenarse en scripts que extraigan series temporales de actividad parlamentaria de la XIX legislatura.
- Evaluacion de robustez fuera de dominio: util para medir el comportamiento de un modelo especializado cuando recibe preguntas no cubiertas (el autor documenta que responde siempre, sin rechazar).

## Benchmarks y rendimiento

Exactitud de ejecucion (la consulta generada debe devolver los mismos resultados que la consulta gold):

| Escenario | Con este adaptador | Modelo base, 3-shot |
|---|---|---|
| Tipos de pregunta no vistos | 3,9 % (11/279) | 0,0 % (0/279) |
| Diputados y proyectos de ley no vistos | 97,4 % (228/234) | 1,3 % (3/234) |
| Preguntas nuevas de tipos conocidos | 98,9 % (274/277) | 1,4 % (4/277) |

## Requisitos de hardware

- Ejecucion restringida a Mac con Apple Silicon, ya que el adaptador usa la libreria MLX.
- Memoria unificada: el autor entreno en un Mac con 48 GB; para inferencia con el base en bf16 se necesita aproximadamente la misma franja (el adaptador ocupa 0.2 GB).
- No es compatible con GPU NVIDIA ni con despliegues en vLLM, TGI, llama.cpp u Ollama en su forma actual, porque los pesos estan en formato MLX.
- Latencia y throughput no disponibles.
- Descarga de pesos: `hf download roccopan/quorum-ministral-3-8b-lora adapters.safetensors --local-dir adapters/lora_8b`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| quorum-ministral-3-8b-lora | LoRA r16 sobre 8B | no disponible | 97,4 % en entidades no vistas; 3,9 % en tipos no vistos | Apache 2.0 | Hugging Face, solo MLX |
| Ministral-3-8B-Instruct-2512-bf16 (base, 3-shot) | 8B | no disponible | 1,3 % en entidades no vistas; 0,0 % en tipos no vistos | Apache 2.0 | Hugging Face, MLX |
| Otros modelos text-to-SPARQL | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo funciona con los 65 tipos de pregunta con los que fue entrenado; fuera de ellos la exactitud cae al 3,9 % y la mayoria de consultas erroneas se ejecutan sin errores, por lo que no hay aviso.
- No fue entrenado para rechazar preguntas: ante 7 preguntas que los datos no pueden responder, genero una consulta en todos los casos.
- Dependencia de MLX y de Apple Silicon, lo que limita el despliegue en infraestructura Linux o con GPU NVIDIA.
- Requiere el prompt exacto de entrenamiento, incluida la fecha del dia, para un funcionamiento correcto.
- Las consultas generadas omiten los prefijos `ocd`, `dc`, `foaf`, `rdf`, `rdfs` y `xsd`, que deben declararse en `quorum/sparql.py`.
- Solo soporta italiano; no hay evaluacion en otros idiomas.
- Los datos de entrenamiento provienen de dati.camera.it bajo licencia CC BY-SA 4.0, lo que puede afectar a la redistribucion de los datos derivados aunque el adaptador sea Apache 2.0.
- Riesgo de alucinacion en entidades o propiedades no presentes en la ontologia OCD.
- Repositorio con 0 descargas y 1 like en el momento de la consulta; es una prueba de concepto, no un modelo listo para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/roccopan/quorum-ministral-3-8b-lora
- Repositorio quorum: https://github.com/rocco822/quorum
- Endpoint SPARQL de la Camara de Diputados: https://dati.camera.it/sparql
- Modelo base: https://huggingface.co/mlx-community/Ministral-3-8B-Instruct-2512-bf16
