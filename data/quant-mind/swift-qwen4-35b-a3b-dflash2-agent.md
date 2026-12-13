# quant-mind/Swift-Qwen4-35B-A3B-Dflash2-Agent

## Resumen

Swift-Qwen4-35B-A3B-Dflash2-Agent es un modelo borrador (draft model) de decodificación especulativa DFlash2, desarrollado por el usuario quant-mind. No es un modelo generativo autónomo: se trata de un checkpoint auxiliar que acelera la inferencia de un modelo objetivo (target), en concreto ukisai/Swift-Qwen4-35B-A3B servido mediante la variante HyperQwen. El modelo propone tokens candidatos que el target verifica en paralelo, reduciendo la latencia de decodificación sin alterar la distribución de salida.

El checkpoint es un fine-tune de quant-mind/Qwen4-35B-A3B-Dflash2-Uncensored-Agent, que a su vez deriva de RadixArk/Qwen4-35B-A3B-Dflash2. La innovación principal es el ajuste específico sobre turnos de agente de codificación: los prompts y las respuestas proceden de sesiones reales de coding-agent con esquemas de herramientas y resultados de tool calls, en inglés y portugués. Esto eleva la longitud de aceptación (acceptance length) frente al borrador original en cargas de trabajo agénticas.

El repositorio pesa 0,8 GB y declara 395.158.784 parámetros en safetensors, un tamaño coherente con un borrador ligero y no con un modelo de 35B, pese a lo que sugiere el nombre. Mantiene la configuración y las formas de tensor del checkpoint RadixArk (config.json idéntico byte a byte), por lo que carga en cualquier entorno donde cargue el original. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo borrador de decodificación especulativa DFlash2 sobre base Qwen3 (configuración idéntica a RadixArk/Qwen4-35B-A3B-Dflash2) |
| Parámetros totales | 395.158.784 (según safetensors) |
| Parámetros activos | no disponible (el nombre sugiere un MoE con 3B activos, pero no se confirma en la información proporcionada) |
| Longitud de contexto | no disponible (ventana de entrenamiento de 2.048 tokens antes de cada respuesta) |
| Tipos de cuantización | no disponible (el target asociado se sirve en NVFP4) |
| Idiomas soportados | no disponible (datos de entrenamiento en inglés y portugués) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería vllm) |

## Arquitectura y entrenamiento

El modelo es un borrador DFlash2 para decodificación especulativa. Su función es predecir varios tokens futuros que el modelo objetivo valida en una sola pasada, de modo que la generación avanza más de un token por paso cuando las predicciones son aceptadas. La configuración y las formas de tensor son las del checkpoint RadixArk/Qwen4-35B-A3B-Dflash2 (config.json byte-idéntico); solo cambian los pesos. Se inicializa desde el padre quant-mind/Qwen4-35B-A3B-Dflash2-Uncensored-Agent.

El entrenamiento parte de los 7.731 prompts de la mezcla del padre: contextos extraídos de sesiones de coding-agent con esquemas de herramientas y resultados de tool calls, en inglés y portugués, además de prompts de código, generales y de sondeo de rechazo. Cada respuesta se regeneró con Swift (el checkpoint NVFP4 quant-mind/Swift-Qwen4-35B-A3B-HyperQwen) a temperatura 1.0, top-p 0.95, top-k 20, con el esfuerzo de razonamiento de cada sesión y un máximo de 2.048 tokens nuevos. Las características son los estados ocultos de Swift en las capas de tap del borrador (19, 23, 27, 31 y 35), con una ventana de 2.048 tokens previa a cada respuesta: 7.692 muestras y 15,7 millones de tokens.

El entrenamiento se realizó con SpecForge en modo offline, con 256 anchors, batch 1 con acumulación de 4 pasos, learning rate 3e-5 con 3 % de warmup, 2 épocas (3.846 pasos) y arranque desde el padre. El checkpoint publicado corresponde al paso 3.750, el mejor score en el conjunto de validación.

## Capacidades

- Decodificación especulativa: propone tokens candidatos para que el modelo objetivo los verifique, acelerando la generación.
- Ajuste específico para turnos de agente de codificación: entrenado sobre sesiones con esquemas de herramientas y resultados de tool calls.
- Soporte de tool calling heredado del ecosistema del target (esquemas de herramientas presentes en los datos de entrenamiento).
- Soporte de razonamiento multi-paso en contextos agénticos (el entrenamiento usa el esfuerzo de razonamiento de cada sesión).
- Bilingüe en los datos de entrenamiento: inglés y portugués.
- No es un modelo generativo autónomo: no dispone de embedding, cabeza de salida, tokenizer ni plantilla de chat propios; los hereda del target.
- No se documentan capacidades de visión, audio ni modo de pensamiento propio.

## Casos de uso

