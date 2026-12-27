# Xylolabs/DaisyRose-27B-Tenstorrent-Tensix

## Resumen

DaisyRose-27B-Tenstorrent-Tensix es una cuantizacion especializada del modelo base RadixArk/DaisyRose-27B (27.000 millones de parametros), publicada por Xylolabs para ejecutarse en aceleradores NPU de Tenstorrent con arquitectura Tensix (Wormhole y Blackhole). El repositorio redistribuye los pesos en formato de bloques empaquetados para Tensix (`bfp4-packed/`), empleando `bfloat4_b` en las matrices MLP, `bfloat8_b` en atencion y `bf16` en normas y embeddings, resultado de un pipeline GPTQ de punto flotante por bloques (BFP).

El modelo resuelve un problema muy concreto de despliegue: llevar un LLM de 27B a hardware Tenstorrent sin las limitaciones de las cuantizaciones pensadas para GPU, mediante tiles Tensix empaquetados y kernels nativos que se ejecutan con `tensix-runner` sobre la pila tt-metal/ttnn (TT-NN 0.83.0). El repo ocupa 22,4 GB empaquetado.

Es relevante ahora porque el hardware alternativo a GPU necesita formatos de cuantizacion propios: el autor reporta una divergencia media KL de 0,03091 frente a BF16 y un top-1 del 92,92 %, con rendimiento en Blackhole (TT-QuietBox 2) de hasta 2.094,71 tok/s en prefill y 48,43 tok/s en decode sostenido con 4 chips y 271 W, con coincidencia greedy-32 de 32/32 frente a transformers. El modelo es solo de texto, la licencia es Apache 2.0 y no hay datos de arquitectura interna, contexto ni idiomas en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base RadixArk/DaisyRose-27B; cuantizacion BFP4/BFP8 empaquetada en tiles Tensix) |
| Parametros totales | 27B (segun denominacion y modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLP `bfloat4_b`, atencion `bfloat8_b`, normas y embeddings `bf16`; empaquetado BFP (block-floating-point) para Tensix; unpack a BF16 disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (coincide con el modelo base) |
| Formato de pesos | safetensors empaquetados como tiles Tensix en `bfp4-packed/`; unpack a `bfp4-bf16` mediante `tensix-bfp-gptq` |
| Tamano del repositorio | 22,4 GB |
| Pipeline | text-generation |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole), pila tt-metal/ttnn |
| Fecha de creacion / actualizacion | 2026-12-03 / 2026-12-24 |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura del modelo base ni los datos de entrenamiento: no se indica numero de tokens, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas del modelo original. Lo unico que se puede afirmar con certeza es que el modelo base es RadixArk/DaisyRose-27B y que esta version solo contiene pesos cuantizados (`base_model_relation: quantized`), no un modelo entrenado de nuevo.

La aportacion tecnica de esta ficha esta en el pipeline de cuantizacion: el proyecto `tensix-bfp-gptq` de Xylolabs aplica GPTQ con formato de punto flotante por bloques (BFP) y empaqueta los resultados como tiles Tensix, con precision diferenciada por componente (`bfloat4_b` en MLP, `bfloat8_b` en atencion y `bf16` en normas y embeddings). El autor reporta una divergencia media KL de 0,03091 frente a BF16 y un top-1 del 92,92 %, asi como coincidencia greedy-32 de 32/32 con transformers y una PCC por capa >= 0,999989 en configuraciones de 1, 2 y 4 chips. Se puede desempaquetar a BF16 para inspeccion o verificacion.

## Capacidades

- Generacion de texto en modo autocompletado, pipeline text-generation; no se documentan capacidades de razonamiento, codigo o matematicas especificas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte para agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponible (no hay lista de idiomas en el repo).
- Sin modo vision, audio u otras modalidades: el pipeline es solo de texto.
- Ejecucion sobre NPU Tenstorrent Tensix (Wormhole, Blackhole) con `tensix-runner` y kernels `tensix-kernels` sobre tt-metal/ttnn.
- Decodificacion traumatica basica (`plain traced decode`, MTP desactivado en las mediciones).
- Compatibilidad verificada con el modelo base en greedy-32 (32/32 aciertos) y PCC >= 0,999989 por capa.

## Casos de uso

- Despliegue en infraestructura Tenstorrent con Blackhole o Wormhole: es el unico proposito practico documentado; el modelo se ejecuta con `tensix-runner` sobre `bfp4-packed/` y no requiere GPU.
- Servicios de generacion de texto en armarios con TT-QuietBox 2: con 4 chips Blackhole el autor reporta 45,60 tok/s en decode y 48,43 tok/s sostenido a 271 W, adecuado para chatbots internos de baja concurrencia.
- Prototipado de cuantizacion BFP4 en entornos de investigacion: el repo permite despaquetar a BF16 con `tensix-bfp-gptq` y comparar la fidelidad frente a `transformers` (KL, top-1, PCC).
- Evaluacion comparativa de hardware: el rendimiento documentado (973,32 tok/s de prefill con 1 chip y 2.094,71 tok/s con 4) sirve para dimensionar instalaciones Tenstorrent frente a alternativas en GPU.
- Aplicaciones con requisito de eficiencia energetica: 4,431 J/token con 1 chip y 5,596 J/token con 4 chips permiten estimar coste por token en despliegues de borde.
- Integracion en pipelines de CI/CD de IA: el prompt de "Quickstart with agents" permite que un agente de codigo clone el repo y ejecute el modelo automaticamente para pruebas de regresion de cuantizacion.
- Generacion de texto general de 27B en entornos donde no hay GPU: la reduccion a 22,4 GB empaquetado facilita caber en memoria de NPU en lugar de requerir GPUs de gran memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible. Los unicos datos cuantitativos son de fidelidad de cuantizacion y de rendimiento hardware.

