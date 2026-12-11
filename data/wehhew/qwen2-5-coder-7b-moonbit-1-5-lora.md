# wehhew/Qwen2.5-Coder-7B-MoonBit-1.5-LoRA

## Resumen

Qwen2.5-Coder-7B-MoonBit-1.5-LoRA es un adaptador PEFT de tipo LoRA desarrollado por el usuario wehhew que especializa el modelo base Qwen/Qwen2.5-Coder-7B en la generacion de codigo MoonBit 1.0, un lenguaje de programacion moderno orientado a WebAssembly. El adaptador se publica como pesos BF16 nativos con rango 32 y alpha 64, directamente montables sobre el modelo base oficial sin necesidad de fusion previa, y esta entrenado sobre el corpus propio wehhew/moonbit-corpus v1.5.

El modelo resuelve un problema muy concreto: los modelos generalistas de generacion de codigo apenas conocen MoonBit, un lenguaje relativamente nuevo, por lo que su tasa de compilacion y de exito en tests es marginal. Este adaptador eleva el pass@1 en un holdout de 736 tareas de MoonBit 1.0 desde el 2,31 % del modelo base hasta el 47,01 % en modo de un turno y el 51,36 % en modo de tres turnos con reparacion de compilacion.

La relevancia actual del adaptador radica en su enfoque de verificacion por compilador: el entrenamiento y la evaluacion se realizan en un sandbox Wasm real con el compilador moonc, sin fuga de tests, y se publican resultados de ablacion de cinco brazos. Se distribuye bajo licencia Apache 2.0, con soporte para ingles y chino, y con un GGUF Q4_K_M listo para Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-Coder-7B |
| Parametros totales | 7B en el modelo base; adaptador LoRA de 392 tensores BF16 (r=32, alpha=64) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configurado en el ejemplo de vLLM); contexto nativo del base segun Qwen2.5 |
| Tipos de cuantizacion | BF16 nativo (adaptador); GGUF Q4_K_M (4,46 GiB) publicado aparte |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en repo separado |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-Coder-7B, un transformer decoder-only de 7.000 millones de parametros. El entrenamiento se estructura en dos etapas sobre los siete modulos lineales objetivo (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj): una fase de continued pre-training (CPT) de 400 pasos con r=16 y alpha=32, seguida de una fase de supervised fine-tuning (SFT) de una epoca con r=16 y alpha=32 sobre 721 trayectorias multi-turno de reparacion de compilacion generadas de forma organica.

La innovacion tecnica principal es la composicion exacta de rangos: como el adaptador CPT se fusiona antes de entrenar el SFT sobre los mismos modulos, la actualizacion total de pesos equivale a concatenar las matrices B y A de ambas etapas, produciendo un unico adaptador standalone de r=32 y alpha=64. El autor verifica esta equivalencia contra los pesos fusionados del brazo Arm B+ con una diferencia absoluta maxima de 8,95e-6. Ademas, se incluyen generation_config.json y chat_template.jinja para un corte limpio tras el cierre del bloque de codigo, con una probabilidad del 99,9978 % de emitir el token EOS tras la secuencia de cierre. No se menciona uso de RLHF ni DPO en esta version; la ablacion incluye un brazo con GRPO de 4 bits (Arm C) que no supera al Arm B+ final.

## Capacidades

- Generacion de codigo MoonBit 1.0 con sintaxis y convenciones del lenguaje, incluyendo docstrings en el formato nativo.
- Reparacion de errores de compilacion en modo multi-turno (hasta tres turnos con diagnosticos del compilador moonc).
- Generacion de codigo verificable por compilador, con alineacion de parada para evitar texto residual tras el bloque de codigo.
- Razonamiento de codigo orientado a tareas tipo HumanEval, MBPP y McEval-Hard.
- Conversacion multi-turno con plantilla de chat compatible con Qwen2.5.
- Soporte bilingue en ingles y chino.
- No se documentan capacidades de tool calling, vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Generacion de codigo MoonBit en produccion: el adaptador produce funciones MoonBit 1.0 que compilan en el 76,36 % de los casos en el holdout, lo que permite integrarlo en pipelines de generacion de modulos con verificacion posterior por compilador.
- Reparacion automatica de errores de compilacion: en modo de tres turnos el modelo alcanza un pass@1 del 51,36 %, adecuado para un bucle agente que recibe diagnosticos de moonc y corrige el codigo de forma iterativa.
- Asistente de migracion a MoonBit: util para equipos que portan codigo desde otros lenguajes y necesitan borradores idiomáticos que pasen la compilacion con advertencias minimas.
- Educacion y formacion en MoonBit: el modelo genera ejemplos y ejercicios con docstrings nativos, util para materiales didacticos del lenguaje.
- Evaluacion comparativa de modelos de codigo: el harness de evaluacion en sandbox Wasm y el holdout de 736 tareas permiten medir la calidad real de generacion de codigo sin fuga de tests.
- Despliegue local en Ollama: el GGUF Q4_K_M de 4,46 GiB permite ejecutar el adaptador en estaciones de trabajo sin GPU dedicada de gama alta.
- Servicio multi-tenant con vLLM: el soporte de LoRA dinamica permite servir el adaptador junto al modelo base con `--enable-lora` y `--max-lora-rank 32`.

