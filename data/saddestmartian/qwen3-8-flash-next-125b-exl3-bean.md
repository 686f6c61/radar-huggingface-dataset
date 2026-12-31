# saddestmartian/Qwen3.8-Flash-Next-125B-EXL3-BEAN

## Resumen

Qwen3.8-Flash-Next-125B-EXL3-BEAN es un paquete de inferencia en formato `.jane` para el runtime Phylotic, derivado del modelo base Qwen/Qwen3.8-Flash-Next de Qwen. No se trata de un modelo entrenado desde cero, sino de una cuantizacion EXL3 a 1,66 bits por peso (`mul1`, `1.66 bpw`) de un MoE de 125B parametros y 512 expertos, empaquetada junto con un drafter especulativo Tree-DFlash2 afinado on-policy y una tabla de embeddings por capas (`ng3 PLE`) disenada para streaming directo desde NVMe. El autor es saddestmartian y el objetivo declarado es ejecutar el modelo completo en una unica GPU Blackwell de consumo (RTX 5090 de 32 GB, arquitectura `sm_120a`) sin repacking.

La relevancia practica del paquete reside en las cifras verificadas que reporta el autor sobre 1x RTX 5090: pesos objetivo de 25,81 GiB en VRAM, contexto residente de 256K con KV en K4V4 mas cola FP16 rodante, y contexto de 1M mediante Cold-KV con prefetch desde disco. Con decodificacion especulativa exacta (`TVD=0`) alcanza 412,7 t/s de media y 443,5 t/s de pico en `c=1`, y hasta 1.321 t/s en regimen continuo con `c=64`. El modelo base conserva la licencia Qwen Community License 1.0, con las clausulas de servicio comercial y de umbrales de MAU/ingresos que esta impone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de 125B parametros y 512 expertos, con 36 capas GDN y 12 capas QSA (hibrida segun el autor) |
| Parametros totales | 125B (modelo base Qwen/Qwen3.8-Flash-Next) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K en VRAM (K4V4 + Rolling FP16 Tail); 1M con DeepSelect v2 Cold-KV |
| Tipos de cuantizacion | EXL3 `mul1` 1,66 bpw (`1.66bpw_h4_ng3`); drafter en NVFP4; embeddings en `ng3` |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (`license: other`) |
| Formato de pesos | `.jane` (JANEv001, alineado a 256 bytes), `.ple` para embeddings NVMe, `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 125B parametros totales y 512 expertos, organizado en 36 capas GDN y 12 capas QSA segun la nomenclatura del autor. Sobre ese base, este repositorio aplica una cuantizacion EXL3 de 1,66 bits por peso (variante `mul1`, `1.66bpw_h4_ng3`, procedente de `turboderp/Qwen3.8-Flash-Next-exl3`) que reduce los pesos objetivo a 25,813 GiB, y separa la tabla de embeddings por capas en un fichero `.ple` de 18,478 GiB que se transmite desde NVMe con una huella de 1,5 GiB en RAM de host.

El paquete incorpora ademas un drafter especulativo Tree-DFlash2 de 5 capas y `B=8`, afinado on-policy a partir de `incoai/Qwen3.8-Flash-Next-DFlash2` (Apache-2.0) y cuantizado en NVFP4 (0,575 GiB). Segun el autor, la decodificacion especulativa es exacta (`TVD=0`) y se complementa con un modo `SAM K=63` para borradores de edicion de codigo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen3.8-Flash-Next (sin datos especificos de entrenamiento en la informacion disponible).
- Decodificacion especulativa exacta con Tree-DFlash2 (`TVD=0`, `B=8`) y modo `SAM K=63` para borradores de edicion de codigo.
- Contexto largo: 256K tokens residentes en VRAM con KV K4V4 mas cola FP16 rodante, y hasta 1M tokens mediante DeepSelect v2 Cold-KV con prefetch desde NVMe.
- Batching continuo con estado recurrente FP16 aislado por lote activado por defecto (14 de 64 slots residentes).
- Prefill Row-Major que, segun el autor, acelera el prefill de 1M en 23,2x (13,0K pp/s).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Vision y audio: no disponible.

## Casos de uso

- Atencion al cliente automatizada con contexto muy largo: el modelo mantiene 256K tokens en VRAM con TTFT de 104,7 ms en reanudaciones de prefijo multi-turno a 256K, lo que permite conversaciones con historial extenso y documentos adjuntos sin truncar.
- Asistentes de codigo en produccion: el drafter Tree-DFlash2 con `SAM K=63` alcanza 1.060,4 t/s en modo de dos ediciones y hasta 2.047 t/s, adecuado para autocompletado y edicion de codigo de baja latencia integrada en IDE o pipelines de CI/CD.
- Analisis de repositorios y documentos de hasta 1M tokens: el modo Cold-KV con prefetch desde NVMe (29,13 GiB, needle test superado a 1M) permite indexar y consultar corpus completos en una sola GPU de consumo.
- Servidores de inferencia multi-cliente: con 14 slots residentes y batching continuo, el autor reporta 1.081,1 t/s en `c=8`, 1.117,8 t/s en `c=12` y 1.321,0 t/s en `c=64`, util para despliegues con decenas de usuarios concurrentes.
- Evaluacion de modelos en investigacion con presupuesto de hardware limitado: permite estudiar un MoE de 125B en una RTX 5090 sin recurrir a clusters, gracias a la cuantizacion a 1,66 bpw y al streaming de embeddings.
- Prototipado de agentes con arranque rapido: el cold boot de 5,02-5,53 s y el servidor con interfaz local en `http://127.0.0.1:8099/` facilitan ciclos de iteracion cortos en desarrollo.
- Despliegue de codigo abierto con requisitos de licencia claros: la Qwen Community License 1.0 permite uso comercial sujeto a las clausulas de servicio y de visualizacion de MAU/ingresos.

