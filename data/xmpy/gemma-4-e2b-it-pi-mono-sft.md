# xmpy/gemma-4-E2B-it-pi-mono-sft

## Resumen

`xmpy/gemma-4-E2B-it-pi-mono-sft` es un ajuste fino supervisado (SFT) del modelo multimodal `google/gemma-4-E2B-it` de Google, publicado por el usuario xmpy. El modelo resultante se obtiene fusionando un adaptador QLoRA entrenado sobre el dataset `badlogicgames/pi-mono`, un conjunto de trazas de agente de codificación (agent traces) que incluye interacciones con herramientas de terminal. El objetivo es especializar el modelo base en tareas de agente de código de múltiples turnos.

El entrenamiento emplea la receta canónica `train_sft.py` del tutorial de SFT sobre trazas, usando TRL `SFTTrainer` con pérdida solo en la completación (completion-only loss), cuantización 4-bit NF4 y LoRA aplicado a 205 proyecciones lineales del decodificador de lenguaje. Se realizó un barrido de cuatro configuraciones de hiperparámetros en cuatro GPU A100-SXM4-40GB y se seleccionó la mejor por menor `eval_loss` en el conjunto de validación.

El modelo es relevante porque demuestra que un ajuste fino ligero sobre trazas de agente mejora ligeramente las capacidades de generación de código del modelo base (HumanEval +3,66 puntos, MBPP +2,33 puntos) sin degradar el rendimiento general, y se publica con licencia Apache 2.0. El repositorio ocupa 20,4 GB e incluye los pesos fusionados en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Gemma 4; detalles internos del modelo base no disponibles |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el entrenamiento usó `max_length=4096`) |
| Tipos de cuantizacion | Entrenado con QLoRA 4-bit NF4; pesos publicados en safetensors (precisión original del base, presumiblemente bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Modelo base | google/gemma-4-E2B-it |
| Dataset de entrenamiento | badlogicgames/pi-mono |
| Librería | transformers |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it`, un modelo multimodal de la familia Gemma 4 que procesa entradas de imagen y texto. Sobre él se aplicó un ajuste fino supervisado con QLoRA: cuantización 4-bit NF4 del modelo base y adaptadores LoRA de rango 16 y alpha 32 sobre 205 proyecciones lineales del decodificador de lenguaje. El entrenamiento usó TRL `SFTTrainer` con pérdida solo en la completación, `max_length=4096`, `max_steps=200`, tamaño de batch efectivo de 16, 5.846 ejemplos de entrenamiento y 256 de validación, semilla 42 y tasa de aprendizaje 2e-4. Se declararon los esquemas de herramientas (`KNOWN_TOOL_SCHEMAS`) durante el entrenamiento.

El dataset `badlogicgames/pi-mono` contiene trazas de agente de codificación con interacciones sobre herramientas de terminal (`bash`, `read`, `edit`, `write`, `grep`, `find`, `ls`, `todo`). El barrido de cuatro configuraciones (rangos 8, 16 y 32; tasas 1e-4 y 2e-4) se ejecutó en paralelo en cuatro GPU A100-SXM4-40GB. La configuración ganadora fue r=16, alpha=32, lr=2e-4, con `eval_loss` de 0,5053 y precisión de token del 87,34 % (perplejidad 1,66) en el conjunto de validación. No se aplicó RLHF ni DPO; el proceso es exclusivamente SFT.

## Capacidades

- Generación de texto y razonamiento general heredados del modelo base Gemma 4 E2B-it.
- Generación de código Python: el ajuste mejora HumanEval y MBPP respecto al base.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Soporte de tool calling / function calling, reforzado por el entrenamiento con esquemas de herramientas declarados.
- Ejecución de trazas de agente de codificación de múltiples turnos sobre herramientas de terminal (`bash`, `read`, `edit`, `write`, `grep`, `find`, `ls`, `todo`).
- Razonamiento multi-paso orientado a tareas de agente.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: el modelo base lo soporta, pero el ajuste se entrenó y evaluó con `enable_thinking=False`.

## Casos de uso

- Agente de codificación en terminal: el modelo puede navegar repositorios, leer y editar ficheros y ejecutar comandos mediante las herramientas para las que fue entrenado (`bash`, `grep`, `edit`), lo que lo hace adecuado para asistentes de desarrollo integrados en CLI.
- Automatización de tareas de refactorización: dado un repositorio y una instrucción, el modelo puede localizar ficheros relevantes con `find`/`grep`, leerlos y proponer ediciones concretas con `edit`.
- Generación de funciones Python en pipelines de CI: su mejora en HumanEval (67,07 % pass@1) y MBPP (69,65 % pass@1) permite usarlo para sintetizar y verificar funciones unitarias en flujos automatizados.
- Asistente de resolución de incidencias: con acceso a herramientas de terminal, puede inspeccionar logs, ejecutar comandos de diagnóstico y proponer correcciones en un bucle multi-turno.
- Prototipado de agentes con tool calling: al estar entrenado con esquemas de herramientas declarados, sirve como base para experimentar con orquestación de agentes y recuperación ante errores de herramientas.
- Análisis de capturas o diagramas junto a código: al ser image-text-to-text, puede recibir una imagen (por ejemplo, un diagrama de arquitectura o una captura de error) y combinarla con instrucciones de código.
- Evaluación comparativa de recetas SFT: el repositorio documenta un barrido reproducible de hiperparámetros, útil como referencia para quien diseñe sus propios ajustes sobre trazas de agente.

## Benchmarks y rendimiento

| Benchmark | Split / muestras | Métrica | Base (google/gemma-4-E2B-it) | SFT final | Delta |
|---|---|---|---|---|---|
| Inspect AI `humaneval` | openai/openai_humaneval (164) | Accuracy pass@1 | 63,41 % ± 3,77 % | 67,07 % ± 3,68 % | +3,66 % |
| Inspect AI `mbpp` | sanitized (257), agentic=False, epochs=1 | Accuracy pass@1 | 67,32 % ± 2,93 % | 69,65 % ± 2,87 % | +2,33 % |
| Held-out pi-mono SFT | 256 ejemplos, max_length=4096 | Eval loss / token acc | — | 0,5053 / 87,34 % (PPL 1,66) | mejor de 4 ejecuciones |

Evaluación realizada con `inspect-ai` 0.3.297, decodificación greedy (`do_sample=False`), `enable_thinking=False`, `max_tokens=512`, sandbox local y bfloat16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el repositorio ocupa 20,4 GB, lo que sugiere que los pesos en precisión original requieren al menos esa cantidad, pero no debe inferirse el tamaño del modelo a partir del recuento de parámetros.
- GPU recomendadas: el entrenamiento se realizó en NVIDIA A100-SXM4-40GB; para inferencia en precisión original se recomienda al menos una GPU con 24-40 GB (A100, L40S, RTX 4090 con cuantización).
- Cabe en GPU de consumo: probablemente con cuantización (GGUF/AWQ/GPTQ), aunque no se proporcionan pesos cuantizados en el repositorio.
- Opciones de despliegue: transformers (librería declarada); compatible con endpoints según los tags. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xmpy/gemma-4-E2B-it-pi-mono-sft | no disponible | no disponible | 67,07 % | Apache 2.0 | Hugging Face |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | 63,41 % | Apache 2.0 (según tags del repo) | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría (agentes de código multimodales de tamaño similar) en la documentación proporcionada.

## Limitaciones y advertencias

- Los benchmarks HumanEval y MBPP miden generación de funciones Python aisladas, no navegación multi-turno de repositorios ni recuperación ante errores de herramientas; la mejora en capacidad agéntica real no está medida directamente.
- El split de validación se realizó a nivel de ejemplo, no agrupado por sesión, por lo que turnos de una misma sesión larga pueden aparecer en entrenamiento y validación, lo que puede inflar ligeramente las métricas de validación.
- MBPP se evaluó con `agentic=False`, `split=sanitized` (257 tareas) y `epochs=1`; los resultados no son comparables con ejecuciones multi-turno `agentic=True` ni con `pass@k` multi-muestra.
- El ajuste se entrenó y evaluó con thinking desactivado y límite de 512 tokens de generación; el comportamiento con thinking activado no está caracterizado.
- El sandbox de evaluación fue local (Docker no estaba disponible), lo que puede afectar a la reproducibilidad de las pruebas de ejecución de código.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; el entrenamiento se centró en trazas de código, presumiblemente en inglés.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Gemma 4, que puede imponer condiciones adicionales de uso aceptable.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.

## Enlaces

- Repositorio de pesos fusionados: https://huggingface.co/xmpy/gemma-4-E2B-it-pi-mono-sft
- Adaptador LoRA seleccionado: https://huggingface.co/xmpy/gemma-4-E2B-it-pi-mono-lora
- Adaptador LoRA ganador del barrido: https://huggingface.co/xmpy/gemma-4-E2B-it-pi-mono-lora-lr2e4-r16-len4k
- Adaptador LoRA r=32: https://huggingface.co/xmpy/gemma-4-E2B-it-pi-mono-lora-lr1e4-r32-len4k
- Adaptador LoRA r=8: https://huggingface.co/xmpy/gemma-4-E2B-it-pi-mono-lora-lr2e4-r8-len4k
- Adaptador LoRA lr1e4-r16: https://huggingface.co/xmpy/gemma-4-E2B-it-pi-mono-lora-lr1e4-r16-len4k
- Dashboard de Trackio: https://huggingface.co/spaces/xmpy/youtube-livestream-1-trackio
- Dataset de entrenamiento: https://huggingface.co/datasets/badlogicgames/pi-mono
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