- Aceleración de agentes de codificación en producción: usar el borrador junto al target Swift-Qwen4-35B-A3B-HyperQwen para reducir la latencia en tareas de arreglo de tests o construcción de módulos, donde el modelo reporta mejoras del 13-28 % frente al borrador original.
- Servicio de asistentes de código con tool calling: al estar entrenado sobre esquemas de herramientas y resultados reales, mantiene una alta aceptación en turnos que intercalan llamadas a funciones.
- Despliegue en GPUs de consumo: con dos RTX 3090 en TP2 y el target en NVFP4, el conjunto target+borrador se sirve en hardware no empresarial, como demuestra la configuración de referencia.
- Reducción de coste por token en pipelines de CI/CD: una mayor longitud de aceptación implica más tokens generados por paso de verificación, lo que baja el coste computacional por token en tareas repetitivas de agente.
- Sustitución directa del borrador RadixArk: al ser compatible a nivel de configuración y formas de tensor, se puede intercambiar en despliegues vLLM existentes sin cambios de infraestructura.
- Evaluación de decodificación especulativa en investigación: sirve como caso de estudio de fine-tuning de borradores sobre estados ocultos de un target concreto (SpecForge, taps en capas 19-35).

## Benchmarks y rendimiento

Conjunto de validación: 309 muestras de Swift de sesiones no usadas en entrenamiento (80 % turnos de agente). Modo offline con SpecForge `simulated_acc_len` (256 anchors):

| Borrador | Longitud de aceptación |
|---|---|
| RadixArk/Qwen4-35B-A3B-Dflash2 | 2,332 |
| Padre (Qwen4-35B-A3B-Dflash2-Uncensored-Agent) | 3,281 |
| Este checkpoint | 3,322 |

Modo live con HyperQwen vLLM sirviendo el target Swift NVFP4 en TP2 sobre dos RTX 3090, 7 tokens especulativos, spec-lookup desactivado, temperatura 1.0, 96 prompts de validación y 1.024 tokens nuevos:

| Borrador | Longitud media de aceptación | tok/s |
|---|---|---|
| RadixArk | 2,681 | 211,1 |
| Padre | 3,152 | 226,9 |
| Este checkpoint | 3,074 | 228,0 |

Configuración de producción (24 tokens especulativos, spec-lookup activado), tareas de pi coding-agent de extremo a extremo, medianas de 3 ejecuciones:

| Tarea | RadixArk (1 ejecución) | Padre | Este checkpoint |
|---|---|---|---|
| Arreglar tests que fallan | 294,6 | 378,3 | 377,7 |
| Construir un módulo desde una especificación | 367,8 | 413,8 | 414,0 |

Según el autor, ambos borradores ajustados para agentes superan al original en un 13-28 % en trabajo agéntico. Frente a su padre, este checkpoint empata en live y lidera en offline por un 1,3 %.

## Requisitos de hardware

- VRAM del borrador: 0,8 GB de pesos en safetensors; el consumo real depende del target y de la configuración de decodificación especulativa.
- VRAM del conjunto: el target Swift-Qwen4-35B-A3B-HyperQwen se sirve en NVFP4; la configuración de referencia usa dos RTX 3090 en TP2.
- GPU recomendadas: RTX 3090 (configuración validada), y por capacidad, A100, H100 o RTX 4090 para el target; el borrador en sí es ligero.
- Cabe en GPU de consumo: sí, el borrador por separado; el conjunto target+borrador requiere evaluar el target.
- Despliegue: vLLM con `--speculative-config` y método `dflash`; el autor no documenta otros motores (llama.cpp, Ollama, TGI).
- Throughput observado: 228,0 tok/s con 7 tokens especulativos en la configuración live descrita; latencias medianas de 377,7 s y 414,0 s en las dos tareas de agente de producción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Longitud de aceptación (offline) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint | 395.158.784 | no disponible | 3,322 | apache-2.0 | Hugging Face |
| quant-mind/Qwen4-35B-A3B-Dflash2-Uncensored-Agent (padre) | no disponible | no disponible | 3,281 | no disponible | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | 2,332 | no disponible | Hugging Face |

No se dispone de datos de benchmarks de propósito general (MMLU, HumanEval, GSM8K) para estos checkpoints, ya que son borradores de decodificación especulativa y no modelos generativos autónomos.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el target Swift-Qwen4-35B-A3B-HyperQwen (o compatible) para embedding, cabeza de salida, tokenizer y plantilla de chat.
- Específico de dominio: el ajuste está orientado a turnos de agente de codificación en inglés y portugués; el rendimiento fuera de ese dominio no está documentado.
- Idiomas: no se declaran idiomas oficialmente en la model card; los datos de entrenamiento son inglés y portugués.
- Ventana de entrenamiento de 2.048 tokens antes de cada respuesta; no se especifica la longitud de contexto soportada en inferencia.
- El nombre incluye "35B-A3B" pero el checkpoint real tiene 395 millones de parámetros; conviene no confundir el tamaño del borrador con el del target.
- Riesgo de alucinación: no aplica directamente al borrador, pero las predicciones rechazadas por el target no alteran la salida; la calidad final depende del target.
- Licencia Apache 2.0: permite uso comercial, pero el autor no documenta garantías ni soporte.
- Sin descargas ni likes en el momento de la consulta (0/0), lo que limita la validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/quant-mind/Swift-Qwen4-35B-A3B-Dflash2-Agent
- Modelo base (padre): https://huggingface.co/quant-mind/Qwen4-35B-A3B-Dflash2-Uncensored-Agent
- Checkpoint original RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Target Swift (NVFP4): https://huggingface.co/quant-mind/Swift-Qwen4-35B-A3B-HyperQwen
- Target ukisai/Swift-Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- SpecForge (entrenador): https://github.com/sgl-project/SpecForge
