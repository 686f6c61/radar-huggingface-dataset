# puggykk/Qwen4-35B-A3B-FP8-fbxk-RNGD-2chip-32k

## Resumen

Paquete de despliegue en formato FXB_EX que sirve el modelo Qwen/Qwen4-35B-A3B-FP8 sobre dos chips NPU FuriosaAI RNGD en un mismo host, mediante fbxk, un servidor HTTP compatible con la API de OpenAI con streaming y hasta 4 peticiones concurrentes. El modelo subyacente es un transformer MoE cuantizado en FP8 con 35B parametros totales y 3B activos, orientado a generacion de texto.

El paquete, publicado por el usuario puggykk bajo el identificador t109r-32k-1.0, fija un limite de contexto de 32.768 tokens (prompt mas max_tokens) y una configuracion de motor T109r con 4 slots y schedule S2. Su relevancia radica en que demuestra un flujo de empaquetado reproducible para inferencia en aceleradores NPU especificos, con verificacion de integridad por sha256 y cache de compilacion pregenerada.

La informacion disponible es limitada: no se publican datos de entrenamiento, benchmarks ni idiomas soportados, y el paquete depende estrictamente de versiones concretas del SDK propietario de FuriosaAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (segun el modelo base Qwen4-35B-A3B-FP8); detalles internos no disponibles |
| Parametros totales | 35B (segun el nombre del modelo base) |
| Parametros activos | 3B (segun el nombre del modelo base) |
| Longitud de contexto | 32.768 tokens (prompt + max_tokens); fallback a 16.384 o 4.608 si falla la verificacion de evidencias |
| Tipos de cuantizacion | FP8 (modelo base); el paquete FXB_EX no documenta cuantizaciones adicionales |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 para el codigo fbxk y del motor; la cache de compilacion (cache/) es salida del SDK de FuriosaAI y no es Apache-2.0 |
| Formato de pesos | FXB_EX (paquete .fxbx de 54.812.501.993 bytes); descarga adicional de 20 archivos originales (22,8 GB) del modelo base en safetensors/config/tokenizer |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna ni el proceso de entrenamiento del modelo base Qwen4-35B-A3B-FP8 en la documentacion proporcionada. Por el nombre del modelo base se infiere una arquitectura Mixture of Experts con 35B parametros totales y 3B activos, cuantizada en FP8, pero no hay datos sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas especificas.

La capa de despliegue si esta documentada: el motor T109r ejecuta tensor-parallel sobre 2 chips RNGD (`set_multi_chip(2)`), con 4 slots concurrentes, schedule S2, `--k 1`, `--eager-reset`, `--lite-staging`, `--device-reset`, `--fragments on` y `--ensure`. Los programas compilados provienen exclusivamente de la cache incluida en el paquete; un fallo de cache es un error en tiempo de ejecucion y no existe ruta de recompilacion. En el arranque se recalculan hashes del codigo del motor, ajustes T109r, archivo de palancas y orden de warm-up, y se comprueban las evidencias de 16K y 32K fijadas en `ref/cert_verdict.json`.

## Capacidades

- Generacion de texto via API compatible con OpenAI (`POST /v1/chat/completions` y `POST /v1/completions`), con streaming.
- Entrada de prompt como texto o como lista de IDs de tokens.
- Hasta 4 peticiones concurrentes con 4 slots.
- Ventana de contexto de 32.768 tokens compartida entre prompt y max_tokens; el valor por defecto de max_tokens es min(512, limite menos tokens de prompt).
- Endpoints de salud y listado de modelos (`GET /health`, `GET /v1/models`).
- Capacidades de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de chat interno en infraestructura con NPU FuriosaAI RNGD: el servidor expone una API compatible con OpenAI, por lo que clientes existentes pueden conectarse cambiando la URL base a `127.0.0.1:8000` sin reescribir integraciones.
- Procesamiento de documentos largos de hasta 32K tokens: el limite de contexto permite resumir o extraer informacion de contratos, informes o expedientes completos en una sola peticion, siempre que prompt y salida sumen menos de 32.768 tokens.
- Generacion de codigo en entornos con requisitos de soberania o hardware no GPU: al ejecutarse sobre NPU RNGD, encaja en despliegues donde no se dispone de GPU NVIDIA pero si de aceleradores FuriosaAI.
- Clasificacion y extraccion por lotes con hasta 4 peticiones concurrentes: los 4 slots del motor permiten atender varias peticiones simultaneas con un solo paquete y un solo host.
- Prototipado y evaluacion de modelos MoE en FP8 sobre NPU: el paquete incluye verificacion de integridad y evidencias de contexto certificadas, lo que facilita reproducir resultados en entornos de investigacion.
- Backend de aplicaciones de texto con streaming: el soporte de streaming en la API permite mostrar respuestas token a token en interfaces de usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento operativo documentados son tiempos de instalacion y arranque: verificacion del paquete en 57-69 s, extraccion en 100-106 s (3.754 archivos, 54,81 GB), descarga inicial de 22,8 GB de archivos originales, hash de esos archivos en 14,8 s con cache de pagina caliente, carga del motor en 32,9 s mas 10,0 s de espera mas 29,6 s de warm-up, y arranque hasta estado listo de 70 s en la prueba de humo de 32K. En la prueba de instalacion se sirvieron 4 peticiones con prompts de 1K y 4K tokens con salidas identicas al motor de benchmark.

