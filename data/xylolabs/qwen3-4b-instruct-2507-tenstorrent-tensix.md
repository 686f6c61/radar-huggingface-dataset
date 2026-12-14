# Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix

## Resumen
Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix es una cuantización de los pesos de Qwen/Qwen3-4B-Instruct-2507 preparada específicamente para las NPU Tensix de Tenstorrent. El modelo base es un transformer causal de 4.000 millones de parámetros (3.600 millones sin embeddings), 36 capas, atención con GQA (32 cabezas de consulta y 8 de clave-valor) y una ventana de contexto nativa de 262.144 tokens. Fue entrenado por Alibaba Qwen y publicado en su versión Instruct-2507 en modo no-thinking, con mejoras sustanciales en seguimiento de instrucciones, razonamiento lógico, matemáticas, ciencia, código y uso de herramientas.

La contribución de Xylolabs es la conversión de los pesos a formatos block-floating-point (bfloat4_b y bfloat8_b) empaquetados como tiles Tensix, junto con utilidades para ejecutarlos en hardware Tenstorrent Blackhole y para desempaquetarlos de vuelta a bf16 para su uso en Transformers. El repositorio ofrece dos carpetas: bfp4-packed/ (3,612 GB empaquetados, KL media de 0,04267 frente a BF16) y bfp8-packed/ (5,428 GB, KL media de 0,00092 frente a BF16). Es relevante porque permite desplegar un modelo instructivo de 4B con contexto muy largo directamente sobre aceleradores Tenstorrent, sin GPU, y con métricas de rendimiento publicadas sobre un chip Blackhole de una placa p300c.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con GQA (32 cabezas Q, 8 KV), 36 capas |
| Parámetros totales | 4,0 B (base); 3,6 B sin embeddings |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantización | bfloat4_b y bfloat8_b (block-floating-point, solo atención y MLP; el resto en bf16) |
| Idiomas soportados | no disponible (la model card del base menciona cobertura multilingüe sin listado) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (tensix_pack.json, quant4.json); desempaquetables a bf16 (safetensors) |

## Arquitectura y entrenamiento
El modelo base Qwen3-4B-Instruct-2507 es un transformer causal de 36 capas con atención por grupos (GQA), 32 cabezas de consulta y 8 de clave-valor, y 262.144 tokens de contexto nativo. Se entrenó en dos fases (pretraining y post-training) sobre datos no detallados en la información disponible; la model card del base indica mejoras en cobertura de conocimiento de cola larga en múltiples idiomas y mejor alineación con preferencias del usuario, sin especificar el número de tokens ni si se usó RLHF o DPO.

La versión de Xylolabs aplica cuantización block-floating-point con granularidad de bloque (bfloat4_b y bfloat8_b) únicamente sobre las capas de atención y MLP, manteniendo el resto en bf16. Los pesos se almacenan como tiles Tensix listos para cargar con tensix-runner (requiere la revisión e4361257 o posterior) o para desempaquetar a bf16 mediante tensix_bfp.packed del repositorio tensix-bfp-gptq. La fidelidad de la cuantización se mide con KL frente a BF16 sobre 16.272 posiciones de inglés y coreano (WikiText-2 test y Wikipedia en coreano, en texto plano y con plantilla de chat): 0,04267 para BFP4 y 0,00092 para BFP8.

## Capacidades
- Generación de texto en modo instructivo no-thinking (el modelo base no soporta thinking mode).
- Razonamiento lógico, comprensión de texto, matemáticas, ciencia y programación, según las mejoras declaradas del base.
- Uso de herramientas y function calling, con mejoras explícitas en la versión 2507.
- Comprensión de contexto largo de hasta 262.144 tokens.
- Cobertura multilingüe ampliada respecto a iteraciones anteriores del base (idiomas concretos no disponibles).
- Ejecución en NPU Tenstorrent Tensix mediante tensix-runner, con decodificación trazada y batch 1.
- Conversión a bf16 para uso en Transformers mediante tensix_bfp.packed.

## Casos de uso
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con documentos extensos adjuntos gracias a su contexto nativo de 262.144 tokens, ejecutándose en NPU Tenstorrent sin depender de GPU.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD o asistentes de IDE para autocompletado, generación de tests y refactorización sobre repositorios grandes.
- Procesamiento de documentación técnica: resumen y extracción de entidades sobre manuales, patentes o normativas de cientos de miles de tokens en una sola pasada, aprovechando la ventana larga.
- Asistentes de razonamiento matemático y científico: resolución de problemas paso a paso y verificación de cálculos en entornos educativos o de análisis, con el modelo base mostrando mejoras específicas en matemáticas y ciencia.
- Despliegue en infraestructura Tenstorrent: escenarios donde el coste energético o la disponibilidad de GPU son limitantes, usando bfp8-packed/ (5,428 GB) para máxima fidelidad o bfp4-packed/ (3,612 GB) para menor huella.
- Sistemas RAG y búsqueda aumentada: el modelo puede consumir múltiples fragmentos recuperados en una sola ventana y generar respuestas con citas, integrándose con bases vectoriales.
- Agentes multi-paso con herramientas: planificación y ejecución de tareas encadenadas mediante function calling en flujos de automatización de oficina o análisis de datos.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), un chip de placa p300c, batch 1, decodificación trazada sin MTP, relojes de fábrica, media de 3 ejecuciones con tensix-runner 580d273 sobre TT-NN 0.83.0:

