# NovaeonStudio/Qwen3.8-35B-A3B-Distill-oQ8-fp16-mtp

## Resumen

Qwen3.8-35B-A3B-Distill-oQ8-fp16-mtp es una cuantizacion en 8 bits del modelo destilado `empero-ai/Qwen3.8-35B-A3B-Distill`, publicada por NovaeonStudio dentro de su familia de builds oMLX para Apple Silicon. El modelo base es un Mixture of Experts disperso de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, destilado a partir de profesores de la familia Qwen3.8 para tareas de razonamiento, uso de herramientas y funcionamiento agentico.

La aportacion diferencial de este build no es solo la cuantizacion: el autor mantiene el router en fp16, anade una cabeza nativa de multi-token prediction (MTP) que acelera la decodificacion especulativa y conserva la torre de vision del modelo base, de modo que acepta entradas de texto e imagen. En la practica es un modelo multimodal y agentico de contexto largo orientado a ejecucion local en equipos con memoria unificada grande, no a servidores con GPU discreta.

Su relevancia actual radica en la combinacion de velocidad y fiabilidad en tool calling: segun las mediciones del autor, alcanza 120 tokens por segundo en decodificacion a contexto corto y 105 a 41.000 tokens, manteniendo un 0 de llamadas invalidas a herramientas en sus pruebas internas. Hasta el 4 de diciembre de 2026 fue el modelo local detras de los agentes del propio autor, en un Apple M5 Max de 128 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso con atencion hibrida (cache KV creciente en aproximadamente 10 de 40 capas), torre de vision y cabeza MTP nativa; tipo `qwen3_5_moe` |
| Parametros totales | 35B (aproximadamente, segun la denominacion del modelo) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | 8 bits casi uniforme (oQ8) con router en fp16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para MLX (libreria `mlx`); tamano del repo 39,5 GB |
| Modalidades | Texto e imagen como entrada; texto como salida (`image-text-to-text`) |
| Motor de ejecucion | oMLX (motor VLM sobre MLX); compatible tambien con mlx-vlm |
| Modelo base | `empero-ai/Qwen3.8-35B-A3B-Distill` (relacion: quantized) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con atencion hibrida: solo una parte de las capas acumula cache KV creciente, lo que permite manejar contextos de 262.144 tokens con un coste de memoria mucho menor que un transformer denso equivalente. Segun el autor, el modelo fue destilado a partir de profesores de la familia Qwen3.8, lo que le dota de comportamiento de razonamiento orientado a tareas agenticas. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; esos datos no estan disponibles.

