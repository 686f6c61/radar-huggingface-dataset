# Pearcenator/Hy4.1-flash-IQR-V4-4.66bpw-RAD

## Resumen

Hy4.1-flash-IQR-V4-4.66bpw-RAD es una cuantizacion calibrada a 4,66 bits por peso (bpw) del modelo base tencent/Hy4.1-flash, publicada por el usuario Pearcenator el 24 de diciembre de 2026. El modelo base es un MoE de 220.000 millones de parametros que incorpora mecanismos Engram y DFly2.1 (drafter especulativo nativo), y esta ficha se centra en el contenedor Radiance de 153,51 GiB (164.831.170.560 bytes) que permite servirlo en configuraciones multi-GPU de consumo profesional.

La relevancia de esta version radica en su ajuste especifico para 4x AMD Radeon AI PRO R9700 en tensor parallel TP4 con un limite estricto de 210 W por tarjeta, usando Radiance v2.13.0 + TP4-Lab (ABI 53). Frente al BF16 de referencia, la cuantizacion mantiene un KLD medio de 0,07703 en una ventana de 64K (94,35 % de acuerdo Top-1) y alcanza 189,1 tok/s de decodificacion ponderada, con 262.144 tokens de contexto maximo.

El repositorio ocupa 660,3 GB e incluye el contenedor, la configuracion de serving `tp4-hy41-flash.yaml` y sumas SHA-256. No se dispone de informacion sobre idiomas soportados ni pipeline declarado en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (220B) con Engram y DFly2.1 (drafter especulativo nativo) |
| Parametros totales | 220.000 millones (modelo base Hy4.1-flash) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (i8 KV cache en VRAM + 64 GiB de cache de prefijo en host) |
| Tipos de cuantizacion | IQR-V4 calibrado a 4,66 bpw; GPTQ rotado para `output.weight` (fwht128); `i8` para `ffn_latent_out`; expertos enrutados con DP-Pareto IQR-V4 |
| Idiomas soportados | no disponible |
| Licencia | other (ver restricciones en el modelo base tencent/Hy4.1-flash) |
| Formato de pesos | Contenedor Radiance (`.rad`, `hy41-flash-iqr-v4-4.66bpw.rad`, 153,51 GiB) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4.1-flash es un transformer de mezcla de expertos (MoE) de 220.000 millones de parametros que anade dos componentes propietarios: Engram, un mecanismo de memoria o indexado integrado en la arquitectura, y DFly2.1, un drafter de decodificacion especulativa nativo. El contenedor Radiance conserva el drafter dentro del paquete y la configuracion de serving reserva `num-speculative-tokens: 5` y `place-shadow-slots: 4`, lo que indica que la decodificacion especulativa se ejecuta en produccion sobre esta cuantizacion.

La cuantizacion es un GPTQ rotado y calibrado (IQR-V4) con transformada FWHT de 128 puntos en la capa de salida (`output.weight`), `i8` para la salida de las capas FFN latentes y asignacion DP-Pareto de bits para los expertos enrutados, con una media de 4,66 bpw. La calibracion se evaluo contra una referencia BF16 de 69.444 posiciones en 64K con concurrencia 1 y KV `i8`: KLD medio de 0,07703 con 94,35 % de acuerdo Top-1, mientras que en posiciones cortas y estables (sin flips del indexador sparse-DSA) el KLD baja a aproximadamente 0,0103 con 97,9 % de Top-1. No hay informacion en la model card sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto con razonamiento de multiples pasos, con `reasoning-effort-map` configurable en el YAML de serving.
- Generacion de codigo y edicion de ficheros: el benchmark interno incluye tareas especificas de `code` y `file_edit`.
- Matematica: evaluada en la categoria `math` de BetterBench.
- Salida estructurada JSON: evaluada en la categoria `json`.
- Decodificacion especulativa nativa mediante el drafter DFly2.1 integrado.
- Ventana de contexto larga de 262.144 tokens con KV cache en `i8` y cache de prefijo en host de 64 GiB.
- Atencion dispersa DSA (sparse-DSA) con indexador configurable (`RADIANCE_HY4_INDEXER=fp8`).
- Soporte de concurrencia: hasta 16 secuencias concurrentes segun la configuracion TP4.
- Soporte de tool calling, agentes e idiomas: no disponible en la informacion proporcionada.

## Casos de uso

- Resumen de documentos largos: con 262.144 tokens de contexto y 234,2 tok/s en la categoria `summarization`, el modelo puede procesar contratos, informes o expedientes completos en una sola pasada sin troceado previo.
- Asistencia a la programacion en produccion: las categorias `code` (195,6 tok/s) y `file_edit` (212,2 tok/s) lo hacen adecuado para tareas de refactorizacion y edicion de ficheros dentro de un pipeline de desarrollo asistido.
- Razonamiento matematico y analisis tecnico: 221,2 tok/s en `math` y el mapa de esfuerzo de razonamiento permiten ajustar la profundidad de la respuesta segun el caso.
- Generacion de salida JSON para integraciones: 205,6 tok/s en `json` lo hacen adecuado para extraccion estructurada de datos dirigida a APIs y bases de datos.
- Inferencia de alto rendimiento en laboratorio con GPUs RDNA4: el contenedor esta calibrado para 4x R9700 con limite de 210 W, lo que permite desplegar un MoE de 220B en hardware de escritorio profesional con 447,5 tok/s agregados a concurrencia 8.
- Servicio de chat interactivo con baja latencia: TTFT p50 de 51,8 ms y p99 de actualizacion de stream de 16,6 ms permiten conversaciones de multiples turnos con respuesta percibida como inmediata.
- Procesamiento por lotes de contexto largo: el prefill de 64K a 5.951,8 tok/s (y 6.932,1 tok/s a 2K) permite indexar o evaluar grandes volumenes documentales en pipelines offline.

