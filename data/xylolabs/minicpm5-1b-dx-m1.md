# Xylolabs/MiniCPM5-1B-DX-M1

## Resumen

MiniCPM5-1B-DX-M1 es un paquete de grafos compilados en INT8 (formato DXNN v9) y runtime de host para el modelo base openbmb/MiniCPM5-1B, publicado por Xylolabs. Su proposito no es definir una arquitectura nueva, sino portar el modelo original a las NPU DEEPX DX-M1, de modo que la inferencia se ejecute sobre aceleradores de borde en lugar de GPU o CPU convencionales.

El paquete incluye 112 grafos de decodificacion (`S = 1`) y 96 grafos de prefill por lotes (`S = 16`), todos ejecutados como una unica particion NPU. Las proyecciones lineales de las 24 capas del transformer (16 cabezas de query, 2 de KV, hidden 1536, intermedio 4608) y los 16 fragmentos del LM-head con vocabulario de 130.560 tokens usan pesos INT8, mientras que los embeddings de tokens permanecen en FP16 y las normas RMSNorm, tablas RoPE y escalas en FP32. Las operaciones que no se delegan a la NPU (embeddings, normas, RoPE, atencion, estado de convolucion corta y muestreo) se ejecutan en el host.

Es relevante porque demuestra un flujo completo de cuantizacion y compilacion para NPU de borde con datos medidos de rendimiento y paridad numerica frente a FP32 y BF16, algo poco habitual en el ecosistema open source de modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base MiniCPM5-1B); grafos DXNN v9 compilados para NPU DEEPX DX-M1 |
| Parametros totales | No disponible en la informacion proporcionada (el nombre indica 1B; el modelo base es openbmb/MiniCPM5-1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como limite oficial; el ejemplo de ejecucion usa `--ctx 512` |
| Tipos de cuantizacion | INT8 en proyecciones lineales y LM-head (DXNN v9, E/S de grafo FP32); embeddings en FP16; normas, RoPE y escalas en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada del modelo base openbmb/MiniCPM5-1B) |
| Formato de pesos | Grafos `.dxnn` compilados (DXNN v9) + pack de runtime de host (`embed_head.f16`, `norms.f32`, `rotary.f32`, `balanced.f32`, `head_scale.f32`, tokenizer y config) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de 24 capas con 16 cabezas de query y 2 de KV (GQA), dimension oculta 1536 y dimension intermedia 4608. Las proyecciones lineales se agrupan en `qkv` fusionado, `o`, `gate|up` fusionado y `down`, y el LM-head esta atado (tied) con los embeddings y repartido en 16 fragmentos para cubrir un vocabulario de 130.560 tokens. La model card menciona ademas "short-convolution state" ejecutado en el host, lo que sugiere componentes de convolucion corta en el modelo base.

No se proporcionan datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) ni sobre el proceso de cuantizacion mas alla de que se trata de pesos INT8 en DXNN v9 con E/S de grafo en FP32. La innovacion tecnica destacable es la compilacion de todos los grafos (208/208) como particiones unicas NPU 1 / CPU 0 mediante `dx-com 2.5.1`, junto con un esquema de prefill por lotes `S = 16` y escalas balanceadas de entrada/salida en FP32 para preservar la precision.

## Capacidades

- Generacion de texto autoregresiva con decodificacion greedy y muestreo en el host.
- Razonamiento con modo thinking: el prompt de ejemplo incluye etiquetas think en el turno del asistente.
- Conversacion multi-turno con plantilla de chat tipo ChatML (`<|im_start|>`, `<|im_end|>`).
- Prefill por lotes de 16 tokens para reducir el tiempo hasta el primer token.
- Ejecucion en NPU de borde DEEPX DX-M1 con runtime Rust `dx_open_llm`.
- Soporte de cuantizacion INT8 con paridad medida frente a FP32 y BF16.
- Capacidades de codigo, matematicas, tool calling o vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales en dispositivos de borde: el modelo puede gestionar dialogos multi-turno con la plantilla ChatML incluida y ejecutarse integramente en una NPU DX-M1 de bajo consumo, sin depender de GPU ni de la nube.
- Inferencia local en hardware embebido: con un footprint de pesos de 0,82 GiB en grafos de decodificacion (1,46 GiB incluyendo prefill `S = 16`), cabe en tarjetas M.2 con 3,92 GiB de LPDDR5, lo que permite desplegarlo en equipos compactos.
- Procesamiento de prompts de hasta 512 tokens con baja latencia inicial: el prefill por lotes `S = 16` ofrece un TTFT de 224,4 ms para 128 tokens, adecuado para aplicaciones interactivas donde importa la respuesta inmediata.
- Generacion de texto a 32,38 tokens por segundo en un Ryzen 5 9600X con DX-M1: suficiente para resumenes, clasificacion y respuestas cortas en tiempo real en entornos de produccion ligeros.
- Evaluacion y prototipado de pipelines NPU: el paquete incluye manifiesto con digests SHA-256 y datos de paridad (KL, top-1, PPL) que permiten validar la fidelidad numerica antes de integrar el modelo en un producto.
- Despliegue en entornos con restricciones de licencia permisivas: al heredar Apache-2.0 del modelo base, puede integrarse en productos comerciales siempre que se respeten las obligaciones de atribucion y aviso.
- Pruebas de razonamiento con modo thinking en tareas de respuesta corta: la comprobacion greedy de 33 items obtuvo 22/33 aciertos frente a 20/33 de BF16, sin regresiones, lo que respalda su uso en tareas de QA sencillas.

