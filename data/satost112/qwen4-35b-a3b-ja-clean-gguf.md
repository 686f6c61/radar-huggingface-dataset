# satost112/Qwen4-35B-A3B-ja-clean-GGUF

## Resumen

Qwen4-35B-A3B-ja-clean-GGUF es una cuantización GGUF para llama.cpp del modelo Qwen4-35B-A3B-ja-clean, un ajuste en japonés del modelo base Qwen/Qwen4-35B-A3B. Lo desarrolla la empresa japonesa Skill Bridge (スキルブリッジ株式会社) y lo publica en Hugging Face el usuario satost112. El objetivo es doble: por un lado, reducir la mezcla de caracteres chinos simplificados, hangul y fragmentos de inglés que el modelo original introduce en respuestas en japonés; por otro, ofrecer una versión cuantizada que quepa en una única GPU de 24 GB manteniendo intactos los 256 expertos del modelo original.

El modelo es de arquitectura MoE con 35B parámetros totales y 3B activos por token, e incorpora capas MTP (multi-token prediction) y componentes GatedDeltaNet junto a la atención convencional. El repositorio incluye tres cuantizaciones (IQ3_M, IQ4_XS y Q4_K_M) calibradas con una matriz de importancia (imatrix) en japonés, más el fichero de calibración. La innovación principal es el almacenamiento de la tabla de asociación de tokens de la primera capa (per_layer_token_embd, unos 41 GB en BF16) en 4 bits no lineal (iq4_nl) con carga diferida por mmap, lo que permite mantener las 41 capas en GPU sin consumir VRAM para esa tabla.

Es relevante para quien necesite desplegar un modelo de razonamiento y conversación de gran tamaño con buena calidad en japonés sobre hardware de una sola GPU, sin renunciar a los 256 expertos del modelo original (la versión de 28B reduce a 192 expertos). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con componentes GatedDeltaNet, MTP y Hyper-Connection (según tensores descritos en la model card) |
| Parametros totales | 35B (pesos completos en metadatos del Hub: 56.376.690.560) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 16.384 tokens en la configuración medida; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | IQ3_M, IQ4_XS, Q4_K_M (con imatrix en japonés); tensores sensibles en f16, q8_0 y q6_k |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano de fichero | IQ3_M: 26,26 GiB; IQ4_XS: 29,35 GiB; Q4_K_M: 31,68 GiB |
| VRAM medida (H200, 16k contexto) | IQ3_M: 15,91 GiB; IQ4_XS: 18,92 GiB; Q4_K_M: 21,16 GiB |
| Capas en GPU | 41 (40 del cuerpo más 1 MTP), con -ngl 99 |
| Modelo base | satost112/Qwen4-35B-A3B-ja-clean (a su vez derivado de Qwen/Qwen4-35B-A3B) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un MoE de 35B parámetros totales con 3B activos y 256 expertos por capa. La model card menciona tensores propios de esta arquitectura: Hyper-Connection en la salida (output_hc_.*), puertas de decaimiento de GatedDeltaNet (ssm_beta_alpha), una convolución corta en la primera capa (ple_conv1d), expertos compartidos siempre activos (ffn_.*_shexp) y una capa MTP para decodificación multi-token (nextn.eh_proj). No se detalla en la información disponible el número de tokens de entrenamiento ni la composición del dataset del modelo base.

El ajuste en japonés (ja-clean) se centra en suprimir la mezcla de idiomas en las respuestas. Según la tabla de evaluación, el modelo original presenta un 46,0 % de mezcla de caracteres simplificados en la prueba de 300 preguntas, mientras que la variante ja-clean BF16 lo reduce al 1,7 % y la cuantización IQ4_XS al 0,7 %. No se especifica en la información proporcionada si el ajuste empleó RLHF, DPO u otra técnica de alineamiento. La cuantización usa una imatrix calibrada con 100 fragmentos en japonés y protege selectivamente tensores: output.weight en q8_0, token_embd.weight en q6_k, Hyper-Connection de salida, puertas GatedDeltaNet y ple_conv1d en f16, y capas de unión de streams, expertos compartidos y proyección MTP en q8_0. La tabla per_layer_token_embd se guarda en iq4_nl y se carga bajo demanda con --lazy-mode on mediante mmap.

