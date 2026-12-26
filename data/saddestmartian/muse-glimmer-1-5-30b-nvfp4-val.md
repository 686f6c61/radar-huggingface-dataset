# saddestmartian/Muse-Glimmer-1.5-30B-NVFP4-VAL

## Resumen

Muse-Glimmer-1.5-30B-NVFP4-VAL es un paquete de ejecución en formato `.jane` para el runtime Phylotic, derivado del modelo base `meta-models/Muse-Glimmer-1.5-30B-NVFP4`. Lo publica el usuario de Hugging Face `saddestmartian` bajo licencia Apache 2.0 y agrupa pesos densos de 30B en cuantización NVFP4 junto con un drafter especulativo (`Tree-DFlash2`) y el tokenizador de Hugging Face.

El empaquetado está orientado a GPUs Blackwell (`sm_120a`) de un solo dispositivo, con soporte nativo de NVFP4 y una arquitectura híbrida de atención indicada como `39 SWA / 13 Global NoPE`. La propuesta destacada por el autor es ejecutar un contexto de 1M tokens con un pico de 22,57 GiB de VRAM, lo que permite encajarlo en tarjetas de 24 GB.

Es relevante ahora porque combina tres piezas habitualmente costosas en inferencia local: pesos NVFP4 sin repack, caché KV global cuantizada (`NVFP4-g16`) con backend VMM perezoso y caché persistente en NVMe, y decodificación especulativa exacta (`TVD=0`). El repositorio ocupa 17,6 GB y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido denso con atencion dividida en 39 capas SWA y 13 capas Global NoPE (informado por el autor) |
| Parametros totales | 30B (segun el nombre del modelo) |
| Parametros activos | No aplica: modelo denso |
| Longitud de contexto | 1M tokens (segun tags y resultados verificados) |
| Tipos de cuantizacion | NVFP4 en pesos; KV cache en NVFP4-g16 y K8V8; FP16-TC en el camino NoPE |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.jane` (JANEv001, alineado a 256 bytes); tokenizer en `tokenizer.json` |

Ficheros incluidos en el repositorio:

| Fichero | Tamano | Descripcion |
|---|---:|---|
| `muse-glimmer-1.5-30b-nvfp4.jane` | 14,597 GiB | Pesos objetivo NVFP4 |
| `muse-glimmer-1.5-30b-nvfp4-dflash2.jane` | 1,742 GiB | Drafter especulativo `Tree-DFlash2` |
| `tokenizer.json` | 0,026 GiB | Tokenizador de Hugging Face |

## Arquitectura y entrenamiento

La arquitectura declarada es un transformer híbrido denso de 30B parámetros que alterna 39 capas de atención de ventana deslizante (SWA) con 13 capas globales sin codificación posicional (Global NoPE). El autor indica que el camino Global NoPE opera en FP16-TC sin desbordamiento, con un rendimiento de 489,5 TF. El prefill del MLP usa una implementación de 2 términos con TMA bidimensional.

La caché KV global se almacena en bloques de 16 con cuantización NVFP4 (`NVFP4-g16`) y se respalda de forma perezosa mediante CUDA VMM, lo que reduce el consumo en reposo entre 7,41 GiB (K8V8 a 1M) y 3,69 GiB (NVFP4 a 1M). El paquete incorpora además `Tree-DFlash2`, un drafter especulativo exacto con `TVD=0` y un modo `SAM K=63`, activado en batching continuo hasta `c=64`.

No se ha publicado información sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. Los tags mencionan cuantización consciente del entrenamiento (QAT) para los pesos NVFP4, pero no se detallan los datos ni el proceso.

## Capacidades

- Generación de texto autoregresiva con ventana de contexto de hasta 1M tokens.
- Razonamiento y conocimiento general evaluados en el ledger del autor: MMLU-Pro, GPQA e IFEval.
- Generación de código medida en LCB v6 (LeetCode-Bench v6).
- Decodificación especulativa exacta con drafter integrado (`TVD=0`), incluida en modo batching.
- Batching continuo con concurrencia hasta `c=64`.
- Caché de prefijo en RAM y persistente en NVMe con reanudación entre sesiones.
- Modo de cuantización KV seleccionable: K8V8 y NVFP4-g16.
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Procesamiento de documentos largos (contratos, informes, expedientes): el modelo admite 1M de contexto con un pico de 22,57 GiB, por lo que permite analizar documentos completos sin trocear en una GPU de 24 GB.
- Asistente de código en local: el LCB v6 registrado (8/12) y el soporte de decodificación especulativa a 543,1 t/s en `c=1` con 1K de contexto lo hacen apto para autocompletado interactivo en un único dispositivo Blackwell.
- Servicio de chat multiusuario: el batching continuo con `c=64` alcanza 6.253,2 t/s en modo estable (secuencias cortas) y 2.442,3 t/s end-to-end con 64K de contexto, adecuado para un servidor pequeño de atención al cliente.
- Consultas con contexto recuperado (RAG de alta recuperación): la caché de prefijo persistente en NVMe restaura 64K en 473,5 ms con 99,97 % de acierto, útil cuando varios turnos comparten un mismo conjunto de documentos.
- Evaluación de instrucciones y tareas de seguimiento: IFEval registrado en 55/60 (91,7 %), útil para validar plantillas de prompts antes de desplegar en producción.
- Reanudación rápida de sesiones: el arranque desde NVMe en 1,53–1,56 s permite levantar y bajar el servicio con frecuencia en entornos de desarrollo.
- Investigación con ventanas extremas: la prueba de agujas con 9/9 aciertos de 1K a 1M en 22,57 GiB facilita experimentos de recuperación a muy largo plazo en hardware de consumo profesional.

## Benchmarks y rendimiento

Ledger de calidad del autor (154 ítems, `--kv-mode nvfp4`, 128K, `T=0.6`): 128/154 (83,1 %).

| Tarea | Resultado | Porcentaje |
|---|---:|---:|
| MMLU-Pro | 32/42 | 76,2 % |
| GPQA | 33/40 | 82,5 % |
| IFEval | 55/60 | 91,7 % |
| LCB v6 | 8/12 | 66,7 % |
| Agregado adicional | 95/114 | 83,3 % |

Rendimiento declarado en 1× RTX 5090 32 GB (`sm_120a`, Phylotic v3):

| Escenario | Metrica |
|---|---|
| Decodificación especulativa sin caché (`c=1`, 1K K8V8) | 543,1 t/s (pico 1.332) |
| Decodificación especulativa (`c=1`, 64K NVFP4-g16) | 475,1 t/s (14,43 ms/petición) |
| Decodificación especulativa (`c=1`, 256K) | 332,5 t/s |
| Decodificación especulativa (`c=1`, 1M NVFP4-g16) | 220,7 medio / 261,6 máx. t/s |
| Modo SAM K=63 | 1.626–2.513 t/s |
| Decodificación simple `T=1` | 99,7 t/s |
| Prefill en frío (2-Term 2D TMA) | 16,7K pp/s (8K); 13,35K pp/s (64K K8V8); 12,06–12,56K pp/s (64K NVFP4); 6,0K pp/s (256K); 2,06K pp/s (1M) |
| Prueba de agujas 1M con KV NVFP4 | 9/9 correctas en 22,57 GiB de pico (cos 0,999999 frente a referencia FP32) |
| TTFT con prefijo caliente | 15,7–18,0 ms (64K, dos turnos en RAM); 77–99 ms (8K–64K multihilo) |
| Restauración NVMe en arranque en frío | 473,5 ms (×13,8, 99,97 % de acierto) |
| Batching continuo | `c=8`: 825,7 E2E / 890,9 estable; `c=64`: 6.253,2 estable (corto) y 2.442,3 E2E / 2.857,0 estable (64K, 19,60 GiB) |
| Ahorro de memoria en reposo (VMM perezoso) | -7,41 GiB (1M K8V8) / -3,69 GiB (1M NVFP4) |
| Arranque desde NVMe | 1,53–1,56 s |

## Requisitos de hardware

- GPU Blackwell con `sm_120a`: los resultados declarados corresponden a 1× RTX 5090 de 32 GB. El autor indica que el contexto de 1M con KV NVFP4 cabe en 22,57 GiB, por lo que también es viable en tarjetas de 24 GB compatibles.
- No hay soporte declarado para arquitecturas anteriores (Ampere, Ada) ni para formatos GGUF o safetensors nativos en este paquete.
- Peso de disco: 14,597 GiB de pesos + 1,742 GiB de drafter + 0,026 GiB de tokenizador (17,6 GB de repositorio).
- Memoria en `c=64` con 64K de contexto: 19,60 GiB en el escenario medido.
- Despliegue: exclusivamente mediante el runtime Phylotic (`phylotic pull`, `phylotic run --model-preset muse-glimmer`), con servidor y UI local en `http://127.0.0.1:8099/`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: ver tabla de la sección anterior; pico de decodificación especulativa 543,1 t/s a 1K y 220,7 t/s medios a 1M; prefill de 16,7K pp/s a 8K y 2,06K pp/s a 1M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4-VAL | 30B denso | 1M | NVFP4 + KV NVFP4-g16 | Apache 2.0 | Paquete `.jane` en HF (Phylotic) |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 (modelo base) | 30B denso | No disponible | NVFP4 | No disponible en la informacion recibida | HF (origen del paquete) |
| meta-models/Muse-Glimmer-1.5-30B (modelo original) | 30B denso | No disponible | Original | No disponible en la informacion recibida | Referencia citada en la model card |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No se proporcionan modelos comparables en la informacion |

