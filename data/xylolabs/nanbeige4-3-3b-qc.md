# Xylolabs/Nanbeige4.3-3B-QC

## Resumen

Nanbeige4.3-3B-QC es un paquete de inferencia precompilado para la NPU Hexagon HTP v68 de Qualcomm, derivado del modelo base Nanbeige/Nanbeige4.3-3B. No es un modelo nuevo: es una distribucion cuantizada y compilada a context binaries QNN que ejecuta el 100 % de los shards del transformer y la LM head sobre la NPU Hexagon, sin fallback a CPU (`session.disable_cpu_ep_fallback=1`). Lo publica Xylolabs Inc. bajo licencia Apache 2.0.

El modelo base es un transformer con arquitectura "looped": 22 capas fisicas que se ejecutan en dos bucles, dando una profundidad efectiva de 44 capas con reutilizacion doble de pesos. El paquete incluye cuatro shards de contexto HTP v68 (6+6+5+5 = 22 capas) para decodificacion `AR=1` y prefill `AR=64`, una LM head `W8A16` con vocabulario de 166.144 tokens, embeddings en FP16 mapeados en memoria y una matriz de transicion ortogonal de 3072x3072 entre el bucle 0 y el bucle 1. El repositorio ocupa 4,9 GB.

Su relevancia es practica: permite ejecutar un modelo de 3B parametros en hardware de borde Qualcomm (por ejemplo, QCS6490 DragonWing) con cuantizacion agresiva `W4A16` y una rotacion Hadamard offline que reduce los picos de activacion entre 39x y 140x, mitigando los outliers de canal residual del modelo base (pico de 30.926). Los idiomas declarados son ingles, chino y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looped" (22 capas fisicas x 2 bucles = 44 capas efectivas) |
| Parametros totales | 3B (segun el nombre del modelo base; no se detalla desglose) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens en la configuracion medida (`ctx_len=1024`); el modelo base podria soportar mas, no confirmado |
| Tipos de cuantizacion | `W4A16` per-channel (proyecciones del decoder), `W8A16` per-channel en `down_proj` de L1/L20/L21 y en LM head, KV en `UINT8` alineado, embeddings en FP16 |
| Idiomas soportados | ingles (en), chino (zh), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | Context binaries QNN para Hexagon HTP v68 (`*.ctx.*`), `embed_tokens.fp16.npy`, `loop_transition.fp16.npy`, `rope_tables.npz`, `manifest.json`, `tokenizer.json`, `config.json` |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer con reutilizacion de capas: 22 capas fisicas se ejecutan dos veces, logrando una profundidad efectiva de 44 capas. El paquete QC preserva esta estructura y anade una matriz ortogonal exacta `loop_transition.fp16.npy` (3072x3072) que actua entre el bucle 0 y el bucle 1, junto con dos bancos de KV cache separados (indices 0..21 y 22..43).

La innovacion tecnica clave del paquete es la cuantizacion robusta frente a outliers. El modelo base presenta un outlier de canal residual con magnitud pico de 30.926 entre ambos bucles. Xylolabs aplica una rotacion Hadamard ortogonal offline (`R_3 x H_1024`) fusionada en todas las proyecciones lineales y en los pesos de RMSNorm, lo que reduce los picos de activacion entre 39x y 140x. Tres `down_proj` de MLP de alto rango (L1, L20, L21) se mantienen en INT8 per-channel (`W8A16`) y el resto del decoder en INT4 per-channel (`W4A16`). No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles, chino y coreano.
- Razonamiento aritmetico basico verificado en silicio: `23 * 17 = 391` con paridad matematica exacta frente a BF16 en CPU.
- Razonamiento en coreano verificado (3/3 top-1 frente a BF16 en CPU QDQ).
- Ejecucion completa en NPU Hexagon HTP v68 sin fallback a CPU, con `lazy_prefill` para cargar secuencialmente los context binaries de prefill y decode.
- Soporte de dos modos de atencion: `AR=1` para decodificacion autoregresiva y `AR=64` para prefill.
- Reutilizacion de pesos entre bucles con bancos de KV cache independientes.
- No se declara soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Inferencia en dispositivos de borde Qualcomm: el paquete esta disenado para ejecutarse en placas con Hexagon HTP v68 (por ejemplo, QCS6490 DragonWing) con 12 GB de RAM, sin GPU ni CPU dedicada, lo que habilita asistentes locales en dispositivos embebidos.
- Asistentes conversacionales multilingues en ingles, chino y coreano: el modelo cubre los tres idiomas declarados y puede gestionar conversaciones de hasta 1024 tokens de contexto en la configuracion medida.
- Automatizacion en vehiculos o IoT industrial: la ejecucion 100 % en NPU con bajo consumo (temperatura medida de 55,1 a 58,3 C y RSS de 426 MB) lo hace adecuado para entornos con restricciones termicas y de memoria.
- Prototipado de cuantizacion extrema en hardware real: sirve como referencia reproducible para validar tecnicas de rotacion Hadamard y cuantizacion `W4A16` sobre NPU, con manifiesto SHA-256 de todos los ficheros.
- Razonamiento aritmetico y QA en el dispositivo: los benchmarks en silicio muestran paridad exacta con BF16 en operaciones aritmeticas y QA en ingles, util para tareas de calculo ligero sin conexion.
- Evaluacion comparativa entre NPU y CPU: el paquete incluye comparativa frente a cuatro nucleos Cortex-A78 (3,14x mas rapido en prefill), util para decidir arquitecturas de despliegue en borde.

