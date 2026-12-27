# nickname-xingxing/ReKey-v2-27B

## Resumen

ReKey-v2-27B es un adaptador LoRA de tipo PEFT para el modelo base Qwen/Qwen3.5-27B, desarrollado por el usuario nickname-xingxing en el marco del trabajo "ReKey: Benchmarking and Learning Agentic Keyframe Reflection for Video Generation" (ICLR 2027). Resuelve un problema concreto dentro de los pipelines de generacion de video: decidir si un keyframe candidato requiere rectificacion antes de continuar la generacion secuencial.

Dado un prompt de video, un plan de keyframes, el keyframe previamente seleccionado y un keyframe candidato, el modelo clasifica la situacion en tres acciones posibles (`keep`, `local_edit` o `regenerate`) y redacta una instruccion de edicion concreta. Es un modelo vision-lenguaje especializado en reflexion agentica sobre keyframes, con 27B parametros heredados del base y un adaptador de rango 128.

Su relevancia actual reside en que propone un enfoque agentico y ligero (un LoRA de 7,5 GB sobre un VLM ya existente) para mejorar la coherencia de la generacion de video, acompanado de un benchmark especifico (ReKey-Bench, 784 tareas de keyframe y 400 casos de video secuencial).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (base Qwen3.5-27B) con adaptador LoRA PEFT |
| Parametros totales | 27B (heredados del modelo base); rango del adaptador r = 128 |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador en float32; base tipicamente en bfloat16) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (adaptador); el uso del base sigue la licencia Qwen3.5 |
| Formato de pesos | safetensors (PEFT); se fusiona sobre el base y puede exportarse via `save_pretrained` |

Detalles adicionales del adaptador: `r = 128`, `alpha = 256`, precision float32. Tamano del repositorio: 7,5 GB.

## Arquitectura y entrenamiento

El modelo no es una arquitectura propia, sino un adaptador LoRA (r=128, alpha=256) sobre Qwen/Qwen3.5-27B, un VLM multimodal accesible mediante `AutoModelForImageTextToText` y `AutoProcessor`. El adaptador se fusiona con `merge_and_unload()` sin aproximacion, reproduciendo los pesos evaluados de ReKey-v2-27B. El prompt de entrada coloca las imagenes antes del texto: `[candidate]` en el primer keyframe y `[previous keyframe, candidate]` en los posteriores, sin mensaje de sistema.

El entrenamiento se asocia al trabajo ReKey (ICLR 2027) sobre reflexion agentica de keyframes. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO. La inferencia evaluada usa `enable_thinking=False`, decodificacion greedy y `max_new_tokens=2048`. El modelo responde con un bloque `<visual_assessment>…</visual_assessment>` seguido de un objeto JSON con los campos `needs_rect`, `repair_type`, `reason` e `instruction`.

## Capacidades

- Reflexion sobre keyframes: dado un prompt de video y keyframes candidatos, decide entre `keep`, `local_edit` y `regenerate`.
- Generacion de instrucciones de edicion concretas en formato JSON (`needs_rect`, `repair_type`, `reason`, `instruction`).
- Comprension multimodal con orden de imagenes especifico (keyframe previo y candidato).
- Razonamiento agentico de un paso orientado a pipelines de generacion de video.
- Salida estructurada en JSON precedida de un bloque de evaluacion visual.
- Capacidades generales del VLM base (generacion de texto, razonamiento, codigo, matematicas, tool calling u otras) no documentadas especificamente para este adaptador.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Control de calidad en generacion de video secuencial: el modelo evalua cada keyframe candidato y decide si conservarlo o rectificarlo, evitando continuar la generacion con frames inconsistentes.
- Automatizacion de flujos de generacion con edicion de keyframes: integrado antes de un editor de imagenes (en el paper se usa Qwen-Image-2.1 + PE) para generar instrucciones de edicion concretas que se pasan al editor.
- Bucle agentico de regeneracion selectiva: cuando el modelo detecta que un keyframe es insalvable (`regenerate`), el pipeline puede rearmar el frame en lugar de intentar una edicion local.
- Benchmark y evaluacion de sistemas de video generation: uso del adaptador junto con ReKey-Bench (784 tareas y 400 casos) para medir fidelidad y coherencia de keyframes en pipelines de video.
- Prototipado de research en VLM agenticos: el adaptador LoRA permite experimentar con reflexion de keyframes sobre un base de 27B sin reentrenar el modelo completo.
- Servicio de inferencia centralizado: tras fusionar el adaptador y exportar con `save_pretrained`, se puede servir con vLLM un directorio unico y consumir por API.
- Filtrado previo de keyframes en produccion creativa: marcar automaticamente los frames problematicos antes de que un operador humano revise el resultado.

