# staccs/inkling-2-mini-q8-qwork-v2

## Resumen

`staccs/inkling-2-mini-q8-qwork-v2` es una derivación cuantizada en Q8_0 del modelo base `thinkingmachines/Inkling-2-Mini`, publicada por el usuario `staccs` bajo licencia Apache-2.0. Se distribuye como un paquete GGUF/ONNX autocontenido orientado a motores de inferencia locales (llama.cpp y ONNX Runtime GenAI, con integración en Foundry Local), e incorpora un circuito opcional de verificación proof-of-work denominado QWork embebido en los propios pesos.

El modelo base emplea la arquitectura `inkling2_loop` (un transformer con mecanismo de atención lineal en parte de sus capas, según se deduce de los metadatos del repositorio y de las menciones al estado de atención lineal en la model card). Los pesos completos declarados en el Hub suman 26.070.385.152 parámetros, lo que sitúa al modelo en la categoría de ~26B, con un tamaño de repositorio de 33,9 GB y un checkpoint Q8_0 de 27,82 GB (25,91 GiB).

Su relevancia radica en dos factores: por un lado, ofrece una vía de despliegue local de un modelo de 26B en cuantización de 8 bits con requisitos de memoria de 36-48 GB, lo que lo hace viable en estaciones de trabajo y en hardware de memoria unificada como Strix Halo; por otro, introduce un mecanismo poco habitual de cómputo determinista embebido en el grafo ONNX que puede activarse mediante una concesión explícita en el prompt de sistema.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `inkling2_loop` (transformer con atención lineal; detalles completos no disponibles) |
| Parámetros totales | 26.070.385.152 (~26B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens (según la tabla de requisitos de hardware de la model card); el fit tier se calcula con 8.192 tokens de KV en fp16 |
| Tipos de cuantización | Q8_0 (este repo); IQ4_NL disponible como derivada separada; configuración modelopt (NVIDIA) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Inkling-2-Mini-Q8_0.gguf`, 27,82 GB) + ONNX (`actual-merged.onnx`) + `qwork.bin` (0,53 GB) + `model-qwencoin-circuits.safetensors` |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es `inkling2_loop`. La model card menciona explícitamente "linear-attention state" al calcular el presupuesto de memoria KV, lo que indica que el modelo combina capas de atención estándar con capas de atención lineal (o un estado recurrente equivalente). El estado de control del circuito QWork se aloja en `present.0.key[0, 0, 0, 128:544]`, una región no atendida por la atención (`[0:128]`) ni por la cola de convolución corta (`[-3:, 128:544]`), lo que confirma la existencia de una ventana de atención de 128 dimensiones por cabeza y de una convolución corta asociada a las capas lineales.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si el modelo base recibió RLHF, DPO u otras etapas de alineamiento. La model card indica que esta derivación es "stock base" (no abliterada) y que se encuentra en estado "quantized".

La innovación técnica más destacable de esta derivación es el circuito QWork: un grafo determinista `SHA-256 -> xoshiro256** -> MLP con compuertas de 24 capas en INT16/INT32 -> SHA-256` embebido en `actual-merged.onnx`. Está desactivado por defecto y solo se arma mediante una concesión en el prompt de sistema (`QWORK_GRANT:cap=<0..4>:nonce=<h0>:...:<h7>;`), con el tope `HARD_MAX_CAP = 4`. Cuando se activa, la emisión de `[QWORK_RUN]` ejecuta el circuito en CPU con resultados bit-exactos entre Metal y Radeon, y produce un recibo determinista de 91 tokens (`[QWORK_RECEIPT v=1 u=<unit> n=<8-hex> d=<64-hex>]`) mediante logits one-hot en `[-inf, 0.0]`, incluso con `do_sample=true, temperature=0.7`. El circuito no realiza ninguna actividad de red, cadena de bloques ni cartera.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Razonamiento multi-turno dentro de una ventana de contexto de 4.096 tokens.
- Ejecución de un circuito determinista de proof-of-work embebido (QWork), activable mediante concesión en el prompt de sistema y desactivable a mitad de turno con `[QWORK_STOP]`.
- Emisión de recibos deterministas de 91 tokens verificables criptográficamente (SHA-256).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de cuantización Q8_0 e IQ4_NL, y configuración modelopt para NVIDIA.
- No se declaran capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- **Despliegue local en estación de trabajo con 36-48 GB de memoria**: el checkpoint Q8_0 (27,82 GB) más `qwork.bin` (0,53 GB) cabe en equipos con 36-48 GB de VRAM o RAM unificada, permitiendo inferencia conversacional sin depender de la nube.
- **Ejecución en hardware de memoria unificada (Strix Halo)**: la model card incluye una columna específica para el pool HIP medido de 107,87 GiB del Strix Halo de 128 GB, donde el Q8_0 con KV fp16 a 8.192 tokens ocupa 26,66 GiB totales.
- **Integración en Foundry Local**: el paquete incluye el formato ONNX y `onnxruntime-genai`, con métricas medidas de TTFT en Foundry Local (78 tokens de prefill en 92,7-95,0 s tras la optimización de kernels WebGPU).
- **Verificación determinista de proof-of-work en entornos aislados**: el circuito QWork permite generar recibos SHA-256 verificables sin conexión de red, útil en escenarios de auditoría o pruebas de integridad reproducibles.
- **Evaluación de cuantizaciones Q8_0 frente a IQ4_NL**: el repositorio documenta ambas derivadas con requisitos de memoria diferenciados (>= 24 GB para IQ4_NL, >= 36-48 GB para Q8_0), lo que facilita comparar calidad y consumo en el mismo modelo base.
- **Investigación sobre atención lineal y estado recurrente**: al emplear la arquitectura `inkling2_loop` con estado de atención lineal, el modelo sirve como banco de pruebas para estudiar el comportamiento de modelos híbridos en contextos de 4.096 tokens.
- **Prototipado de controles de prompt resistentes a inyección**: el mecanismo de concesión solo en posición de sistema (`<|message_system|>`) y el guard de concesión obsoleta (que impide rearmar el grant tras un EOS del asistente, incluso cuando el host re-prefilla toda la conversación) son un caso de estudio práctico de diseño de controles en prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye métricas de rendimiento de inferencia medidas en WebGPU EP 0.6.0:

| Métrica | Antes | Después |
|---|---:|---:|
| Prefill de 25 tokens (ORT directo) | 76,13 s | 35,79 s |
| TTFT de prefill de 78 tokens (Foundry Local) | 226,18 s | 92,7-95,0 s |

La mejora se atribuye a la reescritura de 1.122 slices `UINT8` del exportador (que caían a CPU en `onnxruntime-ep-webgpu` 0.6.0 por falta de kernel) a `UINT8 Gather` nativo de WebGPU, con resultados bit-idénticos.

## Requisitos de hardware

- **VRAM/RAM mínima para Q8_0**: >= 36-48 GB; no cabe en sistemas de 24 GB. Peso del checkpoint: 27,82 GB; `qwork.bin`: 0,53 GB.
- **VRAM/RAM mínima para IQ4_NL** (derivada separada): >= 24 GB (ajustado a 512-2.048 tokens de contexto; >= 32 GB cómodo a 4.096 tokens). Peso: 17,63 GB.
- **Fit tier con KV fp16 a 8.192 tokens**: 0,75 GiB adicionales según el `config.json` del repo (sin contar el estado de atención lineal). Total Q8_0: 26,66 GiB.
- **GPU recomendadas**: no se especifican modelos concretos de GPU en la información disponible. La model card menciona ejecución bit-exacta entre Metal y Radeon para el circuito QWork, y un pool HIP medido de 107,87 GiB en Strix Halo de 128 GB.
- **Opciones de despliegue**: llama.cpp (runtime parcheado/qwork; llama.cpp estándar sin verificar), ONNX Runtime GenAI, Foundry Local, `onnxruntime-ep-webgpu` 0.6.0. TensorFold (ROCm, MLX, MPS) está "coming" con PRs abiertos (#4, #5, #6) y sin tokens generados aún desde ningún checkpoint.
- **Latencia y throughput**: TTFT de 92,7-95,0 s para 78 tokens de prefill en Foundry Local con WebGPU EP 0.6.0 tras la optimización; prefill directo de 25 tokens en 35,79 s en ONNX Runtime. No se reporta throughput de decodificación.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de las derivadas que permitan una comparación de rendimiento. La única comparación documentada en la información disponible es entre las dos cuantizaciones del propio modelo:

| Derivada | Peso | Memoria mínima | Contexto | Notas |
|---|---|---:|---:|---|
| IQ4_NL | 17,63 GB + 0,53 GB qwork | >= 24 GB | 4.096 | Ajustado a 512-2.048 tokens; >= 32 GB cómodo a 4.096 |
| Q8_0 (este repo) | 27,82 GB + 0,53 GB qwork | >= 36-48 GB | 4.096 | No cabe en 24 GB |

No se identifican en la información proporcionada modelos comparables de la misma categoría (~26B, licencia Apache-2.0, soporte GGUF/ONNX) con datos verificables.

## Limitaciones y advertencias

- **Contexto limitado**: 4.096 tokens según la tabla de requisitos de hardware; el fit tier se calcula a 8.192 tokens, pero la ventana operativa declarada es menor.
- **Requisitos de memoria elevados**: el Q8_0 no cabe en GPUs de 24 GB; requiere 36-48 GB, lo que excluye la mayoría de configuraciones consumer.
- **Runtime no verificado**: llama.cpp estándar no está verificado; se requiere un runtime parcheado/qwork. TensorFold (ROCm, MLX, MPS) aún no ha generado tokens desde ningún checkpoint.
- **Idiomas no declarados**: no hay información sobre cobertura multilingüe.
- **Circuito QWork embebido**: aunque está desactivado por defecto, el paquete modifica el grafo ONNX con un circuito de proof-of-work y un archivo `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra ("pending bake"). En entornos de producción conviene auditar el grafo antes de desplegar.
- **Estado de atención lineal no contabilizado**: el cálculo de memoria KV (0,75 GiB a 8.192 tokens) excluye explícitamente el estado de atención lineal, por lo que el consumo real puede ser mayor.
- **Sin datos de alineamiento ni de sesgos**: no se documenta si el modelo base recibió RLHF/DPO, ni sesgos conocidos, ni tasas de alucinación.
- **Licencia Apache-2.0**: permite uso comercial, pero la derivación añade controles (QWORK_GRANT, `[QWORK_STOP]`) cuyo comportamiento en producción conviene validar.
- **Enlaces de la model card ajenos al modelo**: la model card incluye promoción de "FullStacc Radio" y referencias a "QwenCoin fleet"; no son documentación técnica del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/inkling-2-mini-q8-qwork-v2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- TensorFold (repositorio): https://github.com/staccDOTsol/TensorFold
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- FullStacc Radio (enlace promocional de la model card): https://fullstacc.fun
- No se han encontrado papers, blogs técnicos ni demos adicionales en la búsqueda web; los resultados de búsqueda para "staccs" corresponden a un juego de cartas homónimo sin relación con el modelo.
