# thegremlin/Qwen4-35B-A3B-UD-Q4_K_XL-v3.5-loom

## Resumen
Qwen4-35B-A3B-UD-Q4_K_XL-v3.5-loom es un paquete de inferencia para AMD Loom (ficheros `.loom` y una tarjeta `model.json`) que ejecuta el checkpoint GGUF sin modificar `unsloth/Qwen4-35B-A3B-GGUF`, en su cuantización UD-Q4_K_XL. No es un modelo entrenado de nuevo: es un artefacto de despliegue generado por el autor `thegremlin` con el flujo de trabajo loom-skills sobre un AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). El modelo subyacente es un Qwen de la familia 4 con 35B de parámetros totales y 3B activos, es decir, una arquitectura MoE, con capacidades de imagen y texto.

Su relevancia práctica radica en que permite servir ese MoE multimodal en hardware AMD integrado (gfx1151, iGPU con memoria unificada) mediante el runtime hrx-loom 0.3.0, con decodificación especulativa MTP activada por defecto, API compatible con OpenAI, tool calling y una ventana declarada de 1.048.576 tokens por petición. El paquete se distribuye con licencia MIT y formato GGUF (más los programas Loom generados que lo ejecutan).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (3B activos de 35B); arquitectura interna del transformer no detallada en la informacion disponible |
| Parametros totales | 35B (segun el identificador del modelo) |
| Parametros activos | 3B (segun el identificador del modelo) |
| Longitud de contexto | 1.048.576 tokens por peticion |
| Tipos de cuantizacion | UD-Q4_K_XL (checkpoint); MTP Q8_0 (drafter); proyector vision `mmproj-F16.gguf` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF, empaquetado como programas Loom (`.loom`, `weights.loom`) con `model.json`, `tokenizer.json`, `llm_config.json` e `info.json` |

## Arquitectura y entrenamiento
El artefacto no aporta informacion sobre el entrenamiento del modelo base: no hay datos de tokens de preentrenamiento, composicion del dataset ni procesos de RLHF o DPO en la informacion disponible. Lo que sí documenta es la configuración de despliegue: sobre el GGUF sin modificar de unsloth se genera un paquete Loom con un drafter MTP (`MTP/mtp-Qwen4-35B-A3B-Q8_0.gguf`) para decodificación especulativa a profundidad 3, activada por defecto, y un proyector multimodal F16 para la entrada de imágenes.

El servidor `loom-serve` expone un endpoint `/v1/chat/completions` de estilo OpenAI, con límite de 4 peticiones concurrentes y 64 pendientes, y un máximo de 4096 tokens de salida fijado por el preset. La card documenta parámetros de ejecución relevantes como `completion_spin_ns=4294967295` (espera activa a las finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria), que son los empleados en las mediciones de rendimiento del autor.

## Capacidades
- Generación de texto y razonamiento con modo thinking activado por defecto; se desactiva con `chat_template_kwargs: {"enable_thinking": false}`.
- Control de esfuerzo de razonamiento mediante `reasoning_effort` con valores low, high y xhigh (por defecto high).
- Tool calling / function calling con formato OpenAI (`tools` y `tool_calls`), validado en el gate `agent` que ejercita bucles multi-turno.
- Entrada de imagen en estilo OpenAI (`image_url`) mediante el proyector `mmproj-F16.gguf`; pipeline `image-text-to-text`.
- Decodificación especulativa MTP a profundidad 3 activada por defecto, con garantía declarada de salida idéntica a la obtenida con especulación desactivada (gate `spec`).
- Ventana de contexto de 1.048.576 tokens por petición y hasta 4096 tokens de salida.
- Sin entrada ni salida de audio ("not applicable").
- Capacidades multilingües: no disponible.

## Casos de uso
- Servicio local de asistente multimodal en Strix Halo: desplegar el paquete con `lemonade pull` o `loom-serve` para ofrecer un endpoint compatible con OpenAI en una estación de trabajo AMD con memoria unificada, sin GPU discreta.
- Procesado de documentos largos de hasta 1M de tokens: analizar informes, contratos o expedientes completos en una sola petición aprovechando la ventana declarada de 1.048.576 tokens, aunque la salida queda limitada a 4096 tokens por respuesta.
- Agentes con herramientas: integrar el endpoint en un bucle autónomo que encadene llamadas a funciones OpenAI-style; el gate `agent` y `agent_think_off` cubren la corrección del renderizado de prompt y del historial en bucles multi-turno.
- Análisis de capturas y diagramas: enviar imágenes por `image_url` para extraer texto, describir interfaces de usuario o revisar diagramas de arquitectura junto a preguntas de texto en la misma conversación.
- Prototipado de asistentes de código con razonamiento configurable: usar `reasoning_effort` en nivel bajo para tareas simples y alto o xhigh para depuración, equilibrando coste y calidad dentro del límite de 4096 tokens de salida.
- Evaluación comparativa de runtimes AMD: emplear los gates de corrección (`golden`, `compare`, `kl`, `vision`, `consistency`, `sampling`, `logits`) para comparar Loom frente a llama.cpp sobre el mismo GGUF antes de llevar el despliegue a producción.
- Despliegue en contenedores o CI: instalar `hrx-loom[hf]==0.3.0` y descargar el paquete mediante `loom-fetch`, fijando versiones y comprobando hashes sha256 para reproducibilidad.

