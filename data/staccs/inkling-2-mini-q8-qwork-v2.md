# staccs/inkling-2-mini-q8-qwork-v2

## Resumen

Inkling-2-Mini Q8_0 QWork v2 es una distribución cuantizada y empaquetada del modelo base `thinkingmachines/Inkling-2-Mini`, publicada por el usuario `staccs` dentro de la flota que el autor denomina QwenCoin. El paquete combina pesos en formato GGUF Q8_0 con un grafo ONNX (`actual-merged.onnx`) que integra un circuito determinista de verificación proof-of-work llamado QWork, desactivado por defecto. El modelo base es un transformer de aproximadamente 26.070 millones de parámetros (unos 25,91 GiB en Q8_0), empaquetado con licencia Apache-2.0.

La relevancia de esta ficha es doble. Por un lado, documenta un modelo de ~26B en cuantización de 8 bits con un contexto de referencia de 4.096 tokens según la model card. Por otro, ilustra un patrón poco habitual: la inyección de circuitos auxiliares dentro de los pesos y del grafo de inferencia, con controles explícitos a nivel de prompt de sistema y estado que vive en zonas no atendidas por la atención. Es un artefacto experimental orientado a entornos con ONNX Runtime GenAI y Foundry Local, más que un modelo listo para producción general.

