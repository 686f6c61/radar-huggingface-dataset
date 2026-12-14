# Xylolabs/Qwen3-0.6B-DX-M1

## Resumen

Qwen3-0.6B-DX-M1 es un paquete de grafos compilados en formato DXNN v9 (INT8) y runtime de host para el modelo base Qwen/Qwen3-0.6B, publicado por Xylolabs y orientado a la ejecucion de inferencia sobre aceleradores NPU DEEPX DX-M1. No es un modelo entrenado desde cero, sino una cuantizacion y compilacion del Qwen3-0.6B original para un backend de hardware especifico (dxrt / dx-open-runtime), con 131 grafos de decodificacion y 112 grafos de prefill batcheado (S = 16).

El paquete resuelve un problema de despliegue en el borde: permite ejecutar un LLM de 0,6B parametros en una tarjeta NPU DX-M1 de bajo consumo (M.2, PCIe Gen3 x4, 3,92 GiB de LPDDR5) con un footprint de pesos de 0,97 GiB incluyendo grafos de prefill, alcanzando 39,44 tokens/s en decodificacion y 318,2 ms de TTFT con prompt de 128 tokens. Es relevante porque demuestra la viabilidad de LLMs cuantizados en NPUs dedicadas de borde, un nicho donde hasta ahora dominaban CPU y GPUs integradas.

La arquitectura subyacente es la del Qwen3-0.6B original (transformer denso de 28 capas), pero las proyecciones lineales (qkv fusionado, o, gate|up fusionado y down) y los 19 shards del LM head atado se ejecutan en INT8 en la NPU, mientras embeddings, RMSNorm, RoPE, atencion, estado de convolucion corta y muestreo corren en el host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 28 capas (base Qwen3-0.6B), compilado a grafos DXNN v9 |
| Parametros totales | 0,6B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de quickstart usa --ctx 512 |
| Tipos de cuantizacion | INT8 en proyecciones lineales y LM head (DXNN v9); embeddings en FP16; RMSNorm, RoPE y escalas en FP32 |
| Idiomas soportados | no disponibles en la model card (heredados del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | Grafos compilados .dxnn (INT8) + pack de host (embed_head.f16, norms.f32, rotary.f32, balanced.f32, head_scale.f32, tokenizer.json) |

## Arquitectura y entrenamiento

El modelo base Qwen3-0.6B es un transformer denso de 28 capas con atencion multi-cabeza y LM head atado. Este paquete no reentrena el modelo: parte del checkpoint `Qwen/Qwen3-0.6B` (revision `c1899de289a0`) y compila las operaciones lineales a grafos DXNN v9 ejecutables en NPU DX-M1. Las proyecciones `qkv` fusionadas, `o`, `gate|up` fusionadas y `down` de las 28 capas, junto con los 19 shards del LM head atado, usan pesos INT8 con I/O de grafo en FP32; los embeddings de tokens se mantienen en FP16 y los pesos de RMSNorm (incluidas las normas de cabeza Q/K), tablas RoPE y escalas de entrada/salida balanceadas permanecen en FP32.

La ejecucion se divide entre NPU y host: los 243 grafos (131 decode S = 1 y 112 prefill S = 16) se ejecutan como particiones unicas en NPU (`NPU 1 / CPU 0` con `dx-com 2.5.1`), mientras que token embeddings, normas, RoPE, atencion o estado de convolucion corta y muestreo se ejecutan en el host. No se documenta en la informacion disponible el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO), aunque la model card menciona etiquetas think en el prompt de ejemplo, lo que indica que el modelo base soporta modo de razonamiento.

## Capacidades

- Generacion de texto autoregresiva en castellano y otros idiomas heredados del modelo base Qwen3-0.6B (los idiomas concretos no estan listados en la model card).
- Razonamiento con etiquetas think, segun el prompt de ejemplo del quickstart.
- Ejecucion de inferencia en NPU DEEPX DX-M1 con prefill batcheado (S = 16) y decodificacion token a token.
- Soporte de contexto configurable en tiempo de ejecucion (el ejemplo usa 512 tokens; el maximo del modelo base no se detalla en la model card).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni multi-step reasoning especificas de este paquete.
- Paridad numerica verificada frente a FP32: KL de 0,01591 y 93,00% top-1 en WikiText-2 (4.088 filas); KL de 0,04170 y 91,35% top-1 en 8 prompts de chat (312 filas).

## Casos de uso

- Inferencia de LLM en dispositivos de borde con NPU dedicada: el paquete permite ejecutar Qwen3-0.6B en una tarjeta DX-M1 M.2 de bajo consumo (3,92 GiB LPDDR5), adecuado para cajas industriales, gateways o equipos embebidos donde no hay GPU.
- Asistentes locales de bajo consumo: con 39,44 tokens/s de decodificacion y 318,2 ms de TTFT para 128 tokens, el modelo puede sostener conversaciones interactivas en local sin depender de la nube.
- Clasificacion y extraccion de informacion en flujo continuo: el prefill batcheado S = 16 permite procesar lotes pequenos de prompts cortos con latencia controlada, util para triaje de tickets o etiquetado de textos en produccion.
- Prototipado de pipelines de IA en hardware DEEPX: el runtime `dx_open_llm` y el formato DXNN v9 sirven para validar cargas de trabajo de LLM antes de portar modelos mayores a la misma NPU.
- Evaluacion de cuantizacion INT8 en NPU: los datos de paridad FP32 (KL, top-1, PPL) permiten comparar el impacto de la cuantizacion frente al modelo base en tareas de generacion y chat.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse completamente en local sobre NPU, los prompts y datos no salen del dispositivo, lo que encaja en escenarios con datos sensibles.
- Investigacion sobre compilacion de grafos para NPUs: los 243 grafos y el MANIFEST con digests SHA-256 sirven como referencia reproducible para estudiar particionado NPU/host en transformers pequenos.

