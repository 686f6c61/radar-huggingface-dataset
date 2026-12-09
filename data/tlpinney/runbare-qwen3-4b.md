# tlpinney/runbare-qwen3-4b

## Resumen

runbare-qwen3-4b es un empaquetado del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, distribuido por el autor tlpinney como imagen ejecutable "bare-metal" para el runtime runbare (`bare` / `bared`). No se trata de un modelo nuevo entrenado desde cero, sino de una redistribucion optimizada del modelo base de 4.022 millones de parametros con cuantizacion propia Q4M3, cabecera Q8Head y un cabezal de decodificacion especulativa EAGLE-3, todo empaquetado para ejecutarse sin sistema operativo completo sobre NVIDIA Ada (sm_89, L4) y Apple Silicon (darwin/arm64/hvf-metal).

El proposito del paquete es ofrecer inferencia de muy baja latencia y huella de VRAM reducida en hardware modesto: en una NVIDIA L4 de 24 GiB alcanza 123,98 tok/s de decodificacion (pico de 155,5 tok/s) con solo 3,65 GiB de VRAM y 1,1 s de arranque, frente a los 18,39-20,66 GiB de vLLM o SGLang en FP8. En Apple M4 de 16 GiB logra 50,33 tok/s con arranque en caliente de 1,6 s.

Es relevante ahora porque demuestra que un modelo denso de 4B puede servirse con calidad conversacional y contexto de 32K en GPUs de consumo o edge, con un servidor compatible con la API de OpenAI y arranque bajo demanda (scale-to-zero). La licencia Apache 2.0 del modelo base y del cabezal EAGLE-3 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B-Instruct-2507) empaquetado como imagen bare-metal con runtime runbare; decodificacion especulativa EAGLE-3 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32K (cache KV Q8_0 de 32K en la variante Apple Silicon) |
| Tipos de cuantizacion | Q4M3 + Q8Head (variante principal); Q8M3 (variante lossless en Apple Silicon); pesos base en safetensors del modelo original |
| Idiomas soportados | no disponibles (heredados de Qwen3-4B-Instruct-2507) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propio del runtime runbare (imagen bare-metal); repo de 9,7 GB; compatible con el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B-Instruct-2507, un transformer denso de 4.022 millones de parametros desarrollado por Alibaba Qwen. Sobre el se aplica un pipeline de empaquetado especifico de runbare: cuantizacion Q4M3 con cabecera Q8Head, arena DMA alineada a pagina de 2,29 GiB para transferencia de un solo disparo, prefill en FP8 con tensor cores `cublasLt` nativo en Ada, atencion FlashAttention-2 en PTX puro con `mma.sync`, y decodificacion especulativa EAGLE-3 sin perdida de calidad.

