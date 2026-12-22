# Saltorious/qwen35-4b-harness-dispatcher

## Resumen

Qwen3.5-4B Harness Dispatcher (v5) es un paquete de inferencia publicado por el usuario Saltorious que combina una cuantizacion Q4_K_M del modelo base Qwen/Qwen3.5-4B con cuatro adaptadores LoRA en formato GGUF, cargables de forma dinamica por `llama-server` dentro del entorno Harness. El objetivo declarado es disponer de un unico modelo base con adaptadores especializados por tarea (enrutamiento, evaluacion, redaccion y estilo conversacional) para construir un sistema de despacho multi-agente.

El modelo resuelve un problema practico de despliegue: en lugar de servir cuatro modelos distintos, se mantiene una sola copia del base en memoria y se alternan adaptadores LoRA segun la tarea. El repo ocupa 3,1 GB e incluye los pesos cuantizados y los LoRA etiquetados con `imatrix`.

La relevancia es acotada: se trata de un artefacto de nicho con 0 descargas y 0 likes en el momento de la consulta, sin model card detallada ni evaluaciones publicadas. Su interes esta en el patron de diseno (base cuantizado + LoRA por tarea con carga dinamica en llama.cpp) mas que en resultados de rendimiento verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-4B); detalles de atencion y capas no disponibles |
| Parametros totales | No disponible en la model card; el ID indica 4B para el modelo base, sin verificar |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (base); adaptadores LoRA en GGUF con imatrix |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`qwen35-4b-q4_k_m.gguf` + `loras/*.gguf`) |

Artefactos incluidos segun la model card:

| Archivo | Funcion declarada |
|---|---|
| `qwen35-4b-q4_k_m.gguf` | Base Qwen3.5-4B congelado en Q4_K_M |
| `loras/route.gguf` | Enrutamiento de swarm y tool calling (SFT + GRPO) |
| `loras/judge.gguf` | Evaluacion de turnos, informes y rechazos |
| `loras/writer.gguf` | Briefs de hilo, resumenes y redaccion |
| `loras/voice.gguf` | Formulacion de voz / buddy |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen/Qwen3.5-4B, un transformer decoder-only del que esta ficha no dispone de detalles de configuracion (numero de capas, dimensiones, mecanismo de atencion ni ventana de contexto). Sobre ese base se aplica una cuantizacion Q4_K_M, generada con matrices de importancia (`imatrix`), y se anaden cuatro adaptadores LoRA independientes en formato GGUF.

El unico dato de entrenamiento aportado por el autor es que el adaptador `route.gguf` se entreno con SFT seguido de GRPO (Group Relative Policy Optimization) para tareas de enrutamiento y tool calling. Para `judge.gguf`, `writer.gguf` y `voice.gguf` no se especifican datos, volumen de tokens, composicion del dataset ni si hubo etapas de preferencia adicionales. Tampoco se documenta el proceso de fusion o carga dinamica mas alla de indicar que `llama-server` los carga en tiempo de ejecucion dentro de Harness.

## Capacidades

- Generacion de texto conversacional en el modelo base, con adaptadores especializados por tarea.
- Enrutamiento de peticiones y seleccion de herramientas (`route.gguf`), entrenado con SFT + GRPO.
- Tool calling / function calling segun la descripcion del adaptador de enrutamiento.
- Evaluacion y clasificacion de turnos, informes y rechazos (`judge.gguf`).
- Redaccion de briefs, resumenes y textos de hilo (`writer.gguf`).
- Formulacion de respuestas con tono conversacional (`voice.gguf`).
- Carga dinamica de adaptadores LoRA en `llama-server` (cambio de tarea sin recargar el base).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Razonamiento multi-paso o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Enrutador de un sistema multi-agente: `route.gguf` recibe la consulta del usuario y decide que agente o herramienta debe atenderla, con la ventaja de que el base Q4_K_M permanece cargado una sola vez en memoria.
- Clasificacion de calidad en un pipeline de moderacion: `judge.gguf` evalua turnos de conversacion o informes generados y emite una decision de aceptacion, rechazo o revision, integrable como paso previo a la respuesta final.
- Generacion automatica de resumenes de hilo: `writer.gguf` produce briefs y resumenes a partir de transcripciones largas, util en herramientas de soporte o documentacion interna.
- Capa de estilo conversacional en un asistente: `voice.gguf` reescribe borradores tecnicos con un registro mas cercano, manteniendo el contenido generado por el modelo base.
- Despliegue en hardware modesto: al ser un GGUF Q4_K_M de un base de 4B, el paquete cabe en GPUs de consumo y permite servir las cuatro funciones desde un unico proceso `llama-server`.
- Prototipado de arquitecturas de despacho: sirve como referencia reproducible para evaluar el patron base + LoRA dinamico frente a servir varios modelos separados.
- Inferencia local en entornos sin GPU dedicada: la cuantizacion Q4_K_M permite ejecucion en CPU mediante llama.cpp, con latencia mayor pero sin requisitos de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repo completo ocupa 3,1 GB, lo que da un orden de magnitud del espacio en disco; la VRAM real depende del contexto configurado y del numero de adaptadores cargados simultaneamente.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del artefacto (base de 4B en Q4_K_M), es razonable esperar ejecucion en GPUs de consumo, pero el autor no publica requisitos.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con 8 GB o mas de VRAM; sin cifra confirmada por el autor.
- Opciones de despliegue: `llama-server` (llama.cpp) con carga dinamica de LoRA, segun la model card. Otras opciones como vLLM, Ollama o TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B Harness Dispatcher (v5) | Base 4B (sin verificar) | No disponible | GGUF Q4_K_M + LoRA GGUF | Apache-2.0 | Paquete con 4 adaptadores por tarea |
| Qwen/Qwen3.5-4B (base) | 4B (segun ID) | No disponible | Safetensors / GGUF | Apache-2.0 | Modelo original sin adaptadores |
| Alternativas de 4B con LoRA por tarea | No disponible | No disponible | No disponible | No disponible | No se han identificado comparables directos en la informacion proporcionada |

No se dispone de datos de rendimiento que permitan comparar este paquete con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Artefacto sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion.
- Model card minima: no documenta contexto, idiomas, datos de entrenamiento de tres de los cuatro adaptadores ni procedimiento de evaluacion.
- Riesgo de alucinacion: no evaluado; al ser un base de 4B cuantizado a Q4_K_M, cabe esperar degradacion respecto al modelo en precision completa, pero no hay mediciones.
- La cuantizacion Q4_K_M introduce perdida de precision frente a los pesos originales; no se publica comparativa de calidad frente al base sin cuantizar.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen3.5-4B y de los datos de entrenamiento de cada LoRA.
- Dependencia de `llama-server` y del entorno Harness para la carga dinamica de adaptadores; otros runtimes pueden no soportar el mismo flujo.
- Los adaptadores estan entrenados para tareas muy concretas (enrutamiento, evaluacion, redaccion, estilo); usarlos fuera de ese dominio no esta validado.
- No hay informacion sobre sesgos, comportamiento multilingue ni robustez ante entradas adversarias.

## Enlaces

- Hugging Face: https://huggingface.co/Saltorious/qwen35-4b-harness-dispatcher
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.