## Requisitos de hardware

- Dos chips NPU FuriosaAI RNGD en el mismo host; un solo chip no esta soportado ni planificado.
- VRAM: no disponible (el modelo se ejecuta en NPU, no en GPU).
- GPU recomendadas: no aplica; no se documenta soporte en GPU.
- Almacenamiento: aproximadamente 81 GB libres para el paquete extraido (55 GB) mas los archivos originales (23 GB) mas margen de 3 GB; el manifiesto declara 78 GB en `requires_host`. Si se conserva el archivo .fxbx en el mismo disco, hay que anadir su espacio (54,8 GB).
- Red: descarga de 22,8 GB (20 archivos) desde `Qwen/Qwen4-35B-A3B-FP8` en la revision fijada durante el primer uso; requiere `HF_HUB_OFFLINE=0`.
- Software: FuriosaAI SDK con versiones exactas furiosa-torch 2026.6.0b0, furiosa-kernels 2026.6.0b0, furiosa-tcl 2026.6.0b0, torch 2.14.1+cpu, transformers 5.26.0; Python 3.12.16 probado. El SDK no se incluye y tiene licencia propietaria de FuriosaAI.
- Despliegue: servidor fbxk incluido en el paquete (`python -m fbxk serve`), con verificacion y extraccion mediante `python -m fbxk verify` y `python -m fbxk extract`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 (base) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face (Qwen/Qwen4-35B-A3B-FP8) |
| Paquete fbxk RNGD 2chip 32k (este) | 35B totales / 3B activos | 32.768 tokens | no disponible | Apache-2.0 (codigo); SDK propietario | Hugging Face (puggykk) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Dependencia estricta de dos chips RNGD en el mismo host; un solo chip no esta soportado ni planificado.
- Dependencia de versiones exactas del SDK de FuriosaAI; cualquier desajuste de version es un error de configuracion.
- La cache de compilacion pertenece al SDK propietario y no esta cubierta por Apache-2.0; no existe recompilacion en tiempo de ejecucion.
- No se ha probado si la cache incluida funciona en otro host con distinto driver, firmware o sistema operativo.
- El servidor no tiene autenticacion; por defecto escucha en 127.0.0.1.
- El mecanismo para seleccionar que dos chips usa el servidor no esta documentado ni probado fuera del job runner del autor; marcado como no verificado.
- La primera ejecucion requiere red para descargar 22,8 GB; con modo offline la comprobacion de tamano y sha256 falla.
- El arranque hashea 22,8 GB de archivos originales; el tiempo desde disco frio no se ha medido.
- Si falla la verificacion de evidencias, el contexto se reduce automaticamente a 16.384 o 4.608 tokens.
- Sesgos conocidos, riesgo de alucinacion y limitaciones de idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia para uso comercial: el codigo fbxk y del motor es Apache-2.0, pero el SDK de FuriosaAI y la cache compilada tienen licencia propietaria; revisar antes de uso comercial.

## Enlaces

- [Hugging Face: puggykk/Qwen4-35B-A3B-FP8-fbxk-RNGD-2chip-32k](https://huggingface.co/puggykk/Qwen4-35B-A3B-FP8-fbxk-RNGD-2chip-32k)
- [Modelo base: Qwen/Qwen4-35B-A3B-FP8](https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8)
- No se encontraron otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.
