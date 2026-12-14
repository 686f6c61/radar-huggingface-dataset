# Xylolabs/Nanbeige4.3-3B-DX-M1

## Resumen

Nanbeige4.3-3B-DX-M1 es una compilacion cuantizada a INT8 del modelo Nanbeige/Nanbeige4.3-3B, empaquetada por Xylolabs para ejecutarse sobre aceleradores NPU DEEPX DX-M1 mediante el runtime dx-open-runtime y grafos DXNN v9. El paquete incluye 109 grafos compilados (88 de proyeccion del cuerpo looped y 21 shards del LM head no atado) que ocupan 3.421 GiB de LPDDR5 residente en la tarjeta DX-M1, con todas las particiones ejecutandose en NPU y sin pesos outlier en host.

El modelo base es un Transformer looped de 22 capas fisicas ejecutadas dos veces (44 capas efectivas), con 3.072 dimensiones ocultas y FFN SwiGLU de 10.752, vocabulario de 166.144 tokens y dos bancos de KV-cache independientes. La cuantizacion emplea rotacion ortogonal Walsh-Hadamard por bloques de 256, SmoothQuant y GPTQ INT8, lo que elimina los outliers de activacion en las capas down_proj 1 y 21 y permite mantener el 100% de las matmuls en la NPU.

Su relevancia radica en que demuestra inferencia de un modelo de 3B en una NPU de borde con 3,92 GiB de memoria, alcanzando 4,28 tokens/s en decodificacion con una perdida de calidad minima frente a FP32 (KL 0,01291 en WikiText-2 y 95,30% de top-1). Es un caso practico de despliegue edge para modelos de lenguaje en hardware especializado de bajo consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (22 capas fisicas x 2 loops = 44 capas efectivas), SwiGLU FFN, RMSNorm, RoPE |
| Parametros totales | 3B (modelo base); repo de 4,7 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de quickstart usa --ctx 1024) |
| Tipos de cuantizacion | INT8 (GPTQ + SmoothQuant + rotacion Walsh-Hadamard block-256); embeddings en BF16; RMSNorm, RoPE, escalas y KV-cache en FP32 |
| Idiomas soportados | No disponibles (el benchmark menciona prompts EN/KO, es decir, ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN v9 compilados (.dxnn) + pack de host (embed.bf16, host.f32, scales.f32, hadamard.txt); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura looped Transformer: 22 capas fisicas cuyos pesos se reutilizan en dos pasadas (44 capas efectivas), con dos bancos de KV-cache independientes de 22 capas cada uno y un RMSNorm final aplicado tras el segundo loop. La dimension oculta es de 3.072, el FFN SwiGLU tiene 10.752 unidades intermedias, la frecuencia RoPE es theta = 120.000.000 y el vocabulario alcanza 166.144 tokens con LM head no atado.

La version DX-M1 es una cuantizacion post-entrenamiento INT8 realizada por Xylolabs. Antes de la cuantizacion GPTQ se aplica una rotacion ortogonal Walsh-Hadamard por bloques de 256 a todas las proyecciones lineales (qkv, o, gate_up, down) y a los 21 shards del LM head, seguida de escalado SmoothQuant. Esta combinacion mitiga los outliers severos de activacion en las capas down_proj 1 y 21. La compilacion produce 109 grafos DXNN v9 (88 de proyeccion + 21 de LM head) que se ejecutan como particiones unicas NPU 1 / CPU 0. Los datos de entrenamiento del modelo base no se detallan en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva con modo de razonamiento activable (thinking on/off, con etiquetas think).
- Razonamiento multi-paso y resolucion de problemas matematicos y de codigo (el benchmark incluye prompts de math y code).
- Capacidad multilingue limitada: los benchmarks documentan ingles y coreano (EN/KO).
- Inferencia en hardware de borde sobre NPU DEEPX DX-M1 con runtime C++20 propio (dxm1_new_rt.cpp).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en dispositivo de borde: el modelo puede ejecutarse integramente en una tarjeta DX-M1 de 3,92 GiB LPDDR5, adecuado para dispositivos con restricciones de consumo energetico y sin conexion a la nube.
- Procesamiento de texto en ingles y coreano en entornos embebidos: util para aplicaciones locales de traduccion o resumen en mercados coreanos, dado que los benchmarks validan ambos idiomas.
- Generacion de codigo asistida en IDE local: el modelo mantiene calidad cercana a BF16 (94,94% top-1 en prompts de chat) y puede integrarse en herramientas de autocompletado sin GPU dedicada.
- Razonamiento matematico en sistemas de analisis offline: el modo thinking permite resolver problemas paso a paso en escenarios sin acceso a red.
- Evaluacion y prototipado de cuantizacion INT8: el paquete incluye manifest, receipts de silicio y scripts de comparacion, util para investigadores que estudian tecnicas de rotacion Walsh-Hadamard y SmoothQuant.
- Despliegue en kioscos o terminales industriales: 4,28 tokens/s permiten generar respuestas cortas en tiempo interactivo en hardware de bajo coste.

## Benchmarks y rendimiento

Medidos en una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, 3,92 GiB LPDDR5) con dx-open-runtime sobre kernel dxm1-open 3.0.0:

