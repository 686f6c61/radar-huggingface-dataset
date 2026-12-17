# zjardyn/Qwen4-35B-A3B-Radiance-W6NL64-I8-GPTQ-DFlash2

## Resumen

Qwen4-35B-A3B-Radiance-W6NL64-I8-GPTQ-DFlash2 es una redistribución cuantizada del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario zjardyn, empaquetada como un único contenedor `.rad` para el motor de inferencia radiance, orientado a GPUs AMD RDNA4 (gfx1201) con ROCm. El modelo base es un transformer híbrido MoE de 35B parámetros totales y 3B activos, con 40 capas de texto (30 GatedDeltaNet y 10 de atención completa), 256 expertos enrutados con top-8 más un experto compartido, torre de visión y un contexto nativo de 1.048.576 tokens (servido a 262.144).

La particularidad de esta build es la combinación de cuantización mixta (expertos en w6nl con GPTQ, tronco de atención en int8 rotado, hiperconexiones en E4M3, torre de visión en bf16 sin cuantizar) con un drafter de difusión por bloques RadixArk DFlash2 que añade decodificación especulativa. El resultado es un checkpoint de 46,8 GiB que cabe en dos GPUs de 32 GiB con ~441 tok/s en decodificación single-stream, o en una sola GPU de 32 GiB con contexto reducido a 32K y ~253 tok/s. Es relevante porque demuestra una ruta de despliegue de un MoE grande en hardware AMD consumer/prosumer con pérdida de fidelidad muy baja (KL media de 0,0205 frente a la referencia BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 40 capas (30 GatedDeltaNet + 10 full attention cada 4ª), MoE con 256 expertos enrutados top-8 más experto compartido, QSA indexer, hyper-connections (hc_count 4), torre de visión, PLE 3-gram drafter |
| Parametros totales | 35B (según nombre del modelo base; no se detalla desglose en la información disponible) |
| Parametros activos | 3B (según nombre del modelo base) |
| Longitud de contexto | 1.048.576 nativo; servido a 262.144 con TP=2 y a 32.768 con TP=1 |
| Tipos de cuantizacion | Expertos: w6nl 6-bit con GPTQ (group=64, escala E4M3 + scale2 f32, transformada fwht128); tronco de atención y experto compartido: int8 rotado (group=128); cabeza de salida: int8 sin rotar; hiperconexiones y MTP: E4M3; tabla PLE n-gram: E4M3 con escala fija; torre de visión: bf16 sin cuantizar; drafter: int8 RTN rotado |
| Idiomas soportados | No disponible (la model card no enumera idiomas; el modelo base Qwen4 presumiblemente multilingüe, pero no se confirma) |
| Licencia | qwen-license (etiquetada como "other" en la metadata de Hugging Face) |
| Formato de pesos | Contenedor `.rad` propietario del motor radiance (46,8 GiB, 50.253.201.408 bytes); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina atención completa con capas GatedDeltaNet (una variante de atención lineal/SSM), organizadas de forma que cada cuarta capa es de atención completa. El MoE usa 256 expertos enrutados con selección top-8 y un experto compartido siempre activo, lo que da una relación de activación de 3B sobre 35B parámetros totales. Incluye 16 cabezas de query y 2 de KV con head_dim 256, un indexer QSA de 4 cabezas × 128 con presupuesto de 2048, hyper-connections con hc_count 4, un drafter PLE de 3-gramas con 8 cabezas por token y una torre de visión.

Esta build concreta no entrena el modelo: redistribuye los pesos del build W6NL64-I8-GPTQ byte a byte idénticos y añade encima el drafter RadixArk DFlash2, que reemplaza la cabeza MTP. El drafter son seis capas densas de 2048 de ancho que leen ocho taps del tronco y proponen un bloque de 7 tokens en una pasada (block_size 8), cuantizado en int8 RTN rotado, sin datos de calibración y con ~0,4 GiB. La decodificación especulativa resultante alcanza ~4,3 tokens por paso con una tasa de aceptación de 0,46. No se han publicado detalles sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento con modo de esfuerzo configurable mediante `reasoning_effort` en la plantilla de chat.
- Generación de código y matemáticas (el modelo base Qwen4 está orientado a tareas de razonamiento y programación, aunque no se detallan benchmarks).
- Soporte de tool calling y function calling a través de la plantilla de chat de Qwen con herramientas.
- Capacidades de visión gracias a la torre de visión incluida en el contenedor (333 tensores en bf16).
- Capacidades multilingües presumibles por herencia del modelo base, aunque no se enumeran idiomas en la información disponible.
- Decodificación especulativa por bloques mediante el drafter DFlash2, con hasta 7 tokens propuestos por paso.
- Contexto largo nativo de 1M tokens (servido a 262K en configuración TP=2).
- Razonamiento multi-paso y uso en agentes (soportado por el contexto largo y el tool calling).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 262.144 tokens en configuración TP=2, lo que permite arrastrar historiales largos y documentación de producto sin truncar.
- Generación de código en producción: soporta tool calling y plantilla de chat con herramientas, por lo que puede integrarse en pipelines de CI/CD para revisión de código, generación de tests o corrección automática de errores.
- Análisis de documentos largos con visión: la torre de visión en bf16 permite procesar capturas, diagramas o documentos escaneados junto con texto, útil para extracción de información de informes extensos.
- Asistentes de investigación con razonamiento multi-paso: el modo `reasoning_effort` y el contexto de 262K permiten encadenar búsquedas, síntesis y verificación sobre corpus grandes.
- Despliegue en hardware AMD RDNA4: es una de las pocas rutas documentadas para servir un MoE de 35B en GPUs Radeon AI PRO R9700 con ROCm, con 441 tok/s single-stream en TP=2.
- Servicio batch de alta concurrencia: con 4-way batch decode a 897 tok/s (224 tok/s por stream) en TP=2, es adecuado para servir múltiples usuarios simultáneos en un nodo de dos GPUs.
- Evaluación de cuantización y motores de inferencia: el contenedor incluye métricas de KL frente a BF16 y datos de throughput, útil para investigadores que comparan esquemas de cuantización en MoE.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí publica métricas de fidelidad de cuantización y de throughput:

| Metrica | Valor |
|---|---|
| KL media vs BF16 (721.329 posiciones, 462 documentos) | 0,0205 |
| KL mediana | 0,0054 |
| KL P99 | 0,236 |
| Acuerdo top-1 | 94,5% |
| PPL candidato / referencia | 5,770 / 5,768 (1,000x) |
| Decode single-stream, 2× R9700, TP=2, 262K | 441 tok/s |
| Decode 4-way batch, 2× R9700, TP=2 | 897 tok/s (224/stream) |
| Prefill ~2,8K, 2× R9700, TP=2 | 12.400 tok/s |
| Decode single-stream, 1× R9700, TP=1, 32K | 253 tok/s |
| Decode 4-way batch, 1× R9700, TP=1 | 549 tok/s (151/stream) |
| Prefill ~2,8K, 1× R9700, TP=1 | 9.430 tok/s |
| Ganancia del drafter vs build sin drafter (TP=2, single-stream) | +49% (441 vs 297) |
| Ganancia del drafter (TP=1, single-stream) | +45% (253 vs 174) |

## Requisitos de hardware

- VRAM estimada: 26,1 GiB por tarjeta en configuración TP=2 con 262K de contexto; 28,2 GiB en una sola tarjeta con 32K de contexto (placement `expert_tiered`).
- RAM de host: 19,1 GiB adicionales para la tabla PLE n-gram (colocada en RAM con `ngram-placement: ram`).
- GPU recomendadas: AMD Radeon AI PRO R9700 (gfx1201, 32 GiB) en configuraciones de 1 o 2 unidades. No hay datos de funcionamiento en NVIDIA ni en GPUs consumer de menos VRAM.
- Cabe en consumer GPU: no en GPUs de 24 GiB o menos según los datos disponibles; requiere al menos una GPU de 32 GiB para el modo TP=1 con contexto reducido.
- Opciones de despliegue: exclusivamente el motor radiance (versión 2.6.0 con kernels `libr4d`) mediante su plugin `qwen4exp`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; el prefill del drafter cuesta ~1,2K tok/s menos (12,4K vs 13,6K en TP=2).
- Pool KV: en TP=2 se reservan 11,9 GiB por tarjeta para 8 secuencias × 262K en el peor caso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base, BF16) | 35B totales / 3B activos | 1.048.576 | BF16, safetensors | qwen-license | Hugging Face |
| Qwen4-35B-A3B-Radiance-W6NL64-I8-GPTQ (sin drafter) | 35B / 3B | 1.048.576 | w6nl + int8, `.rad` | qwen-license | Hugging Face (zjardyn) |
| Esta build (con DFlash2) | 35B / 3B | 1.048.576 (servido a 262K) | w6nl + int8 + drafter int8, `.rad` | qwen-license | Hugging Face (zjardyn) |

