# unigilby/Flint-1.1-SiOQ-4.5bpw-gfx115x

## Resumen

Flint-1.1-SiOQ-4.5bpw-gfx115x es una cuantizacion empaquetada del modelo base RecursiveSI/flint-v1.1, un modelo de tipo mezcla de expertos (MoE) orientado a razonamiento y generacion de texto. La publica el usuario unigilby bajo licencia Apache-2.0 y utiliza el formato propietario SiOQ (Silicon-Optimized Quantization) v0.8.0, un contenedor de pesos con mapeo en memoria cero-copia disenado especificamente para maximizar el ancho de banda de memoria en APUs AMD Strix Halo (gfx1151, RDNA 3.5).

El paquete no contiene ficheros `.safetensors`: distribuye los pesos en dos shards `SIOQ0001` page-aligned que suman 21,414 GiB, lo que equivale a 4,62 bits por peso (bpw) sobre los 39.785B parametros totales del modelo. La receta de precision es mixta: INT4 Hadamard directo (`HINT4_U4_LINEAR`) en las 256 capas MoE enrutadas e INT8 (`HINT8_G128`) en atencion densa, expertos compartidos y `lm_head`, alimentando las instrucciones WMMA `iu8` nativas de gfx1151.

Su relevancia es doble: por un lado demuestra una via de despliegue de un MoE de ~40B en hardware de consumo con memoria unificada de 128 GiB; por otro, publica mediciones verificadas de throughput, divergencia KL y paridad numerica frente a la referencia BF16, algo poco habitual en cuantizaciones comunitarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (256 expertos enrutados, segun la receta de cuantizacion) |
| Parametros totales | 39.785B |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (flag `--ctx 262144` verificado; needles a 65K y 131K PASS) |
| Tipos de cuantizacion | SiOQ 4,62 bpw: `HINT4_U4_LINEAR` (MoE enrutado) + `HINT8_G128` (atencion densa, expertos compartidos, `lm_head`) + BF16 nativo (normas, biases, embeddings); KV cache `Q8_g32` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `SIOQ0001` v0.8.0 (2 shards `.sioq`, 0 ficheros `.safetensors`), `layout_abi=AMD_GFX115X` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 256 expertos enrutados por capa (49 capas en el forward completo, segun la evaluacion de divergencia KL). La cuantizacion emplea una transformada de Hadamard directa a INT8 (`HINT4`/`HINT8`) con tiles de 16x16x16 y semilla de rotacion `rot_seed_right=0x510c000800000001`, empaquetada directamente desde BF16 (revision `db1fdc0fbffecf3b1df4fa2b0d44b75e5237e469`) sin pasar por un checkpoint intermedio en safetensors. El contenedor incluye 632 tensores y cabecera con CRC32C verificado.

La innovacion tecnica principal es el formato SiOQ: un layout de pesos con mmap cero-copia y `hipHostRegisterMapped` que permite cargar el modelo en 1,304 s en frio, junto con kernels WMMA `iu8` agrupados (`BM=64`) para el MoE y un contrato de 0-ULP entre formas de onda `M=1` y `M=5`. La decodificacion especulativa se delega en el drafter upstream incoai/Flint-DFlash2 (0,750 GiB BF16, cuantizado a Q4 en carga con `FLINT_DFLASH_Q4=1`). No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y razonamiento con modo thinking siempre activo (etiquetas think por defecto).
- Razonamiento matematico (68/100 en gsm8k dentro del quality suite publicado).
- Conocimiento general y respuesta a preguntas tipo MMLU (50/100 medido).
- Seguimiento de instrucciones (14/14 en items completados del suite de instrucciones).
- Manejo de contexto largo verificado con needles a 65K y 131K tokens.
- Decodificacion especulativa con drafter externo (Flint-DFlash2) con paridad greedy exacta de 1024/1024 tokens.
- Cache de prefijo en disco `.sioq-kv` para reanudacion rapida de contexto.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades multimodales (vision, audio): no disponible en la informacion.

## Casos de uso

- Razonamiento de contexto largo en local: con 262.144 tokens de ventana y needles verificados a 131K, el modelo puede analizar repositorios completos, expedientes o documentacion extensa en una sola pasada sobre un APU Strix Halo con 128 GiB de memoria unificada.
- Asistente de codigo y chat interactivo: los 75,66 tok/s en decode `c=1` para codigo y 65,31 tok/s para chat (T=1.0) permiten una experiencia conversacional fluida en hardware de consumo sin GPU dedicada.
- Servicio multiusuario ligero: con `--seats 4` y decodificacion concurrente `c=4` a 152,5 tok/s, es viable atender a varios usuarios simultaneos en un unico equipo para tareas de razonamiento y resumen.
- Procesamiento por lotes con cache de prefijo: el recargado en frio de prefijos `.sioq-kv` desde NVMe en 10,80-16,66 ms para bloques de 4K acelera pipelines que reutilizan el mismo contexto (por ejemplo, evaluacion repetida de documentos con prompts variables).
- Razonamiento matematico asistido: el rendimiento en gsm8k (68/100 con truncado a 512 tokens) lo hace util para tutoria o verificacion de calculos paso a paso, siempre con supervision humana por el riesgo de alucinacion en cadenas largas.
- Investigacion en cuantizacion y kernels: el paquete publica metricas reproducibles de divergencia KL (0,0729 en M=1, 0,0489 en PP), acuerdo Top-1 del 100% y contrato 0-ULP, lo que lo convierte en una referencia para estudiar formatos de pesos optimizados por ISA.
- Despliegue en entornos con restricciones de memoria: al ocupar 21,4 GiB en disco y cargar por mmap cero-copia en 1,3 s, encaja en estaciones de trabajo con memoria unificada donde un BF16 de 75 GiB no cabria.