La innovacion principal no esta en el entrenamiento sino en el runtime: kernel ARM64 EL1h de 6.896 bytes para Apple Silicon, soporte de IPC CUDA con VRAM compartida entre workers (un segundo worker se engancha a los pesos ya cargados en 245 ms con 0 MiB extra de VRAM de pesos), y un daemon `bared` que expone un endpoint compatible con la API de OpenAI con arranque automatico bajo demanda. Los detalles de datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Qwen3-4B-Instruct-2507.
- Razonamiento y respuesta a instrucciones en modo instruct (variante 2507).
- Capacidad de codigo y matematicas propia del modelo base Qwen3-4B-Instruct-2507 (no se detallan variantes especificas en la informacion).
- Servido mediante API compatible con OpenAI (`/v1/chat/completions`) en `http://127.0.0.1:8080`.
- Decodificacion especulativa EAGLE-3 con arbol Tree-8 en Apple Silicon, que acelera la generacion sin perdida de calidad.
- Soporte multi-worker concurrente en una misma GPU mediante IPC de VRAM compartida.
- Arranque bajo demanda (scale-to-zero) gestionado por el daemon `bared`.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de chat local en GPU de consumo: con 3,65 GiB de VRAM en una L4 (o equivalente Ada) se puede desplegar un endpoint compatible con OpenAI para prototipos y demos sin necesidad de infraestructura cloud, gracias a los 123,98 tok/s de decodificacion.
- Asistente conversacional de baja latencia en edge: el TTFT de 25,2 ms y el arranque de 1,1 s permiten respuestas casi instantaneas en aplicaciones interactivas, con scale-to-zero para no consumir GPU cuando no hay trafico.
- Despliegue en Apple Silicon para desarrollo y demos: en un M4 de 16 GiB alcanza 50,33 tok/s y 87,8 ms de TTFT, adecuado para entornos de desarrollo locales o demos en portatil sin GPU dedicada.
- Multi-tenant ligero en una sola GPU: el IPC CUDA con VRAM compartida permite atender varios workers concurrentes en una L4 de 24 GiB (4,89 GiB totales para dos workers), util para aislar sesiones o clientes sin duplicar pesos.
- Procesamiento por lotes de texto con contexto largo: la ventana de 32K con cache KV Q8_0 permite resumir, clasificar o extraer informacion de documentos extensos en pipelines offline.
- Backend de agentes y automatizacion: al exponer una API compatible con OpenAI, se integra directamente en frameworks de orquestacion de agentes y herramientas que ya hablan ese protocolo.
- Evaluacion comparativa de runtimes: sirve como referencia para medir latencia y throughput frente a vLLM, SGLang o llama.cpp en el mismo hardware, segun los benchmarks publicados por el autor.

## Benchmarks y rendimiento

Resultados publicados por el autor en NVIDIA L4 (24 GiB, sm_89), suite de 6 prompts con `temperature=0.0` y 3.072 tokens generados:

| Motor (Qwen3-4B-Instruct-2507, NVIDIA L4) | Arranque | TTFT (corto) | Decodificacion c1 (tok/s) | prefill_512 | prefill_2048 | VRAM pico |
|---|---:|---:|---:|---:|---:|---:|
| runbare (Q4M3 + EAGLE-3) | 1,1 s | 25,2 ms | 123,98 (pico 155,5) | 6.800,6 | 7.253,2 (bruto 8.234) | 3,65 GiB |
| runbare (Q4M3, sin EAGLE) | 1,0 s | 19,2 ms | 81,88 | 7.150,0 | 7.005,5 | 3,44 GiB |
| SGLang 0.5.23 (FP8) | 236,2 s | 9.498,5 ms | 44,86 | 6.589,7 | 6.795,9 | 20,66 GiB |
| vLLM 0.34.0 (FP8) | 228,2 s | 40,8 ms | 52,72 | 5.604,0 | 4.723,4 | 18,39 GiB |
| llama-server (Q8_0 -fa on) | 3,0 s | 28,3 ms | 51,51 | 3.471,2 | 4.602,2 | 4,85 GiB |

Resultados en Apple M4 Mac mini (16 GiB):

| Motor (Qwen3-4B-Instruct-2507, Apple M4 16 GB) | Arranque en caliente | TTFT (corto) | Decodificacion c1 (tok/s) | prefill_512 | prefill_2048 |
|---|---:|---:|---:|---:|---:|
| runbare (Q4M3 + EAGLE-3) | 1,6 s | 87,8 ms | 50,33 | 246,7 | 250,9 |
| Mirai uzu v0.7.5 (4-bit) | 98,2 s* | 558,6 ms | 29,23 | 165,0 | 190,5 |
| Apple MLX (4-bit) | 10,9 s | 108,1 ms | 22,84 | 159,4 | 204,0 |
| runbare (Q8M3 + EAGLE-3 lossless) | 1,6 s | 91,6 ms | 16,20 | 160,5 | 170,2 |
| llama-server (Q8_0 -fa on) | 22,2 s | 205,6 ms | 8,64 | 81,3 | 100,0 |

\*Incluye la descarga inicial del modelo.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible; los datos anteriores son de rendimiento del runtime.

## Requisitos de hardware

