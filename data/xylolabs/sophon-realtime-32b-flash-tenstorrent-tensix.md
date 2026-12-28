# Xylolabs/Sophon-Realtime-32B-Flash-Tenstorrent-Tensix

## Resumen

Sophon-Realtime-32B-Flash-Tenstorrent-Tensix es una cuantizacion de los pesos BF16 del modelo adventists-ai/Sophon-Realtime-32B-Flash-BF16, empaquetada especificamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El trabajo lo publica Xylolabs, que convierte los pesos a un formato propio de block floating point (BFP4d) con tiles Tensix empaquetados en la carpeta `bfp4d-packed/`. No es un modelo nuevo, sino una distribucion de inferencia optimizada para hardware que no es GPU.

El modelo base tiene 32.000 millones de parametros y esta orientado a generacion de texto en tiempo real (`base_model_relation: quantized`). La cuantizacion aplica `bfloat4_b` a las capas gate/up del MLP en capas intermedias, `bfloat8_b` a las down projections, capas de borde y atencion, y mantiene `bf16` en el resto. Segun la model card, la perdida media en KL frente al BF16 es de 0,02240 y el top-1 se mantiene en el 94,82 %, unas cifras razonables para una cuantizacion de 4 bits en esas capas.

Su relevancia reside en el despliegue alternativo a GPU: con 28,159 GB empaquetados, un contexto de 32K exige 8,6 GB de cache adicional y suma 36,7 GB, por lo que necesita al menos dos chips Blackhole (32 GB cada uno), mientras que con 4.096 tokens cabe en un solo chip. El proyecto es comunitario y no esta afiliado a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer derivado del modelo base Sophon-Realtime-32B-Flash-BF16; no se detalla en la model card) |
| Parametros totales | 32B (segun nomenclatura del modelo base y del repo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (referenciado por el requisito de cache de 8,6 GB para un contexto de 32K); contexto maximo del modelo base: no disponible |
| Tipos de cuantizacion | Block floating point BFP4d empaquetado: `bfloat4_b` en MLP gate/up de capas intermedias, `bfloat8_b` en down, capas de borde y atencion, `bf16` en el resto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (coincide con la del modelo base; modificaciones en `NOTICE`) |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4d-packed/`), con opcion de desempaquetado a BF16 |
| Tamano del repo | 28,2 GB (carpeta empaquetada: 28,159 GB) |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole), stack tt-metal/tt-nn |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La model card no documenta el preentrenamiento ni la arquitectura interna del modelo base: es una publicacion de cuantizacion y portabilidad. Lo que si se detalla es el esquema de cuantizacion: BFP4d, un formato de block floating point que comparte exponente por bloque, aplicado selectivamente. Las matrices gate y up de las capas MLP intermedias usan `bfloat4_b` (4 bits), mientras que las down projections, las capas de borde y los bloques de atencion conservan `bfloat8_b` (8 bits), y el resto permanece en `bf16`. El resultado se empaqueta como tiles Tensix compatibles con tt-metal y tt-nn, lo que permite que el runtime ejecute la inferencia sin reordenar los pesos en tiempo de carga.

La calibracion se refleja en las metricas publicadas: KL medio de 0,02240 frente al BF16 y 94,82 % de top-1. La verificacion de correccion indica que la decodificacion greedy de 32 tokens coincide 32/32 con transformers y que la PCC por capa es >= 0,999976 en configuraciones de 1, 2 y 4 chips. El proyecto incluye utilidades para desempaquetar los tiles a BF16 (`python -m tensix_bfp.packed unpack`) y documenta que la primera ejecucion compila los kernels, con una latencia inicial mayor.

## Capacidades

- Generacion de texto autoregresiva con ventana de 32K tokens.
- Decodificacion de baja latencia orientada a escenarios "realtime" segun el nombre del modelo base; no se publican detalles de mecanismos de decodificacion especulativa (la model card indica "MTP off" en las mediciones, es decir, sin multi-token prediction).
- Inferencia en NPU Tenstorrent: prefill y decode trazados sobre tt-metal/tt-nn.
- Soporte de cuantizacion de 4/8 bits con perdida medida frente al BF16.
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponibles en la informacion proporcionada (dependen del modelo base, no documentado aqui).
- Capacidades multilingues: no disponibles.
- Vision, audio o modo de razonamiento explicito: no disponibles.

## Casos de uso

- Servicio de chat en tiempo real sobre una TT-QuietBox 2 de cuatro chips: con 4 chips se alcanzan 39,28 tok/s sostenidos y 2.203,63 tok/s de prefill, suficiente para atender un flujo de conversacion con un solo usuario por instancia y contexto corto.
- Razonamiento de contexto largo en entornos academicos o de investigacion: los 32K de ventana permiten resumir documentos extensos, siempre que se disponga de dos chips Blackhole para alojar los 8,6 GB de cache.
- Evaluacion comparativa de formatos de cuantizacion: el repo incluye las metricas KL y top-1 frente a BF16, lo que lo convierte en un caso de estudio reproducible para investigar block floating point en hardware no GPU.
- Portabilidad de modelos a hardware alternativo: util para equipos que quieran ejecutar un modelo de 32B sin depender de NVIDIA o AMD, usando el runtime `tensix-runner` y los `tensix-kernels`.
- Prototipado de asistentes con presupuesto energetico restringido: las mediciones publican 5,086 J/token con un chip y 88,9 W, datos utiles para dimensionar costes en despliegues donde la eficiencia energetica importa.
- Integracion en pipelines internos de generacion de texto en un clúster Tenstorrent: mediante `hf download` de la carpeta `bfp4d-packed/` y ejecucion con `tensix-runner`, sin necesidad de GPU ni de infraestructura CUDA.

## Benchmarks y rendimiento

Metricas de calidad de cuantizacion (frente al modelo BF16):

| Carpeta | Formatos | Tamano (GB) | KL medio a BF16 | Top-1 (%) |
|---|---|---:|---:|---:|
| Xylolabs BFP4d (`bfp4d-packed/`) | MLP gate/up `bfloat4_b`; down, bordes y atencion `bfloat8_b`; resto `bf16` | 28,159 | 0,02240 | 94,82 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c a 180 W, batch 1, decodificacion trazada, MTP desactivado):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4d-packed/` | 1 | 950,66 | 17,31 | 16,28 | 17,47 | 88,9 | 5,086 |
| `bfp4d-packed/` | 2 | 1.636,42 | 28,94 | 26,67 | 29,94 | 165,9 | 5,542 |
| `bfp4d-packed/` | 4 | 2.203,63 | 37,65 | 34,77 | 39,28 | 280,6 | 7,144 |

Nota: las mediciones se tomaron con fuente de `tensix-runner` del 15 al 17 de diciembre de 2026, fuente de `tensix-kernels` del 14 de diciembre de 2026 y TT-NN 0.83.0. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM de NPU: 28,159 GB en pesos empaquetados; con cache de contexto de 32K se anaden 8,6 GB (36,7 GB totales), por lo que se necesitan al menos dos chips Blackhole.
- Con 4.096 tokens de contexto cabe en un solo chip Blackhole.
- No cabe en GPU consumer ni es ejecutable en CUDA: el formato de pesos son tiles Tensix empaquetados, no safetensors estandar.
- Hardware objetivo: Tenstorrent Wormhole y Blackhole; plataforma de referencia TT-QuietBox 2 con Blackhole p300c (limite de placa de 180 W).
- Despliegue: `tensix-runner` (repositorio XylolabsInc/tensix-runner) con `tensix-kernels` (rama v0.4.0); la primera ejecucion compila los kernels y tarda mas.
- Latencia y throughput: prefill de 950,66 a 2.203,63 tok/s segun el numero de chips; decode sostenido de 17,47 a 39,28 tok/s; consumo de 5,086 a 7,144 J/token.
- Opciones de vLLM, llama.cpp, Ollama o TGI: no disponibles para este formato empaquetado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Observaciones |
|---|---:|---|---|---|---|
| Sophon-Realtime-32B-Flash-Tenstorrent-Tensix | 32B | 32K (requiere 2 chips) | BFP4d empaquetado, NPU Tensix | Apache 2.0 | Port comunitario de Xylolabs; KL 0,02240 y top-1 94,82 % frente a BF16 |
| adventists-ai/Sophon-Realtime-32B-Flash-BF16 | 32B | no disponible | BF16 (safetensors) | no disponible | Modelo base, sin cuantizar ni empaquetar para Tensix |
| Alternativas de 32B en cuantizacion 4 bits para GPU (por ejemplo, variantes GPTQ/AWQ de modelos de 32B) | 32B | variable segun el modelo base | GGUF/GPTQ/AWQ, CUDA | segun modelo | No hay datos de comparacion publicados en la informacion disponible |
| Modelos comparables en NPU Tensix | no disponible | no disponible | no disponible | no disponible | No se han encontrado referencias en la documentacion del repo |

## Limitaciones y advertencias

- Es una cuantizacion: la calidad se degrada respecto al BF16, con un KL medio de 0,02240 y un 5,18 % de perdida de top-1.
- Solo ejecuta en NPU Tenstorrent (Wormhole/Blackhole) con el stack tt-metal/tt-nn; no es directamente usable en GPU, CPU ni en runtimes estandar como vLLM, llama.cpp u Ollama.
- Con contexto de 32K necesita al menos dos chips Blackhole; la memoria de un solo chip (32 GB) no basta.
- La primera ejecucion compila kernels, lo que implica una latencia inicial significativa.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en la informacion disponible.
- Idiomas soportados no especificados; no hay garantia de rendimiento multilingue fuera del idioma de entrenamiento del modelo base.
- El repo no tiene descargas ni likes (0/0), lo que sugiere una publicacion reciente y con validacion comunitaria limitada.
- No se han publicado benchmarks de tareas estandar (MMLU, HumanEval, GSM8K), solo metricas de fidelidad de la cuantizacion y rendimiento en hardware.
- Requisitos de licencia: Apache 2.0 permite uso comercial, pero conviene verificar el `NOTICE` con las modificaciones declaradas y la licencia del modelo base, que no aparece en la informacion proporcionada.
- Proyecto comunitario no afiliado a Tenstorrent Inc.; no hay soporte oficial del fabricante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash-BF16
- Guia de ejecucion del model zoo: https://modelzoo.xylolabs.com/m/sophon-realtime-32b-flash-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-kernels (rama v0.4.0): https://github.com/XylolabsInc/tensix-kernels
- Benchmark completo (BENCHMARKS.md): en el propio repositorio de Hugging Face del modelo.