## Benchmarks y rendimiento

Datos medidos en una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, 3,92 GiB LPDDR5, host Ryzen 5 9600X) con Rust `dx_open_llm` (`EXEC_BATCH`, `--fast --fast-math --threads 6`) sobre `dxm1-open 3.2.2` (`exec_abi=3`), prompt de 128 tokens, 128 tokens de salida greedy, mediana de 10 ejecuciones.

| Metrica | Valor |
|---|---|
| Grafos compilados | 112 decode + 96 prefill (`S = 16`); 208/208 en NPU 1 / CPU 0 (`dx-com 2.5.1`) |
| Footprint de pesos | 0,82 GiB en grafos decode; 1,46 GiB incluyendo prefill `S = 16` |
| TTFT con prefill por lotes (128 tokens) | 224,4 ms (`S = 16`) |
| Throughput de decodificacion | 32,38 tokens/s (TPOT 30,89 ms/token; 31,99 ms en firmware NPU; 0,71 ms fuera del runtime) |
| Paridad WikiText-2 frente a FP32 (4.088 filas) | KL 0,05396; top-1 88,04 %; PPL 39,88 |
| Paridad chat de 8 prompts frente a FP32 (315 filas) | KL 0,05835; top-1 87,94 %; PPL 100,07 |
| Comprobacion greedy de 33 items | 22/33 aciertos frente a 20/33 de BF16 (0 regresiones, 0 roturas) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1 en formato M.2 con PCIe Gen3 x4, firmware 2.7.6 y 3,92 GiB de LPDDR5; dispositivo `/dev/dxrt0`.
- VRAM/memoria: 0,82 GiB de pesos en grafos de decodificacion y 1,46 GiB con prefill `S = 16`; el repo ocupa 2,0 GB.
- Host: Linux de 64 bits con Rust; el benchmark usa un Ryzen 5 9600X con 6 hilos.
- GPU: no aplica; el paquete esta compilado para NPU DX-M1, no para CUDA ni ROCm.
- Opciones de despliegue: runtime Rust `dx_open_llm` del repositorio `dx-open-runtime` (rama `feat/dx-llm-supergraphs`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 224,4 ms para 128 tokens con prefill `S = 16`; 32,38 tokens/s de decodificacion (30,89 ms por token).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-1B-DX-M1 | No disponible (base 1B) | No disponible (ejemplo con 512) | DXNN v9 INT8 para NPU DX-M1 | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| openbmb/MiniCPM5-1B | 1B (segun nombre) | No disponible | Pesos originales del modelo base | Apache-2.0 | Hugging Face (modelo base referenciado) |
| Alternativas de 1B en formato GGUF | No disponible | No disponible | GGUF para CPU/GPU | Variable | No disponible en la informacion proporcionada |

La comparativa se limita al modelo base y a la ausencia de datos sobre alternativas equivalentes en la informacion proporcionada; no se dispone de cifras de rendimiento de terceros para contrastar.

## Limitaciones y advertencias

- Dependencia de hardware especifico: los grafos solo se ejecutan en NPU DEEPX DX-M1 con firmware 2.7.6 y el runtime `dx_open_llm`; no son portables a GPU ni a CPU sin recompilar.
- Cobertura parcial en NPU: embeddings, normas, RoPE, atencion, estado de convolucion corta y muestreo se ejecutan en el host, por lo que el rendimiento depende tambien de la CPU.
- Precision: la cuantizacion INT8 introduce una divergencia medible frente a FP32 (KL 0,05396 en WikiText-2, top-1 88,04 %), aceptable para chat pero no identica al modelo original.
- Longitud de contexto: no se documenta un limite oficial; el ejemplo usa `--ctx 512` y no hay datos sobre contextos mayores.
- Idiomas: no se especifican los idiomas soportados; no se puede asumir un rendimiento multilingue concreto.
- Sesgos y alucinacion: no hay informacion sobre sesgos conocidos ni sobre tasas de alucinacion del modelo base.
- Madurez del paquete: el repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay evidencia de uso en produccion.
- Licencia: Apache-2.0 heredada del modelo base; el empaquetado y la documentacion del runtime se rigen por el archivo NOTICE, que conviene revisar antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-DX-M1
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B/tree/ac83f813ba7da263c51a9f3ec37c2072597e54af
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Benchmarks del paquete: BENCHMARKS.md (en el repositorio de Hugging Face)
- Manifiesto: MANIFEST (en el repositorio de Hugging Face)
- Datos cross-NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantizacion referenciado en los assets: https://github.com/XylolabsInc/tensix-bfp-gptq