No se han aportado datos de modelos externos comparables, por lo que la comparativa se limita a la cadena de derivación declarada por el autor.

## Limitaciones y advertencias

- Dependencia fuerte de hardware: el paquete está etiquetado para Blackwell (`sm_120a`) y usa instrucciones NVFP4 y TMA; no hay evidencia de funcionamiento en GPUs no Blackwell.
- Dependencia de software: solo se documenta el runtime Phylotic; el formato `.jane` no es interoperable con vLLM, llama.cpp, Ollama o TGI segun la información disponible.
- Superficie de validación reducida: el ledger de calidad tiene 154 ítems, insuficiente para caracterizar sesgos o robustez; las cifras de rendimiento son del propio autor.
- Riesgo de alucinación no cuantificado: no se publican métricas de fidelidad ni de calibración.
- Idiomas: no se declara la lista de idiomas soportados ni se evalúan tareas multilingües.
- Ausencia de capacidades declaradas: no hay evidencia de tool calling, agentes, visión o audio.
- Licencia Apache 2.0: permite uso comercial, pero se debe verificar la licencia del modelo base y del drafter, que la model card remite a la misma licencia sin documentar más detalle.
- Conteo de descargas y "likes" igual a cero en el momento de la consulta, sin historial de mantenimiento salvo la actualización del 24 de diciembre de 2026.
- La cuantización NVFP4 reduce la precisión numérica; el autor reporta cos 0,999999 frente a FP32 en KV, pero no detalla la degradación en pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/saddestmartian/Muse-Glimmer-1.5-30B-NVFP4-VAL
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4 (referenciado en la model card)
- Modelo original: `meta-models/Muse-Glimmer-1.5-30B` (referenciado en la model card; sin URL directa proporcionada)
- Drafter asociado: `meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant` (referenciado en la model card; sin URL directa proporcionada)
- Runtime Phylotic: https://github.com/saddestmartian/phylotic
