# staccs/ds41-tensorfold-amd

## Resumen

TensorFold (HIP) lane es un paquete de despliegue, no un modelo entrenado desde cero, publicado por el usuario staccs en Hugging Face. Empaqueta el motor de inferencia TensorFold, escrito en Zig con backend HIP/ROCm, junto con los kernels compilados y un frontend compatible con la API de OpenAI para servir el checkpoint DeepSeek-V4.1-Flash-1017-abliterated-pqhaz-lecore-vq11cal en formato GGUF. El objetivo es ejecutar un modelo de gran tamano de forma integra en la GPU de un sistema con APU AMD Ryzen AI MAX+ 395 y grafica Radeon 8060S (arquitectura gfx1151, Strix Halo), sin recurrir a llama.cpp ni a descarga de pesos por token.

El checkpoint servido es una variante cuantizada por vectores (vector quantization) y abliterated de la familia DeepSeek-V4.1-Flash, con un peso GGUF de 103.425.694.816 bytes (unos 96,3 GiB) que se mantiene residente en un pool HIP de 115,8 GB. El motor usa atencion de ventana dispersa con compresor de KV, enrutamiento MoE con 384 expertos (6 activos por token) y una etapa Engram de dos capas. La relevancia actual radica en que demuestra la viabilidad de servir un modelo de decenas de miles de millones de parametros en hardware consumer de gama alta con memoria unificada, aunque con latencias todavia altas.

La licencia declarada es MIT, el repositorio no contiene pesos (0.0 GB) sino binarios y codigo, y no se han publicado resultados de benchmarks ni especificaciones completas del modelo base en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion de ventana dispersa (SWA) y compresor de KV; etapa Engram de 2 capas; motor TensorFold en Zig con backend HIP |
| Parametros totales | no disponible (peso GGUF de 103.425.694.816 B, ~96,3 GiB) |
| Parametros activos | no disponible (6 de 384 expertos activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (kernel GEMV Q4_K incluido); vector quantization (VQ) en el checkpoint base |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base); artefactos del repo: `.exe`, `.hip`, `.co` (code objects gfx1151), `.py`, `.ps1` |

## Arquitectura y entrenamiento

El modelo servido es un transformer con mezcla de expertos (MoE) de 384 expertos y 6 activos por token, segun los kernels y las notas del repositorio. Incorpora atencion de ventana dispersa (sparse-window attention) con un compresor de KV dedicado, una etapa Engram de dos capas con proyeccion propia y un mecanismo de fusion mHC. El checkpoint base ha pasado por un proceso de cuantizacion por vectores (VQ) y por una modificacion de tipo abliterated, ademas de un ajuste posterior (lecore). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica del repositorio no esta en el entrenamiento sino en el motor de inferencia: TensorFold ejecuta el checkpoint completo residente en el pool HIP de la GPU (99,2 GB de 115,8 GB), sin E/S de pesos por token. Los kernels HIP (proyeccion Engram, RMS norm, expertos enrutados, router, proyeccion VQ, atencion SWA, compresor KV y GEMV Q4_K) se compilan con hipRTC para gfx1151. El enrutamiento MoE se hace con paridad exacta respecto al host: descarga de 384 logits y top-k en f64. El worker actual solo soporta decodificacion greedy; el muestreo (T 0.6, top_p 0.95, min_p 0.05 recomendado por la model card del checkpoint) aun no esta conectado.

## Capacidades

- Generacion de texto autoregresiva mediante el worker `ds41-serve.exe` y el frontend OpenAI-compatible (`/v1/models`, `/v1/chat/completions`).
- Razonamiento y generacion de codigo heredados del checkpoint DeepSeek-V4.1-Flash base (no verificados en este repositorio).
- Enrutamiento MoE con 384 expertos y 6 activos por token, con paridad de tokens respecto al host.
- Atencion de ventana dispersa con compresor de KV para gestionar contexto largo con menor coste de memoria.
- Etapa Engram de dos capas para proyeccion y mapeo de tokens (`engram-token-map.bin`).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Servicio local de inferencia en estacion de trabajo con APU Strix Halo: el lane arranca en `127.0.0.1:8008` y expone una API compatible con OpenAI, lo que permite conectar clientes existentes sin cambios de codigo.
- Prototipado de agentes en local: el checkpoint base esta pensado para uso agente con T 0.6 / top_p 0.95 / min_p 0.05, aunque el worker actual solo hace greedy y habria que anadir muestreo antes de usarlo en produccion.
- Evaluacion de modelos abliterated: permite probar en hardware consumer una variante sin rechazos del checkpoint DeepSeek-V4.1-Flash para estudiar comportamiento y sesgos.
- Investigacion sobre cuantizacion por vectores: el repositorio sirve como banco de pruebas para medir el impacto de VQ y Q4_K en calidad y latencia sobre un MoE de 384 expertos.
- Benchmarking de kernels HIP en gfx1151: los code objects publicados (SWA, compresor KV, GEMV Q4_K, expertos enrutados) permiten medir fases por separado (Engram 215 ms, atencion 175 ms, expertos 100 ms, FFN 48 ms, head 3 ms por token).
- Desarrollo de motores de inferencia alternativos: el codigo Zig y los kernels sirven de referencia para implementar serving sin llama.cpp con pesos residentes en memoria unificada.
- Despliegue de un asistente de codigo o chat de uso interno en una sola maquina Windows con 115 GB de commit disponible, aceptando la latencia de 0,70 s/token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se incluyen medidas de latencia del propio autor en su equipo:

