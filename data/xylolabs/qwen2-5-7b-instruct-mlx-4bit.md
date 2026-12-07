# Xylolabs/Qwen2.5-7B-Instruct-MLX-4bit

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-MLX-4bit es una cuantizacion de 4 bits del modelo Qwen2.5-7B-Instruct de Alibaba, empaquetada en formato MLX para su ejecucion nativa en Apple Silicon. El modelo base es un transformer denso de 7.615.616.512 parametros con 32.768 tokens de contexto, afinado para instrucciones y conversacion. Esta version reduce el peso en disco a 4,39 GB, lo que permite ejecutar un modelo de 7B en equipos con 16 GB de memoria unificada.

La aportacion tecnica del autor es el uso de calibracion Hessian OBS (Optimal Brain Surgeon) con precision mixta affine (4/6/8 bits, grupo de 64) y normas, escalas y sesgos en BF16. Segun la model card, la divergencia KL media respecto a la referencia BF16 es de 0,036836 en WikiText-2 y 0,023599 en prosa reservada, con una concordancia top-1 del 91,01% y 92,93% respectivamente. Es una perdida de fidelidad notablemente mayor que la variante de 8 bits del mismo autor (KL de 0,00139), pero a la mitad de tamano.

El modelo es relevante para desarrolladores que trabajan en macOS y necesitan inferencia local de un LLM conversacional con contexto largo sin depender de GPU dedicadas. La licencia Apache 2.0 del modelo base se mantiene, lo que facilita uso comercial. El repo tiene 76 descargas y ningun like en el momento de la consulta, lo que indica una adopcion todavia muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), decodificador causal |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit con calibracion Hessian OBS, precision mixta 4/6/8 bits, affine con grupo de 64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B-Instruct es un transformer denso de tipo decodificador causal con atencion por query/key/value agrupadas y RoPE, entrenado por Alibaba. La model card de esta cuantizacion no detalla la composicion del dataset de preentrenamiento ni las fases de RLHF/DPO del modelo original; esa informacion corresponde a la model card oficial de Qwen, no incluida en la informacion proporcionada.

La innovacion de esta ficha es el proceso de cuantizacion: se aplica calibracion Hessian OBS para decidir la asignacion de bits por capa, con una mezcla de 4, 6 y 8 bits en pesos affine de grupo 64, manteniendo normas, escalas y sesgos en BF16. El autor reporta evaluacion de divergencia KL contra la referencia BF16 en WikiText-2 y en un corpus de prosa reservado, con concordancia top-1 superior al 91%. No se documenta el numero de tokens de calibracion ni el procedimiento exacto de busqueda de asignacion de bits.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat de Qwen2.5.
- Razonamiento y matematicas basicas e intermedias, heredadas del modelo base.
- Generacion de codigo en multiples lenguajes, segun las capacidades del Qwen2.5-7B-Instruct original.
- Soporte de tool calling / function calling segun el formato de Qwen2.5 (no verificado en esta cuantizacion concreta).
- Capacidades multilingues del modelo base (la model card no lista idiomas; el modelo original soporta principalmente ingles y chino, entre otros).
- No dispone de vision ni audio: es un modelo puramente de texto.
- No se documenta modo thinking explicito en esta cuantizacion.

## Casos de uso

- Asistente de desarrollo local en macOS: con 4,39 GB y 32K de contexto, se puede cargar en un MacBook Air de 16 GB y usarse para autocompletar, explicar y refactorizar codigo sin conexion.
- Chatbot de atencion al cliente en prototipos: la ventana de 32K permite mantener conversaciones largas con historial extenso en un portatil Apple Silicon, util para demos y validacion de flujos.
- Procesamiento de documentos en local: resumen y extraccion de informacion de contratos o informes de hasta decenas de miles de tokens, manteniendo los datos en el dispositivo.
- Generacion de codigo en pipelines de CI: integrable via `mlx_lm` para tareas de generacion de tests o documentacion en runners macOS con Apple Silicon.
- Educacion y tutoria: asistente conversacional offline para explicar conceptos, con coste cero de API y sin enviar datos a terceros.
- Investigacion en cuantizacion: util como referencia para comparar tecnicas de cuantizacion 4-bit (OBS vs GPTQ vs AWQ) midiendo KL y concordancia top-1 contra BF16.
- Prototipado de agentes: el soporte de tool calling del modelo base permite construir agentes simples en local antes de migrar a despliegues en servidor.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion (divergencia KL y concordancia top-1) frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K).

| Metrica | MLX 4-bit OBS | MLX 8-bit (referencia del autor) |
|---|---:|---:|
| Tamano | 4,39 GB | 8,09 GB |
| WikiText-2 KL | 0,036836 | 0,0013906 |
| WikiText-2 top-1 | 91,01% | 97,76% |
| Held-out KL | 0,023599 | 0,0011029 |
| Held-out top-1 | 92,93% | 98,23% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 16 GB para cargar el modelo con contexto de 32K (segun tabla del autor).
- Equipos soportados segun la model card: MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra con 16, 24, 36, 48, 64, 128 o 256 GB de memoria unificada.
- No esta pensado para GPU NVIDIA ni CUDA: el formato es MLX y requiere Apple Silicon.
- Despliegue: `mlx_lm.generate` es el metodo documentado; tambien es compatible con el ecosistema MLX (mlx-lm, mlx-examples). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---:|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-MLX-4bit | 7,6B | 32K | 4-bit OBS mixta | Apache 2.0 | MLX safetensors |
| Xylolabs/Qwen2.5-7B-Instruct-MLX-8bit | 7,6B | 32K | 8-bit | Apache 2.0 | MLX safetensors |
| Qwen/Qwen2.5-7B-Instruct (BF16) | 7,6B | 32K | sin cuantizar | Apache 2.0 | safetensors |

La comparativa se limita a las variantes del mismo autor y al modelo base, ya que la informacion proporcionada no incluye otros modelos comparables con datos verificables.

## Limitaciones y advertencias

- Perdida de fidelidad significativa frente a BF16: KL de 0,0368 y concordancia top-1 del 91% implican que aproximadamente 1 de cada 11 tokens predichos difiere del modelo original; puede degradar tareas sensibles a precision (codigo, matematicas).
- Solo ejecutable en Apple Silicon: no hay pesos GGUF ni safetensors estandar para GPU NVIDIA/AMD.
- La model card no documenta idiomas soportados ni evaluacion multilingue de esta cuantizacion.
- Riesgo de alucinacion inherente al modelo base de 7B, agravado por la cuantizacion.
- No se han publicado benchmarks de tareas; no se puede garantizar el rendimiento en MMLU, HumanEval o GSM8K respecto al original.
- Adopcion muy baja (76 descargas, 0 likes) y autor sin historial extenso verificable en la informacion disponible; conviene validar antes de usar en produccion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen2.5-7B-Instruct.
- No se documenta el corpus de calibracion ni su dominio, lo que puede introducir sesgo hacia el estilo de WikiText-2.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
