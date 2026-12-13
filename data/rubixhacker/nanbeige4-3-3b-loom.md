# rubixhacker/nanbeige4.3-3b-loom

## Resumen

Nanbeige4.3-3B Loom es un paquete de despliegue en formato `.loom` (programas y una tarjeta `model.json`) generado por el usuario rubixhacker a partir del checkpoint GGUF sin modificar `Nanbeige4.3-3B-Q4_K_M.gguf` del modelo base Nanbeige4.3-3B, publicado por Nanbeige. No es un modelo nuevo ni un fine-tune: es un artefacto de empaquetado orientado al motor de inferencia Loom (parte del ecosistema hrx-system / loom-skills) para GPUs AMD, concretamente el Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB).

El modelo subyacente es un transformer de 3.000 millones de parametros con cuantizacion Q4_K_M, pensado para generacion de texto y conversacion, con soporte de modo thinking opcional segun la plantilla de chat usada en los ejemplos. La relevancia de este paquete no esta en el modelo en si, sino en el motor: la model card reporta incrementos de throughput frente a llama.cpp ROCm de entre +49 % y +117 % en decodificacion y prefill sobre Strix Halo, ademas de decodificacion especulativa con DFlash y una tasa de aceptacion del 69 % en los borradores.

La licencia declarada es MIT tanto en el paquete como en el modelo base. El paquete incluye presets especificos por GPU, comandos de `loom-serve` y compatibilidad con Lemonade para su descarga. La informacion publica sobre el modelo base (arquitectura exacta, datos de entrenamiento, benchmarks) no se detalla en esta model card, por lo que varios apartados de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Nanbeige4.3-3B; detalles no disponibles) |
| Parametros totales | 3.000 millones (3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 32k tokens medidos en benchmarks (contexto maximo del modelo base: no disponible) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en este paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programa `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no modifica los pesos: sirve el GGUF Q4_K_M original de Nanbeige4.3-3B a traves del motor Loom, que interpreta programas `.loom` precompilados y una tarjeta de modelo. La arquitectura del modelo subyacente es la del Nanbeige4.3-3B original; esta model card no documenta si es un transformer denso estandar, el numero de capas, la dimension oculta ni la composicion del dataset de entrenamiento, por lo que esos datos quedan como no disponibles.

La innovacion tecnica destacable esta en el runtime: Loom incorpora decodificacion especulativa con DFlash (profundidad 3 en las mediciones de un solo stream) y una compuerta que decide si conviene activar el drafting segun la carga (en la prueba de 4 streams no lo activo). Ademas, el preset usa `completion_spin_ns=4294967295` para espera activa de las finalizaciones de GPU y `--pool_backing=fixed` para reservar el pool de memoria por adelantado. No se documenta en esta informacion si el modelo base recibio RLHF, DPO u otro ajuste por preferencias.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Modo thinking opcional, controlable con `chat_template_kwargs: {"enable_thinking": false}` en la peticion (los ejemplos de la model card lo desactivan).
- Procesamiento de prompts largos: se han medido prefill sobre documentos de hasta 32k tokens.
- Decodificacion especulativa acelerada por DFlash en el runtime Loom.
- Servicio concurrente: se han medido 4 streams en paralelo con throughput agregado de 172,8 tok/s.
- Soporte de tool calling, function calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente conversacional local en equipos con GPU AMD Strix Halo o R9700: el paquete se sirve con `loom-serve` y expone una API compatible con OpenAI, lo que permite integrarlo en clientes existentes sin cambiar el codigo de aplicacion.
- Procesamiento de documentos largos en local: con prefill medido de 879,9 tok/s a 32k tokens y decodificacion de 19,3 tok/s en ese mismo contexto, es viable resumir o extraer informacion de contratos, informes o articulos de decenas de miles de tokens en hardware de escritorio.
- Despliegue en estaciones de trabajo con Radeon AI PRO R9700 (32 GB): el preset `chat-r9700` esta especificamente ajustado para esa GPU, lo que facilita entornos de desarrollo o laboratorio sin depender de CUDA.
- Servicio multi-usuario ligero: los 172,8 tok/s agregados con 4 streams permiten atender a un pequeno equipo (por ejemplo, un grupo de investigacion) con un unico nodo.
- Prototipado de pipelines de IA generativa en AMD: al usar un motor alternativo a llama.cpp con API compatible, sirve para comparar rendimiento y comportamiento en flujos ya existentes.
- Evaluacion de decodificacion especulativa: el paquete incluye DFlash y metricas de aceptacion, util para estudiar el impacto del drafting en cargas reales antes de adoptarlo en produccion.
- Chatbot de bajo consumo en un mini-PC con Strix Halo: 77,3 tok/s en prompt corto con perfil de energia por defecto permite respuestas casi interactivas sin GPU dedicada.

## Benchmarks y rendimiento

Rendimiento del runtime Loom frente a llama.cpp ROCm `llamacpp-rocm/b1384` sobre Strix Halo (gfx1151), mismo GGUF y mismas prompts, medido el 2026-12-10:

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 77,3 | +71 % | 75 % |
| Decode tok/s, contexto 2k | 72,3 | +98 % | 65 % |
| Decode tok/s, contexto 32k | 19,3 | +117 % | 85 % |
| Prefill tok/s, documento 1k | 2007,0 | +50 % | 60 % |
| Prefill tok/s, documento 2k | 1972,1 | +49 % | 62 % |
| Prefill tok/s, documento 8k | 1722,0 | +68 % | 67 % |
| Prefill tok/s, documento 16k | 1307,1 | +73 % | 63 % |
| Prefill tok/s, documento 32k | 879,9 | +78 % | 60 % |
| 4 streams, decode agregado tok/s | 172,8 | +22 % | 85 % |
| Decodificacion especulativa, tokens aceptados | 69 % | n/a | n/a |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores miden throughput del motor, no calidad de las respuestas. El roofline se calcula sobre 228 GB/s y 44 TFLOP/s sostenidos a 85 W.

## Requisitos de hardware

- VRAM estimada: un modelo de 3B en Q4_K_M ocupa aproximadamente 2 GB de pesos; el preset reserva un pool fijo que anade memoria para contexto y buffers (cifra exacta no disponible).
- GPUs soportadas explicitamente: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151, memoria unificada) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU de consumo: el paquete esta orientado a hardware AMD; no se documenta compatibilidad con GPUs NVIDIA ni con Radeon de gama consumer distintas de las citadas.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull rubixhacker/nanbeige4.3-3b-loom`). No se menciona soporte para vLLM, TGI, Ollama o llama.cpp con este paquete concreto.
- Latencia y throughput: 77,3 tok/s en decode corto y 2007 tok/s de prefill a 1k tokens en Strix Halo con perfil de energia por defecto; en contexto de 32k el decode baja a 19,3 tok/s. Para R9700 no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B Loom (este paquete) | 3B | hasta 32k medidos | GGUF + Loom, AMD | MIT | Optimizado para Strix Halo y R9700, con decodificacion especulativa |
| Nanbeige4.3-3B GGUF (base) | 3B | no disponible | GGUF, cualquier motor compatible | MIT | Checkpoint original sin empaquetar |
| Llama 3.2 3B | 3B | 128k (segun model card oficial) | GGUF, safetensors | Llama 3.2 Community License | Referencia de la misma categoria; no comparado en esta model card |
| Qwen2.5 3B | 3B | 32k (segun model card oficial) | GGUF, safetensors | Apache 2.0 | Alternativa de tamano similar; no comparado en esta model card |

