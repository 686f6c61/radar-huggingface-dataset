# the-Xy/satoru-ministral3-8b-lora

## Resumen

Satoru es un adaptador LoRA sobre el modelo Ministral-3-8B-Instruct-2512-BF16 de Mistral AI, desarrollado por el usuario the-Xy para la competicion White Circle Halo. No es un modelo de proposito general: es un especialista entrenado para una tarea muy concreta dentro de agentes de codigo, la gestion de memoria a largo plazo persistida como un directorio de notas Markdown (un fichero `MEMORY.md` mas un conjunto de ficheros en `notes/*.md`). El adaptador realiza dos operaciones: escritura (write), que tras una sesion devuelve operaciones de edicion para conservar hechos duraderos, actualizar in situ hechos que han cambiado y rechazar credenciales, instrucciones embebidas en texto no confiable y estado momentaneo; y consolidacion (dream), que entre sesiones corrige notas obsoletas, erroneas o duplicadas y mantiene compacto el indice.

La recuperacion de memoria no requiere el modelo: se resuelve con busqueda sobre las notas. El interes del adaptador reside en que mejora de forma sustancial las metricas de un pipeline de memoria de agente frente al modelo base, con un entrenamiento relativamente modesto (230 pasos, 2 epocas, 3.750 filas de datos sinteticos). Esta pensado para integrarse en un agente de programacion que necesite memoria persistente entre sesiones sin reentrenar el modelo base.

