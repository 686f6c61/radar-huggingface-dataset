# relog-run/seg-qwen3.5-9b-lora

## Resumen

seg-qwen3.5-9b-lora es un adaptador LoRA de tipo PEFT (56 MB) desarrollado por relog-run sobre el modelo base Qwen/Qwen3.5-9B. No es un modelo generalista: su funcion es actuar como escritor de extraccion y actualizacion de estado para la API JSON de seg, un sistema de memoria para agentes que expone las operaciones `record`, `retract` y `tick`. En tiempo de ejecucion se recomienda mantener el Qwen3.5-9B original para las respuestas al usuario y reservar este adaptador para la capa de memoria.

El adaptador se entreno exclusivamente con 2.030 ejemplos sinteticos de llamadas JSON a la API de seg (1.936 de entrenamiento y 94 de validacion), sin contaminacion de los conjuntos STALE ni MemoryAgentBench. Los resultados publicados muestran mejoras notables en la extraccion de hechos sobre dialogos ruidosos (STALE) y un mantenimiento del rendimiento casi perfecto en hechos limpios (MemoryAgentBench), sin romper ante esquemas no vistos.

La relevancia actual reside en la tendencia a separar la generacion de respuestas de la gestion de memoria en agentes: un adaptador pequeno y especializado permite delegar la escritura estructurada de memoria a un modelo ligero sin degradar el modelo principal. La licencia Apache 2.0 y su naturaleza PEFT facilitan su integracion en despliegues existentes con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-9B |
| Parametros totales | 9B en el modelo base; adaptador de 56 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | heredada del modelo base Qwen3.5-9B (no especificada en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se entrena en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango `r=8`, `lora_alpha=16` y `lora_dropout=0.05` aplicado sobre las proyecciones lineales del modelo de lenguaje (`q/k/v/o/gate/up/down_proj`) del Qwen3.5-9B. El entrenamiento se realizo en `bf16` con mascara de perdida solo sobre los tokens del asistente (assistant-only loss masking), de modo que el adaptador aprende a emitir llamadas JSON a la API de seg sin alterar la capacidad generativa del modelo base. El conjunto de datos consta de 2.030 ejemplos sinteticos (1.936 train / 94 val) estrictamente de llamadas JSON a seg, con cero ejemplos de STALE o MemoryAgentBench.

La innovacion principal no es arquitectonica sino de especializacion: el adaptador convierte al modelo base en un escritor de estado estructurado que emite operaciones `record`, `retract` y `tick` con cero errores JSON en las pruebas reportadas. En dialogos ruidosos extrajo casi el doble de hechos que el modelo base con seg (287 frente a 157 por dialogo), a costa de un intercambio entre T1 y T2 (T1 baja de 60,0% a 48,3% y T2 sube de 21,7% a 36,7%). No se documentan tecnicas como decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de llamadas JSON estructuradas a la API de seg (`record`, `retract`, `tick`).
- Extraccion de hechos y actualizacion de estado en dialogos multi-turno.
- Escritura de memoria para agentes con tolerancia a esquemas no vistos (no rompe ante un schema nuevo en MemoryAgentBench).
- Mantenimiento del rendimiento del modelo base en hechos limpios (199/200 respuestas identicas, 2.310/2.310 hechos registrados).
- No esta pensado para respuestas al usuario: la model card indica mantener el Qwen3.5-9B original para la cara visible.
- Soporte de tool calling / function calling: implicito en su funcion de emision de llamadas a API, aunque no se detalla un formato generico.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Memoria persistente de agentes conversacionales: el adaptador recibe el turno del usuario y emite las operaciones `record`/`retract`/`tick` para actualizar el estado del agente, mientras el Qwen3.5-9B original genera la respuesta. Es adecuado porque su entrenamiento esta centrado exclusivamente en esa tarea.
- Extraccion de hechos en dialogos ruidosos: en entornos con transcripciones imperfectas o conversaciones largas, el adaptador extrae casi el doble de hechos que el modelo base con seg (287 frente a 157 por dialogo) y sin errores JSON.
- Pipelines de agentes con memoria a largo plazo: integrado via vLLM con `--enable-lora`, permite servir el adaptador junto al modelo base y enrutar solo las llamadas de escritura de memoria al LoRA.
- Sistemas de atencion al cliente con historial: el adaptador registra y retrae datos del cliente a medida que avanza la conversacion, manteniendo el estado actualizado sin que el modelo principal tenga que gestionar la estructura.
- Investigacion en memoria de agentes: sirve como linea base reproducible para experimentos de escritura de estado, con metodologia y benchmarks publicados en seg.relog.run/notes/small-models.
- Despliegue economico de memoria estructurada: al ser un adaptador de 56 MB sobre un modelo de 9B, permite anadir la capa de memoria sin entrenar ni servir un modelo adicional de gran tamano.
- Evaluacion de robustez ante esquemas nuevos: util para probar como se comporta un escritor de memoria especializado ante esquemas no vistos, dado que no fallo en MemoryAgentBench con un schema desconocido.

## Benchmarks y rendimiento

| Benchmark | Qwen 3.5 9B contexto completo | Qwen 3.5 9B + seg | Qwen 3.5 9B + este LoRA + seg |
|---|---:|---:|---:|
| STALE (global / T2 implicito) | 35,0% / 18,3% | 40,8% / 21,7% | 42,5% / 36,7% |
| MemoryAgentBench 32k (global / multi-hop) | 23,5% / 3,0% | 83,5% / 82,0% | 83,0% / 82,0% |

Notas reportadas por el autor: en STALE el adaptador extrajo 287 hechos por dialogo frente a 157 del modelo base con seg, con 0 errores JSON, y subio T2 de 21,7% a 36,7% con un retroceso en T1 (48,3% frente a 60,0%). La ganancia global sobre Qwen + seg es modesta (+1,7 pp). En MemoryAgentBench, con hechos limpios de una linea, el modelo base ya esta cerca del techo y el adaptador lo iguala (199/200 respuestas identicas, 2.310/2.310 hechos registrados) sin romper ante un esquema no visto.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen3.5-9B; el adaptador anade solo 56 MB. En bf16 el modelo base requiere aproximadamente 18 GB, y en cuantizacion de 4 bits alrededor de 6-7 GB (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: A100 o H100 para servicio en bf16 con contexto largo; RTX 4090 (24 GB) viable en bf16 para el modelo base.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas en bf16, o en 16 GB con cuantizacion (no confirmado por el autor).
- Opciones de despliegue: vLLM con `--enable-lora` y `--lora-modules seg-lora=relog-run/seg-qwen3.5-9b-lora` (unico metodo documentado). Otras opciones como llama.cpp, Ollama o TGI no estan documentadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | STALE (global) | MemoryAgentBench 32k (global) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-9B (base, contexto completo) | 9B | no disponible | 35,0% | 23,5% | no disponible | Hugging Face |
| Qwen3.5-9B + seg (sin LoRA) | 9B | no disponible | 40,8% | 83,5% | no disponible | Hugging Face |
| seg-qwen3.5-9b-lora (este) | 9B + 56 MB | heredado del base | 42,5% | 83,0% | apache-2.0 | Hugging Face |

No se dispone de datos de otros adaptadores de memoria de agentes comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no sustituye al modelo base para respuestas al usuario: la model card indica explicitamente mantener el Qwen3.5-9B original para esa funcion.
- La ganancia global en STALE sobre Qwen + seg es modesta (+1,7 pp) y conlleva un retroceso en T1 (48,3% frente a 60,0%).
- Entrenado con solo 2.030 ejemplos sinteticos, lo que limita la diversidad de esquemas y estilos de dialogo cubiertos.
- No se han publicado datos sobre sesgos, riesgo de alucinacion o comportamiento en idiomas distintos del usado en el entrenamiento.
- Longitud de contexto, idiomas y cuantizaciones no estan especificados en la model card; dependen del modelo base.
- Despliegue documentado unicamente en vLLM; otras herramientas no estan verificadas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B tiene su propia licencia que debe revisarse por separado.
- Riesgo de sobreajuste al esquema de seg: el autor reporta que no rompe ante un schema no visto en MemoryAgentBench, pero no hay garantias fuera de ese conjunto.

## Enlaces

- Hugging Face: https://huggingface.co/relog-run/seg-qwen3.5-9b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Sitio y quickstart de seg: https://seg.relog.run/
- Benchmarks y metodologia: https://seg.relog.run/notes/small-models/
- Especificacion de API / MCP: https://seg-api.relog.run/llms.txt
