# tlpinney/runbare-qwen3-4b

## Resumen

runbare-qwen3-4b es un empaquetado del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, distribuido por tlpinney como imagen ejecutable "bare-metal" y CUDA sin sistema operativo para el runtime runbare (`bare` / `bared`). No se trata de un modelo nuevo ni de un fine-tune: los pesos subyacentes son los del Qwen3-4B-Instruct-2507 original (4.022.468.096 parametros), pero el repositorio incluye artefactos especificos de despliegue (arena DMA Q4M3 + Q8Head, kernel ARM64 EL1h de 6.896 bytes, cabezal EAGLE-3) que permiten arrancar el modelo en hardware desnudo con latencias muy reducidas.

El problema que resuelve es el coste de arranque y la huella de VRAM de los servidores de inferencia convencionales. Segun la model card, en una NVIDIA L4 de 24 GiB el motor runbare arranca en 1,1 s frente a los 228-236 s de vLLM 0.34.0 o SGLang 0.5.23, y ocupa 3,65 GiB de VRAM frente a 18-20 GiB de esos mismos motores en FP8. En Apple Silicon, el arranque en caliente es de 1,6 s frente a 10,9 s de MLX 4-bit y 22,2 s de llama-server.

La relevancia actual esta en el nicho: despliegues de un solo modelo 4B en GPUs de gama media (L4, Apple M3/M4) donde el tiempo de arranque, el consumo de VRAM y el soporte de multiples workers concurrentes sobre los mismos pesos importan mas que la flexibilidad de un servidor generalista. La licencia Apache 2.0 del modelo base y del cabezal EAGLE-3 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B-Instruct-2507) empaquetado en runtime runbare bare-metal / CUDA |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el KV cache Q8_0 referenciado es de 32K |
| Tipos de cuantizacion | Q4M3 + Q8Head (GPU CUDA), Q4M3, Q8M3 (Apple Silicon), Q8_0 para KV cache |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | runbare (no GGUF); el tag `no-gguf` lo indica explicitamente |

## Arquitectura y entrenamiento

El modelo base es Qwen3-4B-Instruct-2507, un transformer decoder-only denso de 4.022 millones de parametros desarrollado por Alibaba Qwen. La model card de este repositorio no aporta informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO; esos detalles corresponden a la model card del modelo base, no incluida en la informacion proporcionada.

La innovacion tecnica de este empaquetado esta en el runtime, no en los pesos. En NVIDIA Ada (sm_89, L4) usa una arena DMA alineada a pagina de 2,29 GiB con Q4M3 + Q8Head, prefill FP8 con Tensor Cores via `cublasLt`, atencion FlashAttention-2 en PTX puro con `mma.sync`, y decodificacion especulativa EAGLE-3 sin perdida. En Apple Silicon ejecuta un kernel ARM64 EL1h bare-metal de 6.896 bytes con Q4M3 (2,50 GiB) y KV cache Q8_0 de 32K, con arbol EAGLE-3 Tree-8. El soporte multi-worker CUDA IPC permite que procesos worker adicionales se adjunten a los pesos ya cargados en 245 ms sin VRAM extra de pesos (4,89 GiB totales para 2 workers concurrentes en una L4 de 24 GiB).

## Capacidades

- Generacion de texto conversacional y razonamiento, heredadas del Qwen3-4B-Instruct-2507.
- Generacion de codigo y matematicas, segun las capacidades del modelo base (no se detallan en esta model card).
- Servidor compatible con la API de OpenAI en `http://127.0.0.1:8080/v1/chat/completions` via `bared`, con auto-arranque scale-to-zero.
- Decodificacion especulativa EAGLE-3 sin perdida de calidad (lossless) integrada en el runtime.
- Soporte de multiples workers concurrentes sobre los mismos pesos en CUDA (CUDA IPC shared-VRAM).
- Despliegue en hardware desnudo sin sistema operativo: kernel ARM64 EL1h en Apple Silicon, imagen CUDA en NVIDIA Ada.
- Tool calling, function calling, agentes y capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de chat de baja latencia en GPU L4: con 25,2 ms de TTFT y 123,98 tok/s de decodificacion (155,5 tok/s pico), el modelo es adecuado para asistentes conversacionales interactivos donde el arranque rapido (1,1 s) permite escalar a cero entre peticiones.
- Despliegue multi-tenant en una sola L4 de 24 GiB: el soporte de CUDA IPC permite ejecutar 2 workers concurrentes con solo 4,89 GiB de VRAM total, aislando sesiones sin duplicar pesos.
- Inferencia en Apple Silicon para desarrollo local: en un Mac mini M4 de 16 GiB arranca en 1,6 s y decodifica a 50,33 tok/s con EAGLE-3, adecuado para prototipado y pruebas de integracion en estaciones de trabajo.
- Backend compatible con OpenAI para herramientas existentes: al exponer `/v1/chat/completions`, se puede conectar a clientes y SDKs que ya hablan el protocolo OpenAI sin cambios de codigo.
- Entornos con requisitos de arranque estricto: el arranque en 1,1 s y el boot en caliente de 87 ms via `MAP_SHARED` en Apple Silicon lo hacen apto para funciones serverless o contenedores efimeros donde el cold start domina el coste.
- Laboratorios de investigacion en hardware acotado: con 3,65 GiB de VRAM en L4 y 2,50 GiB de pesos en Apple Silicon, deja margen para ejecutar otros procesos en la misma GPU.
- Evaluacion comparativa de runtimes: sirve como referencia reproducible para medir motores de inferencia alternativos (vLLM, SGLang, llama.cpp, MLX) sobre el mismo modelo base.

## Benchmarks y rendimiento

