# Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix-BFP4

## Resumen

Nanbeige4.3-33B-Tenstorrent-Tensix-BFP4 es una version cuantizada del modelo Nanbeige4.3-33B preparada por Xylolabs para ejecutarse en acceleradores NPU de Tenstorrent (Tensix, arquitecturas Wormhole y Blackhole). El paquete no esta pensado para transformers convencionales: distribuye los pesos como tiles Tensix empaquetados en la carpeta `bfp4-packed/`, con atencion y MLP en formato bloc-floating-point `bfloat4_b` y el resto en `bf16`, y se ejecuta mediante el stack `tensix-runner`, `tensix-kernels` y `tt-metal`/`ttnn`.

El problema que resuelve es la falta de pesos de LLM de 33B optimizados para hardware Tenstorrent, un ecosistema emergente que compite con GPUs en eficiencia energetica. Los datos del autor muestran 22,62 tok/s de decodificacion en un chip Blackhole con 91,1 W, 37,48 tok/s en dos chips y 46,05 tok/s en cuatro, manteniendo una fidelidad de KL de 0,0702 respecto al modelo en BF16. Es relevante para equipos que evaluan despliegue de LLM en silicio Tenstorrent o que investigan cuantizacion bloc-floating-point en NPUs.

El modelo base Nanbeige4.3-33B es de Nanbeige y soporta ingles y chino. La licencia del paquete y del modelo base es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia LLaMA segun los tags del repo); pesos empaquetados como tiles Tensix |
| Parametros totales | 33B (segun nombre y modelo base `Nanbeige/Nanbeige4.3-33B`; recuento sin verificar) |
| Parametros activos | No es MoE segun la informacion disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP4 (bloc-floating-point): atencion y MLP en `bfloat4_b`; resto en `bf16` |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` en el repo; pesos empaquetados como tiles Tensix en `bfp4-packed/` (no GGUF estandar) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer causal Nanbeige 4.3-33B y no se ha reentrenado: Xylolabs ha aplicado cuantizacion GPTQ a los tensores de atencion y de las capas MLP a formato de coma flotante por bloques `bfloat4_b`, manteniendo el resto de componentes (embeddings, normalizaciones, cabezas) en `bf16`. Los pesos resultantes se empaquetan en tiles nativos de Tensix para ejecutarse directamente sobre el stack `tt-metal`/`ttnn` y `tt-forge`, con kernels compilados que se pueden rastrear (`--trace`) para acelerar la decodificacion.

La fidelidad de la cuantizacion se documenta como KL media de 0,0702 frente al modelo en BF16, medida sobre 16.220 posiciones de WikiText-2 (test) y Wikipedia en coreano. En Blackhole p300c (limite de 180 W) los trazados en greedy coinciden con el modelo en transformers en 30-31 de 32 tokens segun configuracion (1, 2 o 4 chips) y el PCC por capa es mayor o igual a 0,999987. No se detallan en la informacion disponible los datos de preentrenamiento del modelo base (numero de tokens, composicion, RLHF/DPO).

## Capacidades

- Generacion de texto autoregresiva en ingles y chino.
- Razonamiento de proposito general y respuesta a preguntas (capacidad heredada del modelo base; no se detallan benchmarks).
- Ejecucion en NPUs Tenstorrent Wormhole y Blackhole mediante `tensix-runner`.
- Decodificacion trazada (traced decode) con kernels precompilados para reducir latencia; MTP desactivado en las mediciones publicadas.
- Soporte de paralelismo tensorial por chips: 1, 2 y 4 chips (TP1/TP2/TP4).
- Desempaquetado a BF16 con `tensix-bfp-gptq` para reutilizar los pesos en otros entornos.
- Integracion con la interfaz `oTensix` bajo el nombre corto `nanbeige4.3:33b`.
- No consta soporte de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Inferencia en NPUs Tenstorrent: despliegue de un LLM de 33B sobre Wormhole o Blackhole sin depender de GPUs NVIDIA, aprovechando la eficiencia energetica mostrada (91,1 W en un chip).
- Servicios de generacion de texto bilingue en chino e ingles: el modelo cubre ambos idiomas de forma nativa, adecuado para asistencia con usuarios de Asia Oriental.
- Prototipado en TT-QuietBox 2: con cuatro chips se alcanzan 46,05 tok/s de decodificacion, util para demos interactivas o generacion de documentos largos en entornos de estacion de trabajo.
- Investigacion en cuantizacion BFP4: el paquete expone KL media frente a BF16 y trayectorias de capa, sirviendo como banco de pruebas para estudiar el impacto de `bfloat4_b` en atencion y MLP.
- Validacion de stack `tt-metal`/`tt-forge`: las trazas y los kernels compilados permiten medir rendimiento de compiladores y de ejecucion en silicio Tensix.
- Entrenamiento/reutilizacion del peso base: al poder desempacar a BF16 con `tensix-bfp-gptq`, los pesos cuantizados pueden servir como variante ligera para evaluaciones en GPUs u otros aceleradores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente publica mediciones de runtime y fidelidad de cuantizacion:

| Configuracion | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Blackhole p300c, `bfp4-packed/` | 1 | 711,76 | 22,62 | 21,18 | 22,92 | 91,1 | 3,976 |
| Blackhole p300c, `bfp4-packed/` | 2 | 702,24 | 37,48 | 34,59 | 38,51 | 167,5 | 4,350 |
| Blackhole p300c, `bfp4-packed/` | 4 | 627,00 | 46,05 | 42,48 | 48,29 | 285,8 | 5,918 |

Mediciones con batch 1, decodificacion trazada simple (MTP off), `tensix-runner` del 15-16 de diciembre de 2026 y `tensix-kernels` del 14 de diciembre de 2026 sobre TT-NN 0.83.0. Fidelidad: KL media 0,0702 frente a BF16 sobre 16.220 posiciones.

## Requisitos de hardware

- NPU Tenstorrent Tensix: Wormhole y Blackhole (probado en Blackhole p300c con limite de 180 W; TT-QuietBox 2 con 1, 2 y 4 chips).
- Tamano del paquete: 22,1 GB en `bfp4-packed/`; el repositorio completo ocupa 22,1 GB.
- No apto para GPUs NVIDIA/AMD ni consumo en `llama.cpp`, Ollama o vLLM: los pesos son tiles Tensix empaquetados, no GGUF ni safetensors estandar de transformers.
- Opciones de despliegue: `tensix-runner` (v0.4.0 de `tensix-kernels` referenciada), `tensix-kernels`, `tt-metal`/`ttnn` 0.83.0, `tt-forge` y `oTensix` (nombre corto `nanbeige4.3:33b`).
- Latencia y throughput de referencia: 22,62 tok/s en 1 chip, 37,48 tok/s en 2, 46,05 tok/s en 4; prefill pp512 de 711,76 tok/s en 1 chip. No hay datos publicados de latencia por peticion.
- La primera ejecucion compila los kernels y tarda mas que las siguientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Nanbeige4.3-33B-Tenstorrent-Tensix-BFP4 | 33B | No disponible | BFP4 (`bfloat4_b`) + BF16 | Apache 2.0 | NPUs Tenstorrent Wormhole/Blackhole |
| Nanbeige/Nanbeige4.3-33B | 33B | No disponible | BF16 original | Apache 2.0 | GPU/CPU via transformers |
| Otros modelos 33B en GGUF (p. ej. Q4_K_M de la familia LLaMA) | 33B | No disponible | Q4_K_M / Q5_K_M | Segun modelo base | GPU consumer, CPU, Ollama |

La comparativa relevante es la del propio paquete frente al modelo base: el mismo numero de parametros y la misma licencia Apache 2.0, pero orientado a NPUs Tenstorrent en lugar de GPUs y con cuantizacion BFP4. No hay en la informacion disponible modelos comparables publicados con cuantizacion BFP4 para Tensix.

## Limitaciones y advertencias

- Requiere hardware Tenstorrent Tensix; no se puede cargar directamente en transformers, vLLM ni llama.cpp sin desempaquetar los tiles a BF16.
- La cuantizacion introduce perdida frente al BF16: KL media de 0,0702 en la muestra evaluada, por lo que no se garantiza equivalencia exacta en tareas sensibles.
- Solo ingles y chino; el castellano no esta entre los idiomas declarados.
- No se documentan longitud de contexto, datos de entrenamiento, sesgos ni alineamiento del modelo base.
- El primer arranque dispara compilacion de kernels (`ttnn`/`tt-forge`) y puede tardar; las mediciones son con MTP desactivado y batch 1, por lo que el rendimiento en produccion con batches mayores puede diferir.
- Proyecto comunitario independiente, no afiliado a Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Apache 2.0 permite uso comercial, pero cualquier modificacion debe documentarse en `NOTICE` y mantenerse la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Model Zoo (guia de ejecucion): https://modelzoo.xylolabs.com/m/nanbeige4.3-33b-tenstorrent-tensix/
- `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- `oTensix`: https://github.com/XylolabsInc/oTensix
- `BENCHMARKS.md`: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
