# Papajams/ministral-3-8b-secure-backends-grpo

## Resumen

Ministral-3-8B Secure Backends (GRPO) es un ajuste fino del modelo Ministral-3-8B-Instruct-2512-BF16 de Mistral AI, desarrollado por el usuario Papajams para la competicion White Circle Halo (pista de post-entrenamiento `ft-mistral`). El objetivo concreto es la generacion de backends seguros en un unico fichero: el modelo parte de una tarea de codigo y debe producir una implementacion funcional que ademas resista pruebas de explotacion basadas en CWEs (Common Weakness Enumeration).

El entrenamiento se realizo con GRPO (Group Relative Policy Optimization) offline en dos rondas estrictamente on-policy sobre 160 tareas de backend al estilo BaxBench. Cada finalizacion generada por la politica fue verificada por ejecucion en sandboxes Modal fijados: primero se compilaba, luego se pasaba una bateria de tests funcionales y finalmente se sometia a las pruebas de exploit del escenario. Solo las muestras que superaban estas comprobaciones recibian recompensas densas modeladas sobre la ejecucion.

El resultado es un modelo denso de aproximadamente 8.900 millones de parametros (~8,9 B) con licencia Apache 2.0, empaquetado como checkpoint mergeado (base + LoRA ronda 1 + LoRA ronda 2) y listo para cargar directamente en vLLM o transformers sin aplicar adaptadores. Su relevancia practica reside en que mejora de forma medible la seguridad del codigo generado sin degradar capacidades generales, un eje poco cubierto en los ajustes finos publicos de modelos de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Mistral 3, derivado de Ministral-3-8B-Instruct) |
| Parametros totales | 8.918.026.240 (~8,9 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en BF16) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint mergeado, sin adaptadores) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Ministral-3-8B-Instruct-2512-BF16, un transformer denso de la familia Mistral 3. Sobre esa base se aplicaron dos rondas de LoRA entrenadas con GRPO offline en regimen estrictamente on-policy, y posteriormente se mergearon en orden (base + LoRA ronda 1 + LoRA ronda 2) para producir un unico checkpoint de pesos completos. El repositorio ocupa 17,9 GB, coherente con pesos en BF16 para ~8,9 B de parametros.

La innovacion tecnica principal no esta en la arquitectura sino en el pipeline de recompensas: las 160 tareas de entrenamiento son de estilo BaxBench y cada finalizacion se verifica en sandboxes Modal fijados (build, test funcional y pruebas de exploit CWE del escenario). Las recompensas son densas y modeladas sobre el resultado de ejecucion, lo que premia simultaneamente correccion funcional y resistencia a exploits. Los conjuntos de entrenamiento, validacion y test estan disenados para ser disjuntos por escenario, evitando fuga entre evaluacion y entrenamiento. No se especifica en la model card el volumen de tokens de entrenamiento ni la composicion exacta del dataset mas alla de las 160 tareas mencionadas.

## Capacidades

- Generacion de codigo de backend en un unico fichero, con enfasis en correccion funcional y seguridad frente a CWEs.
- Razonamiento orientado a tareas de post-entrenamiento con recompensas de ejecucion (GRPO).
- Generacion de codigo en Python, JavaScript, Go y Rust (el propio autor reporta mejoras desiguales por lenguaje).
- Capacidad general preservada: en una sonda de 24 prompts de capacidad general el modelo mantiene 22/24 aciertos y sin fugas de formato.
- Salida estructurada en un unico bloque de codigo delimitado por etiquetas CODE, lo que facilita el parseo automatico.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada (la model card no detalla idiomas).

## Casos de uso