## Benchmarks y rendimiento

Resultados verificados por el autor sobre 1x RTX 5090 32 GB (`sm_120a`, Phylotic v3.3):

| Metrica | Valor |
|---|---|
| Decodificacion especulativa `c=1` (media / pico) | 412,7 t/s / 443,5 t/s |
| Decodificacion agente 64K / 128K / 256K K4V4 | 393,9-472,3 / 357,4-434,1 / 339,1-392,1 t/s |
| Decodificacion 1M Cold-KV (64K) | 293,3-349,5 t/s |
| Decodificacion plana `T=1` | 219,4-222,1 t/s |
| Prefill frio 16K / 64K / 256K / 1M | 14,8K / 14,7K / 13,9K / 13,0K pp/s |
| TTFT con prefijo multi-turno 1K-128K | 57,7-69,0 ms |
| TTFT 256K multi-turno | 104,7 ms |
| Throughput sostenido `c=8` / `c=12` / `c=24` / `c=64` | 1.081,1 / 1.117,8 / 1.095,8 / 1.321,0 t/s |
| Cold boot | 5,02-5,53 s |
| Calidad global (ledger de 154 items) | 127/154 (82,5%) |
| MMLU-Pro | 35/42 (83,3%) |
| GPQA | 29/40 (72,5%) |
| IFEval | 56/60 (93,3%) |
| LCB v6 | 7/12 (58,3%) |

No se han publicado resultados de benchmarks adicionales (como HumanEval o GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 25,813 GiB de pesos objetivo EXL3 en VRAM, mas 0,575 GiB del drafter DFlash2; el contexto de 256K K4V4 anade KV en VRAM (el paquete completo con 1M Cold-KV ocupa 29,13 GiB segun el autor).
- RAM de host: 1,5 GiB de huella para el streaming `ng3 PLE` desde NVMe; se requiere almacenamiento NVMe rapido para los 18,478 GiB del fichero `.ple`.
- GPU recomendada: 1x RTX 5090 32 GB (`sm_120a`) es la plataforma de referencia verificada.
- Cabe en GPU de consumo: si, en RTX 5090 32 GB; no hay datos para GPUs de menor VRAM.
- Opciones de despliegue: runtime Phylotic (`pip install -e ".[hf]"`, comandos `phylotic pull`, `phylotic run` con `--max-ctx`, `--kv-mode k4v4`, `--preset 1m`, `--cold-kv-prefetch`); servidor local con interfaz en `http://127.0.0.1:8099/`. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: TTFT de 12,79-15,73 ms en aciertos de prefijo a 1K y 64K; 104,7 ms a 256K; throughput de hasta 1.321,0 t/s en `c=64`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-125B-EXL3-BEAN | 125B (MoE, 512 expertos) | 256K VRAM / 1M Cold-KV | 412,7 t/s `c=1`; 1.321 t/s `c=64`; 82,5% en ledger de 154 items | Qwen Community License 1.0 | Hugging Face (`saddestmartian`) |
| Qwen/Qwen3.8-Flash-Next (base) | 125B (MoE, 512 expertos) | no disponible | no disponible | Qwen Community License 1.0 | Hugging Face (`Qwen`) |
| turboderp/Qwen3.8-Flash-Next-exl3 | 125B (MoE, 512 expertos) | no disponible | no disponible | no disponible | Hugging Face (`turboderp`) |
| incoai/Qwen3.8-Flash-Next-DFlash2 | no disponible (drafter de 5 capas) | no disponible | no disponible | Apache-2.0 | Hugging Face (`incoai`) |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- La cuantizacion EXL3 a 1,66 bpw introduce perdida de calidad frente al modelo base: el autor reporta un incremento de perplejidad de vocabulario completo del +0,73% en la variante Uncensored y un 82,5% en el ledger de 154 items, con LCB v6 en 58,3%.
- El paquete esta atado al runtime Phylotic y a la arquitectura Blackwell `sm_120a`; no se documenta compatibilidad con otros motores de inferencia ni con GPUs no Blackwell.
- Requiere NVMe para el streaming de embeddings (`ng3 PLE`, 18,478 GiB); el rendimiento dependera de la velocidad del disco.
- La licencia Qwen Community License 1.0 impone clausulas de servicio comercial y de visualizacion de MAU/ingresos; es obligatorio revisar el fichero `LICENSE` incluido antes de un uso comercial.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no documenta validacion independiente de las cifras de rendimiento.
- Existe una variante Uncensored separada (`Qwen3.8-Flash-Next-125B-EXL3-BEAN-Uncensored`) con 0/68 rechazos; esta variante stock no documenta su tasa de rechazos.

## Enlaces

- Hugging Face: https://huggingface.co/saddestmartian/Qwen3.8-Flash-Next-125B-EXL3-BEAN
- Variante Uncensored: https://huggingface.co/saddestmartian/Qwen3.8-Flash-Next-125B-EXL3-BEAN-Uncensored
- Repositorio Phylotic: https://github.com/saddestmartian/phylotic
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantizacion EXL3 de referencia: https://huggingface.co/turboderp/Qwen3.8-Flash-Next-exl3
- Drafter DFlash2 de referencia: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