## Benchmarks y rendimiento

Mediciones en QCS6490 DragonWing (Radxa Dragon Q6A, Hexagon HTP v68, 12 GB RAM, kernel `6.18.2-3-qcom`), modo `burst` de QNN, sin fallback a CPU, `ctx_len=1024`:

| Metrica | Valor |
|---|---|
| Profundidad efectiva / reutilizacion de pesos | 44 capas efectivas desde 22 fisicas (2 bucles, 2x reutilizacion) |
| Precision | `W4A16` con rotacion Hadamard + `W8` en `down_proj` de L1/L20/L21 + KV `UINT8` + LM head `W8` |
| Huella de context binary | 2.097 MB (`AR=1` + head) / 1.598 MB (`AR=64`) |
| Carga inicial / swap prefill-to-decode | 0,69 s / 1,88 s |
| Prefill (`pp128`) | 58,38 tokens/s (2.193 ms, 3,14x frente a cuatro Cortex-A78) |
| Decode (`tg32`) | 2,84 tokens/s (352,2 ms por token) |
| RSS del host / temperatura pico | 426 MB / 55,1 a 58,3 C |
| Paridad en silicio | Matematica exacta (`23 * 17 = 391`), QA en ingles, razonamiento en coreano (3/3 top-1 vs BF16 en CPU QDQ) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU: Hexagon HTP v68 de Qualcomm (obligatorio para ejecutar los context binaries QNN). Requiere `/dev/fastrpc-cdsp` habilitado en Linux.
- RAM del host: 12 GB en la placa de referencia; RSS medido de 426 MB.
- Huella en disco: 4,9 GB de repositorio; context binaries de 2.097 MB (`AR=1`) y 1.598 MB (`AR=64`).
- No cabe en GPU consumer ni en CPU estandar como paquete: los `.ctx` son especificos de HTP v68. El modelo base Nanbeige4.3-3B podria ejecutarse en GPU, pero no es el objeto de este paquete.
- Despliegue: ONNX Runtime 1.27.0 + `onnxruntime-qnn` 2.9.0, con runner `run_qnn_llm.py` (NumPy + `tokenizers` + ONNX Runtime QNN). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill 58,38 tokens/s (`pp128`), decode 2,84 tokens/s (`tg32`), 352,2 ms por token en QCS6490.

## Comparativa con modelos similares

No se dispone de comparativas con otros paquetes QNN HTP v68 en la informacion proporcionada. Como referencia del modelo base, el paquete QC comparte parametros (3B), idiomas (en, zh, ko) y licencia (Apache 2.0) con Nanbeige/Nanbeige4.3-3B, pero anade cuantizacion `W4A16`/`W8A16`, rotacion Hadamard y compilacion a context binaries QNN para Hexagon HTP v68.

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-QC | 3B | 1024 (medido) | Context binaries QNN HTP v68 | Apache 2.0 | Hexagon HTP v68 |
| Nanbeige/Nanbeige4.3-3B | 3B | no disponible | Pesos del modelo base | Apache 2.0 | GPU/CPU generica |
| Otros paquetes QNN HTP v68 | no disponible | no disponible | no disponible | no disponible | Hexagon HTP v68 |

## Limitaciones y advertencias

- El paquete esta acoplado al hardware Hexagon HTP v68: no es portable a otras NPU, GPU ni CPU sin recompilar.
- La longitud de contexto medida es de 1024 tokens; no se confirma soporte de contextos mayores en este paquete.
- El decode es lento (2,84 tokens/s, 352,2 ms por token), lo que limita su uso en aplicaciones interactivas de baja latencia.
- La cuantizacion `W4A16` y la rotacion Hadamard pueden introducir degradacion en tareas no verificadas; solo se documenta paridad en aritmetica, QA en ingles y razonamiento en coreano.
- Solo se declaran tres idiomas (en, zh, ko); el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion inherente a un modelo de 3B; no se documentan evaluaciones de sesgo ni de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el paquete depende de ONNX Runtime QNN y de controladores Qualcomm con sus propias condiciones.
- El repositorio tiene solo 2 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.
- Requiere kernel Linux con `/dev/fastrpc-cdsp` habilitado; no se documenta soporte en Windows ni en Android.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-QC
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/2840e39d4ab71e0b7fc34c9ee2b3acfcae134a12
- Benchmarks del paquete: BENCHMARKS.md (en el repositorio)
- Manifiesto: MANIFEST (en el repositorio)
- Datos cross-NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
