# zeddius1983/Muse-Glimmer-1.5-30B-loom

## Resumen

Muse-Glimmer-1.5-30B-loom es un paquete de despliegue para el runtime Loom (ecosistema HRX/ROCm) que empaqueta el checkpoint GGUF sin modificar `unsloth/Muse-Glimmer-1.5-30B-GGUF`, en su variante `UD-Q4_K_XL`. Lo publica el usuario zeddius1983 y no es un modelo nuevo: es un artefacto de ejecución (programas `.loom` y una tarjeta `model.json`) generado con el flujo `loom-skills` sobre un AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El modelo subyacente es multimodal de tipo image-text-to-text, con 30B de parámetros nominales, modo de razonamiento siempre activo y una ventana de contexto declarada de 1.048.576 tokens por petición. Su relevancia radica en que demuestra la ejecución de un modelo de 30B cuantizado en Q4 sobre una APU con memoria unificada, con soporte de API compatible con OpenAI, tool calling, entrada de imágenes y concurrencia de cuatro peticiones.

La licencia declarada es MIT. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB, lo que sugiere que los pesos no están alojados en el propio repositorio sino resueltos vía `loom-fetch` desde Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; detalles de arquitectura no publicados en la informacion disponible) |
| Parametros totales | 30B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens por peticion |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (unsloth Dynamic Quant); proyector visual en BF16 (`mmproj-Muse-Glimmer-1.5-30B-BF16.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como `.loom` + `model.json` para Loom; el GGUF original en `unsloth/Muse-Glimmer-1.5-30B-GGUF`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de transformer, atencion, posibles componentes MoE o hibridos), ni sobre el corpus de entrenamiento, numero de tokens, composicion del dataset o si hubo etapas de RLHF o DPO. La model card del paquete Loom no documenta nada de esto: se limita a describir el empaquetado y el rendimiento del runtime.

Lo que si se documenta es la innovacion a nivel de despliegue: el paquete incluye kernels generados para gfx1151 validados contra implementaciones de referencia (75/75 tests `kernel_tests` en verde), una puerta de correccion `golden` que compara tokens greedy y top-5 log-probs contra llama.cpp sobre el mismo GGUF en prompts cortos y documentos de 1k a 32k tokens, y una comparacion token a token (`compare`) donde toda divergencia es un empate cercano. El modo de razonamiento esta siempre activo y se controla mediante `reasoning_effort` con niveles low, medium, high y xhigh (por defecto xhigh). La decodificacion especulativa no aplica en este paquete.

## Capacidades

- Generacion de texto y razonamiento: modo de razonamiento siempre activo, con control de esfuerzo (`reasoning_effort`: low, medium, high, xhigh).
- Entrada de imagenes: soporte image-text-to-text mediante partes `image_url` al estilo OpenAI, con proyector `mmproj-Muse-Glimmer-1.5-30B-BF16.gguf`.
- Tool calling / function calling: soporte de `tools` y `tool_calls` al estilo OpenAI.
- API compatible con OpenAI: endpoint `/v1/chat/completions`.
- Concurrencia: hasta 4 peticiones simultaneas.
- Muestreo configurable: `temperature`, `top_p`, `top_k`, `seed`, `min_p`, `presence_penalty`, `frequency_penalty`, `repeat_penalty`.
- Contexto largo: hasta 1.048.576 tokens por peticion.
- Limite de salida: 4.096 tokens por defecto (`max_tokens` del preset).
- Audio: estado no determinado segun la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local con privacidad de datos: el modelo acepta imagenes y texto en el mismo endpoint OpenAI, de modo que se puede desplegar en una estacion de trabajo con GPU AMD y procesar capturas, documentos escaneados o diagramas sin enviar datos a la nube.
- Analisis de documentos extensos: la ventana de 1.048.576 tokens permite cargar manuales, expedientes o bases de codigo completas en una sola peticion; el rendimiento medido en prefill se mantiene entre 474,9 y 500,7 tok/s desde 8k hasta 32k tokens de documento.
- Agentes con tool calling: el soporte de `tools`/`tool_calls` al estilo OpenAI permite integrar el modelo en bucles de agente multi-paso (busqueda, calculo, acceso a APIs) sin adaptadores propietarios.
- Generacion y revision de codigo asistida: el modo de razonamiento configurable (`reasoning_effort` de low a xhigh) permite ajustar el coste de computo segun la tarea, usando xhigh para depuracion compleja y low para autocompletado o clasificacion rapida.
- Servicio de chat concurrente de baja escala: con 4 peticiones concurrentes y 53,5 tok/s agregados en decodificacion, es adecuado para equipos pequenos o entornos de desarrollo interno, no para cargas de produccion masivas.
- Evaluacion e investigacion de runtimes: el paquete incluye puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) que lo convierten en un banco de pruebas reproducible para comparar Loom frente a llama.cpp ROCm sobre el mismo GGUF.
- Despliegue en hardware de consumo con memoria unificada: al ejecutarse en un Ryzen AI Max+ 395 con 228 GB/s de ancho de banda, sirve como referencia de que un modelo de 30B en Q4 es viable en una APU sin GPU dedicada de gran VRAM.

## Benchmarks y rendimiento

Los unicos datos publicados son de rendimiento del runtime Loom frente a llama.cpp ROCm `llamacpp-rocm/b1413`, sobre el mismo GGUF y la misma maquina (AMD Ryzen AI Max+ 395 con Radeon 8060S, Ubuntu 24.04, hrx-loom 0.3.0). No hay benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 13,9 | +15 % | 91 % |
| Decode tok/s, contexto 2k | 13,6 | — | 89 % |
| Decode tok/s, contexto 32k | 12,8 | — | 86 % |
| Prefill tok/s, documento 1k | 458,3 | +22 % | 53 % |
| Prefill tok/s, documento 2k | 483,6 | +39 % | 57 % |
| Prefill tok/s, documento 8k | 500,7 | +46 % | 60 % |
| Prefill tok/s, documento 16k | 492,8 | +50 % | 60 % |
| Prefill tok/s, documento 32k | 474,9 | +51 % | 60 % |
| 4 streams, decode agregado tok/s | 53,5 | +45 % | 88 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a |

Metodologia relevante: valores medianos de 1 sesion (mediana de 4 muestras en decode_2k, una muestra en el resto); Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; en las filas de 1 stream llama.cpp uso drafting n-gram (`--spec-type ngram-simple`) y Loom sin drafting; en 4 streams ambos motores con drafting desactivado. El margen se calcula como (Loom / max(ROCm, Vulkan) - 1) × 100 %. Roofline: 228 GB/s y 44 TFLOP/s sostenidos a 85 W en gfx1151. Medicion del 2026-12-22.

## Requisitos de hardware

- VRAM/memoria estimada: no se publica cifra explicita. El checkpoint es un GGUF de 30B en Q4_K_XL, por lo que el peso de los pesos ronda los 17-18 GB mas el proyector visual BF16; en una APU con memoria unificada se reparte entre RAM y VRAM compartida.
- GPU recomendadas: el paquete esta generado y medido para AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151, Radeon 8060S). No hay datos de rendimiento en A100, H100 ni RTX 4090 en la informacion disponible.
- GPU de consumo: cabe en una APU con memoria unificada como Strix Halo; no se documenta compatibilidad con GPUs consumer NVIDIA en este paquete.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), Lemonade (`lemonade pull zeddius1983/Muse-Glimmer-1.5-30B-loom`), y llama.cpp ROCm como referencia comparativa. No se documenta vLLM, Ollama ni TGI para este paquete.
- Latencia y throughput: 13,9 tok/s en decodificacion con prompt corto, 12,8 tok/s con 32k de contexto, 458-501 tok/s en prefill segun longitud del documento y 53,5 tok/s agregados con 4 streams, todo sobre Strix Halo.
- Ajustes de despliegue relevantes: `completion_spin_ns=4294967295` activa espera activa para finalizaciones de GPU (consume CPU mientras el trabajo esta en vuelo) y `--pool_backing=fixed` reserva el pool de memoria por adelantado.

## Comparativa con modelos similares

No hay comparativas de calidad publicadas en la informacion disponible. La unica comparacion documentada es de motor de inferencia, no de modelo:

| Aspecto | Loom (este paquete) | llama.cpp ROCm b1413 | Notas |
|---|---|---|---|
| Modelo | Mismo GGUF UD-Q4_K_XL | Mismo GGUF UD-Q4_K_XL | Comparacion controlada |
| Decode, prompt corto | 13,9 tok/s | ~12,1 tok/s (inferido del +15 %) | Loom por delante |
| Prefill, documento 32k | 474,9 tok/s | ~314,5 tok/s (inferido del +51 %) | Loom por delante |
| 4 streams agregado | 53,5 tok/s | ~36,9 tok/s (inferido del +45 %) | Loom por delante |
| Drafting | No aplica | n-gram simple en 1 stream | Eleccion distinta por motor |
| Licencia del paquete | MIT | — | — |

Modelos alternativos de tamano comparable (30B multimodales): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta evaluaciones de sesgo ni de seguridad.
- Riesgo de alucinacion: no se publican tasas de alucinacion ni evaluaciones de fidelidad; el modo de razonamiento siempre activo no garantiza correccion factual.
- Idiomas: no se especifica la lista de idiomas soportados, por lo que no se puede asumir calidad en castellano u otros idiomas sin evaluacion propia.
- Contexto: aunque se declara 1.048.576 tokens por peticion, el rendimiento medido solo llega a 32k; el comportamiento mas alla de ese punto no esta validado en la informacion disponible.
- Salida limitada: `max_tokens` por defecto de 4.096, lo que puede truncar respuestas largas si no se ajusta.
- Licencia: MIT en el paquete, pero conviene verificar la licencia del modelo base `unsloth/Muse-Glimmer-1.5-30B-GGUF` antes de uso comercial, ya que la model card no la detalla.
- Madurez del artefacto: 0 descargas y 0 likes, creado y actualizado el 2026-12-23, con repo de 0,0 GB (los pesos se resuelven externamente via `loom-fetch`). Es un paquete reciente y sin validacion comunitaria.
- Dependencia de hardware: el paquete esta generado y medido para gfx1151 (Strix Halo); no hay evidencia de funcionamiento en otras GPUs.
- Rendimiento modesto en decodificacion: 12,8-13,9 tok/s en un solo stream limita su uso interactivo a tareas donde la latencia no sea critica.
- Mediciones con una sola sesion y, en la mayoria de filas, una sola muestra: la robustez estadistica de los numeros es limitada.
- Audio: estado no determinado segun la propia model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zeddius1983/Muse-Glimmer-1.5-30B-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Loom / HRX system (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade server (instalacion): https://lemonade-server.ai/docs/guide/install/
