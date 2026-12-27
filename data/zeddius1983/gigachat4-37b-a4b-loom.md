# zeddius1983/GigaChat4-37B-A4B-loom

## Resumen

GigaChat4-37B-A4B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `ai-sage/GigaChat4-37B-A4B-GGUF` (concretamente la cuantizacion Q4_K_M). Lo publica el usuario zeddius1983 y esta orientado a la ejecucion del modelo sobre GPUs integradas AMD bajo la pila HRX-Loom, generado en un AMD Ryzen AI Max+ 395 "Strix Halo" mediante el flujo de trabajo `loom-skills`.

El modelo subyacente es GigaChat4-37B-A4B, un modelo de arquitectura de mezcla de expertos (MoE) con 37.000 millones de parametros totales y unos 4.000 millones activos por token, disenado para generacion de texto, razonamiento, codigo y llamadas a herramientas con soporte de modo "thinking". Su relevancia practica radica en que el paquete Loom permite ejecutarlo en hardware de consumo AMD con memoria unificada (124 GiB en el equipo de referencia) con decodificacion especulativa mediante MTP (multi-token prediction) y ventanas de contexto de hasta 1.048.576 tokens por peticion.

La ficha se basa exclusivamente en la informacion publicada en el repositorio de Hugging Face y en la model card del autor; los datos no documentados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) segun el modelo base GigaChat4-37B-A4B; detalles internos del transformador no disponibles |
| Parametros totales | 37B (segun denominacion del modelo base) |
| Parametros activos | 4B (denominados "A4B") |
| Longitud de contexto | 1.048.576 tokens por peticion (preset de Loom); contexto de entrenamiento del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (unica incluida en este paquete) |
| Idiomas soportados | No disponible |
| Licencia | MIT (tag de licencia del paquete; condiciones del modelo base no disponibles) |
| Formato de pesos | GGUF (Q4_K_M) empaquetado en formato Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no reentrena ni modifica los pesos: toma el GGUF Q4_K_M de `ai-sage/GigaChat4-37B-A4B-GGUF` y lo compila en programas `.loom` ejecutables con `loom-serve` (HRX-Loom 0.3.0 sobre `hrx-system`). El modelo base es una mezcla de expertos de 37B totales y 4B activos, lo que explica que quepa en memoria unificada de 124 GiB con cuantizacion Q4_K_M y que alcance tasas de decodificacion altas en hardware integrado. La model card menciona tambien DSA (una variante de atencion dispersa) a traves de los conjuntos de pruebas de kernel (79 principales + 6 DSA + 4 GC4 = 89/89 superados), aunque no se detalla en que capas se aplica.

No hay informacion sobre volumen de datos de entrenamiento, composicion del dataset, ni uso de RLHF o DPO del modelo base. En el lado del motor de inferencia destaca la decodificacion especulativa mediante MTP (multi-token prediction) con profundidad 2, activada por defecto, ademas de un modo de razonamiento ("thinking") activado por defecto y desactivable con `chat_template_kwargs: {"enable_thinking": false}`. El gestor de memoria permite `--pool_backing=fixed` para reservar el pool completo al arrancar, y el servidor llama a la atencion de GPU de forma activa con `completion_spin_ns=4294967295`.

## Capacidades

