# saddestmartian/Qwen3.8-Flash-Next-125B-EXL3-BEAN

## Resumen

Qwen3.8-Flash-Next-125B-EXL3-BEAN es un paquete de pesos cuantizados en formato propietario `.jane` para el runtime Phylotic, derivado del modelo base Qwen/Qwen3.8-Flash-Next de Qwen. El autor, saddestmartian, lo distribuye como un bundle orientado a GPUs Blackwell (sm_120a), empaquetando los pesos de un modelo MoE de 125B parámetros con 512 expertos en cuantización EXL3 de 1,66 bits por peso (25,81 GiB), junto con una tabla de embeddings por capa (`ng3` PLE) que se transmite directamente desde NVMe y un borrador especulativo DFlash2 de 5 capas.

El modelo resuelve el problema de ejecutar un MoE de 125B en una única GPU de consumo de 32 GB (RTX 5090) mediante cuantización extrema, gestión de KV cache de 256K tokens con cuantización K4V4 más cola FP16 rotativa, y decodificación especulativa exacta (`TVD=0`). Es relevante ahora porque demuestra que un modelo de 125B puede servir inferencia de contexto largo a velocidades de 380-529 t/s en hardware consumer, algo impensable con pesos en precisión completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (36 capas GDN / 12 capas QSA, 512 expertos) |
| Parametros totales | 125B (modelo base); pesos cuantizados 25,81 GiB |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens (K4V4 + Rolling FP16 Tail) |
| Tipos de cuantizacion | EXL3 mul1 1,66 bpw (objetivo), NVFP4 (borrador DFlash2), ng3 PLE |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 |
| Formato de pesos | `.jane` (JANEv001, alineado a 256 bytes), `.ple` (ng3), tokenizer JSON |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 512 expertos y 48 capas divididas en 36 capas GDN (probablemente Gated DeltaNet o arquitectura lineal similar) y 12 capas QSA (atención con mecanismo específico). El bundle cuantiza los pesos a EXL3 `mul1` de 1,66 bits por peso, lo que reduce el tamaño a 25,81 GiB manteniendo el modelo en una sola GPU. La tabla de embeddings por capa (`ng3` PLE) ocupa 18,48 GiB y se transmite desde NVMe con una huella de 1,5 GiB en RAM del host.

El sistema incluye decodificación especulativa con un borrador DFlash2 de 5 capas en NVFP4, con `Tree-DFlash2 B=8` y `SAM K=63` para edición de código exacta (`TVD=0`). La gestión de KV cache usa cuantización K4V4 más una cola FP16 rotativa para mantener 256K tokens en 30,09 GiB de VRAM. No se dispone de información sobre los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento: el modelo base Qwen3.8-Flash-Next está orientado a tareas de razonamiento complejo, según los resultados de MMLU-Pro y GPQA.
- Generación de código: soporta generación y edición de código, con rendimiento verificado en LiveCodeBench v6 (58,3%).
- Seguimiento de instrucciones: IFEval de 93,3% en el ledger de evaluación.
- Decodificación especulativa exacta: `Tree-DFlash2 B=8` y `SAM K=63` para edición de código con `TVD=0`.
- Contexto largo: 256K tokens con gestión K4V4 más cola FP16 rotativa, verificado con 3/3 needles a 16K y 64K.
- Modo de razonamiento: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se listan idiomas soportados.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia de un MoE de 125B en una sola GPU consumer: el bundle permite ejecutar el modelo en una RTX 5090 de 32 GB gracias a la cuantización EXL3 de 1,66 bpw y la transmisión NVMe de la tabla PLE, con 30,09 GiB de VRAM para 256K de contexto.
- Generación de código en producción con baja latencia: el borrador DFlash2 alcanza 407-529 t/s en código y 1.873-2.047 t/s en edición de código, adecuado para asistentes de código que requieren respuestas rápidas en pipelines de CI/CD.
- Edición de código exacta: el modo `SAM K=63` con `TVD=0` permite aplicar parches de código sin desviación de distribución, útil en herramientas de refactorización automatizada.
- Procesamiento de documentos largos: con 256K tokens de contexto y TTFT de 15,9 ms en warm a 16K, el modelo puede analizar contratos, informes o bases de código extensas en una sola pasada.
- Razonamiento matemático y científico: los resultados de GPQA (72,5%) y MMLU-Pro (83,3%) lo hacen adecuado para asistentes de investigación que resuelven problemas de dominio específico.
- Servicio de chat con contexto largo: el TTFT de 20,5 ms en cold y 0,46 ms en warm permite conversaciones multi-turno con historial extenso sin penalización perceptible.
- Evaluación de modelos cuantizados: el ledger de 154 ítems con resultados detallados sirve como referencia para comparar el impacto de la cuantización EXL3 frente a pesos en mayor precisión.

## Benchmarks y rendimiento

Resultados verificados en 1× RTX 5090 32 GB, `sm_120a`, `c=1`, con EXL3 1,66 bpw, K4V4 + Tail, 64K, T=0,6:

