# xThr45hx/LFM2.5-8B-A1B-Tensor_G6

## Resumen

LFM2.5-8B-A1B-Tensor_G6 es un empaquetado del modelo MoE LFM2.5-8B-A1B de LiquidAI, publicado por el usuario xThr45hx, preparado específicamente para ejecutarse en la NPU del Google Tensor G6 (utilizada en el Pixel 11). El problema que resuelve es la aceleracion de inferencia on-device: todos los matmuls de pesos del modelo (expertos MoE, capas densas y la cabeza de vocabulario de 128k) se ejecutan en la NPU mediante el backend `ggml-g6npu` de llama.cpp, mientras el cache KV, las normalizaciones, la conv corta y el router permanecen en CPU.

El modelo base tiene 8.467.856.832 parametros totales y aproximadamente 1B activos (MoE), con soporte de contexto de hasta 128k. El repositorio ocupa 7,6 GB e incluye un GGUF de 5,8 GB mas un directorio de kernels NPU de 22 MB con plantillas de programas para cada operacion. La relevancia actual radica en que demuestra inferencia de un modelo de 8B parametros moe en un telefono, con velocidades reportadas de hasta ~31 tok/s en decodificacion y ~739 tok/s en prompt mediante un motor alternativo independiente ("one-call engine").

Este GGUF es utilizable exclusivamente con el backend NPU: los expertos estan rotados con transformada de Hadamard, por lo que llama.cpp CPU estandar produce salida incorrecta. Para CPU debe usarse el GGUF oficial de LiquidAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer, formato GGUF |
| Parametros totales | 8.467.856.832 (~8,5B) |
| Parametros activos | ~1B (4 expertos por token) |
| Longitud de contexto | 128.000 tokens (soportado hasta 128k, con segmentacion en 4.096 celdas) |
| Tipos de cuantizacion | Expertos MoE en int4 per-channel (Hadamard-rotated + GPTQ, almacenados como Q4_0); resto de pesos y embeddings en BF16 (runtime los cuantiza a int8 per-channel al cargar); cache KV int8 K + uint4 V |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (LiquidAI, licencia "other") |
| Formato de pesos | GGUF (5,8 GB) + kernels NPU en `Tensor_G6_kernels/` (22 MB) |

## Arquitectura y entrenamiento

El modelo base LFM2.5-8B-A1B de LiquidAI emplea una arquitectura MoE con aproximadamente 8,5B parametros totales y ~1B activos, activando 4 expertos por token. El formato Tensor_G6 aplica una rotacion de Hadamard a los expertos junto con cuantizacion GPTQ antes de almacenarlos como tensores Q4_0. El runtime `ggml-g6npu` empaqueta los pesos en layouts NPU desde el GGUF al cargar el modelo.

La innovacion principal es el despliegue en la NPU del Google Tensor G6: todos los matmuls de pesos (expertos, capas densas, cabeza de vocabulario y, desde el 2026-12-09, atencion desde 1.024 tokens cacheados) se ejecutan en la NPU. Los programas NPU incluyen un loop de expertos (`exprot_m16_loop`) que ejecuta los 4 expertos de un token en una sola llamada NPU (reduciendo 88 a 22 llamadas por token, con mejora del 13-16% en tiempo MoE en decode). Existe tambien un motor "one-call" alternativo que ejecuta cada token como una cadena de 47 llamadas NPU sin glue CPU entre ellas. No se detallan datos de entrenamiento, dataset, RLHF/DPO ni numero de tokens de entrenamiento, ya que esta ficha se centra en el empaquetado para NPU y remite al modelo base de LiquidAI.

## Capacidades