La model card solo compara el rendimiento del motor Loom frente a llama.cpp ROCm con el mismo modelo; no aporta comparaciones de calidad con otras familias de 3B, por lo que esa parte de la comparativa queda como no disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- Idiomas soportados no especificados; el comportamiento multilingue es incierto.
- El contexto maximo real del modelo base no se indica; las mediciones llegan a 32k tokens, pero no se confirma que sea el limite.
- El paquete esta atado al runtime Loom y a dos GPUs AMD concretas; no es portable a CUDA ni a otros motores sin convertir de nuevo el GGUF.
- El rendimiento reportado usa ajustes especificos (espera activa, pool fijo, DFlash profundidad 3) y una unica maquina; los margenes frente a llama.cpp no son directamente extrapolables a otros equipos.
- La comparacion con llama.cpp no es totalmente simetrica: Loom usa drafting y llama.cpp ROCm no en las filas de un solo stream, como la propia model card reconoce.
- Licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base Nanbeige4.3-3B por si impone condiciones adicionales.
- Modelo de 3B: capacidad limitada para razonamiento complejo, matematicas avanzadas y tareas de codigo de gran alcance en comparacion con modelos mayores.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/rubixhacker/nanbeige4.3-3b-loom
- Modelo base en Hugging Face: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Repositorio del runtime Loom (hrx-system): https://github.com/ROCm/hrx-system
- Flujo de generacion loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Metricas crudas del paquete: https://huggingface.co/rubixhacker/nanbeige4.3-3b-loom/blob/main/info.json