- Generacion de texto y razonamiento mediante modo "thinking" activado por defecto (etiquetas think), desactivable por peticion.
- Llamadas a herramientas y funciones mediante API compatible con OpenAI (`tools` y `tool_calls`).
- API OpenAI-style `/v1/chat/completions`, con concurrencia de hasta 4 peticiones simultaneas.
- Contexto extremadamente largo: hasta 1.048.576 tokens por peticion.
- Limite de salida de 4096 tokens por defecto (preset `max_tokens`).
- Decodificacion especulativa con MTP, profundidad 2, activa por defecto.
- Muestreo: solo decodificacion greedy (no admite sampling configurable).
- Razonamiento de esfuerzo (reasoning effort): no aplicable en este servidor.
- Entrada de imagen y entrada/salida de audio: no determinado.
- Capacidades multilingues: no disponible (la model card no lista idiomas).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede sostener conversaciones multi-turno muy largas y recuperar informacion de hilos de hasta 1M de tokens, util para historiales extensos o bases de conocimiento pegadas en el prompt, con tool calling para consultar CRM o pasarelas de pago.
- Agentes de razonamiento y automatizacion: el modo "thinking" y el soporte de `tool_calls` permiten cadenas de pasos con llamadas a APIs; el servidor acepta 4 peticiones concurrentes, adecuado para pipelines de agentes ligeros en local.
- Generacion de codigo asistida en el IDE: el limite de salida de 4096 tokens cubre funciones y parches completos; la decodificacion greedy garantiza determinismo en tests de regresion.
- Procesamiento de documentos largos en Strix Halo: los 1M de tokens de contexto permiten cargar manuales tecnicos o expedientes enteros; las tasas de prefill medidas (2.394 tok/s en 1k y 2.062 tok/s en 32k) hacen viable el analisis de documentos extensos en hardware integrado.
- Analisis de logs y trazas en produccion: la ventana larga y el prefill de hasta 16k documentos a 2.279 tok/s permiten triangular incidentes con varias fuentes en una sola inferencia.
- Prototipado local sin nube: al ejecutarse en un Ryzen AI Max+ 395 con 124 GiB de memoria unificada y licencia MIT, encaja en entornos de desarrollo aislados donde no se puede usar GPU dedicada ni servicios en la nube.
- Evaluacion de modelos MoE en hardware AMD: util como banco de pruebas para researchers que comparan Loom frente a llama.cpp ROCm/Vulkan en la misma maquina y con el mismo GGUF.

## Benchmarks y rendimiento

Mediciones del autor sobre un AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151, 124 GiB de RAM unificada, Ubuntu 24.04) comparando Loom 0.3.0 contra llama.cpp ROCm (`llamacpp-rocm/b7d68b6`) con el mismo GGUF, las mismas peticiones y la misma maquina; valores medianos de 2 sesiones. En las filas de un flujo, Loom usa MTP profundidad 2 y llama.cpp sin drafting (configuracion no simetrica).

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 88,9 | +92 % | 111 % |
| Decode tok/s, contexto 2k | 81,1 | +88 % | 104 % |
| Decode tok/s, contexto 32k | 62,7 | +71 % | 111 % |
| Prefill tok/s, documento 1k | 2394,3 | +191 % | 47 % |
| Prefill tok/s, documento 2k | 2536,8 | +270 % | 51 % |
| Prefill tok/s, documento 8k | 2397,1 | +199 % | 59 % |
| Prefill tok/s, documento 16k | 2279,1 | +405 % | 70 % |
| Prefill tok/s, documento 32k | 2062,1 | +716 % | 88 % |
| 4 flujos, decode agregado tok/s | 156,7 | +85 % | 55 % |
| Decodificacion especulativa, tokens aceptados | no medido | n/a | n/a |

Las cifras por encima del 100 % del roofline se explican porque el autor reconoce que la roofline es una estimacion (228 GB/s de ancho de banda efectivo, 44 TFLOP/s sostenidos a 85 W). No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) del modelo en la informacion disponible.

## Requisitos de hardware