## Benchmarks y rendimiento

Datos medidos en una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, 3,92 GiB LPDDR5, host Ryzen 5 9600X) con Rust `dx_open_llm` (`EXEC_BATCH`, `--fast --fast-math --threads 6`) sobre `dxm1-open 3.1.0` (`exec_abi=3`), prompt de 128 tokens, 128 tokens de salida greedy, mediana de 10 ejecuciones:

| Metrica | Valor |
|---|---|
| Grafos compilados | 131 decode + 112 prefill (S = 16), 243/243 en NPU (`dx-com 2.5.1`) |
| Footprint de pesos | 0,56 GiB en grafos decode; 0,97 GiB incluyendo prefill S = 16 |
| TTFT con prefill batcheado (128 tokens) | 318,2 ms |
| Throughput de decodificacion | 39,44 tokens/s (25,36 ms/token TPOT; 22,72 ms NPU FW; 1,93 ms fuera del runtime) |
| Paridad FP32 en WikiText-2 (4.088 filas) | KL 0,01591; top-1 93,00%; PPL 29,43 |
| Paridad FP32 en 8 prompts de chat (312 filas) | KL 0,04170; top-1 91,35%; PPL 35,03 |
| Comprobacion greedy de 33 items | 21/33 correctas, igual que BF16 (21/33), 0 regresiones, 0 rotas |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este paquete.

## Requisitos de hardware

- NPU obligatoria: DEEPX DX-M1 (tarjeta M.2, PCIe Gen3 x4, firmware 2.7.6, dispositivo `/dev/dxrt0`). El paquete no es ejecutable en GPU ni en CPU sin el runtime dxrt.
- Memoria: la tarjeta de referencia tiene 3,92 GiB LPDDR5; el footprint de pesos es de 0,56 GiB en decode y 0,97 GiB con prefill S = 16.
- Host: Linux de 64 bits; el benchmark se midio con un Ryzen 5 9600X y 6 hilos (`--threads 6`).
- No cabe en GPU de consumo (RTX 4090, etc.) porque los grafos son DXNN especificos de NPU DEEPX; no hay soporte documentado para CUDA, ROCm ni llama.cpp.
- Despliegue: runtime Rust `dx_open_llm` del repositorio `dx-open-runtime` (rama `feat/dx-llm-supergraphs`), compilado con Cargo. No se documenta soporte para vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput estimados: TTFT de 318,2 ms (128 tokens, prefill S = 16) y 39,44 tokens/s en decodificacion (25,36 ms/token TPOT) en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Backend | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-0.6B-DX-M1 | 0,6B | No disponible (ejemplo con 512) | NPU DEEPX DX-M1 (DXNN v9, INT8) | Apache-2.0 | Paquete compilado y cuantizado del Qwen3-0.6B; 39,44 tok/s en DX-M1 |
| Qwen/Qwen3-0.6B | 0,6B | No disponible en la informacion proporcionada | GPU/CPU generico (safetensors) | Apache-2.0 | Modelo base original; sin compilacion para NPU |
| Otros paquetes cuantizados de Qwen3-0.6B (GGUF, AWQ, etc.) | 0,6B | No disponible | llama.cpp, vLLM, etc. | Apache-2.0 (heredada) | No disponibles en la informacion proporcionada; no comparables en backend NPU |

No se dispone en la informacion proporcionada de datos de rendimiento de los modelos comparables para establecer una comparativa numerica directa.

## Limitaciones y advertencias

- Dependencia de hardware: solo funciona en NPU DEEPX DX-M1 con firmware 2.7.6 y el runtime `dx-open-runtime`; no hay soporte para GPU, CPU ni otros aceleradores.
- La model card no detalla sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma especificas; estos riesgos se heredan del modelo base Qwen3-0.6B y de su cuantizacion INT8.
- La cuantizacion INT8 introduce una degradacion medible frente a FP32 (KL 0,01591 en WikiText-2 y 0,04170 en chat), aunque la comprobacion greedy de 33 items no muestra regresiones frente a BF16.
- El contexto maximo no esta documentado en la model card; el ejemplo de quickstart usa 512 tokens y el modelo base puede tener un limite distinto.
- La licencia Apache-2.0 se hereda del modelo base; el empaquetado y la documentacion del runtime se rigen por el NOTICE del repositorio, que conviene revisar antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (14 de diciembre de 2026); no hay validacion comunitaria ni mantenimiento demostrado.
- El paquete requiere compilar el runtime Rust desde una rama especifica (`feat/dx-llm-supergraphs`), lo que anade friccion de despliegue y riesgo de cambios en la API.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-0.6B-DX-M1
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Benchmarks del paquete: https://huggingface.co/Xylolabs/Qwen3-0.6B-DX-M1/blob/main/BENCHMARKS.md
- Manifest con digests: https://huggingface.co/Xylolabs/Qwen3-0.6B-DX-M1/blob/main/MANIFEST
- Benchmarks cross-NPU: https://github.com/XylolabsInc/npu-benchmarks