Este build concreto aplica una cuantizacion de 8 bits casi uniforme y mantiene el router de expertos en fp16, una decision habitual para no degradar la seleccion de expertos en modelos MoE. Ademas incorpora una cabeza de multi-token prediction (MTP) funcional que actua a modo de decodificacion especulativa: el autor reporta una mejora de aproximadamente el 40 % en decodificacion a contexto corto respecto a la misma build con MTP desactivado. La torre de vision del modelo base se conserva, por lo que el resultado es un modelo image-text-to-text. No se dispone de informacion sobre procesos de alineacion adicionales introducidos por NovaeonStudio.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento opcional: los benchmarks se midieron con "thinking off" y el autor menciona la suite agentica ejecutada tanto con thinking activado como desactivado.
- Uso de herramientas y function calling: 6/6 en pruebas de tool-use y 0 llamadas invalidas en las suites del autor.
- Razonamiento agentico multi-paso: 9/9 y 13/13 en dos suites de sandbox de herramientas, con soporte de llamadas paralelas a herramientas.
- Entrada multimodal texto + imagen, con salida de texto.
- Contexto largo nativo de 262.144 tokens, con recuperacion tipo needle verificada a 130.000 tokens (y 320.000 en una prueba anterior segun el autor).
- Capacidades de codigo y ejecucion de herramientas tipo `run_python` dentro de bucles agenticos.
- Decodificacion especulativa mediante cabeza MTP integrada.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Agente local de automatizacion en Apple Silicon: el modelo puede gestionar bucles multi-paso de llamadas a herramientas con un 0 de llamadas invalidas reportado, y un rendimiento de 96 a 134 tokens/s permite interaccion casi en tiempo real en un portatil o sobremesa con memoria unificada.
- Atencion al cliente y asistentes conversacionales de turnos largos: la ventana de 262.144 tokens permite mantener historiales extensos y documentos de referencia sin truncado, con recuperacion verificada a 130k tokens.
- Analisis documental con imagenes: al conservar la torre de vision, el modelo permite extraer e interpretar contenido de capturas, diagramas o documentos escaneados junto con texto, todo dentro del mismo bucle agentico.
- Automatizacion de tareas de escritorio y operaciones (RPA asistida): la combinacion de tool calling fiable y baja tasa de llamadas espurias reduce el riesgo de bucles infinitos, un fallo que el autor reporta explicitamente en comparativas (por ejemplo, un competidor con un 45 % mas de llamadas a herramientas).
- Prototipado y desarrollo en local sin nube: el footprint de 39,5 GB en disco y 41,5 GB en memoria residente permite convivir con otros modelos en un Mac de 64 GB o mas, util para equipos que no pueden enviar datos a servicios externos.
- Procesos de razonamiento asistido en contexto largo (revision de codigo extenso, analisis de registros): la combinacion de prefill a 2.883 tokens/s a 41k y decodificacion a 70 tokens/s a 124k permite tratar grandes volumenes de entrada con latencias manejables (time to first token de 14,3 s a 41k y 70,9 s a 124k).
- Clasificacion y extraccion estructurada ligada a herramientas: el buen resultado en IFEval (86,33 de precision estricta a nivel de instruccion) lo hace util para pipelines que requieren respuestas conforme a esquemas estrictos.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, medidos en esta build, thinking off, no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Seguimiento de instrucciones | google/IFEval | inst-level strict accuracy | 86,33 |
| Seguimiento de instrucciones | google/IFEval | prompt-level strict accuracy | 80,22 |
| Seguimiento de instrucciones | google/IFEval | media (avg) | 84,86 |

Pruebas agenticas y de velocidad declaradas en la model card (mediciones propias del autor, sin verificacion externa):

| Prueba | Resultado |
|---|---|
| Suite agentica A (sandbox de herramientas) | 9/9 |
| Suite agentica B (sandbox de herramientas) | 13/13 |
| Pruebas de tool-use | 6/6, con 0 llamadas invalidas |
| Agent gate, casos de un solo turno | 39–40 / 43 |
| Agent gate, conjunto de mitigaciones | 15–16 / 17 |
| Decodificacion a contexto de ~300 tokens | ~120 tok/s |
| Decodificacion a ~41k tokens | 105 tok/s |
| Decodificacion a ~124k tokens | 70 tok/s |
| Prefill a ~41k tokens | 2.883 tok/s |
| Prefill a ~124k tokens | 1.746 tok/s |
| Time to first token | 0,24 s (~300) · 14,3 s (~41k) · 70,9 s (~124k) |

El autor reporta tambien ~216 tok/s agregados con 4 peticiones en paralelo y carga en frio de 1 a 6 s con cache de disco caliente, todo medido en un Apple M5 Max de 128 GB con oMLX 0.7.3.

## Requisitos de hardware

- Memoria: aproximadamente 41,5 GB residentes y 39,5 GB en disco. El autor indica que funciona junto a otros modelos en un Mac con 64 GB o mas de memoria unificada.
- Hardware objetivo: Apple Silicon con memoria unificada (el autor midio en un Apple M5 Max de 128 GB). No se distribuyen pesos para GPU CUDA, por lo que el despliegue en NVIDIA/A100/H100 no es directo con este formato.
- GPU de consumo: los pesos encapsulan un modelo de 35B en 8 bits; encajarian teoricamente en tarjetas de 48 GB o mas, pero al ser formato MLX no existe una ruta de ejecucion en CUDA con este artefacto.
- Opciones de despliegue: oMLX (motor VLM recomendado por el autor) y mlx-vlm. No se reporta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput estimados: 120 tok/s de decodificacion a contexto corto, 105 tok/s a 41k, 70 tok/s a 124k; prefill de 2.883 tok/s a 41k; primer token en 0,24 s a contexto corto y 70,9 s a 124k.