Fidelidad de cuantizacion:

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media a BF16 | Top-1 (%) |
|---|---|---:|---:|---:|
| Xylolabs BFP4 `bfp4-packed/` | MLP `bfloat4_b`; atencion `bfloat8_b`; normas y embeddings `bf16` | 22,452 | 0,03091 | 92,92 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de placa de 180 W, batch 1, decode trazado, MTP off):

| Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Decode sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 973,32 | 18,08 | 17,47 | 18,88 | 83,7 | 4,431 |
| 2 | 1.427,17 | 28,51 | 28,07 | 29,81 | 141,9 | 4,761 |
| 4 | 2.094,71 | 45,60 | 44,95 | 48,43 | 271,0 | 5,596 |

Condiciones medidas: TT-NN 0.83.0, `tensix-runner` (fuente de 2026-12-15 para 1c y de 2026-12-17 para 2c/4c) y `tensix-kernels` (fuente de 2026-12-14). Verificacion de exactitud: coincidencia greedy-32 con transformers 32/32 y PCC por capa >= 0,999989 en 1c, 2c y 4c.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, en concreto Wormhole y Blackhole. No esta pensado para GPU ni CPU.
- Memoria: repo de 22,4 GB empaquetado; el modelo base tiene 27B parametros, con pesos MLP en `bfloat4_b` y atencion en `bfloat8_b`.
- Minimpo probable: 1 chip Blackhole en TT-QuietBox 2, con 973,32 tok/s de prefill y 18,08 tok/s de decode. El autor recomienda 2 o 4 chips para mayor throughput (hasta 48,43 tok/s sostenido con 4).
- Potencia medida: 83,7 W con 1 chip, 141,9 W con 2 y 271,0 W con 4, con placa p300c limitada a 180 W.
- Opciones de despliegue: `tensix-runner` con `tensix-kernels` sobre tt-metal/ttnn (TT-NN 0.83.0). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Descarga y extraccion: `hf download Xylolabs/DaisyRose-27B-Tenstorrent-Tensix --include "bfp4-packed/*"` y `python -m tensix_bfp.packed unpack` para obtener BF16.
- Latencia y throughput: los valores de la tabla de benchmarks son los unicos publicados; no hay datos para batch > 1 ni con decodificacion especulativa (MTP desactivado).
- No cabe en GPU de consumo por formato: los pesos estan empaquetados en tiles Tensix y requieren unpack a BF16 (tamano superior a 22,4 GB) para su uso fuera de Tenstorrent.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DaisyRose-27B-Tenstorrent-Tensix (este) | 27B | no disponible | KL 0,03091, top-1 92,92 %; 2.094,71 tok/s prefill y 48,43 tok/s decode con 4 chips Blackhole | Apache 2.0 | Hugging Face, solo Tensix |
| RadixArk/DaisyRose-27B (modelo base) | 27B | no disponible | referencia BF16; sin benchmarks publicados en la informacion disponible | Apache 2.0 (segun el repo derivado) | Hugging Face, formato estandar |
| Alternativas cuantizadas para GPU (ex. GPTQ/AWQ de 27B) | 27B | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos de models comparables de Tenstorrent Tensix en la informacion proporcionada; la unica comparacion directa posible es con el modelo base, del que se reportan la KL media y el top-1 frente a BF16.

## Limitaciones y advertencias

- Restriccion de hardware: solo se ejecuta en NPUs Tenstorrent Tensix (Wormhole, Blackhole). No hay kernels, soporte ni documentacion para GPU, CPU o Apple Silicon.
- La cuantizacion introduce perdida: KL media de 0,03091 y top-1 del 92,92 % frente a BF16; no se documentan evaluaciones de tareas largas ni de codigo.
- No hay informacion sobre sesgos, toxicidad, alucinacion ni idiomas del modelo base; el autor no publica evaluaciones de seguridad.
- Contexto desconocido: no se documenta la longitud de ventana, lo que impide planificar casos de uso conversacionales largos.
- Solo texto: sin vision, audio ni modalidades adicionales.
- Rendimiento medido en condiciones muy concretas (p300c a 180 W, batch 1, MTP off, TT-NN 0.83.0); los numeros no son extrapolables a otros entornos sin verificar.
- Dependencia de versiones concretas de `tensix-runner` y `tensix-kernels` (fuentes de diciembre de 2026); cambios futuros pueden alterar el rendimiento o la exactitud.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de comunidad.
- Licencia Apache 2.0, incluida la clausula de patentes; las modificaciones figuran en `NOTICE`. No es un proyecto oficial de Tenstorrent: las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/DaisyRose-27B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/daisyrose-27b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Pipeline de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio de Hugging Face
