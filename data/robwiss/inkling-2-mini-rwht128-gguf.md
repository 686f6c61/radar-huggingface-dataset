# robwiss/Inkling-2-Mini-RWHT128-GGUF

## Resumen

Inkling-2-Mini-RWHT128-GGUF (etiqueta `RWHT128-V2D`) es una cuantizacion GGUF de 12,00 GiB del modelo Inkling 2 Mini de Thinking Machines, publicada por el usuario robwiss. No es un modelo nuevo, sino una derivacion cuantizada del checkpoint base `thinking-machines/Inkling-2-Mini`, orientada a ejecutar un modelo MoE de 26.070.385.152 parametros totales en una unica GPU NVIDIA Ampere o superior con 12-16 GiB de VRAM mediante el motor PolyStrata (`strata-poly`).

La aportacion tecnica principal es la rotacion ortogonal Walsh-Hadamard de 128 elementos (RWHT128) aplicada sin conexion sobre los pesos antes de cuantizarlos, junto con una matriz de importancia calibrada sobre los pesos rotados y reglas de cuantizacion mixtas por capas. El resultado es que los 48 grupos de matrices de expertos enrutados se ejecutan en tensor cores int8 `i8_mma` durante el prefill, con una divergencia KL inferior a la de las variantes `nvfp4_q2xl` comparadas y velocidades de prefill de 1.794,6 a 1.858,3 tok/s en contextos de 16K a 32K.

Es relevante ahora porque demuestra una ruta practica para servir un modelo MoE de ~26B en GPUs de consumo (RTX 3080 Ti de 12 GB) con contexto de hasta 131.072 tokens y un resultado declarado de 63,4% en SWE-bench Verified (`pass@1`, 317/500), un caso de uso de agente de programacion que habitualmente exige hardware de datacenter. La licencia Apache-2.0 del modelo base y de la cuantizacion facilita su evaluacion y uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (`inkling2_loop`): prelude + nucleo con bucle de 12 capas ejecutadas 3 veces por token + coda; 48 grupos de matrices de expertos enrutados (`gu: 24/24`, `down: 24/24`) |
| Parametros totales | 26.070.385.152 (metadatos del Hub); el archivo GGUF ocupa 12.887.517.984 bytes (12,002 GiB) tras cuantizacion |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (`--max-context 131072`); el autor recomienda compactar a ~96K en agentes de programacion |
| Tipos de cuantizacion | Mixta por capas: expertos enrutados de L00-L17 en `Q4_0`; en L18-L23, `gate`/`up` en `IQ2_S` y `down` en `IQ4_NL`; matriz de importancia calibrada (`imatrix_rwht128.gguf`); KV cache `q8_0` en la configuracion recomendada |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un unico archivo, arquitectura `inkling2_loop`), consumido por el motor PolyStrata (`strata-poly`) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini, de Thinking Machines, es un MoE con una estructura de bucle: un prelude, un nucleo de 12 capas que se ejecutan tres veces por token y una coda de 6 capas (L18-L23). Sobre esa estructura, esta cuantizacion aplica una transformacion Walsh-Hadamard de Rademacher de 128 elementos, simetrica e involutiva, con la formulacion `Q = (1/sqrt(128)) * D * H128 * D` y una mascara de signos fija (`kSignLo = 0xD53A14921020E1CD`, `kSignHi = 0x9327923F37B82F9B`), aplicada sin conexion a `attn_output`, a las entradas de `ffn_gate`, `ffn_up` y `ffn_down`, a `ffn_gate_inp` y a `output.weight`. Como la matriz es ortogonal e involutiva, el motor aplica la transformacion inversa equivalente en registros durante la inferencia con una sobrecarga despreciable.

