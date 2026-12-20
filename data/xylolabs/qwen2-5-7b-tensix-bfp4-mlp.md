# Xylolabs/Qwen2.5-7B-Tensix-BFP4-MLP

## Resumen

Xylolabs/Qwen2.5-7B-Tensix-BFP4-MLP es una cuantizacion de los pesos de Qwen/Qwen2.5-7B empaquetados como tiles de Tensix (formato *block floating point*) para su ejecucion en NPUs de Tenstorrent (Wormhole y Blackhole). El modelo no es un entrenamiento nuevo: mantiene la arquitectura y las capacidades del Qwen2.5-7B original y solo cambia la representacion numerica de los pesos para aprovechar los formatos nativos de la unidad Tensix.

La variante BFP4 usa `bfloat4_b` en las capas MLP, `bfloat8_b` en la atencion y `bf16` en el resto, lo que reduce el paquete empaquetado a 6,269 GB frente a los 9,121 GB de la variante BFP8. La perdida de calidad medida como KL medio frente a BF16 es de 0,05152 (sobre 8.184 posiciones de WikiText-2 y Wikipedia en coreano), frente a 0,00133 en BFP8.

Es relevante porque demuestra una via de despliegue de un LLM de 7B en silicio no-GPU con metricas publicadas de throughput, potencia y energia por token en Blackhole (TT-QuietBox 2), lo que interesa a quien evalua alternativas de inferencia de bajo consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-7B), pesos empaquetados como tiles Tensix |
| Parametros totales | 7B (modelo base Qwen/Qwen2.5-7B); recuento exacto no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (`bfloat4_b` en MLP, `bfloat8_b` en atencion, `bf16` en el resto) y BFP8 (`bfloat8_b` en atencion y MLP, `bf16` en el resto) |
| Idiomas soportados | Ingles (segun la model card); el modelo base Qwen2.5-7B soporta mas idiomas, no detallados aqui |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`, `bfp8-packed/`), con utilidad de desempaquetado a BF16; safetensors como formato del repo |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen2.5-7B original (transformer decoder-only con atencion por grupos de consultas y MLP con activacion SwiGLU), sin cambios estructurales. Lo que aporta esta publicacion es la cuantizacion post-entrenamiento a formatos de bloque propietarios de Tensix: `bfloat4_b` y `bfloat8_b`, que agrupan valores en bloques con un exponente compartido. El proceso se implementa en el repositorio `tensix-bfp-gptq`, que tambien permite desempaquetar los tiles a BF16.

No se documentan en la informacion disponible datos de entrenamiento adicional, numero de tokens, composicion del dataset ni fases de RLHF/DPO: el modelo hereda el entrenamiento del Qwen2.5-7B base. La innovacion tecnica destacable es el empaquetado nativo para TT-NN y la verificacion de fidelidad: la decodificacion greedy de 32 tokens coincide con `transformers` (32/32 en 1 chip y TP4, 31+1/32 en TP2) con un PCC minimo por capa de 0,999806.

## Capacidades

- Generacion de texto en ingles, con las capacidades heredadas de Qwen2.5-7B.
- Razonamiento, codigo y matematicas (capacidades del modelo base; no se publican benchmarks especificos de esta cuantizacion).
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso en la informacion disponible.
- Capacidades multilingues: la model card declara solo `en`; el base Qwen2.5-7B es multilingue, pero esta ficha no detalla el conjunto de idiomas.
- No se documentan modos especiales (thinking, vision, audio) en la informacion disponible.
- Ejecucion especifica en NPUs Tenstorrent Wormhole y Blackhole mediante `tensix-runner` y kernels TT-NN.

## Casos de uso

- Inferencia de bajo consumo en Blackhole: con `bfp4-packed/` en 1 chip se obtienen 57,82 tok/s en decode tg128 con 70,3 W y 1,206 J/token; adecuado para despliegues donde la eficiencia energetica pesa mas que el throughput bruto.
- Servicio escalado en TT-QuietBox 2: con 4 chips en TP4 el prefill pp512 alcanza 9.194,18 tok/s y el decode tg128 98,56 tok/s, util para cargas de generacion con contexto medio en un nodo de 4 chips.
- Prototipado en hardware Tenstorrent: permite validar pipelines TT-NN/TT-Forge con un modelo de 7B real antes de pasar a modelos mayores, gracias a la coincidencia greedy con `transformers`.
- Evaluacion de cuantizacion BFP: comparar BFP4 (KL 0,05152) frente a BFP8 (KL 0,00133) sobre WikiText-2 y Wikipedia en coreano para decidir el compromiso calidad/memoria en produccion.
- Investigacion en formatos de bloque: usar `tensix-bfp-gptq` para desempaquetar a BF16 y estudiar el efecto de `bfloat4_b` en capas MLP frente a atencion.
- Despliegue en entornos sin GPU: alternativa a GPU para inferencia de texto en ingles cuando se dispone de Wormhole o Blackhole y se quiere evitar el consumo de una RTX/A100.

## Benchmarks y rendimiento

Calidad (KL medio frente a BF16 sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano):

| Variante | Formato | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---:|---:|
| BFP4 | MLP `bfloat4_b`, atencion `bfloat8_b`, resto `bf16` | 6,269 | 0,05152 |
| BFP8 | Atencion y MLP `bfloat8_b`, resto `bf16` | 9,121 | 0,00133 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de placa de 180 W, batch 1, decode trazado sin MTP, TT-NN 0.83.0):

| Variante | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.296,26 | 57,82 | 53,67 | 58,27 | 70,3 | 1,206 |
| `bfp4-packed/` | 2 | 6.756,73 | 77,41 | 71,04 | 79,36 | 120,3 | 1,516 |
| `bfp4-packed/` | 4 | 9.194,18 | 98,56 | 87,61 | 100,76 | 214,7 | 2,131 |
| `bfp8-packed/` | 1 | 3.811,71 | 43,33 | 41,24 | 44,02 | 74,2 | 1,686 |
| `bfp8-packed/` | 2 | 6.195,61 | 59,71 | 57,11 | 64,23 | 133,3 | 2,076 |
| `bfp8-packed/` | 4 | 7.443,09 | 86,39 | 76,51 | 89,24 | 229,8 | 2,575 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo esta pensado para NPUs Tensix, no para GPU. El paquete empaquetado ocupa 6,269 GB (BFP4) o 9,121 GB (BFP8) en disco.
- GPU recomendadas: no disponible; el despliegue documentado es en Tenstorrent Wormhole y Blackhole (Blackhole p300c con limite de 180 W por placa).
- Cabe en consumer GPU: no disponible; no se documenta ejecucion en GPU consumer. La ejecucion en GPU requeriria desempaquetar a BF16 con `tensix-bfp-gptq`.
- Opciones de despliegue: `tensix-runner` (repositorio XylolabsInc/tensix-runner) con kernels TT-NN, y TT-Forge/TT-Metal como stack asociado. No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de Blackhole; en 1 chip BFP4, 57,82 tok/s en tg128 y 4.296,26 tok/s en pp512; con 4 chips, 98,56 tok/s y 9.194,18 tok/s respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Tensix-BFP4-MLP | 7B | No disponible | BFP4/BFP8 Tensix | Apache 2.0 | Tenstorrent Wormhole/Blackhole |
| Qwen/Qwen2.5-7B (base) | 7B | No disponible en esta ficha | BF16 | Apache 2.0 | GPU/CPU |
| Xylolabs/Qwen2.5-7B-Tensix (BFP8) | 7B | No disponible | BFP8 Tensix | Apache 2.0 | Tenstorrent Wormhole/Blackhole |

No se dispone de datos de benchmarks comparativos frente a otras cuantizaciones (GPTQ, AWQ, GGUF) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una perdida medible de calidad: KL medio de 0,05152 frente a BF16, unas 38 veces mayor que la variante BFP8 (0,00133). Para tareas sensibles a la precision conviene usar BFP8.
- La model card declara solo ingles (`en`); no se garantiza el comportamiento multilingue del base Qwen2.5-7B en esta version empaquetada.
- El modelo esta acoplado al stack Tenstorrent (TT-NN, `tensix-runner`, kernels especificos); no es un checkpoint portable a GPU o CPU sin desempaquetar.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No se documentan sesgos especificos, tasas de alucinacion ni limites de contexto en la informacion disponible; deben evaluarse sobre el modelo base Qwen2.5-7B.
- Licencia Apache 2.0: permite uso comercial, con las obligaciones habituales de atribucion y aviso de cambios (recogidos en `NOTICE`).
- El rendimiento medido corresponde a una configuracion concreta (TT-NN 0.83.0, batch 1, decode trazado sin MTP, limite de placa de 180 W); no es extrapolable a otras configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen2.5-7b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md en el repositorio del modelo en Hugging Face