## Comparativa con modelos similares

Datos declarados por el autor en sus propias pruebas en un mismo equipo y sesion:

| Modelo (local) | Golden /43 | Mitigaciones /17 | Agentico | Decodificacion (tok/s) | Veredicto del autor |
|---|---|---|---|---|---|
| Este build (oQ8-fp16-mtp) | 39–40 | 15–16 | 9/9 · 13/13 | 96–134 | Pasa; asiento del autor hasta 4 dic 2026 |
| Gemma-4-26B-A4B-it heretic (8 bits) | 41 | 17 | 8/9 | 82 (frente a 104) | Pasa, ~20 % mas lento |
| Nemotron-3.5-Lightning | 34 | 16 | 11/13 | 107 (frente a 96) | Falla el gate |
| Qwen3.8-27B TURBO-Fable-Heretic oQ8 (denso) | No disponible | 17 | 9/9 | 33 (frente a 120) | Invento una herramienta |
| Qwen3.8 denso 27B | 38 | 17 | No disponible | ~16 | Demasiado lento para agentes |
| Qwen3.8-35B-A3B-Distill Heretic oQ8 | 36 | 14 | No disponible | No disponible | Falla el gate |
| Qwen Flash-Next (oQ3e) | 25 | No disponible | No disponible | No disponible | 2 llamadas invalidas |

En cuanto a ficha tecnica, el modelo base de este build (Qwen3.8-35B-A3B-Distill) tiene la misma arquitectura MoE de 35B totales y ~3B activos, y la variante APEX Abliterated (39/43, 15/17) no supuso mejora segun el autor. El contexto nativo de 262.144 tokens es, segun la informacion disponible, comparable o superior al de los rivales de su clase, aunque el autor no detalla la ventana de contexto de cada competidor.

## Limitaciones y advertencias

- Soporte idiomatico limitado al ingles: el campo `language` solo declara `en`; no hay garantia de calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion e invencion de llamadas a herramientas: el autor registra que un modelo denso comparable "invento una herramienta" y que otro hizo 2 llamadas invalidas; este build reporta 0, pero los datos no estan verificados por terceros.
- Rendimiento inferior en algunas metricas de calidad frente a rivales: Gemma-4-26B puntua 2 casos mas en el suite de un turno y los modelos densos de 27B son algo mas cuidadosos en el conjunto de mitigaciones.
- Datos de benchmarks declarados por el autor y no verificados: todos los valores de IFEval, agent gate y throughput provienen de mediciones internas de NovaeonStudio en su propio hardware.
- Contexto y memoria: aunque el contexto nativo es de 262.144 tokens, la latencia del primer token a 124k es de 70,9 s, lo que limita casos de uso interactivos con entradas muy largas.
- Dependencia de plataforma: los pesos en MLX/oQ8 no tienen ruta de ejecucion en GPU NVIDIA; la portabilidad a produccion en servidores CUDA implicaria reconvertir desde el modelo base.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restriccion de campo de uso, pero no se han incluido garantias ni auditorias externas sobre la destilacion del modelo base.
- Cuantizacion casi uniforme de 8 bits: puede introducir degradacion respecto al modelo base en tareas sensibles al detalle numerico, aunque la model card no cuantifica esa perdida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NovaeonStudio/Qwen3.8-35B-A3B-Distill-oQ8-fp16-mtp
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-35B-A3B-Distill
- Motor oMLX (repositorio): https://github.com/jundot/omlx
- Build sucesora mencionada por el autor (Qwen4-35B-A3B oQ8): https://huggingface.co/NovaeonStudio/Qwen4-35B-A3B-oQ8-fp16-mtp
- Dataset de referencia IFEval: google/IFEval (no se proporciona URL directa en la informacion disponible)
