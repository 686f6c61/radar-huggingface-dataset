# Xylolabs/Qwen3.5-9B-Base-MLX-8bit

## Resumen

Qwen3.5-9B-Base-MLX-8bit es una cuantizacion de 8 bits del modelo base Qwen/Qwen3.5-9B-Base, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion en Apple Silicon. El modelo original pertenece a la familia Qwen3.5 de Alibaba, con una arquitectura transformer densa de aproximadamente 8.950 millones de parametros, y esta pensado como modelo base para generacion de texto y ajuste posterior.

Esta version concreta no introduce cambios en los pesos mas alla de la cuantizacion: reproduce el comportamiento del modelo BF16 de referencia con una divergencia KL de 0,000773 sobre WikiText-2 y un acuerdo top-1 del 97,85%, segun la propia model card. El repositorio ocupa 9,5 GB y esta orientado exclusivamente a `mlx-lm` sobre hardware de Apple con memoria unificada.

Su relevancia practica es acotada: sirve para ejecutar un modelo de casi 9B en Macs con memoria unificada abundante sin recurrir a GPU dedicadas, manteniendo una fidelidad muy alta respecto al original. Al ser un modelo base (no instruct), no incluye alineamiento conversacional ni plantillas de chat, por lo que su uso directo se limita a continuacion de texto y como punto de partida para fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, tag `qwen3_5`) |
| Parametros totales | 8.953.801.728 (8,95B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit (esta version); el autor publica tambien 4-bit MLX y GGUF Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3.5-9B-Base, un transformer denso de 8,95B parametros. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo original y no se reproducen aqui. El tag `base-model` confirma que se trata de un modelo sin alineamiento instruct.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion de Xylolabs, que produce pesos de 8 bits con una perdida de fidelidad muy baja respecto a BF16. La model card reporta divergencia KL de 0,000773 (WikiText-2) y 0,000771 (held-out), con acuerdo top-1 de 97,85% y 98,15% respectivamente. El autor incluye tambien una variante 4-bit MLX (5,04 GB, KL 0,0248) y una GGUF Q4_K_M (5,78 GB, KL 0,0245) para comparar el compromiso tamano-fidelidad.

## Capacidades

- Generacion de texto autoregresiva y continuacion de prompts, propio de un modelo base.
- Razonamiento y conocimiento general heredados del modelo Qwen3.5-9B-Base (sin datos especificos en la informacion disponible).
- Capacidad de servir como base para fine-tuning supervisado o ajuste con preferencias.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; al ser modelo base no incluye alineamiento para agentes.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Continuacion de texto en local sobre Apple Silicon: el modelo se ejecuta con `mlx_lm.generate` en Macs con memoria unificada, aprovechando el formato MLX y los 9,5 GB de pesos para generacion de texto sin GPU dedicada.
- Fine-tuning como modelo base: al ser un `base-model`, es adecuado como punto de partida para ajuste supervisado en dominios concretos (legal, medico, tecnico) antes de desplegarlo.
- Prototipado de investigacion en Mac: util para experimentar con un modelo de casi 9B en entornos de desarrollo Apple sin infraestructura de servidor.
- Generacion de texto por lotes de baja latencia en hardware unificado: la cuantizacion 8-bit reduce el uso de memoria frente a BF16 manteniendo alta fidelidad (KL inferior a 0,001).
- Evaluacion comparativa de cuantizaciones: sirve como referencia 8-bit para medir el impacto de cuantizaciones mas agresivas (4-bit, Q4_K_M) en tareas downstream.
- Base para pipelines de generacion de codigo o documentacion tras un ajuste especifico, dado el contexto de 32K que permite prompts largos.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion frente a BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K).

| Metrica | Xylolabs MLX 8-bit | Xylolabs MLX 4-bit | Xylolabs Q4_K_M |
|---|---:|---:|---:|
| Tamano | 9,51 GB | 5,04 GB | 5,78 GB |
| WikiText-2 KL | 0,000773 | 0,024769 | 0,024531 |
| WikiText-2 top-1 | 97,85% | 91,324% | 92,309% |
| Held-out KL | 0,000771 | 0,030472 | 0,027924 |
| Held-out top-1 | 98,15% | 91,363% | 92,255% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 9,5 GB de pesos en 8-bit; en Apple Silicon se recomienda reservar adicionalmente memoria para KV cache y overhead del runtime.
- Hardware objetivo: Apple Silicon con memoria unificada. La model card indica 128 GB, 256 GB y 512 GB unificados, con contexto de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este formato; MLX esta disenado para Apple Silicon.
- Cabe en consumer GPU: no en el sentido de GPU dedicada; si en Macs con memoria unificada suficiente.
- Despliegue: `mlx-lm` (unica libreria indicada). Para otras plataformas, el autor ofrece la variante GGUF Q4_K_M.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs Qwen3.5-9B-Base MLX 8-bit | 8,95B | 32K | MLX safetensors | Apache-2.0 | KL 0,000773; 9,51 GB |
| Xylolabs Qwen3.5-9B-Base MLX 4-bit | 8,95B | 32K | MLX safetensors | Apache-2.0 | KL 0,024769; 5,04 GB |
| Xylolabs Qwen3.5-9B-Base GGUF Q4_K_M | 8,95B | 32K | GGUF | Apache-2.0 | KL 0,024531; 5,78 GB; multiplataforma |
| Qwen/Qwen3.5-9B-Base (original) | 8,95B | no disponible | safetensors BF16 | Apache-2.0 | Referencia de fidelidad |

Las tres variantes de Xylolabs derivan del mismo modelo base; la diferencia principal es el compromiso tamano-fidelidad y la plataforma de ejecucion. No se dispone de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no instruct: no sigue instrucciones de forma fiable ni mantiene formato conversacional sin ajuste previo.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad.
- Idiomas soportados no documentados en esta ficha.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar el fichero `NOTICE` del repositorio por los cambios introducidos en la cuantizacion.
- Dependencia de plataforma: el formato MLX solo se ejecuta en Apple Silicon con `mlx-lm`; para otros entornos hay que usar la variante GGUF del mismo autor.
- La model card solo documenta fidelidad de cuantizacion; no hay benchmarks de tareas que permitan estimar el rendimiento real en produccion.
- El contexto de 32K aparece en la tabla de hardware de la model card, no como especificacion formal del modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-4bit
- Variante GGUF: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-GGUF
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- MLX: https://github.com/ml-explore/mlx
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-8bit/blob/main/BENCHMARKS.md