No se dispone de datos de benchmarks estándar para comparar con alternativas de otros fabricantes; la comparación se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- El contenedor `.rad` solo es compatible con el motor radiance y el plugin `qwen4exp`; no se puede cargar en vLLM, llama.cpp, Ollama ni TGI.
- Requiere hardware AMD RDNA4 (gfx1201) con ROCm; no hay soporte documentado para NVIDIA.
- La licencia qwen-license impone restricciones que deben revisarse antes de uso comercial; la metadata la etiqueta como "other".
- La cuantización a 6 bits en expertos y 8 bits en el tronco introduce pérdida de fidelidad: KL P99 de 0,236 y menor cobertura en scripts no latinos, donde la calibración es escasa.
- El contexto servido se reduce a 262.144 tokens en TP=2 y a 32.768 en TP=1, muy por debajo del nativo de 1M.
- El drafter añade coste en prefill (~1,2K tok/s menos en TP=2) y su tasa de aceptación es de 0,46, por lo que la ganancia en decodificación no es lineal.
- La tabla PLE de 19,07 GiB debe residir en RAM de host, lo que exige al menos 19,1 GiB de memoria del sistema además de la VRAM.
- No se enumeran idiomas soportados ni sesgos conocidos en la información disponible.
- Riesgo de alucinación no cuantificado en la model card; al ser un modelo de 35B con 3B activos, la capacidad de razonamiento profundo puede ser inferior a la de modelos densos del mismo tamaño total.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una build reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/zjardyn/Qwen4-35B-A3B-Radiance-W6NL64-I8-GPTQ-DFlash2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build sin drafter: https://huggingface.co/zjardyn/Qwen4-35B-A3B-Radiance-W6NL64-I8-GPTQ
- Drafter RadixArk DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