El proceso de cuantizacion parte de los pesos BF16 obtenidos al descomprimir el checkpoint `Inkling-2-Mini-UD-Q8_K_XL` de Unsloth, calibra una matriz de importancia sobre los pesos ya rotados y aplica reglas de precision por nivel de capa: `Q4_0` en los expertos enrutados de las 12 capas del nucleo (que se ejecutan tres veces por token, de ahi la necesidad de mayor precision) e `IQ2_S`/`IQ4_NL` en la coda. La formulacion Hadamard se basa en la implementacion Apache-2.0 de Famelos-Hive. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (`conversational` en las etiquetas del Hub).
- Razonamiento y resolucion de tareas de programacion en formato de agente, con resultados declarados en SWE-bench Verified.
- Ejecucion de agentes de programacion de varios pasos con contexto largo de hasta 131.072 tokens.
- Soporte de decodificacion especulativa mediante el drafter DFlash2 de PolyStrata (`Inkling-2-Mini-DFlash2`, 551.600.700 bytes), activado por defecto en tarjetas de 16 GB o mas y desactivado en tarjetas de 12 GB con offload parcial.
- Ejecucion en tensor cores int8 Ampere (`i8_mma`) para los 48 grupos de matrices de expertos enrutados durante el prefill.
- Capacidades multilingues: no disponible.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Agente de programacion autonomo en estacion de trabajo: con 131.072 tokens de contexto, el modelo puede mantener el estado de un repositorio completo y encadenar ediciones, ejecuciones de tests y correcciones en varios pasos; la ventana de 128K y el resultado de 63,4% en SWE-bench Verified lo hacen adecuado para tareas de parcheo de bugs reales.
- Integracion en pipelines de CI/CD para generacion y revision de codigo: el formato GGUF y el motor `strata-poly` permiten levantar un servidor de inferencia en una unica GPU de 12-16 GB, con prefill de ~1.800 tok/s en 16K-32K que reduce el tiempo de procesado de diffs y ficheros de contexto.
- Asistente de refactorizacion sobre codebases grandes: la compactacion de conversaciones a ~96K tokens recomendada por el autor encaja con flujos donde el agente resume el estado del proyecto y libera presupuesto de contexto sin perder el hilo.
- Evaluacion de cuantizaciones en investigacion: la receta RWHT128 con matriz de importancia calibrada y reglas por capa es reproducible y sirve como referencia para estudiar la relacion entre rotacion ortogonal, precision por nivel de capa y divergencia KL en modelos MoE.
- Despliegue en entornos con restricciones de memoria: el espejo fijado en host (`--mirror-mib 2048`) permite usar 2 GiB de RAM fijada para DMA por PCIe en tarjetas de 12 GB con al menos ~22,6 GB de RAM de sistema, sin replicar el modelo completo en memoria.
- Servicio de generacion de texto conversacional de baja concurrencia: con 66,6-76,0 tok/s de decodificacion en una RTX 3080 Ti, es viable para uso interactivo de un solo usuario o pocos usuarios simultaneos.
- Prototipado de agentes con decodificacion especulativa: en GPUs de 16 GB o mas se activa el drafter DFlash2 por defecto, lo que permite medir el impacto de la decodificacion especulativa sobre un MoE cuantizado sin cambiar el modelo principal.

## Benchmarks y rendimiento

Datos declarados por el autor en una unica RTX 3080 Ti de 12 GB (Windows 11 Pro, Intel Core i9-10850K, 63,85 GiB de RAM, PCIe Gen3 x16, CUDA 13.2):

| Configuracion | Ampere `i8_mma` | Prefill 16K | Prefill 32K | Decode 16K | Decode 32K | KL vs `IQ4_NL` | 3x `inkeval` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `nvfp4_q2xl` (`--kv q8_0`, 10,98 GiB) | 16/48 | 922,1 tok/s | 1.004,4 tok/s | 76,9 tok/s | 66,0 tok/s | 0,03480 | 85,26% (0 runaways) |
| `nvfp4_q2xl` (`--kv wht4`, 10,98 GiB) | 16/48 | 907,0 tok/s | 984,8 tok/s | 54,9 tok/s | 56,7 tok/s | 0,03424 | 85,26% (2 runaways) |
| `nvfp4_q2xl` parcheado (`--kv wht4 --mirror-mib 2048`, 10,98 GiB) | 43/48 | 1.699,1 tok/s | 1.728,4 tok/s | 71,2 tok/s | 62,8 tok/s | 0,03697 | no disponible |
| `RWHT128-V2D` (`--kv q8_0 --mirror-mib 2048`, 12,00 GiB) | 48/48 | 1.794,6 tok/s | 1.858,3 tok/s | 76,0 tok/s | 66,6 tok/s | 0,02821 | no disponible |