## Benchmarks y rendimiento

Resultados en ReKey-Bench (edicion con Qwen-Image-2.1 + PE, generacion con MiniMax H3, evaluacion automatica con Qwen3.8-27B; 784 tareas de keyframe y 400 casos de video secuencial):

| Modelo | Acc. (%) | F1 (%) | S_rect^I | S_imp^V |
|---|---:|---:|---:|---:|
| Original keyframes | — | — | — | 0.4581 |
| Qwen3.5-9B | 78.32 | 62.56 | 0.3038 | 0.5331 |
| Qwen3.5-27B | 80.48 | 65.62 | 0.4373 | 0.5749 |
| ReKey-v2-9B | 86.22 | 76.32 | 0.5610 | 0.6349 |
| ReKey-v2-27B | 87.88 | 80.81 | 0.5958 | 0.6496 |

El autor advierte de que estas cifras usan un editor y un evaluador distintos a los de la Tabla 1 del paper, por lo que no deben compararse directamente con esta.

## Requisitos de hardware

- VRAM estimada en inferencia: el modelo base tiene 27B parametros; en bfloat16 se requieren del orden de 54 GB de VRAM para pesos, ademas de la cache KV y las imagenes de entrada. El adaptador anadido pesa 7,5 GB en el repositorio y en la practica se fusiona con el base (mismo computo que el base en inferencia).
- GPU recomendadas: A100 80GB, H100 80GB, H200 o equivalentes para servir en bfloat16 sin cuantizar. En consumer GPU no cabe con la precision de referencia.
- Opciones con cuantizacion: el autor no publica cuantizaciones especificas; mediante cuantizacion a 8 o 4 bits en herramientas tipo llama.cpp o vLLM con cuantizacion, el modelo podria aproximarse a GPUs consumer de alta gama (por ejemplo RTX 4090 24GB), pero la informacion disponible no documenta este escenario.
- Despliegue: transformers 5.5.4 con peft 0.19.1 para fusionar y exportar; vLLM para servir el directorio fusionado (`save_pretrained` en modelo y processor). No hay datos sobre Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

Advertencia de integracion: para vLLM es necesario fusionar el adaptador, exportar con `model.save_pretrained` y `processor.save_pretrained` y servir el directorio resultante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark ReKey-Bench (Acc. / F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReKey-v2-27B | 27B (LoRA sobre Qwen3.5-27B) | No disponible | 87.88 / 80.81 | Apache 2.0 (adaptador) | Hugging Face |
| ReKey-v2-9B | 9B | No disponible | 86.22 / 76.32 | No disponible en la informacion | Hugging Face |
| ReKey-v1-27B | 27B | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| Qwen3.5-27B (base) | 27B | No disponible | 80.48 / 65.62 | Licencia Qwen3.5 | Hugging Face |

La comparativa directa se limita a variantes del propio proyecto y al modelo base; no se dispone de resultados de otros modelos de la misma tarea en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere descargar y fusionar Qwen/Qwen3.5-27B para funcionar.
- Las cifras de ReKey-Bench no son comparables directamente con las del paper por usar editor y evaluador distintos.
- La salida requiere un parseo cuidadoso: el JSON viene precedido de un bloque `<visual_assessment>`; el autor advierte de no aplicar `json.loads` al texto completo, sino tras la etiqueta de cierre.
- Dependencia de versiones: probado con transformers==5.5.4 y peft==0.19.1; versiones distintas pueden comportarse de forma diferente.
- La licencia del adaptador es Apache 2.0, pero el uso del modelo base exige cumplir la licencia de Qwen3.5.
- No se han documentado sesgos, riesgos de alucinacion propios, idiomas soportados ni evaluaciones fuera del dominio de keyframes de video.
- Modelo recien publicado (0 descargas, 0 likes en el momento de la consulta), sin validacion de terceros independiente.
- No apto para servir por vLLM sin fusionar previamente el adaptador y exportar el directorio fusionado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/nickname-xingxing/ReKey-v2-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Pagina del proyecto: https://lxh118.github.io/ReKey/
- Benchmark ReKey-Bench: https://huggingface.co/datasets/nickname-xingxing/ReKey-Bench
- Modelo menor ReKey-v2-9B: https://huggingface.co/nickname-xingxing/ReKey-v2-9B
- Checkpoint v1 9B: https://huggingface.co/nickname-xingxing/ReKey-v1-9B
- Checkpoint v1 27B: https://huggingface.co/nickname-xingxing/ReKey-v1-27B
