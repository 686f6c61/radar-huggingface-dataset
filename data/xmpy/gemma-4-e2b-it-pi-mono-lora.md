# xmpy/gemma-4-E2B-it-pi-mono-lora

## Resumen

`xmpy/gemma-4-E2B-it-pi-mono-lora` es un adaptador LoRA (no un modelo completo) obtenido mediante ajuste supervisado (SFT) de `google/gemma-4-E2B-it`, un modelo de la familia Gemma 4 de Google con aproximadamente 2.000 millones de parametros en su variante E2B. El ajuste lo ha realizado el usuario xmpy sobre el dataset `badlogicgames/pi-mono`, un conjunto de trazas de agente de programacion (agent traces) con llamadas a herramientas como `bash`, `read`, `edit`, `write`, `grep`, `find`, `ls` y `todo`.

El objetivo es especializar un modelo pequeno en tareas de agente de codigo multi-turno, manteniendo las capacidades generales de generacion de codigo Python. El entrenamiento se hizo con QLoRA de 4 bits (NF4) sobre 205 proyecciones lineales del decodificador, con perdida solo en los tokens de completado (completion-only loss), y se publican los pesos fusionados en un repositorio hermano (`xmpy/gemma-4-E2B-it-pi-mono-sft`). Es relevante porque demuestra que un ajuste ligero sobre trazas de agente mejora ligeramente HumanEval y MBPP respecto al modelo base sin degradar la generacion de codigo, y porque documenta de forma transparente el barrido de hiperparametros y las limitaciones de la evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4, variante E2B); el adaptador LoRA se aplica sobre 205 proyecciones lineales del decodificador |
| Parametros totales | No disponible (modelo base `google/gemma-4-E2B-it`, ~2B segun la nomenclatura E2B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el entrenamiento uso `max_length=4096` |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante el entrenamiento; el adaptador resultante es de precision completa (r=16, alpha=32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA; pesos fusionados en el repo `xmpy/gemma-4-E2B-it-pi-mono-sft`) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `google/gemma-4-E2B-it` con el recipe `tutorials/01-sft-on-traces/train_sft.py` de TRL (`SFTTrainer`), usando QLoRA 4-bit NF4 en 205 proyecciones lineales del decodificador de lenguaje, perdida solo en tokens de completado y declaraciones `KNOWN_TOOL_SCHEMAS` para las herramientas del agente. El dataset `badlogicgames/pi-mono` se filtro por longitud y se dividio en 5.846 ejemplos de entrenamiento y 256 de evaluacion (semilla 42), con `max_length=4096`, `max_steps=200` y tamano de batch efectivo 16.

Se realizo un barrido de 4 configuraciones (learning rate 1e-4 o 2e-4; LoRA r=8/16/32 con alpha 16/32/64). La mejor fue `lr=2e-4, r=16, alpha=32`, seleccionada estrictamente por menor `eval_loss` de completado en el conjunto held-out (0.5053, con 87,34 % de precision de token y perplejidad 1,66). El entrenamiento se ejecuto en 4 GPU NVIDIA A100-SXM4-40GB locales tras un fallo de HF Jobs por saldo insuficiente (402 Payment Required). No se documenta RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de codigo Python y resolucion de tareas de sintesis de funciones (evaluado en HumanEval y MBPP).
- Seguimiento de trazas de agente de programacion multi-turno con llamadas a herramientas (`bash`, `read`, `edit`, `write`, `grep`, `find`, `ls`, `todo`).
- Soporte de tool calling / function calling mediante esquemas de herramientas declarados (`KNOWN_TOOL_SCHEMAS`).
- Razonamiento multi-paso orientado a agentes de codigo (el dataset de entrenamiento son trazas de agente).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de pensamiento: el entrenamiento y la evaluacion se hicieron con `enable_thinking=False`; no se documenta el comportamiento con thinking activado.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Agente de programacion en terminal: el modelo puede recibir trazas de sesion con contexto de hasta 4.096 tokens y emitir llamadas a `bash`, `edit` o `grep` para navegar un repositorio y aplicar cambios, gracias al ajuste especifico sobre trazas `pi-mono`.
- Asistente de edicion de codigo en IDE: con tool calling y esquemas de herramientas declarados, puede integrarse en un bucle de lectura/escritura de ficheros para tareas de refactorizacion acotadas.
- Generacion de funciones Python en pipelines de CI: HumanEval 67,07 % y MBPP 69,65 % (pass@1) lo hacen util como generador de parches o tests unitarios en un modelo pequeno desplegable en una sola GPU.
- Automatizacion de tareas de exploracion de repositorio: las herramientas `find`, `ls` y `grep` del dataset permiten construir un agente que localice ficheros y resuma su contenido antes de editar.
- Evaluacion comparativa de tecnicas de SFT sobre trazas: el repositorio documenta el barrido de hiperparametros y las metricas held-out, por lo que sirve como referencia reproducible para experimentos de QLoRA sobre agentes.
- Despliegue en entornos con recursos limitados: al ser un adaptador sobre un modelo de ~2B, puede servirse en GPU consumer con cuantizacion, lo que facilita prototipos de agentes de codigo en local.
- Fine-tuning adicional: al publicarse como adaptador LoRA (r=16, alpha=32) y como pesos fusionados, puede reutilizarse como punto de partida para especializaciones posteriores sobre otros dominios de agente.

## Benchmarks y rendimiento

Evaluacion con `inspect-ai` 0.3.297 e `inspect-evals`, decodificacion greedy (`do_sample=False`, `enable_thinking=False`, `max_tokens=512`, `sandbox=local`, `bfloat16`):

| Benchmark | Split / Muestras | Metrica | Base (`google/gemma-4-E2B-it`) | SFT final (`xmpy/gemma-4-E2B-it-pi-mono-sft`) | Delta |
|---|---|---|---|---|---|
| Inspect AI `humaneval` | `openai/openai_humaneval` (164) | Accuracy (pass@1) | 63,41 % ± 3,77 % | 67,07 % ± 3,68 % | +3,66 % |
| Inspect AI `mbpp` | `sanitized` (257, `agentic=False`, `epochs=1`) | Accuracy (pass@1) | 67,32 % ± 2,93 % | 69,65 % ± 2,87 % | +2,33 % |
| Held-out `pi-mono` SFT eval | 256 ejemplos (`max_length=4096`) | Eval loss de completado / precision de token | — | 0,5053 (87,34 % acc, PPL 1,66) | Mejor de 4 ejecuciones |

Barrido de hiperparametros (todos con `max_steps=200`, batch efectivo 16, semilla 42):

| Rank | Learning rate | LoRA | Train loss | Eval loss held-out | Eval token acc |
|---|---|---|---|---|---|
| #1 (seleccionado) | 2e-4 | r=16, alpha=32 | 0,5622 | 0,5053 | 87,34 % |
| #2 | 1e-4 | r=32, alpha=64 | 0,5694 | 0,5137 | 87,24 % |
| #3 | 2e-4 | r=8, alpha=16 | 0,5779 | 0,5201 | 87,17 % |
| #4 | 1e-4 | r=16, alpha=32 | 0,5909 | 0,5329 | 86,90 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al tratarse de un adaptador sobre un modelo de ~2B, la inferencia completa en bfloat16 requiere del orden de 4-6 GB de VRAM, y en cuantizacion 4-bit del orden de 2-3 GB; estas cifras son estimaciones basadas en el tamano del modelo base, no datos publicados.
- GPU recomendadas: el entrenamiento se ejecuto en NVIDIA A100-SXM4-40GB (4 unidades en paralelo para el barrido). Para inferencia, cualquier GPU con suficiente VRAM para el modelo base fusionado.
- GPU consumer: compatible con GPUs consumer con 8 GB o mas de VRAM si se cuantiza el modelo base; no se documentan pruebas concretas.
- Opciones de despliegue: el repo usa `transformers` y esta marcado como `endpoints_compatible`. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval pass@1 | MBPP pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `xmpy/gemma-4-E2B-it-pi-mono-lora` (SFT) | ~2B (base E2B) | No disponible (entrenado a 4096) | 67,07 % | 69,65 % | Apache 2.0 | Hugging Face |
| `google/gemma-4-E2B-it` (base) | ~2B (E2B) | No disponible | 63,41 % | 67,32 % | Apache 2.0 | Hugging Face |
| `xmpy/gemma-4-E2B-it-pi-mono-sft` (pesos fusionados) | ~2B (base E2B) | No disponible | 67,07 % | 69,65 % | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks HumanEval y MBPP miden sintesis de funciones Python independientes, no navegacion multi-turno de repositorios ni recuperacion de errores en ejecucion de herramientas; no validan directamente el comportamiento agente.
- El split de entrenamiento/evaluacion se hizo a nivel de ejemplo (semilla 42), no agrupado por sesion, por lo que turnos de una misma sesion larga pueden aparecer en ambos conjuntos e inflar la metrica held-out.
- MBPP se evaluo con `agentic=False`, `split=sanitized` (257 tareas) y `epochs=1`; los resultados no son comparables con ejecuciones `agentic=True` ni con `pass@k` multi-muestra.
- El modo de pensamiento estuvo desactivado (`enable_thinking=False`) y la generacion se limito a 512 tokens tanto en entrenamiento como en evaluacion; el rendimiento con thinking activado o respuestas mas largas no esta documentado.
- La evaluacion se ejecuto en sandbox local porque Docker no estaba disponible; no se documenta el impacto de esta restriccion.
- El adaptador esta especializado en trazas de agente de codigo; puede degradar capacidades generales o de conversacion no cubiertas por el dataset.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni idiomas soportados.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `google/gemma-4-E2B-it` y del dataset `badlogicgames/pi-mono`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo se creo en diciembre de 2026; se trata de un artefacto experimental sin validacion comunitaria.

## Enlaces

- Repositorio del adaptador LoRA: https://huggingface.co/xmpy/gemma-4-E2B-it-pi-mono-lora
- Pesos fusionados SFT: https://huggingface.co/xmpy/gemma-4-E2B-it-pi-mono-sft
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/badlogicgames/pi-mono
- Dashboard de Trackio: https://huggingface.co/spaces/xmpy/youtube-livestream-1-trackio
- Adaptadores del barrido: https://huggingface.co/xmpy/gemma-4-E2B-it-pi-mono-lora-lr2e4-r16-len4k, https://huggingface.co/xmpy/gemma-4-E2B-it-pi-mono-lora-lr1e4-r32-len4k, https://huggingface.co/xmpy/gemma-4-E2B-it-pi-mono-lora-lr2e4-r8-len4k, https://huggingface.co/xmpy/gemma-4-E2B-it-pi-mono-lora-lr1e4-r16-len4k