## Capacidades

- Generación de texto conversacional en japonés e inglés con baja tasa de mezcla de idiomas (0,7 % de caracteres simplificados en la medición con IQ4_XS).
- Razonamiento multi-paso con modo de pensamiento activable (etiquetas think mediante enable_thinking y reasoning_effort en la plantilla de chat); el modo sin pensamiento está pensado para respuestas rápidas.
- Decodificación multi-token gracias a la capa MTP incluida en el modelo.
- Conservación de tareas en idiomas extranjeros: 27/27 en la prueba de retención de tareas en otros idiomas.
- No se documenta en la información disponible soporte de tool calling, function calling, visión ni audio.
- No se documenta explícitamente capacidad de agente autónomo; el uso previsto es generación de texto conversacional.

## Casos de uso

- Atención al cliente en japonés: el modelo mantiene conversaciones multi-turno con 16.384 tokens de contexto y una tasa de mezcla de caracteres chinos del 0,7 %, lo que reduce el riesgo de respuestas con caracteres incorrectos en producción.
- Asistentes de redacción en japonés: generación de textos largos con coherencia idiomática, apoyándose en la imatrix calibrada específicamente para japonés y en la protección de la capa de salida en q8_0.
- Despliegue en una sola GPU de 24 GB: la cuantización IQ4_XS ocupa 18,92 GiB medidos en H200 con contexto de 16k, dejando unos 5,1 GiB de margen para el sistema y el servidor OpenAI-compatible de llama.cpp.
- Servicio local en estaciones de trabajo con 32 GB o más de memoria unificada (Apple Silicon): la variante Q4_K_M, con 21,16 GiB de VRAM medida, ofrece mayor fidelidad de pesos para entornos sin restricción estricta de memoria.
- Evaluación comparativa de cuantizaciones: el repositorio incluye el fichero imatrix y los scripts de refinado, útiles para reproducir la calibración o generar formatos propios con otras herramientas.
- Investigación sobre mezcla de idiomas en modelos MoE: la tabla de evaluación con 300 preguntas y métricas de contaminación lingüística sirve como referencia para estudiar el fenómeno en modelos Qwen.
- Entornos con 16 GB de VRAM: la model card remite a la variante de 28B con 192 expertos (IQ3_M con 12,62 GiB medidos), adecuada para portátiles con pantalla compartiendo memoria.

## Benchmarks y rendimiento

Resultados publicados en la model card (pfgen-bench: 50 preguntas × 30 intentos; mezcla de idiomas sobre 300 preguntas):

| Modelo | Ejecución | pfgen-bench | Mezcla simplificada (pp=1.5) | Mezcla simplificada (pp=0) | Mezcla total otros idiomas (pp=1.5) | Retención idiomas extranjeros |
|---|---|---:|---:|---:|---:|---:|
| IQ4_XS (4 bits, 18,92 GiB VRAM) | llama.cpp, reintento de respuestas vacías | 0,7444 | 2/300 (0,7 %) | 2/300 (0,7 %) | 5/300 (1,7 %) | 27/27 |
| Qwen4-35B-A3B-ja-clean BF16 | vLLM, una pasada | 0,7613 | 5/300 (1,7 %) | 1/300 (0,3 %) | 6/300 (2,0 %) | 27/27 |
| Qwen4-28B-A3B-ja-clean IQ4_XS | llama.cpp, reintento de respuestas vacías | 0,6997 | 0/300 (0,0 %) | 1/300 (0,3 %) | 2/300 (0,7 %) | 27/27 |
| Qwen/Qwen4-35B-A3B original BF16 | vLLM, una pasada | 0,7320 (0,7285 en medición previa) | 138/300 (46,0 %) | 113/300 (37,7 %) | 141/300 (47,0 %) | 27/27 |