## Benchmarks y rendimiento

Datos publicados en la model card (TP4, 4x R9700, 210 W, `tp-wire: exact`, Radiance v2.13.0 + TP4-Lab, BetterBench 26.12.2.2):

| Metrica | Valor |
|---|---|
| Decodificacion ponderada combinada | 189,1 tok/s |
| `summarization` | 234,2 tok/s |
| `math` | 221,2 tok/s |
| `file_edit` | 212,2 tok/s |
| `json` | 205,6 tok/s |
| `code` | 195,6 tok/s |
| `reasoning` | 167,3 tok/s |
| `chat` | 153,0 tok/s |
| `prose` | 143,2 tok/s |
| TTFT p50 | 51,8 ms |
| Stream update p99 | 16,6 ms |
| Prefill 64K en frio | 5.951,8 tok/s |
| Prefill 2K / 8K / 16K / 32K | 6.932,1 / 6.400,3 / 6.211,1 / 6.073,4 tok/s |
| Concurrencia a c=8 | 447,5 tok/s agregados |

| Calidad frente a BF16 | Valor |
|---|---|
| KLD medio (64K, sparse-DSA, 69.444 posiciones) | 0,07703 |
| Acuerdo Top-1 (64K) | 94,35 % |
| KLD en posiciones estables (sin flips DSA) | ~0,0103 |
| Acuerdo Top-1 en posiciones estables | 97,9 % |
| Referencia BF16 self KLD | 0,00000 |

No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 153,51 GiB para los pesos del contenedor, mas KV cache en `i8` y espacio para el drafter y slots de sombra; el despliegue previsto reparte la carga entre 4 GPUs (38,4 GiB de pesos por tarjeta antes de KV).
- GPU recomendadas: 4x AMD Radeon AI PRO R9700 (RDNA4, 32 GB de VRAM cada una), configuracion para la que esta calibrado.
- Compatibilidad con GPU de consumo: no cabe en una Consumer GPU unica; requiere al menos 4 tarjetas de 32 GB o superior.
- Opciones de despliegue: Radiance v2.13.0 + TP4-Lab (ABI 53) con el YAML `tp4-hy41-flash.yaml`; imagen de contenedor `ghcr.io/pearcenator/radiance-tp4-lab:latest`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 189,1 tok/s ponderados, TTFT p50 de 51,8 ms, p99 de stream de 16,6 ms, 447,5 tok/s agregados a concurrencia 8.
- Configuracion de sistema: `RADIANCE_HY4_INDEXER=fp8`, cache de prefijo en host de 64 GiB, limite de potencia de 210 W por GPU y `tp-wire: exact`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Hy4.1-flash-IQR-V4-4.66bpw-RAD (este) | 220B MoE | 262.144 | 4,66 bpw | other | 189,1 tok/s (TP4, 4x R9700) |
| tencent/Hy4.1-flash (BF16) | 220B MoE | no disponible | BF16 | other | no disponible; referencia de calidad KLD 0,00000 |
| Otras cuantizaciones IQR-V4 de Hy4.1-flash | 220B MoE | no disponible | no disponible | other | no disponible en esta ficha |

No se dispone de datos sobre alternativas de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: KLD medio de 0,07703 frente a BF16 en ventanas de 64K, con perdida de aproximadamente 5,65 puntos de acuerdo Top-1.
- En documentos largos se producen flips discretos del bloque top-k del indexador sparse-DSA que elevan el KLD de ~0,010 a ~0,077; esto afecta especialmente a contextos de 64K o superiores.
- Las metricas de rendimiento estan medidas en una configuracion muy especifica (4x R9700, 210 W, `tp-wire: exact`, ABI 53) y no son extrapolables a otro hardware o versiones de Radiance.
- La licencia es `other`, heredada del modelo base tencent/Hy4.1-flash; es necesario consultar los terminos del modelo base antes de un uso comercial.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de fidelidad factual del modelo cuantizado.
- La infraestructura de ejecucion (Radiance, TP4-Lab, ABI 53) es especifica del autor y requiere la imagen de contenedor o el repositorio de GitHub correspondiente.
- El contenedor tiene 660,3 GB de repositorio; el despliegue exige almacenamiento y transferencia considerables.

## Enlaces

- Hugging Face: https://huggingface.co/Pearcenator/Hy4.1-flash-IQR-V4-4.66bpw-RAD
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Repositorio de ejecucion: https://github.com/Pearcenator/RadianceTP4-Lab
- Imagen de contenedor: ghcr.io/pearcenator/radiance-tp4-lab:latest
- Sumas de comprobacion: https://huggingface.co/Pearcenator/Hy4.1-flash-IQR-V4-4.66bpw-RAD/blob/main/SHA256SUMS.txt
- Configuracion de serving: https://huggingface.co/Pearcenator/Hy4.1-flash-IQR-V4-4.66bpw-RAD/blob/main/tp4-hy41-flash.yaml