## Benchmarks y rendimiento

Resultados del holdout de 736 tareas (HumanEval 154, MBPP 355, McEval-Hard 227) en sandbox Wasm con moonc, BF16, greedy, max_new_tokens=512:

| Modelo / brazo | compile@1 | strict@1 | pass@1 1 turno | pass@1 3 turnos | HumanEval (1t/3t) | MBPP (1t/3t) | McEval-Hard (1t/3t) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base Qwen2.5-Coder-7B 0-shot | 4,08 % | 2,85 % | 2,31 % | — | 4,55 % / — | 1,97 % / — | 1,32 % / — |
| Qwen2.5-Coder-7B-Instruct 0-shot | 11,14 % | 10,87 % | 8,70 % | — | 3,90 % / — | 15,49 % / — | 1,32 % / — |
| v1.0 LoRA (+CPT +SFT +RLVR) | 68,34 % | 64,95 % | 42,53 % | 49,59 % | 46,10 % / 54,55 % | 56,06 % / 61,97 % | 18,94 % / 26,87 % |
| Arm A (SFT-only) | 63,86 % | 60,60 % | 40,08 % | 46,20 % | 44,16 % / 53,25 % | 51,83 % / 56,90 % | 18,94 % / 24,67 % |
| Arm B (CPT 400 + SFT 1.0 ep) | 77,17 % | 73,91 % | 46,20 % | 48,51 % | 51,95 % / 53,90 % | 57,18 % / 59,72 % | 25,11 % / 27,31 % |
| Arm C (+GRPO 4-bit, 80 pasos) | 77,85 % | 74,46 % | 46,06 % | 47,42 % | 51,95 % / 53,25 % | 56,34 % / 58,59 % | 25,99 % / 25,99 % |
| Arm B+ (esta version v1.5) | 76,36 % | 72,15 % | 47,01 % | 51,36 % | 53,25 % / 58,44 % | 57,75 % / 61,13 % | 25,99 % / 31,28 % |

Perplejidad de validacion BF16: 1,684 en el base, 1,313 en Arm A, 1,263 en Arm B y Arm C, 1,265 en Arm B+.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14-16 GB en BF16 para el modelo base con el adaptador montado; alrededor de 5-6 GB con GGUF Q4_K_M.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para BF16; RTX 3090, RTX 4080 o superiores para cuantizacion Q4.
- Cabe en GPU de consumo: si, en RTX 4090 en BF16 y en GPUs con 8 GB o mas usando el GGUF Q4_K_M.
- Opciones de despliegue: transformers + peft, vLLM con `--enable-lora --max-lora-rank 32`, Ollama con el GGUF publicado, llama.cpp.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | pass@1 MoonBit 1.0 (1t/3t) | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Qwen2.5-Coder-7B-MoonBit-1.5-LoRA | 7B + LoRA r=32 | 8192 | 47,01 % / 51,36 % | Apache 2.0 | Hugging Face (adaptador + GGUF) |
| Qwen2.5-Coder-7B (base) | 7B | segun Qwen2.5 | 2,31 % / — | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7B | segun Qwen2.5 | 8,70 % / — | Apache 2.0 | Hugging Face |
| v1.0 LoRA del mismo autor | 7B + LoRA | no disponible | 42,53 % / 49,59 % | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Especializado exclusivamente en MoonBit 1.0; su rendimiento en otros lenguajes no esta documentado y probablemente degrade respecto al modelo base.
- El pass@1 en McEval-Hard es bajo (25,99 % en un turno, 31,28 % en tres), por lo que las tareas de mayor dificultad siguen requiriendo revision humana.
- Riesgo de alucinacion en APIs o construcciones de MoonBit poco representadas en el corpus de entrenamiento.
- Idiomas limitados a ingles y chino; no se documenta soporte de castellano.
- Requiere montar el adaptador sobre Qwen/Qwen2.5-Coder-7B; no es un modelo autonomo.
- El modo multi-turno depende de diagnosticos reales del compilador moonc; sin ese bucle de feedback el rendimiento cae al del modo de un turno.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias explicitas sobre el corpus de entrenamiento mas alla de lo declarado.
- Modelo con cero descargas y cero likes en el momento de la consulta; no hay validacion independiente de terceros.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/wehhew/Qwen2.5-Coder-7B-MoonBit-1.5-LoRA
- GGUF Q4_K_M: https://huggingface.co/wehhew/Qwen2.5-Coder-7B-MoonBit-1.5-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/wehhew/moonbit-corpus
- Repositorio del pipeline y sandbox: https://github.com/wehhew/moonbit-corpus
- Dashboard de benchmarks: https://wehhew.github.io/moonbit-corpus-site/
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- Apoyo al autor: https://afdian.com/a/wehhew