Conviene subrayar que la información disponible es la de la model card del derivado y los metadatos del repositorio. No se aportan datos sobre el corpus de entrenamiento del modelo base, sus benchmarks ni sus idiomas, por lo que esas filas quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `inkling2_loop` (según runtime de la flota); detalles internos del base no disponibles |
| Parametros totales | 26.070.385.152 (~26,07 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens (según tabla de requisitos de hardware del derivado); contexto nativo del base no disponible |
| Tipos de cuantizacion | Q8_0 (principal), IQ4_NL (variante del mismo autor), configuración modelopt (NVIDIA) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Inkling-2-Mini-Q8_0.gguf`), ONNX (`actual-merged.onnx`), safetensors auxiliar (`model-qwencoin-circuits.safetensors`), `qwork.bin` |

## Arquitectura y entrenamiento

El modelo base es un transformer de ~26B parámetros, identificado en la flota como arquitectura `inkling2_loop`. La model card del derivado no documenta la composición del dataset de entrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO; esa información corresponde al repositorio original de `thinkingmachines/Inkling-2-Mini` y no está incluida en el material disponible. Lo que sí describe el derivado es su capa de empaquetado: pesos GGUF Q8_0 de 27,82 GB acompañados de un binario `qwork.bin` de 0,53 GB y un grafo ONNX fusionado.

La innovación técnica destacable no está en el modelo lingüístico sino en el circuito QWork embebido. Se trata de un verificador determinista compuesto por SHA-256, un generador xoshiro256** y una MLP con compuertas de 24 capas en INT16/INT32, ejecutado en CPU y bit-exacto entre Metal y Radeon. Su activación requiere una concesión en el mensaje de sistema (`QWORK_GRANT:cap=<0..4>:nonce=<h0>:...:<h7>;`), se limita a `HARD_MAX_CAP = 4`, se puede desarmar con `[QWORK_STOP]` y se reinicia en cada turno. El estado de control se almacena en `present.0.key[0, 0, 0, 128:544]`, fuera de la zona atendida por la atención (`[0:128]`), de modo que la decodificación del LLM no se corrompe. Adicionalmente, el artefacto reescribe 1.122 operaciones de dequantización a `UINT8 Gather` nativo de WebGPU para evitar round-trips GPU-CPU.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta `conversational` del repositorio.
- Ejecución de un circuito proof-of-work determinista opt-in, con recibos canónicos de 91 tokens emitidos vía logits one-hot.
- Control de activación mediante concesión en mensaje de sistema, con protección frente a inyección de prompts en mensajes de usuario o herramienta.
- Parada a mitad de turno (`[QWORK_STOP]`) y reinicio automático entre turnos.
- Compatibilidad declarada con endpoints y con Foundry Local / ONNX Runtime GenAI.
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes o multilingüismo del modelo base: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue local en estaciones con 36-48 GB de memoria unificada o VRAM: el paquete Q8_0 está pensado para equipos que no caben en 24 GB, con contexto de 4.096 tokens, lo que encaja en workstations y portátiles de gama alta con memoria unificada.
- Experimentación con verificación determinista en pipelines de agentes: el circuito QWork permite generar recibos reproducibles sin actividad de red, útil para auditar que una ejecución concreta se produjo en local.
- Integración en Foundry Local: la model card documenta el uso con `ChatSession` y ONNX Runtime GenAI, por lo que sirve para prototipar asistentes conversacionales en Windows con aceleración WebGPU.
- Pruebas de robustez frente a inyección de prompts: el diseño de concesión solo en mensaje de sistema permite evaluar defensas frente a instrucciones maliciosas en mensajes de usuario o de herramienta.
- Benchmarking de kernels WebGPU: el artefacto incluye métricas de prefill y decodificación en iGPU Radeon 8060S, útil para comparar el rendimiento de `UINT8 Gather` frente a `Slice` en `onnxruntime-ep-webgpu`.
- Evaluación de cuantización Q8_0 frente a IQ4_NL: el mismo autor publica ambas variantes, lo que permite comparar calidad y huella de memoria en el mismo modelo base.
- Investigación sobre arquitecturas con estado no atendido: el uso de `present.0.key` como almacén de control es un caso de estudio para quienes diseñan circuitos auxiliares dentro de grafos de inferencia.

## Benchmarks y rendimiento

La model card no incluye benchmarks de calidad lingüística (MMLU, HumanEval, GSM8K u otros). Sí aporta métricas de rendimiento del runtime WebGPU EP 0.6.0 medidas en una iGPU AMD Radeon 8060S:

| Metrica | Antes | Despues |
|---|---|---|
| Prefill de 25 tokens (ORT directo) | 76,13 s | 35,79 s |
| TTFT de prefill de 78 tokens (Foundry Local) | 226,18 s | 92,7-95,0 s |
| Decodificacion (Radeon 8060S iGPU) | 5,48 s/token | ~3,13 s/token |
| `MemcpyToHost` total | 34,85 s / 27.647 copias | 2,11 s / 1.812 copias |

No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM/RAM mínima para Q8_0: 36-48 GB; no cabe en sistemas de 24 GB. El paquete pesa 27,82 GB de pesos más 0,53 GB de `qwork.bin`.
- Variante IQ4_NL del mismo autor: 17,63 GB de pesos, mínimo 24 GB (ajustado a 512-2.048 tokens de contexto; 32 GB recomendable para 4.096).
- Presupuesto de memoria según la model card: pesos Q8_0 25,91 GiB más KV en fp16 a 8.192 tokens (0,75 GiB), total 26,66 GiB; el estado de atención lineal no se contabiliza.
- GPU recomendadas: no se especifican modelos discretos; las mediciones se hicieron en iGPU AMD Radeon 8060S y se menciona un pool HIP medido de 107,87 GiB en Strix Halo de 128 GB.
- Cabe en consumer GPU: sí, en configuraciones de 36-48 GB (por ejemplo, memorias unificadas de gama alta); no en tarjetas de 24 GB.
- Opciones de despliegue: ONNX Runtime GenAI, Foundry Local, llama.cpp (runtime parcheado/qwork; llama.cpp estándar sin verificar), TensorFold en ROCm/MLX/MPS en camino vía PRs abiertos.
- Latencia y throughput: decodificación de ~3,13 s/token y TTFT de 92,7-95,0 s para 78 tokens en la iGPU medida; no hay datos para GPU discretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| staccs/inkling-2-mini-q8-qwork-v2 | ~26,07 B | 4.096 | Apache-2.0 | GGUF + ONNX, runtime parcheado | Incluye circuito QWork opt-in |
| thinkingmachines/Inkling-2-Mini (base) | ~26,07 B | no disponible | Apache-2.0 | Pesos originales | Sin circuito QWork ni empaquetado ONNX |
| Variante IQ4_NL del mismo autor | ~26,07 B | 4.096 | Apache-2.0 | GGUF | Menor huella (17,63 GB), mínimo 24 GB |

No se dispone de datos de benchmarks para comparar calidad con alternativas de la misma categoría; la comparación disponible es de empaquetado, licencia y requisitos de memoria.

## Limitaciones y advertencias

- Información del modelo base muy escasa: no hay datos de entrenamiento, idiomas, sesgos ni benchmarks de calidad.
- Contexto limitado a 4.096 tokens en la configuración documentada, insuficiente para tareas de contexto largo.
- El circuito QWork es experimental y su propósito (verificación proof-of-work) no aporta capacidades lingüísticas; añade complejidad y superficie de fallo.
- El repositorio incluye un `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra, según la propia model card, lo que dificulta la reproducibilidad.
- El soporte en llama.cpp estándar no está verificado; se requiere runtime parcheado o ONNX Runtime GenAI.
- TensorFold para ROCm, MLX y MPS está en PRs abiertos y, según el autor, ningún checkpoint ha generado tokens todavía en esas plataformas.
- Riesgo de alucinación y sesgos: no evaluado ni documentado en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de evaluación de calidad y la naturaleza experimental del empaquetado desaconsejan producción sin validación previa.
- Las métricas de rendimiento proceden de una única iGPU; no son extrapolables a GPU discretas ni a otros backends.

## Enlaces

- Repositorio del derivado: https://huggingface.co/staccs/inkling-2-mini-q8-qwork-v2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor TensorFold: https://github.com/staccDOTsol/TensorFold
- PR de loaders ROCm/MLX/MPS: https://github.com/staccDOTsol/TensorFold/pull/4
- PR de loaders ROCm/MLX/MPS: https://github.com/staccDOTsol/TensorFold/pull/5
- PR de loaders ROCm/MLX/MPS: https://github.com/staccDOTsol/TensorFold/pull/6