NVIDIA L4 (24 GiB, sm_89), suite de 6 prompts con temperatura 0,0 y 3.072 tokens generados:

| Motor (Qwen3-4B-Instruct-2507, L4) | Arranque | TTFT corto | Decodificacion c1 (tok/s) | prefill_512 | prefill_2048 | VRAM pico |
|---|---:|---:|---:|---:|---:|---:|
| runbare (Q4M3 + EAGLE-3) | 1,1 s | 25,2 ms | 123,98 (pico 155,5) | 6.800,6 | 7.253,2 | 3,65 GiB |
| runbare (Q4M3, sin EAGLE) | 1,0 s | 19,2 ms | 81,88 | 7.150,0 | 7.005,5 | 3,44 GiB |
| SGLang 0.5.23 (FP8) | 236,2 s | 9.498,5 ms | 44,86 | 6.589,7 | 6.795,9 | 20,66 GiB |
| vLLM 0.34.0 (FP8) | 228,2 s | 40,8 ms | 52,72 | 5.604,0 | 4.723,4 | 18,39 GiB |
| llama-server (Q8_0, -fa on) | 3,0 s | 28,3 ms | 51,51 | 3.471,2 | 4.602,2 | 4,85 GiB |

Apple M4 Mac mini (16 GiB):

| Motor (Qwen3-4B-Instruct-2507, M4 16 GB) | Arranque en caliente | TTFT corto | Decodificacion c1 (tok/s) | prefill_512 | prefill_2048 |
|---|---:|---:|---:|---:|---:|
| runbare (Q4M3 + EAGLE-3) | 1,6 s | 87,8 ms | 50,33 | 246,7 | 250,9 |
| Mirai uzu v0.7.5 (4-bit) | 98,2 s* | 558,6 ms | 29,23 | 165,0 | 190,5 |
| Apple MLX (4-bit) | 10,9 s | 108,1 ms | 22,84 | 159,4 | 204,0 |
| runbare (Q8M3 + EAGLE-3, lossless) | 1,6 s | 91,6 ms | 16,20 | 160,5 | 170,2 |
| llama-server (Q8_0, -fa on) | 22,2 s | 205,6 ms | 8,64 | 81,3 | 100,0 |

*Incluye la descarga inicial del modelo. No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible; los datos anteriores son de rendimiento del runtime.

## Requisitos de hardware

- VRAM en NVIDIA L4 (24 GiB): 3,65 GiB con EAGLE-3, 3,44 GiB sin EAGLE-3, 4,89 GiB totales con 2 workers concurrentes.
- GPU recomendada: NVIDIA Ada sm_89 (L4 validada). Otras arquitecturas no estan documentadas en la model card.
- Apple Silicon: validado en Apple M3 (58-103 tok/s) y Apple M4 Mac mini de 16 GiB; pesos Q4M3 de 2,50 GiB y KV cache Q8_0 de 32K.
- GPU de consumo (RTX 4090 y similares): no disponible; la model card solo documenta sm_89 (L4) y Apple Silicon.
- Despliegue: runtime propietario runbare (`bare` / `bared`), instalable en Apple Silicon, Linux amd64 y Linux arm64 via script. No soporta vLLM, llama.cpp, Ollama ni TGI, ya que los pesos estan en formato runbare (`no-gguf`).
- Latencia y throughput: TTFT de 25,2 ms y 123,98 tok/s en L4; TTFT de 87,8 ms y 50,33 tok/s en M4; prefill de 6.800-8.234 tok/s en L4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| runbare-qwen3-4b | 4,02 B | no disponible (KV 32K) | Apache 2.0 | runbare | Empaquetado bare-metal, runtime propietario |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02 B | no disponible | Apache 2.0 | safetensors | Modelo base, pesos sin empaquetar |
| Qwen3-4B-Instruct-2507 servido en vLLM/SGLang | 4,02 B | no disponible | Apache 2.0 | safetensors | Mayor flexibilidad, arranque de 228-236 s y 18-20 GiB VRAM en L4 (FP8) |
| Qwen3-4B-Instruct-2507 en llama.cpp | 4,02 B | no disponible | Apache 2.0 | GGUF | Arranque de 3,0 s y 4,85 GiB VRAM en L4 (Q8_0) |

## Limitaciones y advertencias

- El repositorio no es un modelo nuevo: cualquier limitacion de calidad, sesgo o alucinacion del Qwen3-4B-Instruct-2507 aplica integramente y no se documenta en esta model card.
- La model card no detalla sesgos conocidos, tasas de alucinacion ni limitaciones de contexto o idioma; hay que consultar la model card del modelo base.
- El formato de pesos es propietario de runbare (tag `no-gguf`): no se puede cargar en vLLM, llama.cpp, Ollama, TGI ni MLX sin conversion, que no esta documentada.
- El runtime `bare` / `bared` es un proyecto de un unico autor (tlpinney) con 144 descargas y 0 likes en el momento de la consulta; no hay evidencia de soporte a largo plazo ni de auditoria independiente.
- La validacion de hardware se limita a NVIDIA Ada sm_89 (L4) y Apple Silicon M3/M4; no hay datos para GPUs Ampere, Hopper, RTX de consumo ni ROCm.
- El KV cache Q8_0 de 32K se cita para Apple Silicon; la longitud de contexto efectiva del modelo no se especifica.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos del runtime runbare por separado, ya que el codigo del motor no es el de los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tlpinney/runbare-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Cabezal EAGLE-3: https://huggingface.co/taobao-mnn/Qwen3-4B-Instruct-2507-Eagle3
- Repositorio del runtime runbare: https://github.com/tlpinney/runbare
- Script de instalacion: https://raw.githubusercontent.com/tlpinney/runbare/main/site/install.sh