- Generacion de texto conversacional con contexto largo (hasta 128k tokens).
- Razonamiento en modo thinking: los programas incluyen los ajustes de pesos del interruptor think de las capas 6, 9 y 23.
- Capacidades MoE con 4 expertos activos por token.
- Atencion acelerada en NPU (desde 1.024 tokens cacheados) con cache int8 K + uint4 V.
- Atencion segmentada en celdas de 4.096 tokens para contexto que supera 122k.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`) y `conversational`.
- Tool calling / agentes: se reportan pruebas de agente con 14 de 18 tests correctos y suite de comportamiento 15-16 de 22 prompts.
- Multi-step reasoning y tareas de retrieval de aguja en pajar (needle-in-a-haystack) verificado hasta 122k tokens.
- Idiomas: no disponible (no declarados en la model card).

## Casos de uso

- Asistentes conversacionales on-device en Pixel 11: el modelo puede gestionar conversaciones multi-turno con hasta 128k tokens de contexto ejecutandose enteramente en la NPU, reduciendo el consumo a ~0,45 W de CPU en decode con `-t 1` y floor de frecuencia.
- Procesamiento de documentos largos en el dispositivo: con prompts de hasta 122k tokens y prefill de ~449-748 tok/s, el modelo puede resumir o buscar informacion en contratos o articulos largos sin enviar datos a la nube; la busqueda tipo needle-in-a-haystack se ha validado hasta 65k-122k tokens.
- Agentes locales con tool calling: las pruebas de agente obtienen 14 de 18 tests correctos, por lo que puede integrarse en flujos de automatizacion que requieren calling de herramientas (calendario, correo, consulta de datos) ejecutados en el telefono.
- Generacion de codigo asistida en movil: el empaquetado es compatible con llama.cpp y un servidor OpenAI-compatible (`lfm_serve`), lo que permite usar el modelo como backend local para completar o revisar codigo aunque el idioma y benchmarks de codigo no se detallan.
- Razonamiento con modo thinking: los ajustes de pesos del interruptor think permiten activar razonamiento extendido para tareas de matematicas o logica en el dispositivo, sin acceso a red.
- Despliegue en aplicaciones Android con acceso NPU: apps con uid en la allowlist de EdgeTPU (uso sin root en ejecucion) pueden integrar el motor para resumir notificaciones, transcribir conversaciones o generar respuestas sugeridas.
- Evaluacion de arquitecturas MoE para edge: investigadores pueden reproducir el pipeline de rotacion Hadamard + GPTQ + kernel NPU para estudiar eficiencia energica y latencia de MoE en NPU moviles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se reportan metricas de inferencia en Pixel 11 Pro XL (resultados del repositorio del autor, no comparables con benchmarks academicos):

| Metrica | Valor |
|---|---|
| llama-bench pp512 (uid sin privilegios, SELinux enforcing) | 259,8 t/s |
| llama-bench tg32 | 17,35 t/s |
| Needle-in-a-haystack 4.136 tokens (NPU) | prompt 211,5 t/s / generacion 13,7 t/s |
| Needle-in-a-haystack 4.136 tokens (CPU stock llama.cpp) | prompt 83,8 t/s / generacion 0,6 t/s |
| Atencion en NPU, prompt 16k | prefill 87 s vs 232 s con atencion CPU (2,65x); decode 66 vs 90 ms/token |
| Motor one-call, decode contexto corto | 30,8-33,6 tok/s (26-31 en tareas de agente) |
| Motor one-call, prompt 897 tokens | 739 tok/s (808 con `--pf-fused`) |
| Motor one-call, prompt 3.000 / 16.384 tokens | 748 / 449 tok/s |
| Motor one-call, decode a 34k / 66k / 104k contexto | 21,8 / 17,3 / 13,8 tok/s |
| Motor llama.cpp + backend, decode a 34k / 66k / 104k | 7-9 / 6,2 / 4,3 tok/s |
| Cosino de atencion vs atencion float sobre cache int8 (8k-122k) | >= 0,99986 |
| Consumo CPU decode (`-t 1` + floor) | 15,3-18,2 t/s con mediana 0,45 W |

## Requisitos de hardware

- Hardware objetivo: Google Tensor G6 (Pixel 11 / Pixel 11 Pro XL) con NPU; acceso mediante root o uid en allowlist de EdgeTPU (sin root en ejecucion).
- VRAM: no aplica; el modelo ocupa 5,8 GB de pesos GGUF mas 22 MB de kernels, residente en memoria del telefono. No se reporta huella de RAM total del dispositivo.
- GPU recomendadas: no aplica; el backend es exclusivamente NPU Tensor G6. En CPU/GPU de escritorio no es funcional con este GGUF (pesos rotados).
- CPU en GPU consumer: no aplica.
- Opciones de despliegue: llama.cpp con backend `ggml-g6npu` (script `wire_g6npu.sh`, compilacion con `-DGGML_G6NPU=ON`); motor one-call independiente `lfm_serve` (servidor compatible con OpenAI, source en el repo GitHub `models/lfm2_onecall/`).
- Latencia y throughput: ver tabla de benchmarks; 15,3-18,2 t/s en llama.cpp con `-t 1` y floor de frecuencia, ~31 tok/s en decode con motor one-call, prefill hasta 808 tok/s en 897 tokens, 88,9 s para el primer prompt de 33,9k tokens.
- Requiere ejecucion en un solo hilo CPU para decode (`-t 1`); con `-t 4` un worker OpenMP consume ~2 W y baja a 14-15 t/s.
- Hasta 4.096 tokens por celda de atencion, con segmentacion para contexto mayor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM2.5-8B-A1B-Tensor_G6 | 8,5B totales / ~1B activos | 128k | LFM Open License v1.0 | Solo NPU Tensor G6 |
| LiquidAI/LFM2.5-8B-A1B (base) | 8,5B / ~1B activos | no disponible en esta ficha | LFM Open License v1.0 | Hugging Face; ejecutable en CPU/GPU |
| LiquidAI/LFM2.5-8B-A1B-GGUF | 8,5B / ~1B activos | no disponible en esta ficha | LFM Open License v1.0 | GGUF para llama.cpp CPU (recomendado en CPU) |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El GGUF solo funciona con el backend NPU Tensor G6; llama.cpp CPU estandar da salida incorrecta porque los expertos estan rotados con Hadamard.
- Requiere acceso NPU: root o uid en allowlist de EdgeTPU; sin ello no se puede ejecutar.
- El servicio `llama-server` con atencion en NPU requiere parches de llama.cpp aplicados por `wire_g6npu.sh` (`sched-fa-offload`, `cpu-split-thread-cap`).
- Limitacion de contexto efectiva: se encuentran agujas hasta ~12k de distancia en un prompt de 122k, pero las que estan a ~61k / ~91k de distancia se pierden en ambas rutas (limitacion del modelo, no de la numerica); esto advierte sobre fiabilidad en retrieval a muy larga distancia.
- En prompt de 122k, la precision numerica de atencion int8 es alta (coseno >= 0,99986), pero el modelo base sigue siendo susceptible a alucinacion.
- Licencia LFM Open License v1.0: verificar condiciones de uso comercial en el archivo `LICENSE`; la licencia es "other" y puede imponer restricciones.
- Idioma no declarado: no se garantiza soporte multilingue; no hay datos publicados de idiomas.
- El throughput cae con la longitud de contexto (de ~31 tok/s a contexto corto a 13,8 tok/s a 104k en one-call).
- Con `-t 4` el consumo asciende a 1,4-2,1 W de CPU y el rendimiento baja; solo `-t 1` ofrece el regimen eficiente.
- Los resultados reportados son del autor (Pixel 11 Pro XL, fechas 2026-12); no hay validacion independiente ni benchmarks academicos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xThr45hx/LFM2.5-8B-A1B-Tensor_G6
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- GGUF oficial para CPU: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B-GGUF
- Repositorio del runtime NPU (GitHub): https://github.com/xThr45hx-npu/pixel-tensor-npu
- Documento de resultados: `docs/RESULTS.md` dentro del repo GitHub anterior
- No se han encontrado papers, demos ni blogs adicionales en la informacion proporcionada.