## Benchmarks y rendimiento

Medidos por el autor en AMD Strix Halo (gfx1151, 128 GiB) con `--ctx 262144 --seats 4` y drafter Flint-DFlash2 Q4:

| Metrica | Resultado | Protocolo |
|---|---:|---|
| Decode T=1.0 c=1 (codigo / chat) | 75,66 / 65,31 tok/s | 3 semillas, top_p=0.95, top_k=20 |
| Decode greedy T=0 c=1 con especulacion | 93,2 tok/s | paridad exacta 1024/1024 |
| Decode greedy T=0 concurrente c=4 | 152,5 tok/s | +37,6% sobre baseline previo |
| Prefill en frio pp2K / pp8K | 1.583 / 1.250 tok/s | `FLINT_PREFILL_BM64=1` |
| Carga en frio del modelo | 1,304 s | mmap cero-copia |
| Recarga de prefijo `.sioq-kv` 4K desde NVMe | 10,80-16,66 ms | 66,6-94,6 MiB |
| Quality suite (228 items) | 140/228 (61,4%) | T=0, limite de 512 tokens |
| gsm8k / mmlu / instrucciones / contexto largo | 68/100 / 50/100 / 14/20 / 8/8 | mismo suite |
| Divergencia KL (M=1 / PP) | 0,0729 / 0,0489 | forward completo de 49 capas vs BF16 FP32 |
| Acuerdo Top-1 | 100,0% | M=1 frente a M=5, 0-ULP |

Nota del autor: el limite fijo de 512 tokens por item penaliza al modelo por su modo thinking siempre activo; entre los items que cerraron respuesta dentro del limite, la precision fue del 94,0%.

## Requisitos de hardware

- VRAM/memoria: 21,414 GiB de pesos `.sioq`; con KV cache `Q8_g32` y contexto de 262.144 tokens el consumo adicional depende del numero de asientos, pero el diseno apunta a los 128 GiB de memoria unificada de Strix Halo.
- GPU objetivo: exclusivamente AMD Strix Halo (gfx1151, RDNA 3.5). El layout `AMD_GFX115X` y los kernels `iu8` WMMA estan compilados con `--offload-arch=gfx1151`.
- Compatibilidad con GPU de consumo: si, pero solo APUs Strix Halo; no esta pensado para RTX 4090, A100 ni H100, que no comparten ISA ni layout.
- Opciones de despliegue: servidor propio `gilby/TensorFold` (rama `sioq`), modulo `engines/flint_sioq` compilado con `hipcc`; no hay soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Throughput y latencia: ver tabla de benchmarks (75,66 tok/s decode en c=1, 152,5 tok/s en c=4, prefill 1.583 tok/s a 2K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / precision | Licencia | Hardware |
|---|---|---|---|---|---|
| Flint-1.1-SiOQ-4.5bpw-gfx115x | 39,785B (MoE) | 262.144 | SiOQ 4,62 bpw | Apache-2.0 | AMD gfx1151 |
| RecursiveSI/flint-v1.1 (base) | 39,785B (MoE) | no disponible | BF16 (~75 GiB) | no disponible | GPU generica |
| incoai/Flint-DFlash2 (drafter) | no disponible (0,750 GiB BF16) | no disponible | BF16 / Q4 en carga | Apache-2.0 | AMD gfx1151 |

No se dispone de datos de benchmarks comparativos con otras cuantizaciones del mismo modelo base ni con modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total de hardware AMD gfx1151: el layout `AMD_GFX115X` y los kernels HIP no son portables a NVIDIA ni a otras arquitecturas AMD sin reempaquetar el modelo.
- El formato SiOQ y la libreria `tensorfold` son propietarios y de nicho; requiere compilar el modulo HIP desde el repositorio `gilby/TensorFold` (rama `sioq`) y el proyecto `gilby/sioq`.
- Modo thinking siempre activo: el modelo emite etiquetas think por defecto, lo que infla el consumo de tokens y penaliza suites con limite fijo de 512 tokens (61,4% global frente a 94,0% en items completados).
- Riesgo de alucinacion inherente a modelos de razonamiento; el 50/100 en mmlu y el 68/100 en gsm8k sugieren precision moderada que exige verificacion en produccion.
- Idiomas soportados no documentados: no hay garantia de calidad fuera del ingles.
- La licencia Apache-2.0 cubre el empaquetado, pero la licencia y condiciones del modelo base RecursiveSI/flint-v1.1 no se detallan en la informacion disponible; conviene verificarlas antes de uso comercial.
- Solo 67 descargas y 0 likes en el momento de la consulta: ecosistema muy pequeno, con escasa validacion independiente de las metricas publicadas.
- El drafter especulativo se descarga por separado desde incoai/Flint-DFlash2; sin el, el rendimiento greedy cae respecto a los 93,2 tok/s reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unigilby/Flint-1.1-SiOQ-4.5bpw-gfx115x
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Drafter especulativo: https://huggingface.co/incoai/Flint-DFlash2
- Repositorio del servidor: https://github.com/gilby/TensorFold
- Repositorio del formato SiOQ: https://github.com/gilby/sioq
