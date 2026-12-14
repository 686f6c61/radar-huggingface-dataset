# Xylolabs/Qwen2.5-0.5B-Instruct-DX-M1

## Resumen

Qwen2.5-0.5B-Instruct-DX-M1 es una compilación cuantizada a INT8 del modelo Qwen/Qwen2.5-0.5B-Instruct (commit `7ae557604adf`), publicada por Xylolabs para ejecutarse sobre aceleradores DEEPX DX-M1 (NPU de borde). No es un modelo entrenado desde cero, sino un paquete de grafos DXNN v9 (115 grafos de decodificación `S = 1` y 96 grafos de prefill por lotes `S = 16`) más un runtime de host en Rust (`dx_open_llm`, del repositorio `dx-open-runtime`).

El interés práctico está en que demuestra inferencia de un LLM de 0,5B parámetros íntegramente sobre una NPU de bajo consumo (tarjeta M.2 DX-M1 con 3,92 GiB de LPDDR5), con 48,54 tokens/s de decodificación y un TTFT de 159,5 ms para un prompt de 128 tokens, manteniendo una paridad cercana al modelo original en FP32 (0,02094 de KL en WikiText-2 y 92,00 % de top-1).

Su relevancia es acotada: solo es utilizable si se dispone de hardware DEEPX DX-M1 y del runtime propietario `dxrt`. La licencia Apache 2.0 del modelo base se mantiene para pesos y tokenizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 24 capas (Qwen2.5), cuantizado a INT8 en proyecciones lineales |
| Parametros totales | 0,5B (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de uso emplea `--ctx 512` |
| Tipos de cuantizacion | INT8 (pesos de proyecciones lineales y LM head) en grafos DXNN v9; embeddings en FP16; RMSNorm, sesgos QKV, tablas RoPE y escalas en FP32 |
| Idiomas soportados | No disponibles (heredados del modelo base; la model card no los enumera) |
| Licencia | Apache 2.0 (pesos y tokenizador bajo la licencia del modelo base Qwen2.5-0.5B-Instruct) |
| Formato de pesos | Grafos `.dxnn` compilados (DXNN v9) + paquete de host (`pack/`: `embed_head.f16`, `norms.f32`, `rotary.f32`, `balanced.f32`, `head_scale.f32`, tokenizer y config) |
| Huella de pesos | 0,46 GiB en grafos de decodificación; 0,80 GiB incluyendo prefill `S = 16` |
| Tamano del repositorio | 1,1 GB |
| Libreria | `dxrt` |
| Hardware objetivo | DEEPX DX-M1 (firmware 2.7.6) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-0.5B-Instruct, un transformer denso de 24 capas con atención completa, RoPE y LM head atada (*tied*). Sobre esa base, Xylolabs no entrena nada nuevo: compila las operaciones en grafos DXNN v9 ejecutables en NPU. Las proyecciones lineales de las 24 capas (QKV fusionada con `qkv_bias.f32` en host, `o`, `gate|up` fusionada y `down`) y las 19 particiones del LM head atado usan pesos INT8; los embeddings de tokens (`pack/embed_head.f16`) permanecen en FP16 y las normas RMS, sesgos QKV, tablas RoPE y escalas de entrada/salida se mantienen en FP32.

La división de trabajo es explícita: los 211 grafos (115 de decodificación `S = 1` y 96 de prefill `S = 16`) se ejecutan como particiones únicas en NPU (`NPU 1 / CPU 0`, compilador `dx-com 2.5.1`), mientras que la tokenización, las normas, RoPE, la atención, el estado de convolución corta y el muestreo corren en el host. No hay datos en la model card sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO); esa información corresponde a la documentación de Qwen2.5-0.5B-Instruct.

## Capacidades

- Generación de texto conversacional con plantilla de chat tipo ChatML (`<|im_start|>user ... <|im_end|>`).
- Razonamiento básico y respuesta a preguntas de cultura general, matemáticas sencillas y código, limitado por el tamaño de 0,5B parámetros.
- Ejecución de prefill por lotes (`S = 16`) y decodificación token a token (`S = 1`) sobre NPU.
- Muestreo greedy y decodificación en el host con el runtime `dx_open_llm` (flags `--fast`, `--fast-math`, `--threads`).
- Capacidades multilingües: no documentadas en esta model card; dependen del modelo base.
- No se documenta soporte de tool calling, function calling, modo agente ni visión en esta publicación.

## Casos de uso