La model card advierte que las cifras de llama.cpp y vLLM no son directamente comparables por el distinto tratamiento de respuestas vacías. No se publican resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada con contexto de 16.384 tokens (medición real en NVIDIA H200): IQ3_M 15,91 GiB; IQ4_XS 18,92 GiB; Q4_K_M 21,16 GiB.
- GPU recomendadas: H200 (medición de referencia), GPU de 24 GB (RTX 3090, RTX 4090, L4 de 24 GB) para IQ4_XS y Q4_K_M; GPU de 20-24 GB para IQ3_M con margen amplio.
- La variante IQ3_M no cabe con contexto de 16k en GPU de 16 GB (margen inferior a 100 MiB); para 16 GB se recomienda la variante de 28B con 192 expertos.
- Apple Silicon o estaciones de trabajo con 32 GB o más de memoria unificada: aptas para Q4_K_M.
- Despliegue: llama.cpp (llama-server con API compatible con OpenAI); requiere una versión de llama.cpp con soporte para Qwen4 y la opción --lazy-mode.
- Configuración de referencia: -ngl 99, --lazy-mode on, -ot "token_embd\.weight=CPU", -c 16384, -ctk q8_0 -ctv q8_0, -np 1, -fa on.
- Throughput y latencia: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | pfgen-bench | Mezcla simplificada | Licencia | Disponibilidad |
|---|---|---|---:|---:|---:|---|---|
| Qwen4-35B-A3B-ja-clean IQ4_XS (este) | 35B | 3B | 16k (config. medida) | 0,7444 | 0,7 % | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B-ja-clean BF16 | 35B | 3B | 16k (config. medida) | 0,7613 | 1,7 % | Apache 2.0 | Pesos BF16 en HF |
| Qwen4-28B-A3B-ja-clean IQ4_XS | 28B (192 expertos) | 3B | 16k (config. medida) | 0,6997 | 0,0 % | Apache 2.0 | GGUF en HF |
| Qwen/Qwen4-35B-A3B original BF16 | 35B | 3B | no disponible | 0,7320 | 46,0 % | Apache 2.0 | Pesos BF16 en HF |

La comparativa se limita a las variantes documentadas en la model card; no se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El ajuste está orientado a japonés e inglés; el rendimiento en castellano u otros idiomas no está documentado y la imatrix de calibración es específica de japonés.
- Persiste una tasa residual de mezcla de caracteres simplificados (0,7 % en IQ4_XS) y de fragmentos en otros idiomas (1,7 %); no es cero.
- La cuantización IQ3_M reduce la fidelidad de pesos frente a IQ4_XS y Q4_K_M; la model card no publica su pfgen-bench.
- Las mediciones de VRAM se realizaron en H200, no en GPU de consumo; el consumo real en RTX 4090 o 3090 puede diferir.
- El modelo base puede alucinar; no se documentan medidas específicas de mitigación más allá del ajuste idiomático.
- No se documentan sesgos conocidos en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por si impone condiciones adicionales; la model card incluye LICENSE y NOTICE.
- Requiere una versión de llama.cpp con soporte de Qwen4 y de --lazy-mode; sin ella, la tabla de asociación de tokens consumiría VRAM adicional.
- El contexto medido es de 16.384 tokens; no se confirma la longitud de contexto nativa del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/satost112/Qwen4-35B-A3B-ja-clean-GGUF
- Modelo base ajustado (BF16): https://huggingface.co/satost112/Qwen4-35B-A3B-ja-clean
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante de 28B con 192 expertos: https://huggingface.co/satost112/Qwen4-28B-A3B-ja-clean-GGUF
- Código, scripts de cuantización y evaluación: https://github.com/skill-bridge/qwen4-ja-clean
- Informe técnico: https://github.com/skill-bridge/qwen4-ja-clean/blob/main/compact/technical-report.md
- Script de refinado de la variante de 35B: https://github.com/skill-bridge/qwen4-ja-clean/blob/main/compact/run_35b_refine.sh
- Script de cuantización de la variante de 28B: https://github.com/skill-bridge/qwen4-ja-clean/blob/main/compact/run_28b_gguf.sh
- Desarrollador: https://skillbridge.co.jp/