## Benchmarks y rendimiento
El autor indica explícitamente que los resultados de rendimiento frente a llama.cpp para este paquete **aún no se han vuelto a medir** en Strix Halo (gfx1151). Todos los gates de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured" o sin ejecución registrada, por lo que la card declara que no hay evidencia para ellos. No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput en la información disponible.

| Gate | Estado en Strix Halo |
|---|---|
| `kernel_tests` | no medido |
| `golden` (referencia llama.cpp) | no medido |
| `compare` (salida greedy) | no medido |
| `kl` (probabilidades) | no medido |
| `vision` (entrada de imagen) | no medido |
| `consistency` (concurrencia) | no medido |
| `spec` (especulación activada/desactivada) | no medido |
| `agent` / `agent_think_off` | no medido |
| `sampling` / `logits` / `decision` | no medido |

## Requisitos de hardware
- Destinado a AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con memoria unificada; el autor indica que las mediciones para este paquete aún no se han repetido.
- Con cuantización UD-Q4_K_XL (35B totales), el conjunto de pesos ronda el orden de 3 bytes por parámetro, lo que sitúa la huella en aproximadamente 19-20 GB, más el drafter MTP Q8_0 y el proyector F16; la cifra exacta no está disponible en la información proporcionada.
- No hay datos sobre compatibilidad con GPUs NVIDIA ni sobre consumo de VRAM medido en A100, H100 o RTX 4090: no disponible.
- Opciones de despliegue documentadas: `loom-serve` con `hrx-loom[hf]==0.3.0` y `loom-fetch`, o Lemonade (`lemonade pull thegremlin/Qwen4-35B-A3B-UD-Q4_K_XL-v3.5-loom`). La card no menciona vLLM, TGI, Ollama ni llama.cpp como backends de este paquete (llama.cpp solo aparece como referencia de corrección).
- Concurrencia configurada: 4 peticiones simultáneas y 64 en cola. Latencia y throughput: no disponibles (no medidos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Objetivo |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UD-Q4_K_XL-v3.5-loom | 35B totales / 3B activos | 1.048.576 tokens | GGUF empaquetado en Loom | MIT | Servir el MoE multimodal en AMD Strix Halo con runtime Loom |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible en la informacion | GGUF (incluye UD-Q4_K_XL y MTP Q8_0) | no disponible en la informacion | Checkpoint GGUF de referencia del que se genera este paquete |
| Qwen4-35B-A3B (nombre del identificador) | 35B totales / 3B activos | no disponible en la informacion | no disponible | no disponible | Modelo base de la familia Qwen4 |

No se dispone en la información proporcionada de benchmarks comparativos ni de otras alternativas de igual tamaño para comparar rendimiento.

## Limitaciones y advertencias
- El artefacto no tiene evaluaciones publicadas: todos los gates de corrección y las comparativas de rendimiento frente a llama.cpp están sin medir en Strix Halo, de modo que no hay evidencia registrada de corrección numérica ni de velocidad para esta versión.
- Uso restringido en la práctica a AMD Strix Halo (gfx1151) con el runtime hrx-loom 0.3.0; no se documenta soporte para otras plataformas y el autor indica que el hardware de destino es específicamente el Ryzen AI Max+ 395.
- El límite de 4096 tokens de salida por petición puede ser insuficiente para tareas de generación larga (informes extensos, refactorizaciones grandes, documentos completos), aun disponiendo de una ventana de entrada de 1M de tokens.
- La decodificación especulativa MTP está activada por defecto y requiere el drafter Q8_0 adicional; el gate que garantiza salida idéntica con y sin especulación no tiene ejecución registrada.
- El trazado de muestreo (`sampling`) figura como "not determined"; no hay confirmación publicada de que temperature, top_k, seed y penalizaciones se comporten como se especifica.
- Licencia MIT declarada en la card del paquete; no se detalla la licencia del modelo base en la información disponible, por lo que conviene verificar las condiciones de uso comercial del checkpoint `unsloth/Qwen4-35B-A3B-GGUF` antes de producción.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; no se puede garantizar el comportamiento en castellano.
- La card indica que la versión de `loom-skills` y del generador de la tarjeta son desconocidos, lo que dificulta la reproducibilidad exacta del empaquetado.

## Enlaces
- Paquete en Hugging Face: https://huggingface.co/thegremlin/Qwen4-35B-A3B-UD-Q4_K_XL-v3.5-loom
- Checkpoint base en Hugging Face: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade Server (instalación): https://lemonade-server.ai/docs/guide/install/