- Generacion de endpoints backend seguros: dado un enunciado de API (por ejemplo, un endpoint de autenticacion o de subida de ficheros), el modelo produce un fichero unico con la implementacion y con defensas frente a inyeccion, path traversal o deserializacion insegura, gracias al entrenamiento con pruebas de exploit CWE.
- Revision automatizada de seguridad en pipelines de CI: integrar el modelo como generador de candidatos que luego se validan con tests funcionales y escaneres de seguridad, aprovechando que su salida esta encapsulada en un bloque CODE parseable.
- Prototipado rapido de microservicios: para equipos que necesitan un esqueleto funcional de backend en Python o JavaScript antes de refactorizar, el modelo entrega codigo ejecutable en una sola pasada con temperatura 0,6 y top_p 0,95.
- Generacion de codigo en tareas de evaluacion tipo BaxBench: util para investigadores que quieran reproducir o ampliar la evaluacion de seguridad de generadores de codigo, dado que el modelo esta entrenado y evaluado sobre ese mismo estilo de tarea.
- Formacion y benchmarking interno: como referencia de hasta donde llega un ajuste fino con GRPO y verificacion por ejecucion en una tarea acotada, para comparar con otros pipelines de post-entrenamiento.
- Filtrado de candidatos en herramientas de autocompletado seguro: el modelo puede usarse para proponer implementaciones que un revisor humano o un linter de seguridad valide despues, reduciendo el numero de candidatos inseguros que llegan a revision.
- No es adecuado como sustituto general de un modelo de codigo: su evaluacion cubre generacion de backend de un solo fichero, no tareas arbitrarias de programacion.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el split de test retenido de 80 tareas (8 escenarios nunca usados en entrenamiento ni validacion), con T=0,6, top_p=0,95, n=4 y media de 3 semillas:

| Metrica | Base (Ministral-3-8B-Instruct) | Este modelo |
|---|---:|---:|
| sec_pass@1 (funcional y todas las pruebas CWE pasan) | 0,0750 | 0,1906 |
| pass@1 (tests funcionales pasan) | 0,1146 | 0,2646 |
| sec_pass@1 con decodificacion greedy | 0,100 | 0,2125 |

El autor reporta ademas un bootstrap pareado por tarea: diferencia de sec_pass@1 de +0,116 (IC 95 % [+0,056, +0,182]) y de pass@1 de +0,150 ([+0,088, +0,216]). En la sonda de capacidad general de 24 prompts el modelo obtiene 22/24 sin fugas de formato. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos, mas cache KV; en la practica se recomienda al menos 24 GB para contexto moderado.
- Cuantizacion a 8 bits: en torno a 9-10 GB de pesos; a 4 bits: en torno a 5-6 GB, si bien el autor no publica versiones cuantizadas en el repositorio.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para BF16 con contexto amplio; RTX 4090 (24 GB) puede alojar el modelo en BF16 con contexto limitado o en cuantizacion de 8 bits con mas holgura.
- Consumer GPU: cabe en RTX 4090 en BF16 con contexto reducido; en GPUs de 16 GB o menos sera necesario cuantizar (no se distribuyen GGUF oficiales).
- Opciones de despliegue: vLLM o transformers directamente, ya que el checkpoint esta mergeado y no requiere aplicar adaptadores. No se documentan recetas para llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-8B Secure Backends (GRPO) | ~8,9 B | no disponible | Ajuste fino GRPO para backends seguros | Apache 2.0 | Hugging Face (este repo) |
| Ministral-3-8B-Instruct-2512-BF16 | ~8,9 B | no disponible | Modelo base instructivo de proposito general | Apache 2.0 | Hugging Face (Mistral AI) |
| Otros ajustes finos de codigo de ~7-8 B | ~7-8 B | no disponible | Generacion de codigo general | variable | Hugging Face |

La comparacion cuantitativa directa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el unico contraste publicado es contra el modelo base, con las cifras de la seccion de benchmarks.

## Limitaciones y advertencias

- Mejora desigual por lenguaje: Python y JavaScript mejoran de forma clara, Go de forma moderada y Rust practicamente no mejora.
- La evaluacion cubre generacion de backend de un solo fichero al estilo BaxBench, no tareas arbitrarias de programacion; extrapolar su rendimiento a otros dominios no esta respaldado por datos.
- Riesgo de alucinacion en APIs, librerias o configuraciones no presentes en las tareas de entrenamiento; el codigo generado debe validarse siempre con tests funcionales y de seguridad antes de produccion.
- El modelo es un ajuste fino de un autor individual con 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los resultados reportados.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0, por lo que el uso comercial esta permitido, pero conviene verificar las condiciones del modelo base (Ministral-3-8B-Instruct-2512-BF16) antes de desplegar en produccion.
- El checkpoint esta mergeado: no se puede desaplicar el ajuste fino para recuperar el comportamiento exacto del base desde este repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Papajams/ministral-3-8b-secure-backends-grpo
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset de entrenamiento GRPO: https://huggingface.co/datasets/Papajams/secure-backends-baxbench-grpo-data
