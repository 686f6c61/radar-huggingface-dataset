# Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix-BFP4

## Resumen

Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix-BFP4 es una versión cuantizada del modelo Qwen3-1.7B de Alibaba Qwen, adaptada específicamente para su ejecución sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole y Wormhole). La cuantización no emplea formatos genéricos como INT4 o GGUF, sino el formato de coma flotante por bloques propietario de Tenstorrent (`bfloat4_b` y `bfloat8_b`), almacenado directamente como tiles Tensix para su carga en `tt-metal`/`ttnn`.

El modelo base Qwen3-1.7B es un transformer causal denso de 1.700 millones de parámetros (1.400 millones sin embeddings), 28 capas, atención con GQA (16 cabezas de consulta y 8 de clave/valor) y una ventana de contexto de 32.768 tokens. Incorpora conmutación entre modo de razonamiento (etiquetas think) y modo directo, además de soporte para más de 100 idiomas.

La relevancia de esta ficha radica en que es una de las pocas publicaciones que ofrece pesos listos para hardware Tenstorrent con métricas de fidelidad (KL frente a BF16) y rendimiento medido en un chip Blackhole p300c, lo que permite evaluar el compromiso entre compresión, calidad y velocidad en un acelerador no convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), GQA con 16 cabezas Q y 8 KV, 28 capas |
| Parametros totales | 1.700 millones (1.400 millones sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` (block floating point de Tensix), con tensores restantes en BF16; carpetas `bfp4-packed/` y `bfp8-packed/` |
| Idiomas soportados | El modelo base declara más de 100 idiomas; la model card de la cuantización lista `en` y `ko` en los metadatos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, almacenados como tiles Tensix empaquetados |
| Tamano del repo | 3,9 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer causal denso de Qwen3-1.7B: 28 capas, atención con grouped-query attention (16 cabezas de consulta, 8 de clave/valor) y 32.768 tokens de contexto. El modelo base fue entrenado por Alibaba Qwen en dos fases (pretraining y post-training) con alineación de preferencias humanas; la model card no detalla el número de tokens de entrenamiento ni la composición del dataset.

La contribución específica de Xylolabs es la cuantización a block floating point de Tensix mediante su pipeline `tensix-bfp-gptq`. En la variante `bfp4-packed`, las matrices de gate y up del MLP se cuantizan a `bfloat4_b` mientras que la atención y la proyección down del MLP usan `bfloat8_b`; en `bfp8-packed`, atención y MLP completos usan `bfloat8_b`. El resto de tensores permanece en BF16. Los pesos se empaquetan como tiles Tensix para carga directa con `tensix-runner`. La fidelidad se mide como divergencia KL media frente a BF16: 0,04263 para `bfp4-packed` (sobre 16.240 posiciones en inglés y coreano) y 0,0016 para `bfp8-packed`. En Blackhole p300c, las capas 0, 14 y 27 alcanzan PCC ≥ 0,999990 (`bfp4`) y ≥ 0,999968 (`bfp8`), y la decodificación greedy coincide con Transformers en 32/32 y 31/32 (más un empate), respectivamente.

## Capacidades

- Generación de texto en modo directo y modo de razonamiento conmutables dentro del mismo modelo (etiquetas think).
- Razonamiento matemático y lógico, con mejoras declaradas frente a QwQ en modo thinking.
- Generación de código y soporte de instrucciones técnicas.
- Seguimiento de instrucciones y alineación con preferencias humanas en escritura creativa, role-play y diálogos multi-turno.
- Capacidades de agente y llamada a herramientas (tool calling / function calling) en ambos modos.
- Multilingüismo amplio: el modelo base declara más de 100 idiomas y dialectos, con buena competencia en traducción e instrucciones multilingües.
- Ventana de contexto de 32.768 tokens, adecuada para documentos medianos y conversaciones largas.
- No incluye visión, audio ni otras modalidades.

## Casos de uso

- Atención al cliente automatizada: con 32.768 tokens de contexto, el modelo puede mantener conversaciones multi-turno con historial extenso y documentación de producto adjunta, usando el modo directo para respuestas rápidas.
- Asistente de código en IDE o CI/CD: el soporte de tool calling y el modo de razonamiento permiten integrarlo en pipelines para generar parches, explicar errores o invocar herramientas de análisis estático.
- Agentes autónomos de múltiples pasos: el modelo puede planificar y ejecutar secuencias de llamadas a herramientas en modo thinking, útil en automatización de tareas de back-office.
- Traducción y localización multilingüe: el soporte declarado de más de 100 idiomas lo hace apto para pipelines de traducción automática con instrucciones específicas de estilo.
- Despliegue en hardware Tenstorrent: la cuantización a tiles Tensix permite ejecutar el modelo en chips Blackhole o Wormhole con bajo consumo (68,3 W medidos en Blackhole p300c para `bfp4-packed`), adecuado para entornos de borde o servidores de bajo TDP.
- Prototipado de razonamiento matemático: el modo thinking ofrece un modo de análisis paso a paso útil para tutores o validadores de problemas.
- Generación de documentación técnica: con contexto largo y buen seguimiento de instrucciones, puede redactar documentación a partir de fragmentos de código o especificaciones.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización y rendimiento en hardware Tenstorrent Blackhole p300c (batch 1, decodificación trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energía (J/tok) | KL media vs BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 10.049,47 | 178,04 | 140,94 | 197,30 | 68,3 | 0,346 | 0,04263 |
| `bfp8-packed/` | 1 | 6.411,89 | 158,44 | 131,13 | 172,67 | 69,6 | 0,403 | 0,0016 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible para esta cuantización. El modelo base Qwen3-1.7B remite a su blog y documentación para evaluaciones, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole y Wormhole). Las mediciones se realizaron en un chip Blackhole p300c con TDP de 180 W.
- VRAM/consumo: no aplica VRAM de GPU convencional; el modelo se carga en memoria del chip Tensix. El consumo medido en decodificación sostenida es de 68,3 W (`bfp4-packed`) y 69,6 W (`bfp8-packed`).
- No está pensado para GPU NVIDIA/AMD consumer: el formato de pesos son tiles Tensix empaquetados, no safetensors estándar cargables por `transformers` sin desempaquetado.
- Despliegue: `tensix-runner` (commit `ce67aea` o posterior) para carga directa; `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq` para desempaquetar a BF16 y usar con `transformers`.
- Throughput medido: hasta 10.049 tok/s en prefill (pp512) y 197,30 tok/s en decodificación sostenida con `bfp4-packed` en un solo chip.
- No se proporcionan estimaciones de latencia ni throughput en GPU convencional.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix-BFP4 | 1,7B (1,4B sin embeddings) | 32.768 | `bfloat4_b`/`bfloat8_b` Tensix | Apache 2.0 | Hugging Face, requiere hardware Tenstorrent |
| Qwen/Qwen3-1.7B (base) | 1,7B (1,4B sin embeddings) | 32.768 | BF16 original | Apache 2.0 | Hugging Face, GPU/CPU estándar |
| Qwen3-1.7B en GGUF (comunidad) | 1,7B | 32.768 | Q4_K_M, Q5_K_M, Q8_0, etc. | Apache 2.0 | Hugging Face, llama.cpp/Ollama |
| Qwen3-1.7B en AWQ/GPTQ (comunidad) | 1,7B | 32.768 | INT4/INT8 | Apache 2.0 | Hugging Face, vLLM/TGI |

La diferencia clave frente a las alternativas es el backend: esta versión solo es directamente ejecutable en hardware Tenstorrent, mientras que las variantes GGUF o AWQ/GPTQ se despliegan en GPU NVIDIA o CPU. En calidad, la KL de 0,04263 de `bfp4-packed` es mayor que la de cuantizaciones INT4 típicas, aunque la model card no ofrece comparación directa con esas alternativas.

## Limitaciones y advertencias

- Dependencia de hardware: los pesos están empaquetados como tiles Tensix; no se pueden cargar directamente con `transformers`, `vLLM` o `llama.cpp` sin desempaquetar a BF16, lo que elimina la ventaja de compresión.
- Fidelidad reducida en `bfp4-packed`: la KL media de 0,04263 frente a BF16 es notablemente superior a la de `bfp8-packed` (0,0016), por lo que en tareas sensibles a la precisión conviene usar la variante `bfp8`.
- Idiomas: aunque el modelo base declara más de 100 idiomas, la evaluación de la cuantización solo cubre inglés y coreano; el impacto en otros idiomas no está medido.
- Riesgo de alucinación: como todo LLM de 1,7B, puede generar contenido plausible pero incorrecto, especialmente en modo directo y en dominios especializados.
- Repeticiones infinitas: la model card del base advierte de posibles bucles de repetición y recomienda ajustar `presence_penalty` a 1,5 y seguir las prácticas de muestreo recomendadas.
- Licencia Apache 2.0: permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente y no está afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- Madurez: el repositorio tiene 90 descargas y 0 likes en el momento de la consulta, lo que sugiere un proyecto reciente y poco validado por la comunidad.
- Sin benchmarks estándar publicados para esta cuantización; las métricas disponibles se limitan a KL, PCC y rendimiento en Blackhole.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper arXiv referenciado en los tags: https://arxiv.org/abs/2505.09388