- Asistentes de borde en tiempo real: con 48,54 tokens/s de decodificación y 20,60 ms por token (TPOT) sobre una NPU M.2, el modelo es apto para respuestas conversacionales breves en dispositivos embebidos con presupuesto térmico y energético reducido.
- Clasificación y enrutado de intenciones en local: prompts cortos con `--ctx 512` y prefill de 128 tokens en 159,5 ms permiten etiquetar consultas o decidir rutas en un pipeline sin salida a la nube.
- Generación de resúmenes y extracción de campos en documentos cortos: la ventana de contexto limitada (512 tokens en el ejemplo) lo restringe a fragmentos, pero la huella de 0,46 GiB de grafos de decodificación permite mantenerlo residente en NPU.
- Prototipado de pipelines LLM sobre NPU DEEPX: el paquete incluye `MANIFEST` con SHA-256 y longitudes de cada fichero, lo que facilita la verificación de integridad en despliegues reproducibles.
- Evaluación comparativa de cuantización INT8 frente a FP32/BF16: la model card publica métricas de paridad (KL, top-1, PPL) que sirven para validar la pérdida de precisión antes de adoptar la cuantización en producción.
- Automatización de pruebas de regresión de calidad: el chequeo de 33 ítems greedy (19/33 correctos frente a 18/33 en BF16, sin regresiones) es un punto de partida para integrar el modelo en un pipeline de CI que detecte degradaciones tras recompilar grafos.
- Chat offline en dispositivos sin GPU: al no requerir CUDA ni VRAM de GPU, encaja en equipos con tarjeta DX-M1 y CPU x86-64 (el benchmark usa un Ryzen 5 9600X).

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, 3,92 GiB LPDDR5, host Ryzen 5 9600X) con `dx_open_llm` (`EXEC_BATCH`, `--fast --fast-math --threads 6`), prompt de 128 tokens, 128 tokens greedy de salida, mediana de 10 ejecuciones:

| Metrica | Valor |
|---|---|
| Grafos compilados | 115 decode + 96 prefill (`S = 16`), 211/211 en `NPU 1 / CPU 0` |
| Huella de pesos | 0,46 GiB (decode); 0,80 GiB con prefill `S = 16` |
| TTFT con prefill por lotes (128 tokens) | 159,5 ms (`S = 16`) |
| Throughput de decodificación | 48,54 tokens/s |
| TPOT | 20,60 ms/token (19,06 ms en firmware NPU, 0,62 ms fuera del runtime) |
| Paridad WikiText-2 frente a FP32 (4.088 filas) | KL 0,02094; top-1 92,00 %; PPL 20,75 |
| Paridad en chat de 8 prompts frente a FP32 (444 filas) | KL 0,05716; top-1 89,86 %; PPL 32,18 |
| Chequeo greedy de 33 ítems | 19/33 correctos frente a 18/33 en BF16 (0 regresiones, 0 rotos) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU obligatoria: DEEPX DX-M1 (tarjeta M.2, `/dev/dxrt0`, firmware 2.7.6). Sin esta NPU el paquete no es ejecutable.
- Memoria del dispositivo: 3,92 GiB de LPDDR5 en la tarjeta usada para las mediciones; la huella de pesos es de 0,46 GiB en decodificación y 0,80 GiB con prefill `S = 16`.
- Host: Linux de 64 bits, CPU x86-64 (Ryzen 5 9600X en el benchmark), runtime Rust `dx_open_llm` compilado desde `dx-open-runtime` (rama `feat/dx-llm-supergraphs`).
- No aplica VRAM de GPU: el modelo no se distribuye en formatos GGUF, safetensors ni para CUDA; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: TTFT de 159,5 ms con 128 tokens de prompt; 20,60 ms por token de decodificación; 48,54 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-DX-M1 (este) | 0,5B | No disponible (ejemplo con 512) | Grafos DXNN v9 + `dx_open_llm` | Apache 2.0 | Solo NPU DEEPX DX-M1 |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | No disponible en esta ficha | safetensors, transformers, GGUF vía terceros | Apache 2.0 | Modelo base; ejecutable en GPU, CPU y NPU genéricas |
| Qwen2.5-1.5B-Instruct | 1,5B | No disponible en esta ficha | safetensors, transformers | Apache 2.0 | Mayor calidad, mayor huella; no compilado para DX-M1 |

La comparativa se limita al modelo base y a la variante de 1,5B de la misma familia; no se dispone de datos de otros modelos compilados para DX-M1 en la información proporcionada.

## Limitaciones y advertencias

- Dependencia total de hardware propietario: requiere una NPU DEEPX DX-M1 y el runtime `dxrt`/`dx-open-runtime`; no hay pesos en safetensors ni GGUF para uso general.
- Capacidad limitada por el tamaño: 0,5B parámetros implican menor calidad en razonamiento, matemáticas y código que modelos de 7B o superiores, y mayor propensión a alucinaciones en preguntas abiertas.
- Contexto corto en la práctica: la model card no declara longitud de contexto y el ejemplo usa `--ctx 512`, lo que restringe el uso a prompts y conversaciones breves.
- Idiomas no documentados: la model card no enumera idiomas soportados; conviene validar el comportamiento en castellano antes de usarlo en producción.
- Cuantización INT8: la paridad es alta pero no exacta (KL 0,05716 y 89,86 % de top-1 en el conjunto de chat), por lo que puede haber diferencias en respuestas sensibles.
- Sesgos del modelo base: no se documentan análisis de sesgo específicos para esta compilación; hereda los del Qwen2.5-0.5B-Instruct original.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en producción.
- Licencia Apache 2.0 en pesos y tokenizador; los cambios de empaquetado y documentación se detallan en `NOTICE`, que conviene revisar antes de redistribuir.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-0.5B-Instruct-DX-M1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Benchmarks del paquete: https://huggingface.co/Xylolabs/Qwen2.5-0.5B-Instruct-DX-M1/blob/main/BENCHMARKS.md
- Manifiesto de ficheros: https://huggingface.co/Xylolabs/Qwen2.5-0.5B-Instruct-DX-M1/blob/main/MANIFEST
- Datos cruzados entre NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