| Benchmark | Resultado |
|---|---|
| MMLU-Pro | 35/42 (83,3%) |
| GPQA | 29/40 (72,5%) |
| IFEval | 56/60 (93,3%) |
| LiveCodeBench v6 | 7/12 (58,3%) |
| Ledger global (154 ítems) | 127/154 (82,5%) |
| Subconjunto adicional | 98/114 (86,0%) |

Rendimiento de inferencia:

| Metrica | Valor |
|---|---|
| Decodificación especulativa (prosa) | 381,5 t/s (+8,8% Wave M6 Bayesian SPEC_WHILE) |
| Decodificación especulativa (código) | 407-529 t/s (Tree-DFlash2 B=8) |
| Edición de código | 1.873-2.047 t/s (SAM K=63) |
| Decodificación plana T=1 | 209,2 t/s (RAM PLE) / 202,2 t/s (2 GiB NVMe PLE) |
| Prefill en frío | 14,1K pp/s (16K) / 14,3K pp/s (64K) |
| TTFT corto en frío (pn=40) | 20,5 ms |
| TTFT corto en caliente | 0,46 ms |
| TTFT warm 16K | 15,9 ms |
| Arranque en frío | 4,77 s |
| VRAM 256K idle | 30,09 GiB (CUDA VMM -1,62 GiB) |

## Requisitos de hardware

- VRAM estimada para inferencia: 30,09 GiB para contexto de 256K con K4V4 + Rolling FP16 Tail; el peso objetivo ocupa 25,81 GiB.
- GPU recomendada: RTX 5090 de 32 GB (sm_120a, Blackwell); el bundle está específicamente optimizado para esta arquitectura.
- Cabe en GPU consumer: sí, en RTX 5090 de 32 GB; no se indica compatibilidad con GPUs de menor VRAM.
- Almacenamiento: el repo ocupa 48,2 GB; se recomienda NVMe para la transmisión de la tabla PLE (`ng3`), con 1,5 GiB de huella en RAM del host.
- Opciones de despliegue: runtime Phylotic (repositorio github.com/saddestmartian/phylotic) con `phylotic pull flash-next` y `phylotic run --model-preset flash-next`; incluye servidor y cockpit local en http://127.0.0.1:8099/.
- Latencia y throughput: TTFT de 20,5 ms en frío y 0,46 ms en caliente; decodificación de 381,5 t/s en prosa y hasta 2.047 t/s en edición de código.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-125B-EXL3-BEAN | 125B MoE (cuantizado 1,66 bpw) | 256K | MMLU-Pro 83,3%, GPQA 72,5%, IFEval 93,3%, LCB v6 58,3% | Qwen Community License 1.0 | Hugging Face (saddestmartian) |
| Qwen/Qwen3.8-Flash-Next (base) | 125B MoE | no disponible | no disponible en la información | Qwen Community License 1.0 | Hugging Face (Qwen) |
| turboderp/Qwen3.8-Flash-Next-exl3 | 125B MoE (EXL3) | no disponible | no disponible en la información | no disponible | Hugging Face (turboderp) |
| incoai/Qwen3.8-Flash-Next-DFlash2 | borrador 5L | no disponible | no disponible en la información | Apache-2.0 | Hugging Face (incoai) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada; la comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al derivar de Qwen3.8-Flash-Next, hereda los sesgos del modelo base.
- Riesgo de alucinación: no se han publicado métricas de calibración o tasa de alucinación; el ledger de 154 ítems muestra un 82,5% de acierto global, lo que implica un 17,5% de fallos en esa evaluación.
- Limitaciones de contexto o idioma: no se listan idiomas soportados; el contexto máximo verificado es de 256K tokens con 3/3 needles a 16K y 64K.
- Restricciones de licencia: Qwen Community License 1.0 incluye cláusulas de servicio comercial y de visualización de MAU/ingresos; el uso comercial está sujeto a dichos términos.
- Caveat para producción: el bundle está optimizado exclusivamente para GPUs Blackwell sm_120a (RTX 5090); no se garantiza funcionamiento en otras arquitecturas. El formato `.jane` y el runtime Phylotic son propietarios del autor, lo que limita la portabilidad a otros motores de inferencia como vLLM, llama.cpp u Ollama.
- Dependencia de NVMe: la tabla PLE se transmite desde disco, por lo que el rendimiento puede degradarse con almacenamiento lento.
- Cuantización extrema: 1,66 bpw puede introducir pérdida de calidad frente a pesos en mayor precisión; los benchmarks reportados corresponden a esta cuantización concreta.

## Enlaces

- Hugging Face: https://huggingface.co/saddestmartian/Qwen3.8-Flash-Next-125B-EXL3-BEAN
- Repositorio Phylotic: https://github.com/saddestmartian/phylotic
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantización EXL3 de referencia: https://huggingface.co/turboderp/Qwen3.8-Flash-Next-exl3
- Borrador DFlash2: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Licencia: archivo LICENSE incluido en el repositorio de Hugging Face
