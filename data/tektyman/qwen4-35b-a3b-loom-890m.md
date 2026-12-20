# tektyman/Qwen4-35B-A3B-Loom-890M

## Resumen

Qwen4-35B-A3B-Loom-890M es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF `Qwen4-35B-A3B-Q4_K_M.gguf` del repositorio `loom-fun/Qwen4-35B-A3B-GGUF`, sin modificar sus pesos. Lo publica el usuario `tektyman` y esta orientado a ejecutar el modelo sobre GPUs integradas de AMD mediante el runtime `hrx-loom` y el servidor `loom-serve`, con soporte especifico para la Radeon 890M (arquitectura gfx1150).

El modelo subyacente es un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura del identificador. El paquete anade decodificacion especulativa con Multi-Token Prediction (MTP, profundidad 1), entrada de imagenes mediante un proyector multimodal BF16 y modo de razonamiento configurable. Su relevancia practica esta en que demuestra inferencia de un MoE de 35B en una GPU integrada de portatil con un presupuesto de memoria de 70 GB y un contexto servido de 720.896 tokens por peticion, frente a los 1.048.576 nativos.

La licencia declarada es MIT y el pipeline es `image-text-to-text`. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 20 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) segun nomenclatura del modelo; detalles internos no disponibles |
| Parametros totales | 35.000 millones (35B, segun identificador) |
| Parametros activos | 3.000 millones (3B, segun identificador) |
| Longitud de contexto | 1.048.576 tokens nativos; 720.896 tokens por peticion con presupuesto de memoria de 70 GB en Radeon 890M |
| Tipos de cuantizacion | Q4_K_M (GGUF); proyector multimodal en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Qwen4-35B-A3B-Q4_K_M.gguf`) mas paquete Loom (`.loom` y `model.json`) |
| Modelo base | loom-fun/Qwen4-35B-A3B-GGUF |
| Entrada multimodal | Imagen, via proyector `mmproj-Qwen4-35B-A3B-BF16.gguf` |
| Salida maxima | 32.768 tokens (preset `max_tokens`) |
| Concurrencia | 4 peticiones concurrentes, 64 pendientes |

## Arquitectura y entrenamiento

El checkpoint base es un modelo de lenguaje de arquitectura mixture-of-experts con 35B parametros totales y 3B activos por token, distribuido en GGUF con cuantizacion Q4_K_M. La model card no documenta el numero de capas, la dimension de atencion, el numero de expertos ni el mecanismo de enrutamiento, por lo que esos detalles figuran como no disponibles. Tampoco se especifican el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

El aporte tecnico del paquete no es el entrenamiento, sino el runtime. Loom genera kernels especificos para la GPU objetivo (gfx1150 en la Radeon 890M) y sirve el GGUF sin modificarlo. Incluye decodificacion especulativa basada en Multi-Token Prediction con profundidad 1, activada por defecto, y un modo de espera activa en GPU (`completion_spin_ns=4294967295`) que consume CPU mientras hay trabajo en vuelo. El proyector multimodal se carga como archivo separado en BF16 para habilitar la entrada de imagenes.

## Capacidades

- Generacion de texto con API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento activado por defecto, desactivable con `chat_template_kwargs: {"enable_thinking": false}`; usa etiquetas think internamente.
- Nivel de esfuerzo de razonamiento configurable mediante `reasoning_effort` con valores `low`, `high` y `xhigh` (por defecto `high`).
- Tool calling en estilo OpenAI, con campos `tools` y `tool_calls`.
- Decodificacion especulativa MTP con profundidad 1, activa por defecto.
- Entrada de imagenes en estilo OpenAI mediante partes `image_url`, con proyector `mmproj-Qwen4-35B-A3B-BF16.gguf`.
- Parametros de muestreo: `temperature`, `top_p`, `top_k` y `seed`.
- Concurrencia de 4 peticiones simultaneas con hasta 64 en cola.
- Contexto servido de 720.896 tokens por peticion en Radeon 890M.
- Entrada o salida de audio: no aplicable segun la model card.
- Capacidades multilingues: no disponibles (no se declaran idiomas).

## Casos de uso

- Asistente conversacional de contexto largo en portatil con GPU integrada: el paquete sirve hasta 720.896 tokens por peticion con un presupuesto de 70 GB, lo que permite mantener conversaciones o documentos extensos en un equipo AMD Ryzen AI 9 HX 370 sin GPU dedicada.
- Analisis de documentos e imagenes combinados: la entrada multimodal por `image_url` junto con el contexto largo permite procesar capturas, diagramas o paginas escaneadas y responder preguntas sobre ellos en la misma peticion.
- Automatizacion con tool calling: la API expone `tools` y `tool_calls` en formato OpenAI, de modo que el modelo puede invocar funciones externas (consultas a bases de datos, APIs HTTP) desde un orquestador que ya hable ese protocolo.
- Razonamiento por niveles de esfuerzo: `reasoning_effort` permite usar `low` para tareas de baja latencia y `high` o `xhigh` para problemas que requieren cadenas de razonamiento mas largas, ajustando el coste computacional por peticion.
- Servicio local multiusuario ligero: con 4 peticiones concurrentes y 64 en cola, el servidor `loom-serve` puede atender a un pequeno equipo de desarrollo en una unica maquina sin infraestructura de GPU dedicada.
- Evaluacion comparativa de runtimes: el paquete incluye metodologia y datos de rendimiento frente a llama.cpp ROCm, por lo que sirve como banco de pruebas reproducible para medir decodificacion especulativa y prefill en GPUs gfx1150.
- Generacion de texto con salida acotada: el limite de 32.768 tokens de salida por defecto encaja en tareas de resumen, extraccion estructurada o generacion de codigo de longitud media.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI 9 HX 370 con Radeon 890M (gfx1150), CachyOS Linux, hrx-loom 0.3.0, el 20 de diciembre de 2026, frente a llama.cpp ROCm `72a780e6` con el mismo GGUF y las mismas peticiones:

| Metrica | Loom | Margen vs mejor llama.cpp | Loom % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 44,1 | +74 % | 83 % |
| Decode tok/s, contexto 2k | 42,0 | +71 % | 77 % |
| Decode tok/s, contexto 32k | 39,4 | +89 % | 77 % |
| Prefill tok/s, documento 1k | 1076,4 | +155 % | 26 % |
| Prefill tok/s, documento 2k | 1106,7 | +154 % | 27 % |
| Prefill tok/s, documento 8k | 1099,3 | +150 % | 28 % |
| Prefill tok/s, documento 16k | 1086,6 | +177 % | 27 % |
| Prefill tok/s, documento 32k | 1061,2 | +220 % | 27 % |
| 4 streams, decode agregado tok/s | no medido | — | — |
| Tokens aceptados en decodificacion especulativa | no medido | n/a | n/a |

Tasa de aceptacion del drafter MTP registrada en la misma sesion: 71 % en decode corto, 77 % a 2k y 67 % a 32k. El roofline se calcula con 103,85 GB/s de ancho de banda medido (104 GB/s nominal) y 24 TFLOP/s. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria compartida: el paquete se sirve con `--memory_bytes=70000000000` (70 GB) en la Radeon 890M, que emplea memoria del sistema compartida; no se indica el minimo con otras cuantizaciones.
- GPU objetivo declarada: AMD Radeon 890M (gfx1150), integrada en el Ryzen AI 9 HX 370. Los archivos del paquete son los mismos en cualquier GPU, pero las mediciones solo cubren esa configuracion.
- GPU dedicadas (A100, H100, RTX 4090): no se reportan datos de compatibilidad ni rendimiento en la informacion disponible.
- Despliegue: runtime `hrx-loom` (version 0.3.0, instalable con `pipx install "hrx-loom[hf]==0.3.0"`), descarga con `loom-fetch` y servidor `loom-serve` con API compatible con OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI como opciones de despliegue de este paquete.
- Latencia y throughput: decode de 39,4 a 44,1 tok/s y prefill de 1061,2 a 1106,7 tok/s en la Radeon 890M con espera activa; el margen frente a llama.cpp ROCm va de +71 % a +220 % segun la fila.
- Nota de consumo: `completion_spin_ns=4294967295` mantiene la CPU ocupada mientras hay trabajo en GPU; las cifras de rendimiento se midieron con ese ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Loom-890M (este) | 35B totales / 3B activos | 720.896 servidos (1.048.576 nativos) | MIT | GGUF Q4_K_M + paquete Loom | Hugging Face, 0 descargas |
| loom-fun/Qwen4-35B-A3B-GGUF (base) | 35B totales / 3B activos | no disponible | no disponible | GGUF | Hugging Face |
| llama.cpp ROCm `72a780e6` sobre el mismo GGUF | 35B totales / 3B activos | 35.024 tokens configurados (`-c 35024`) | MIT (llama.cpp) | GGUF | Repositorio publico |

La comparativa relevante es de runtime, no de modelo: Loom y llama.cpp ejecutan exactamente los mismos pesos. En la misma maquina, Loom supera a llama.cpp ROCm entre un 71 % y un 89 % en decode y entre un 150 % y un 220 % en prefill, pero con decisiones distintas (Loom usa MTP profundidad 1; llama.cpp corre sin drafting) y con un contexto configurado mucho menor en llama.cpp. No se dispone de comparativas con otros modelos de 35B MoE en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos, composicion del dataset ni evaluaciones de seguridad; no hay base para valorar sesgos conocidos.
- No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K), por lo que el rendimiento cognitivo del modelo no esta verificado en esta ficha.
- La puerta `kernel_tests` figura como "no evidence": no hay pruebas unitarias de los kernels generados frente a implementaciones de referencia.
- La puerta `golden` (comparacion de tokens greedy y top-5 log-probs contra llama.cpp) aparece sin resultado completo en la informacion disponible.
- El rendimiento reportado corresponde a una unica maquina y GPU (Radeon 890M, gfx1150); no hay datos para otras GPU ni para GPU dedicadas.
- El contexto efectivo en Radeon 890M es 720.896 tokens, inferior al nativo de 1.048.576, por el limite de memoria de 70 GB.
- El modo de razonamiento esta activado por defecto y consume tokens adicionales; debe desactivarse explicitamente si no se necesita.
- El margen frente a llama.cpp no es una comparacion equivalente: Loom usa decodificacion especulativa y llama.cpp no, y el contexto configurado difiere.
- Los idiomas soportados no estan declarados, por lo que no se garantiza cobertura multilingue.
- La licencia MIT se declara en el paquete, pero la licencia del checkpoint base no aparece en la informacion disponible; conviene verificarla antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes y fue creado el mismo dia de la medicion, sin historial de mantenimiento.
- El autor del paquete no es el autor del modelo base; el soporte y la trazabilidad de cambios dependen de `tektyman`.

## Enlaces

- Repositorio del paquete: https://huggingface.co/tektyman/Qwen4-35B-A3B-Loom-890M
- Checkpoint base GGUF: https://huggingface.co/loom-fun/Qwen4-35B-A3B-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Datos brutos de rendimiento y roofline: `info.json` (referenciado en la model card, sin URL directa en la informacion disponible)