Resultados adicionales declarados: 63,4% en SWE-bench Verified (`pass@1`, 317/500) con la configuracion RWHT128-V2D en una RTX 3080 Ti de 12 GB, que sube a ~68,5% (+5,1 puntos porcentuales) con compactacion de cliente a 96K tokens; divergencia KL de 0,02821 frente a 0,03480 de `nvfp4_q2xl --kv q8_0` (reduccion del 18,9%) y frente a 0,03697 de `nvfp4_q2xl --kv wht4` parcheado (reduccion del 23,7%). No se han publicado resultados de benchmarks de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM: el archivo GGUF ocupa 12,002 GiB (12,89 GB), de los cuales 10,857 GiB corresponden al arena de expertos enrutados; el autor lo disena para GPUs de 12-16 GiB.
- GPU recomendadas: NVIDIA Ampere o superior con soporte de tensor cores int8 `i8_mma`; el test de referencia usa una RTX 3080 Ti de 12 GB (`sm_86`). No se aportan datos para A100, H100 ni RTX 4090, aunque por capacidad de VRAM las tarjetas de 16 GB o mas permiten mantener todos los expertos completos en VRAM y activar el drafter DFlash2 por defecto.
- GPU de consumo: si, cabe en una RTX 3080 Ti de 12 GB; en tarjetas de 16 GB o mas el autor indica que todos los expertos caben completos.
- RAM de sistema: en tarjetas de 12 GB se requiere al menos ~22,6 GB de RAM (`ram >= need_ram + 10`) para el espejo fijado de 2 GiB.
- Despliegue: requiere el motor PolyStrata (`strata-poly`) con soporte de rotacion de pesos RWHT128 (PR 3) y espejo de host acotado `--mirror-mib` (PR 2); el script `setup.sh --family inkling --model RWHT128-V2D --context 131072` configura automaticamente el modo de alta precision, `--kv q8_0`, `--mirror-mib 2048` y `--no-draft` en tarjetas de 12 GB. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 1.794,6 tok/s en 16K y 1.858,3 tok/s en 32K; decodificacion de 76,0 tok/s en 16K y 66,6 tok/s en 32K, medidos en una RTX 3080 Ti de 12 GB con PCIe Gen3 x16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-RWHT128-GGUF (esta ficha) | 26.070.385.152 totales | 131.072 | 63,4% SWE-bench Verified; 1.794,6-1.858,3 tok/s prefill; 66,6-76,0 tok/s decode en RTX 3080 Ti 12 GB; KL 0,02821 | Apache-2.0 | GGUF via PolyStrata |
| `nvfp4_q2xl` (`--kv q8_0`, 10,98 GiB) | no disponible | 131.072 (mismo motor) | 922,1-1.004,4 tok/s prefill; 76,9-66,0 tok/s decode; KL 0,03480; 85,26% en `inkeval` | no disponible | referencia interna del mismo autor |
| `nvfp4_q2xl` parcheado (`--kv wht4`, 10,98 GiB) | no disponible | 131.072 (mismo motor) | 1.699,1-1.728,4 tok/s prefill; 71,2-62,8 tok/s decode; KL 0,03697 | no disponible | referencia interna del mismo autor |
| `thinking-machines/Inkling-2-Mini` (modelo base) | no disponible | no disponible | no disponible en esta informacion | Apache-2.0 | pesos base en el Hub |
| `Inkling-2-Mini-UD-Q8_K_XL` (Unsloth) | no disponible | no disponible | no disponible en esta informacion | no disponible | checkpoint de origen de la descomprimir a BF16 |

No se dispone de datos de modelos de terceros de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion es agresiva en la coda: `IQ2_S` en `gate`/`up` de L18-L23 y `IQ4_NL` en `down`, lo que introduce perdida de precision respecto al modelo base en BF16; la divergencia KL medida (0,02821) es relativa a `IQ4_NL`, no al modelo original.
- El modelo base tiene 26.070.385.152 parametros totales y se comprime a 12,002 GiB, por lo que se espera degradacion en tareas sensibles a precision numerica; los benchmarks declarados cubren principalmente codigo y `inkeval`, sin datos de MMLU, HumanEval o GSM8K.
- No hay informacion sobre idiomas soportados en la model card; no se puede asumir un buen rendimiento en castellano sin evaluarlo.
- Los resultados de rendimiento proceden de una unica maquina (RTX 3080 Ti de 12 GB, PCIe Gen3, Windows 11) y de mediciones del propio autor; no hay verificacion independiente ni datos en otras GPU.
- La ejecucion depende de un motor especifico, PolyStrata (`strata-poly`), con soporte de rotacion RWHT128 y espejo de host acotado; no se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- En tarjetas de 12 GB el drafter DFlash2 se desactiva por defecto para no consumir VRAM de expertos, por lo que la decodificacion especulativa no esta disponible en ese caso.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada; al ser un derivado cuantizado de un modelo conversacional, deben aplicarse las mismas cautelas que en cualquier modelo de generacion de texto en produccion.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificacion, pero se debe conservar la atribucion a Thinking Machines (modelo base), a Unsloth (checkpoint de origen) y a Famelos-Hive (formulacion Hadamard); el motor PolyStrata tiene su propia licencia no detallada aqui.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia de comunidad ni de validacion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/robwiss/Inkling-2-Mini-RWHT128-GGUF
- Modelo base: https://huggingface.co/thinking-machines/Inkling-2-Mini
- Checkpoint de origen (Unsloth): `Inkling-2-Mini-UD-Q8_K_XL` (referenciado en la model card, sin URL explicita)
- Correcciones de PolyStrata citadas: PR 3 (soporte de rotacion de pesos RWHT128) y PR 2 (espejo de host acotado `--mirror-mib`)
- Drafter DFlash2: `strata-engine/Inkling-2-Mini-DFlash2`, archivo `Inkling-2-Mini-DFlash2-mix.safetensors` (551.600.700 bytes)
- SHA-256 del GGUF: `6de6fee90cd01e042adf05672dbb97710e99259340eb42cd849ccfe1f4e98bb1`
