# Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix-BFP4

## Resumen

Mistral-7B-v0.3-Tenstorrent-Tensix-BFP4 es una version cuantizada de Mistral-7B-v0.3, el modelo de lenguaje de 7.240 millones de parametros de Mistral AI, adaptada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). La cuantizacion emplea formatos de bloque en coma flotante propios del hardware Tensix (`bfloat4_b` y `bfloat8_b`), almacenados como tiles nativos del acelerador en lugar de tensores convencionales.

El modelo resuelve el problema de ejecutar un LLM de 7.000 millones de parametros en hardware de inferencia no-GPU con memoria limitada: el paquete `bfp4-packed` ocupa 4,466 GB empaquetado frente a los aproximadamente 14,5 GB de los pesos BF16 originales, con una divergencia KL media de 0,01882 respecto a BF16. La variante `bfp8-packed` ocupa 7,956 GB con KL de 0,00040.

Es relevante para desarrolladores que trabajan con el stack `tt-metal`/`ttnn`/`tt-forge` de Tenstorrent y necesitan un modelo abierto con licencia Apache 2.0, contexto de 32.768 tokens y pesos ya empaquetados en el formato de tile del hardware, evitando la conversion manual. El repositorio tiene 96 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-v0.3), cuantizado a tiles Tensix `bfloat4_b`/`bfloat8_b` |
| Parametros totales | 7.240 millones (modelo base Mistral-7B-v0.3) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base) |
| Tipos de cuantizacion | `bfloat4_b` (atencion y MLP en 4 bits de bloque, resto BF16) y `bfloat8_b` (atencion y MLP en 8 bits de bloque, resto BF16) |
| Idiomas soportados | No disponible en la informacion proporcionada (el calculo de KL cubre 8.184 posiciones en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |
| Tamano del repo | 11,9 GB |
| Tamano empaquetado | 4,466 GB (`bfp4-packed`), 7,956 GB (`bfp8-packed`) |
| Modelo base | mistralai/Mistral-7B-v0.3 |
| Libreria declarada | transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral-7B-v0.3: un transformer decoder-only denso con atencion por ventana deslizante y atencion completa, 32 capas, dimension de modelo 4.096 y vocabulario de 32.768 tokens. Xylolabs no reentrena el modelo; aplica cuantizacion post-entrenamiento con su pipeline `tensix-bfp-gptq`, que convierte los tensores de atencion y MLP a formatos de bloque en coma flotante (`bfloat4_b`, `bfloat8_b`) y los empaqueta como tiles Tensix. El resto de tensores (embeddings, normalizaciones, cabezas) permanece en BF16.

La innovacion tecnica principal es el formato block-floating-point nativo de Tensix: en lugar de escalas por canal o grupo como en GPTQ/AWQ, cada bloque comparte un exponente y almacena mantisas de 4 u 8 bits, lo que encaja directamente con las unidades de matriz del acelerador. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el proceso de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas (el modelo base Mistral-7B-v0.3 es multilingue; no se detalla la lista de idiomas soportados).
- Razonamiento y respuesta a preguntas de proposito general, heredados del modelo base.
- Generacion de codigo y matematicas basicas, segun las capacidades de Mistral-7B-v0.3.
- Decodificacion greedy verificada: coincide con Transformers en 32/32 filas segun la model card.
- Soporte de decodificacion trazada (traced decode) en `tensix-runner`, con MTP desactivado en las mediciones publicadas.
- Soporte de tensor parallelism (TP2 y TP4) en Blackhole `p300c`.
- No se documenta tool calling, function calling, modo thinking, vision ni audio en la informacion proporcionada.
- No se documenta soporte de agentes ni razonamiento multi-paso especifico.

## Casos de uso

- Inferencia en aceleradores Tenstorrent Blackhole: el modelo se carga directamente con `tensix-runner` sobre TT-QuietBox 2 (p300c), alcanzando 80,51 tok/s en `tg128 d=0` con un chip en bfp4, lo que permite desplegar un LLM de 7B en hardware no-GPU con 86,4 W de consumo.
- Despliegue con restricciones de memoria: el paquete `bfp4-packed` de 4,466 GB cabe en la memoria de un unico chip Tensix, frente a los 14,5 GB de BF16, habilitando inferencia en dispositivos con presupuesto de memoria reducido.
- Procesamiento de documentos largos: con 32.768 tokens de contexto (heredados del base), el modelo puede resumir o extraer informacion de contratos, informes o articulos que no caben en ventanas de 4K u 8K.
- Generacion de codigo asistida en entornos de desarrollo integrados sobre hardware Tenstorrent: el modelo base tiene capacidad de codigo; las mediciones de pp512 (4.008 tok/s en un chip bfp4) permiten prellenar prompts largos con baja latencia.
- Evaluacion comparativa de cuantizacion: los datos de KL (0,01882 para bfp4, 0,00040 para bfp8) permiten a investigadores medir el impacto de la cuantizacion de bloque en tareas de texto en ingles y coreano.
- Servicio de chat de baja concurrencia en borde: con 89,21 tok/s sostenidos en un chip bfp4 y 0,969 J/tok, es adecuado para asistentes conversacionales en entornos con presupuesto energetico ajustado.
- Escalado horizontal con TP2/TP4: en cuatro chips bfp4 se alcanzan 8.946,90 tok/s en pp512 y 134,58 tok/s sostenidos, util para servir varios usuarios concurrentes en un nodo TT-QuietBox 2.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`, `tensix-runner ce67aea` 1c / `f80b900` 2c TP2 y 4c TP4, `--kernels 02d7470`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.008,45 | 80,51 | 70,43 | 89,21 | 86,4 | 0,969 |
| `bfp4-packed/` | 2 | 5.715,76 | 125,72 | 107,63 | 133,35 | 151,3 | 1,135 |
| `bfp4-packed/` | 4 | 8.946,90 | 125,83 | 111,72 | 134,58 | 227,7 | 1,692 |
| `bfp8-packed/` | 1 | 3.721,26 | 53,23 | 49,45 | 57,57 | 78,7 | 1,367 |

Calidad de cuantizacion (KL media respecto a BF16 sobre 8.184 posiciones de texto plano en ingles y coreano):

| Carpeta | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | Atencion y MLP `bfloat4_b`, resto BF16 | 4,466 | 0,01882 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`, resto BF16 | 7,956 | 0,00040 |

Precision numerica: las capas 0, 16 y 31 alcanzan PCC >= 0,999990; la decodificacion greedy coincide con Transformers en 32/32 filas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 4,466 GB para `bfp4-packed` y 7,956 GB para `bfp8-packed` (tamano empaquetado de pesos; el consumo total incluye buffers de KV cache y activaciones no detallados).
- GPU recomendadas: no aplica; el modelo esta empaquetado para aceleradores Tenstorrent Tensix (Blackhole `p300c` medido; Wormhole mencionado en las marcas registradas, sin mediciones).
- Cabe en consumer GPU: no disponible; los pesos estan en formato de tile Tensix y requieren `tensix-runner` o desempaquetado previo a BF16 con `tensix_bfp.packed unpack`.
- Opciones de despliegue: `tensix-runner` (repositorio XylolabsInc/tensix-runner, version `ce67aea` o posterior), con soporte de TP2 y TP4; `ttnn 0.83.0`; `tt-metal`/`tt-forge`.
- Latencia y throughput: ver tabla de benchmarks; en un chip bfp4 se obtienen 80,51 tok/s en `tg128 d=0` y 70,43 tok/s en `tg128 d=4096`; el consumo sostenido es de 86,4 W con 0,969 J/tok.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-v0.3-Tenstorrent-Tensix-BFP4 | 7.240 M | 32.768 | Tiles Tensix bfp4/bfp8 | Apache 2.0 | Hugging Face (96 descargas) |
| mistralai/Mistral-7B-v0.3 | 7.240 M | 32.768 | safetensors BF16 | Apache 2.0 | Hugging Face (modelo base) |
| Mistral-7B-v0.3 cuantizado GGUF (comunidad) | 7.240 M | 32.768 | GGUF Q4/Q8 | Apache 2.0 | Hugging Face |
| Mistral-7B-v0.3 AWQ/GPTQ (comunidad) | 7.240 M | 32.768 | safetensors 4 bits | Apache 2.0 | Hugging Face |

La diferencia clave frente a las alternativas es el formato de destino: las cuantizaciones GGUF, AWQ y GPTQ estan pensadas para CPU y GPU (llama.cpp, vLLM, TGI), mientras que esta version solo es directamente ejecutable en hardware Tenstorrent mediante `tensix-runner`. No se dispone de datos de rendimiento de las alternativas en la informacion proporcionada para comparar tok/s.

## Limitaciones y advertencias

- El modelo esta empaquetado en tiles Tensix; no es cargable directamente con `transformers`, vLLM, llama.cpp ni Ollama sin desempaquetar a BF16 mediante `tensix_bfp.packed unpack`, lo que anula la ventaja de tamano.
- La cuantizacion bfp4 introduce una divergencia KL de 0,01882 respecto a BF16, mayor que la de bfp8 (0,00040); para tareas sensibles a precision puede ser preferible bfp8.
- El calculo de KL cubre 8.184 posiciones en ingles y coreano; no hay evaluacion publicada en castellano ni en otros idiomas.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta version cuantizada.
- Riesgo de alucinacion inherente a Mistral-7B-v0.3, no mitigado por la cuantizacion.
- Las mediciones se realizaron con MTP desactivado y decodificacion trazada; el rendimiento con otras configuraciones puede variar.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero se debe citar mistralai/Mistral-7B-v0.3 y respetar el archivo `NOTICE` con los cambios.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
