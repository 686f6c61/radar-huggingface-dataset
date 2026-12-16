# olnnn/Inkling-2-Mini-EMEANS

## Resumen

Inkling-2-Mini-EMEANS es una coleccion de cuantizaciones experimentales de precision mixta en formato `.emns` (e-means) del modelo base `thinkingmachines/Inkling-2-Mini`, un transformer MoE de 26,4 mil millones de parametros totales con 5,4 mil millones de parametros activos. El autor, el usuario `olnnn` de Hugging Face, publica cuatro variantes (`EM-Q2_XXS`, `EM-Q2_S`, `EM-Q2_L` y `EM-Q3`) que comprimen los pesos a entre 2,27 y 3,04 bits por peso, con tamanos de 5,89 GiB a 9,20 GiB, pensadas para caber integramente en una GPU de 12 GB de VRAM sin derrame de pesos a memoria del sistema.

La relevancia de esta publicacion radica en que demuestra una via practica para ejecutar un MoE de 26,4B en hardware de consumo (por ejemplo, una RX 6700 XT de 12 GB) a velocidades de decodificacion de 47-48 tok/s, algo impensable con cuantizaciones convencionales GGUF de 4 bits. Para ello introduce un formato propietario de cuantizacion de bajo bit con rotacion Hadamard (WHT) por grupos de 128, codebooks `EM2D_K8_G128` / `EM2D_K16_G128` y kernels CUDA/HIP personalizados que requieren un fork especifico de `llama.cpp` denominado `roland-engine`.