- VRAM estimada: 3,44 GiB sin EAGLE-3 y 3,65 GiB con EAGLE-3 en NVIDIA L4 (Q4M3 + Q8Head); 4,89 GiB totales para dos workers concurrentes con VRAM compartida.
- GPU recomendadas: NVIDIA Ada sm_89 (L4 validada); requiere soporte de FP8 y `mma.sync` para el prefill optimizado.
- Apple Silicon: Apple M3 (58-103 tok/s) y M4 Mac mini de 16 GiB validados; kernel ARM64 EL1h nativo.
- Cabe en GPU de consumo: si, con 3,44-3,65 GiB de VRAM es viable en GPUs consumer con al menos 4 GiB libres, aunque la validacion publicada es sobre L4 y Apple Silicon.
- Opciones de despliegue: runtime runbare (`bare` / `bared`) con daemon de servicio, endpoint compatible con OpenAI en `http://127.0.0.1:8080` y arranque scale-to-zero. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI para este empaquetado concreto (aunque los benchmarks comparan contra ellos con el modelo base).
- Latencia y throughput: TTFT de 25,2 ms (L4) y 87,8 ms (M4); decodificacion de 123,98 tok/s (L4) y 50,33 tok/s (M4); prefill de 6.800-7.253 tok/s en L4 y 246-251 tok/s en M4; arranque de 1,1 s (L4) y 1,6 s (M4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/despliegue | Notas |
|---|---|---|---|---|---|
| runbare-qwen3-4b | 4.022 M | 32K | Apache 2.0 | Runtime runbare bare-metal (CUDA Ada, Apple Silicon) | Paquete optimizado con EAGLE-3 y Q4M3 |
| Qwen3-4B-Instruct-2507 (base) | 4.022 M | 32K (heredado) | Apache 2.0 | safetensors, vLLM, SGLang, llama.cpp | Modelo original sin empaquetado |
| llama-server Q8_0 (mismo base) | 4.022 M | 32K | Apache 2.0 | llama.cpp GGUF | 51,51 tok/s en L4, 4,85 GiB VRAM |
| vLLM 0.34.0 FP8 (mismo base) | 4.022 M | 32K | Apache 2.0 | vLLM | 52,72 tok/s en L4, 18,39 GiB VRAM |

La comparativa se limita al mismo modelo base ejecutado con distintos runtimes, ya que no se dispone de datos de otros modelos de 4B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo nuevo: todas las capacidades linguisticas y de razonamiento son las de Qwen3-4B-Instruct-2507; el valor anadido es el runtime y la cuantizacion.
- La cuantizacion Q4M3 puede introducir degradacion de calidad frente a FP16/FP8; la variante Q8M3 en Apple Silicon es la opcion "lossless" pero reduce el throughput a 16,20 tok/s.
- Los benchmarks publicados son del autor del paquete y miden rendimiento del runtime, no calidad del modelo; no hay evaluaciones independientes ni resultados en MMLU, HumanEval o GSM8K en la informacion disponible.
- El hardware validado es limitado (NVIDIA L4 sm_89 y Apple M3/M4); el soporte en otras GPUs (Ampere, Hopper, consumer RTX) no esta documentado.
- El formato de pesos es propietario del runtime runbare, lo que dificulta migrar a otros motores de inferencia sin volver al modelo base.
- Idioma: los idiomas soportados no estan declarados en la ficha; conviene verificar el comportamiento multilingue del modelo base antes de usarlo en produccion en castellano.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; son los inherentes al modelo base Qwen3-4B-Instruct-2507.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del runtime runbare y del cabezal EAGLE-3 por separado.
- El repo tiene 9,7 GB y solo 191 descargas y 0 likes, lo que indica un proyecto joven con poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tlpinney/runbare-qwen3-4b
- Repositorio del runtime runbare: https://github.com/tlpinney/runbare
- Modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Cabezal EAGLE-3 para Qwen3-4B-Instruct-2507: https://huggingface.co/taobao-mnn/Qwen3-4B-Instruct-2507-Eagle3
- Script de instalacion: https://raw.githubusercontent.com/tlpinney/runbare/main/site/install.sh