| Fase | ms/token |
|---|---:|
| Engram gate (2 capas) | 215 (ruta GPU) |
| Atencion + O-A/O-B + merge | 175 |
| Expertos enrutados (6 de 384, residentes) | 100 |
| FFN / merge mHC | 48 |
| Head (129.280 logits) | 3 |

| Metrica global | Valor |
|---|---|
| Prefill | 12,4 s / 17 posiciones (~0,73 s/pos) |
| Decodificacion | 0,70 s/token (build `6536dffd`, Engram en GPU) |
| Build anterior (Engram en CPU) | 0,57 s/token |

## Requisitos de hardware

- GPU: Ryzen AI MAX+ 395 / Radeon 8060S (gfx1151, Strix Halo), con ROCm 7.2 (`amdhip64_7.dll`).
- Memoria: pool HIP de 115,8 GB, con 99,2 GB ocupados por el checkpoint residente; se requiere un commit de Windows superior a ~115 GB mientras corre el lane (pagefile gestionado por el sistema de hasta ~83 GB).
- VRAM estimada: no aplica en el sentido clasico; al ser memoria unificada, el modelo necesita ~96,3 GiB de peso mas el pool de trabajo.
- GPU consumer: si, pero unicamente en APUs Strix Halo con 128 GB de memoria unificada; no cabe en RTX 4090 (24 GB) ni en GPUs consumer discretas convencionales.
- Opciones de despliegue: motor propietario TensorFold (`ds41-serve.exe` con code objects `.co`), frontend `tf_serve_amd.py` compatible con OpenAI y arranque con `start-lane.ps1`. No usa llama.cpp ni vLLM.
- Latencia y throughput: ~0,70 s/token en decodificacion y ~0,73 s/pos en prefill, medidos en el equipo del autor con decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| staccs/ds41-tensorfold-amd | no disponible (GGUF ~96,3 GiB) | no disponible | MIT | Hugging Face (binarios, sin pesos) | Motor TensorFold HIP para gfx1151; ~0,70 s/token |
| DeepSeek-V4.1-Flash (checkpoint base) | no disponible | no disponible | no disponible | requiere verificacion | Base del modelo; variante abliterated y VQ |
| llama.cpp con GGUF equivalente | no disponible | no disponible | MIT | amplia | Alternativa generica; no soporta este checkpoint especifico segun el autor |
| vLLM | no disponible | no disponible | Apache 2.0 | amplia | No soporta gfx1151 ni este formato de pesos |

No se dispone de datos suficientes para comparar rendimiento de calidad con alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo decodificacion greedy: el muestreo recomendado por la model card (T 0.6, top_p 0.95, min_p 0.05) no esta implementado en el worker, lo que provoca bucles de repeticion a partir de ~20 tokens.
- El bucle de repeticion en greedy es comportamiento del modelo, no del motor, segun el autor.
- El checkpoint es abliterated: puede generar contenido sin los rechazos del modelo original, con riesgos de seguridad y sesgos no evaluados.
- La cuantizacion por vectores y Q4_K pueden degradar la calidad respecto al checkpoint original; no se han publicado evaluaciones.
- Requiere hardware muy especifico (gfx1151, ROCm 7.2, Windows) y un pagefile grande; no es portable a otras GPUs sin recompilar kernels.
- El repositorio no contiene los pesos: hay que obtener el GGUF (103.425.694.816 B) y los shards Engram por separado.
- No se han publicado idiomas soportados, contexto maximo ni benchmarks; el uso en produccion exige validacion propia.
- Licencia MIT declarada, lo que permite uso comercial, pero las obligaciones del checkpoint base subyacente deben verificarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/ds41-tensorfold-amd
- Modelo base (GGUF): https://huggingface.co/staccs/DeepSeek-V4.1-Flash-1017-abliterated-pqhaz-lecore-vq11cal-GGUF
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