Todas las variantes incorporan una LoRA de recuperacion de bucle entrenada con GRPO (`inkling2_grpo_v1`) fusionada en los pesos, y se acompanan de un stub de metadatos en GGUF (tokenizador y configuracion, sin pesos) y un proyector de vision opcional `mmproj-Q4` que habilita el pipeline `image-text-to-text`. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con 128 expertos y recuperacion de bucle GRPO |
| Parametros totales | 26,4 B |
| Parametros activos | 5,4 B |
| Longitud de contexto | 32.768 tokens (valor usado en los comandos de ejemplo del autor; no se especifica maximo oficial) |
| Tipos de cuantizacion | `.emns` e-means de precision mixta: `EM-Q2_XXS` (2,27 bpw), `EM-Q2_S` (2,52 bpw), `EM-Q2_L` (2,50 bpw), `EM-Q3` (3,04 bpw); proyector de vision `mmproj-Q4` (4,0 bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.emns` (formato propietario e-means) + stub `Inkling-2-Mini-metadata-stub.gguf` + `mmproj-Inkling-2-Mini-Q4.emns` opcional |

Detalle de las variantes publicadas:

| Bits | Cuantizacion | Tamano (GiB / GB) | Chequeo local | Decodificacion | Fichero |
|---|---|---:|---|---:|---|
| 2,27 bpw | `EM-Q2_XXS` | 5,89 / 6,33 | 7/12 (suite de 12 tareas) | 48,5 tok/s | `Inkling-2-Mini-EM-Q2_XXS.emns` |
| 2,52 bpw | `EM-Q2_S` | 6,51 / 7,00 | 10/12 (suite de 12 tareas) | 48,1 tok/s | `Inkling-2-Mini-EM-Q2_S.emns` |
| 2,50 bpw | `EM-Q2_L` | 7,59 / 8,15 | 11/12 (suite de 12 tareas) | 48,3 tok/s | `Inkling-2-Mini-EM-Q2_L.emns` |
| 3,04 bpw | `EM-Q3` | 9,20 / 9,87 | 10/13 (`ab_bench`) | 47,6 tok/s | `Inkling-2-Mini-EM-Q3.emns` |
| 4,0 bpw | `mmproj-Q4` (vision opcional) | 0,16 / 0,18 | cos = 0,995 frente a F16 | — | `mmproj-Inkling-2-Mini-Q4.emns` |
| — | stub de metadatos (obligatorio) | 0,011 / 0,012 | — | — | `Inkling-2-Mini-metadata-stub.gguf` |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con 26,4 mil millones de parametros totales y 5,4 mil millones activos por token, lo que reduce el coste computacional de inferencia a pesar del tamano del repositorio. Sobre esa base, el autor aplica una cuantizacion e-means de precision mixta que combina rotacion Hadamard (Walsh-Hadamard Transform) por grupos de 128 elementos con codebooks especificos (`EM2D_K8_G128` para las variantes Q2 y `EM2D_K16_G128` para Q3) y planos de reasignacion de expertos ejecutados en GPU. Las variantes `EM-Q2_S` y `EM-Q2_XXS` podan el numero de expertos de 128 a 104 y reasignan en el kernel, mientras que `EM-Q2_L` conserva los 128 expertos completos a un coste de bpw casi identico al de `EM-Q2_S`.

Todas las compilaciones incorporan una LoRA de recuperacion de bucle entrenada con GRPO (Group Relative Policy Optimization) denominada `inkling2_grpo_v1`, con una tasa de exito declarada de 120/120 en el bucle de evaluacion interno; no se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO adicional. Los kernels de cuantizacion estan implementados como parche sobre `llama.cpp` (commit `b2236cb39`) con soporte para CUDA (WMMA) y ROCm/HIP, y la carga del modelo requiere el motor `roland-engine` en version `v0.2.0-emeans` o superior (las variantes `EM-Q2_*` no son legibles por versiones `v0.1.1-emeans`).

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto de hasta 32.768 tokens.
- Razonamiento de varios pasos y recuperacion de bucles degradados gracias a la LoRA GRPO fusionada.
- Procesamiento de imagen y texto (`image-text-to-text`) cuando se carga el proyector `mmproj-Inkling-2-Mini-Q4.emns`.
- Capacidad de mezcla de expertos con enrutamiento dinamico (128 expertos en `EM-Q2_L` y `EM-Q3`, 104 en `EM-Q2_S` y `EM-Q2_XXS`).
- Ejecucion local en GPU de consumo con soporte CUDA y ROCm/HIP.
- Exposicion mediante API compatible con OpenAI a traves de `llama-server` en cualquier puerto local.
- Integracion con clientes de terceros: Open WebUI, OpenCode, Cline, `pi`, SillyTavern y clientes Python.
- No se documentan capacidades especificas de tool calling, function calling, agentes o modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistente conversacional local en estacion de trabajo con GPU de 12 GB: cargando `EM-Q2_L` (7,59 GiB) o `EM-Q3` (9,20 GiB) mediante `llama-server` en un puerto local y conectando un cliente compatible con OpenAI, se obtiene un chatbot multi-turno con 32.768 tokens de contexto sin depender de la nube.
- Analisis de imagenes y documentos escaneados: con el proyector `mmproj-Inkling-2-Mini-Q4.emns` cargado, el pipeline `image-text-to-text` permite describir imagenes, extraer texto de capturas o resumir diagramas tecnicos en local.
- Generacion de codigo asistida en IDE: el servidor local expuesto en `http://127.0.0.1:<PORT>/v1` se integra con clientes como Cline u OpenCode para autocompletado y refactorizacion sobre repositorios, aprovechando la ventana de 32k tokens.
- Prototipado de agentes y flujos multi-paso: la LoRA GRPO de recuperacion de bucle reduce el riesgo de repeticiones infinitas en cadenas de razonamiento, lo que resulta util en pipelines de agentes experimentales ejecutados en hardware modesto.
- Evaluacion comparativa de cuantizaciones de bajo bit: investigadores que estudian el impacto de bpw en calidad pueden desplegar las cuatro variantes (`EM-Q2_XXS`, `EM-Q2_S`, `EM-Q2_L`, `EM-Q3`) sobre el mismo motor y comparar su comportamiento en tareas propias.
- Servicio de inferencia en entornos con restricciones de memoria: en estaciones con una unica GPU de 12 GB o incluso 8 GB (para `EM-Q2_XXS`, 5,89 GiB), el modelo completo cabe en VRAM con cero derrame de pesos, lo que permite servir peticiones concurrentes sin swap a RAM.
- Investigacion sobre cuantizacion e-means y kernels personalizados: el repositorio incluye el parche sobre `llama.cpp` y los codebooks, lo que facilita reproducir y auditar el esquema de cuantizacion en CUDA y ROCm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica explicitamente que las suites `12-task` y `ab_bench` son pruebas internas de sanity check, no comparables entre filas, y que los benchmarks externos (HumanEval+, MBPP+ y KLD post-GRPO) estan planificados para una siguiente pasada de validacion.

Los unicos datos numericos publicados son los chequeos internos y las velocidades de decodificacion, medidos en una AMD RX 6700 XT:

| Variante | Chequeo interno | Decodificacion (tok/s) |
|---|---|---|
| `EM-Q2_XXS` | 7/12 (suite 12 tareas) | 48,5 |
| `EM-Q2_S` | 10/12 (suite 12 tareas) | 48,1 |
| `EM-Q2_L` | 11/12 (suite 12 tareas) | 48,3 |
| `EM-Q3` | 10/13 (`ab_bench`) | 47,6 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 5,89 GiB (`EM-Q2_XXS`) y 9,20 GiB (`EM-Q3`) solo para pesos; anadir aproximadamente 0,16 GiB si se carga el proyector de vision `mmproj-Q4` y el stub de metadatos (0,011 GiB).
- GPU recomendadas: RX 6700 XT (12 GB, gfx1031) es la referencia medida por el autor; el motor soporta oficialmente CUDA 12.4/12.8 sobre RTX 20/30/40/50, T4, L4, A100 y H100, y ROCm/HIP sobre AMD.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB (todas las variantes) y en tarjetas de 8 GB para `EM-Q2_XXS` (5,89 GiB) y potencialmente `EM-Q2_S` (6,51 GiB) con poco margen para el contexto KV.
- Opciones de despliegue: `llama-server` y `llama-cli` del fork `roland-engine` (v0.2.0-emeans o superior; la release v0.6.0 incluye binarios para Windows y Linux con CUDA y ROCm). No es compatible con LM Studio, Ollama ni `llama.cpp` estandar sin aplicar el parche.
- Latencia y throughput: 47,6-48,5 tok/s de decodificacion en RX 6700 XT con `-ngl 99 -np 1 -c 32768 -ub 128 -fa on -ctk q4_0 -ctv q4_0`, segun los comandos del autor. No se publica latencia de prefill ni throughput con lotes mayores.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones directas con otros modelos en la informacion proporcionada. Como referencia estructural, el modelo base `thinkingmachines/Inkling-2-Mini` (26,4B totales, 5,4B activos) es el unico punto de comparacion documentado; frente a el, esta publicacion reduce el peso en disco de decenas de gigabytes a 5,89-9,20 GiB a cambio de requerir un motor especifico. No se han encontrado en la informacion disponible alternativas comparables con las que establecer una tabla de parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- El formato `.emns` es propietario y no lo leen LM Studio, Ollama ni `llama.cpp` estandar; el usuario debe compilar o descargar `roland-engine` v0.2.0-emeans o superior.
- Las variantes `EM-Q2_*` requieren `v0.2.0-emeans`; versiones `v0.1.1-emeans` solo abren `EM-Q3`.
- Las cuantizaciones de 2,27-3,04 bpw implican perdida de calidad no cuantificada con benchmarks externos; los chequeos internos (7/12 a 11/12) sugieren degradacion significativa, especialmente en `EM-Q2_XXS`.
- La poda de expertos en `EM-Q2_S` y `EM-Q2_XXS` (104 de 128) puede afectar a dominios poco representados en el entrenamiento original.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento multilingue; el campo `language` no esta disponible.
- Riesgo de alucinacion inherente a modelos de 26,4B en cuantizacion agresiva; no se han publicado evaluaciones de fidelidad factual.
- La LoRA GRPO de recuperacion de bucle esta fusionada en pesos y no se documenta su efecto sobre otras tareas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `thinkingmachines/Inkling-2-Mini` puede tener condiciones adicionales no verificadas en esta ficha.
- El autor no publica resultados de benchmarks externos; la evaluacion de calidad en produccion queda pendiente de validacion independiente.
- El repo ocupa 38,9 GB por incluir las cuatro variantes y el proyector; conviene descargar solo los ficheros necesarios con `--include`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olnnn/Inkling-2-Mini-EMEANS
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor `roland-engine` (release v0.6.0): https://github.com/olsn-bit/roland-engine/releases/tag/v0.6.0
- Repositorio `roland-engine`: https://github.com/olsn-bit/roland-engine
- Parche sobre `llama.cpp`: `patches/0001-ggml-cuda-add-e-means-.emns-HIP-CUDA-kernels-WMMA-pr.patch` (dentro del repositorio de `roland-engine`)