| Métrica | BFP8 (bfp8-packed/) |
|---|---|
| Prefill pp512 (tok/s) | 7.209 |
| Primer token, prompt de 512 tokens (ms) | 71,0 |
| Decode tg128 (tok/s) | 39,2 |
| Decode a profundidad 4096 (tok/s) | 35,3 |
| Potencia en decode (W) | 60,6 |

Fidelidad de cuantización (KL media frente a BF16 sobre 16.272 posiciones de inglés y coreano):

| Carpeta | Formato | Tamaño empaquetado (GB) | KL media frente a BF16 |
|---|---|---|---|
| bfp4-packed/ | Atención y MLP en bfloat4_b, resto bf16 | 3,612 | 0,04267 |
| bfp8-packed/ | Atención y MLP en bfloat8_b, resto bf16 | 5,428 | 0,00092 |

En dispositivo, 32 tokens greedy coinciden con Transformers sobre los mismos pesos y las capas 0, 18 y 35 alcanzan un PCC de al menos 0,99997. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole; probado en un chip de TT-QuietBox 2 / placa p300c).
- Huella de pesos empaquetados: 3,612 GB (BFP4) y 5,428 GB (BFP8); el repositorio completo ocupa 7,5 GB.
- No está pensado para ejecutarse en GPU consumer; para uso en GPU o CPU debe desempaquetarse a bf16 (checkpoint de aproximadamente 8 GB en bf16) y cargarse con Transformers.
- Opciones de despliegue: tensix-runner (e4361257 o posterior) sobre TT-NN 0.83.0 con KMD 2.12.0 y firmware 19.15.0; alternativamente, desempaquetado a bf16 con tensix_bfp.packed y ejecución con vLLM, llama.cpp, Ollama o TGI (no verificadas en la información disponible).
- Rendimiento medido en Blackhole con BFP8: 7.209 tok/s de prefill (pp512), 39,2 tok/s de decode (tg128) y 35,3 tok/s a profundidad 4096, con 60,6 W de consumo en decode.
- VRAM estimada para inferencia en GPU: no disponible (no se documenta).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / plataforma | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix | 4,0 B (3,6 B sin embeddings) | 262.144 | Apache 2.0 | Tiles Tensix (bfp4/bfloat8_b), desempaquetable a bf16 | Cuantizado para NPU Tenstorrent Blackhole |
| Qwen/Qwen3-4B-Instruct-2507 | 4,0 B (3,6 B sin embeddings) | 262.144 | Apache 2.0 | safetensors bf16 | Modelo base original; mismo rendimiento de calidad de referencia |
| Qwen3-4B-Instruct-2507 en formato GGUF (comunidad) | 4,0 B | 262.144 | Apache 2.0 | GGUF (Q4, Q8, etc.) | No disponible en la información proporcionada; mencionado como alternativa de despliegue en GPU/CPU |

No se dispone de datos de benchmarks comparativos con otros modelos de 4B en la información proporcionada.

## Limitaciones y advertencias
- El modelo base es de modo no-thinking; no se debe esperar razonamiento extendido con etiquetas think, que no están soportadas.
- La cuantización BFP4 introduce una divergencia notable (KL 0,04267 frente a BF16) que puede degradar tareas sensibles; BFP8 (KL 0,00092) es preferible cuando la fidelidad importa.
- Los pesos están empaquetados como tiles Tensix: no cargan directamente en Transformers ni en runtimes de GPU sin desempaquetarlos antes a bf16.
- Requiere tensix-runner e4361257 o posterior y TT-NN 0.83.0; versiones anteriores pueden no ser compatibles.
- El rendimiento publicado corresponde a batch 1 y decodificación trazada sin MTP; no hay datos de throughput con batching ni de latencia en otros escenarios.
- Riesgo de alucinación inherente a modelos de 4B; no se han publicado evaluaciones de seguridad ni de sesgos en la información disponible.
- La cobertura de idiomas no está listada explícitamente en la model card; la evaluación de fidelidad de cuantización solo cubre inglés y coreano.
- Licencia Apache 2.0: permite uso comercial, pero se deben conservar los avisos de licencia y NOTICE del repositorio.
- Los benchmarks de calidad del modelo base (MMLU, HumanEval, GSM8K) no están incluidos en la información disponible y no deben asumirse.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Model card del base (versión fijada): https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/cdbee75f17c01a7cc42f958dc650907174af0554/README.md
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Paper de referencia (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Chat de Qwen: https://chat.qwen.ai