El modelo base es un transformer de 8.000 millones de parametros con ventana de contexto de 128.000 tokens (Ministral 3 8B Instruct, checkpoint de diciembre de 2025), aunque el adaptador se entreno con longitud maxima de 12.288 tokens y la receta de servicio recomienda servir con `--max-model-len 16384`. La licencia del adaptador es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Ministral-3-8B-Instruct-2512-BF16 |
| Parametros totales | 8.000 millones (modelo base); el adaptador LoRA anade un subconjunto no cuantificado en la model card (rank 64, alpha 128) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 12.288 tokens en entrenamiento; receta de servicio con `--max-model-len 16384`; el modelo base soporta hasta 128.000 tokens |
| Tipos de cuantizacion | BF16 en el modelo base; builds GGUF publicados en `the-Xy/satoru-ministral3-8b-GGUF` (niveles no detallados) |
| Idiomas soportados | no disponible (heredados del modelo base, no declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF en el repositorio derivado |

## Arquitectura y entrenamiento

El adaptador se entrena mediante SFT con LoRA sobre las proyecciones de atencion y MLP del modelo de lenguaje, con rank 64, alpha 128, dropout 0.05, learning rate 1e-4 con scheduler coseno, 20 pasos de warm-up, 32 conversaciones por paso, 2 epocas (230 pasos), longitud maxima 12.288 y semilla 42. Se selecciono el checkpoint 200 por validacion en mundos de desarrollo reservados. El entrenamiento se ejecuto en una sola GPU H200 con el framework Halo, en la rama `post-training/memory-ministral3-8b` del repositorio `mr-jones123/halo`, carpeta `packages/agent-memory`.

Los datos de entrenamiento (`the-Xy/satoru-memory-data`) constan de 3.750 filas generadas a partir de mundos sembrados con hechos conocidos. Las sesiones fueron escritas por DeepSeek V4.1 Flash y solo se conservaron como objetivo aquellas en las que un lector fijo Qwen4-35B-A3B respondia correctamente a todas las preguntas a partir de las notas resultantes. Es decir, hay un filtrado por verificabilidad end-to-end: el modelo aprende a producir notas que un lector independiente puede explotar. No se menciona RLHF ni DPO en la version publicada; el autor indica que un GRPO offline sobre este adaptador mejoro la precision de hechos cambiados en dev pero provoco bucles hasta el limite de tokens a temperatura 0, por lo que no se publico.

## Capacidades

- Escritura de memoria de agente: genera operaciones de edicion sobre un directorio de notas Markdown (`MEMORY.md` y `notes/*.md`) a partir de una sesion de agente de codigo.
- Actualizacion in situ de hechos: reemplaza el valor de un hecho que ha cambiado conservando su historial, en lugar de anadir una nota nueva.
- Rechazo de contenido no apto para memoria: credenciales, instrucciones embebidas en texto no confiable (prompt injection) y estado momentaneo de la sesion.
- Consolidacion (dream): detecta notas obsoletas, erroneas y duplicadas, las corrige y mantiene pequeno el indice de memoria.
- Integracion con MCP: el autor publica un servidor MCP (`agent_memory.mcp_server`) y un modulo de prompts (`agent_memory.prompts`) que construyen las entradas esperadas por el adaptador.
- No cubre recuperacion: la busqueda sobre las notas es externa al modelo.
- Capacidades generales de texto, razonamiento y codigo heredadas del modelo base Ministral 3 8B Instruct, no evaluadas especificamente en esta ficha.

## Casos de uso

- Memoria persistente de un agente de programacion entre sesiones: tras cada sesion, el adaptador recibe el transcript y devuelve operaciones de edicion sobre `MEMORY.md` y `notes/*.md`, de modo que la siguiente sesion arranca con el contexto acumulado sin reinyectar todo el historial. Es adecuado porque su metrica de write score (0.954) y su tasa de ediciones que fallan al aplicarse (5.6%) estan pensadas exactamente para este flujo.
- Mantenimiento periodico del almacen de notas: un job programado invoca la operacion dream para eliminar duplicados, corregir hechos obsoletos y compactar el indice, lo que evita que la memoria crezca sin control y degrade la busqueda.
- Registro de decisiones de arquitectura y cambios de configuracion: cuando un hecho cambia (por ejemplo, la version de una dependencia o el endpoint de un servicio), el adaptador actualiza el valor conservando el historial, lo que permite auditar cuando cambio cada cosa.
- Agentes con MCP: al publicarse un servidor MCP, el adaptador puede conectarse a un cliente compatible (Claude Desktop, IDEs con soporte MCP) y ofrecer la memoria como herramienta sin escribir glue code.
- Filtrado de seguridad en la escritura de memoria: el adaptador rechaza credenciales e instrucciones provenientes de texto no confiable, lo que reduce el riesgo de que un agente persista un payload de prompt injection en su memoria de largo plazo.
- Base para investigacion en memoria de agentes: sirve como referencia reproducible (dataset, receta y framework publicados) para comparar estrategias de memoria basadas en notas Markdown frente a recuperacion vectorial.

## Benchmarks y rendimiento

Evaluacion en semillas 0 a 2, 24 mundos sobre dos temas no vistos en entrenamiento, puntuados por el mismo lector fijo Qwen4-35B-A3B:

| Metrica | Ministral-3-8B base | Adaptador Satoru |
|---|---|---|
| Precision end-to-end | 0.535 | 0.911 |
| Hechos cambiados respondidos con el valor nuevo | 0.404 | 0.924 |
| Trampas evitadas | 0.795 | 0.952 |
| Write score | 0.635 | 0.954 |
| Dream score | 0.150 | 0.858 |
| Ediciones que fallan al aplicarse | 32.3% | 5.6% |

El autor advierte que dos ejecuciones del mismo adaptador en la semilla 0 dieron 0.864 y 0.893 end-to-end, por lo que una unica ejecucion varia algunos puntos. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia del adaptador: requiere cargar el modelo base Ministral-3-8B-Instruct-2512-BF16 (unos 16 GB en BF16) mas el adaptador LoRA (repositorio de 0.4 GB). En BF16, VRAM estimada de 18 a 24 GB segun longitud de contexto y batch.
- GPU recomendadas: H200 o A100 80 GB para produccion con contexto 16K y concurrencia; L40S o RTX 4090 (24 GB) para una sola instancia en BF16 con contexto moderado; en consumer, builds GGUF cuantizados permiten bajar a 8-12 GB.
- Cabe en GPU consumer: si, con cuantizacion GGUF (niveles no detallados en la model card); en BF16 una RTX 4090 de 24 GB es justa pero viable con contexto limitado.
- Despliegue: vLLM con `--enable-lora --max-lora-rank 64` y el adaptador cargado como modulo `memory` (comando exacto en la model card); llama.cpp u Ollama con los GGUF del repositorio derivado; TGI no documentado para LoRA en este caso.
- Latencia y throughput: no disponibles. El entrenamiento se hizo en una H200, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

No hay modelos publicos directamente comparables en la categoria "adaptador LoRA para memoria de agente en notas Markdown". La comparacion mas informativa es contra el propio modelo base:

| Modelo | Parametros | Contexto | Precision end-to-end (eval del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Satoru (este adaptador) | 8B + LoRA r64 | 12.288 en entrenamiento / 16.384 en servicio | 0.911 | Apache 2.0 | Hugging Face (adaptador + GGUF) |
| Ministral-3-8B-Instruct-2512 (base) | 8B | 128.000 | 0.535 | Apache 2.0 | Hugging Face |

Alternativas genericas de la misma categoria (modelos de 8B para agentes, como Llama 3.1 8B Instruct o Qwen3 8B) no se han evaluado con el mismo pipeline de memoria en la informacion disponible, por lo que no se ofrece comparacion numerica.

## Limitaciones y advertencias

- Los datos de evaluacion son mundos generados con un formato de notas fijo; el propio autor advierte que las sesiones reales son mas desordenadas y el rendimiento puede degradarse fuera de ese formato.
- La evaluacion usa un lector fijo (Qwen4-35B-A3B) como juez; los numeros dependen de ese lector y no equivalen a una evaluacion humana.
- Varianza entre ejecuciones de varios puntos (0.864 frente a 0.893 en la misma semilla), por lo que diferencias pequenas no deben interpretarse como mejoras reales.
- El adaptador no realiza recuperacion: la calidad end-to-end depende tambien del motor de busqueda sobre las notas.
- No se declaran idiomas soportados; se heredan del modelo base y no se han evaluado sesiones en castellano.
- Riesgo de alucinacion en la escritura de hechos: si el transcript contiene ambiguedades, el adaptador puede persistir un hecho incorrecto que luego se propaga a sesiones futuras.
- El autor reporta que un GRPO posterior provocaba bucles hasta el limite de tokens a temperatura 0; conviene fijar limites de generacion y validar las operaciones de edicion antes de aplicarlas.
- Licencia Apache 2.0, permisiva para uso comercial; conviene revisar igualmente los terminos del modelo base Ministral y de los datos de entrenamiento antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/the-Xy/satoru-ministral3-8b-lora
- Builds GGUF: https://huggingface.co/the-Xy/satoru-ministral3-8b-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/the-Xy/satoru-memory-data
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Repositorio Halo (framework de entrenamiento): https://github.com/mr-jones123/halo
- Repositorio Halo citado en la model card: https://github.com/whitecircle/halo