- GPU objetivo declarada: AMD Radeon 8060S integrada en Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con 124 GiB de RAM unificada; es el hardware donde se midieron los resultados.
- En ese equipo el preset `Q4_K_M` cabe comodamente en memoria unificada; el peso de VRAM real del GGUF no se detalla, pero un MoE de 37B en Q4_K_M ronda normalmente los 20-22 GB, algo que el autor no confirma y por tanto no debe tomarse como dato.
- No se documenta compatibilidad ni rendimiento en GPUs dedicadas (A100, H100, RTX 4090) ni en GPUs NVIDIA: la pila HRX-Loom apunta a `amdgpu://`.
- No se indica si cabe en GPUs de consumo con menos memoria; por tamano de pesos y contexto maximo de 1M tokens, no es esperable en tarjetas de 16-24 GB sin cuantizacion adicional.
- Despliegue: `loom-serve` (HRX-Loom 0.3.0) o Lemonade (`lemonade pull zeddius1983/GigaChat4-37B-A4B-loom`). No hay soporte declarado para vLLM, TGI, Ollama ni llama.cpp con este paquete, aunque el GGUF base si es compatible con el ecosistema llama.cpp.
- Throughput medido en Strix Halo: 88,9 tok/s en decode corto, 62,7 tok/s con 32k de contexto, 156,7 tok/s agregados con 4 flujos y entre 2,06 y 2,54 k tok/s en prefill.
- Latencia no publicada de forma explicita; la decodificacion se hace con espera activa (`completion_spin_ns`), lo que consume CPU mientras hay trabajo en GPU.
- Pruebas de correccion: 89/89 tests de kernel superados (79 principales + 6 DSA + 4 GC4) y gate `golden` de comparacion con llama.cpp documentado en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GigaChat4-37B-A4B-loom (este) | 37B totales / 4B activos | 1.048.576 tokens | 88,9 tok/s decode en Strix Halo; +92 % vs llama.cpp | MIT (paquete) | Hugging Face, 95 descargas |
| ai-sage/GigaChat4-37B-A4B-GGUF (modelo base) | 37B / 4B | No disponible | Referencia de comparacion en los benchmarks | No disponible | Hugging Face |
| llama.cpp ROCm ejecutando el mismo GGUF | 37B / 4B | Configurado a 40.960 tokens en el benchmark | Base de comparacion: 100 % | MIT (llama.cpp) | GitHub, compilacion local |

No se dispone de datos de comparativa frente a otros modelos de la misma categoria (por ejemplo, otros MoE de ~30-40B con ~4B activos); no disponible.

## Limitaciones y advertencias

- Paquete orientado exclusivamente a AMD (`amdgpu://`, gfx1151); no hay evidencia de funcionamiento en NVIDIA, Apple Silicon ni CPU.
- Solo decodificacion greedy: no se admite ajuste de temperatura, top-p ni otros parametros de muestreo, lo que limita la diversidad de respuestas.
- Limite de 4096 tokens de salida por defecto; tareas que requieran respuestas mas largas necesitan ajustar el preset.
- Concurrencia maxima de 4 peticiones por proceso.
- El autor no determina si el modelo acepta imagenes o audio pese a que el modelo base podria; no asumir capacidades multimodales.
- El margen frente a llama.cpp no es una comparacion totalmente simetrica: Loom usa MTP con profundidad 2 y llama.cpp se ejecuto sin drafting; cualquier evaluacion debe repetirse en condiciones equivalentes.
- Las cifras de roofline son estimaciones (228 GB/s, 44 TFLOP/s a 85 W) y algunas mediciones las superan, segun reconoce el propio autor; tratalas como orientativas.
- Mediciones de una sola maquina y con muestras pequenas (una muestra en varias filas, mediana de 2 sesiones); la varianza puede ser significativa.
- Licencia MIT declarada en el paquete, pero la model card no especifica las condiciones del modelo base `ai-sage/GigaChat4-37B-A4B`; conviene revisar la licencia del modelo base antes de uso comercial.
- Riesgo de alucinacion no cuantificado y sesgos del modelo base no documentados en la informacion disponible.
- Idiomas soportados no declarados: no asumir espanol u otros idiomas sin validacion previa.
- `golden` y otras pruebas de correccion se describen de forma parcial en la model card; no hay garantia publicada de paridad exacta de tokens frente a llama.cpp mas alla de lo indicado.

## Enlaces

- Repositorio del paquete: https://huggingface.co/zeddius1983/GigaChat4-37B-A4B-loom
- Checkpoint GGUF base: https://huggingface.co/ai-sage/GigaChat4-37B-A4B-GGUF
- Plataforma Loom (HRX): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Servidor Lemonade: https://lemonade-server.ai/docs/guide/install/
- Fichero de metricas `info.json`: incluido en el propio repositorio de Hugging Face