| Metrica | Valor |
|---|---|
| Grafos compilados | 109 DXNN v9 (88 cuerpo + 21 LM head, 109/109 NPU 1 / CPU 0) |
| Memoria residente DX-M1 | 3.673.120.768 bytes (3,421 GiB, 87,3% de 3,92 GiB) |
| Tiempo de carga del modelo | 2.365 ms |
| Throughput de decodificacion (44 capas efectivas, mediana de 10 runs) | 4,28 tokens/s (233,487 ms/token: 224,44 ms NPU FW, 15,40 ms host, 14,075 ms LM head) |
| WikiText-2 KL / top-1 vs FP32 (4.088 filas) | 0,01291 / 95,30% (PPL 51,627 vs FP32 51,407) |
| Chat 8 prompts KL / top-1 vs FP32 (494 filas) | 0,00674 / 94,94% |
| Check de respuestas EN/KO (33 items, greedy, thinking on) | 31/33 correctas vs BF16 32/33 (0 rotas) |

## Requisitos de hardware

- VRAM/memoria: 3,421 GiB de LPDDR5 residente en la tarjeta DX-M1 (87,3% de los 3,92 GiB disponibles).
- GPU/NPU recomendadas: DEEPX DX-M1 M.2 (PCIe Gen3 x4) con firmware 2.7.6 y driver dxm1-open 3.0.0 (exec_abi=3).
- No es ejecutable en GPU consumer (RTX 4090, etc.) en este formato: los pesos estan compilados como grafos DXNN v9 para la NPU DX-M1.
- Opciones de despliegue: runtime C++20 dxm1_new_rt.cpp enlazado contra dx-open-runtime (MIT); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 233,487 ms por token en decodificacion (4,28 tokens/s); carga del modelo en 2.365 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Formato |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-DX-M1 | 3B (looped 22x2) | No disponible | NPU DEEPX DX-M1 | Apache 2.0 | Grafos DXNN v9 + pack host |
| Nanbeige/Nanbeige4.3-3B (base) | 3B (looped 22x2) | No disponible | GPU generica | Apache 2.0 | Pesos originales (no detallado) |
| Alternativas de 3B en edge NPU | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no incluye comparativas con otros modelos de la misma categoria; solo se referencia el modelo base Nanbeige4.3-3B como origen de la cuantizacion.

## Limitaciones y advertencias

- El modelo esta compilado exclusivamente para NPU DEEPX DX-M1; no es portable a GPU ni CPU sin recompilacion.
- Contexto de inferencia limitado en el ejemplo de quickstart (--ctx 1024); la longitud maxima de contexto del modelo base no esta documentada en la informacion disponible.
- Idiomas validados: solo ingles y coreano en los benchmarks; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion inherente a modelos de 3B; la cuantizacion INT8 introduce una degradacion adicional medible (KL 0,01291 en WikiText-2, 31/33 vs 32/33 en el check de respuestas).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero el runtime dx-open-runtime es MIT y el codigo C++ de acompanamiento debe revisarse por separado.
- No se documenta soporte de tool calling, agentes ni vision, lo que limita su uso en pipelines complejos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-DX-M1
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/2840e39d4ab71e0b7fc34c9ee2b3acfcae134a12
- Runtime y herramientas de compilacion: https://github.com/XylolabsInc/dx-open-runtime
- Benchmarks del paquete: BENCHMARKS.md (referenciado en la model card)
- Manifest: MANIFEST (referenciado en la model card)
- Datos cross-NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de assets: https://github.com/XylolabsInc/tensix-bfp-gptq
