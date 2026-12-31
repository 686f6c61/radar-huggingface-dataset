# TaoTern/Taollite-T1

## Resumen

Taollite-T1 es un modelo de lenguaje MoE híbrido de 35B de parámetros totales y 3B activos desarrollado por TaoTern, publicado bajo licencia Apache 2.0 en Hugging Face. Se basa en el backbone de 40 capas de Qwen4-35B-A3B (30 capas Gated DeltaNet y 10 capas Full-Attention) y sustituye el mecanismo de atención estándar de estas últimas por Taotern Engram Attention (TEA), una arquitectura de caché KV que mantiene memoria estrictamente O(1) a lo largo de toda la secuencia.

El problema que resuelve es el coste de memoria de los contextos largos: con TEA, la caché KV por usuario ocupa entre 56 y 94 MiB independientemente de si el contexto es de 4K o de 1.048.576 tokens, frente a los 20 GiB por usuario de una Full-Attention BF16 a 1M de contexto (una reducción de hasta 366×). Esto permite servir entre 64 y 80 sesiones concurrentes de 1M de contexto en una única RTX 5090 de 32 GiB.

Es relevante ahora porque propone una alternativa de memoria constante a técnicas como SnapKV, DropKV, GateSight o KVzip que, bien retienen la caché completa O(T) durante el prefill antes de podar, o bien necesitan inspeccionar la consulta del usuario antes de evictar. TEA impone memoria constante desde el token 0 sin ver la query, con una cabeza de saliencia ("TEA-Natural") de 2,65M de parámetros entrenada solo con datos reales de código y web, sin needles sintéticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida Qwen4-35B-A3B (30× Gated DeltaNet + 10× Full-Attention con Taotern Engram Attention), GQA 16Q/2KV, D=256 |
| Parametros totales | 31.518.446.996 (31,52B según metadatos del Hub; 35B-A3B en la model card) |
| Parametros activos | 3B (designación A3B; cifra exacta no disponible) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | Pesos en 8-bit (tag del Hub); banco TEA Tier 3 en INT4 Group-32 simétrico; también disponible en GGUF vía Taotern/Taollite-T1-GGUF |
| Idiomas soportados | Inglés, chino y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 32,6 GB); GGUF en release separado |

## Arquitectura y entrenamiento

Taollite-T1 usa un backbone de 40 capas que combina 30 capas de Gated DeltaNet (atención lineal recurrente) con 10 capas de Full-Attention situadas en los índices {3, 7, 11, 15, 19, 23, 27, 31, 35, 39}, con GQA de 16 cabezas de query y 2 de KV y dimensión de cabeza 256. En cada una de esas 10 capas se inserta Taotern Engram Attention, que organiza la caché KV en una jerarquía de tres niveles con memoria O(1): Tier 1 (sinks) mantiene los primeros N_sink = 8 tokens exactos en BF16 (0,16 MiB); Tier 2 es un anillo local deduplicado con los W_local tokens recientes exactos en BF16 (128 en modo compacto, 2.048 en modo unificado de agente de código); Tier 3 es un banco set-associative elástico de B micro-buckets × W = 16 slots (C = B × W ∈ {4K, 8K, 16K}) en INT4 Group-32 simétrico, con estadísticas elipsoidales (μ_b, σ_b²) por bucket en BF16. Los tokens pasan al Tier 3 solo en el momento de la evicción, sin doble conteo.

La admisión está desacoplada y protege un "diversity floor" semántico (B_res × W_res) antes de rellenar por Top-K global de saliencia, lo que evita la monopolización por un dominio y garantiza retención global Top-(C − B_res × W_res). Incluye además un PCA-Tree equilibrado con re-empaquetado online periódico cada R = 1.024 tokens de decodificación, con complejidad O(C log B) y 100% de ocupación de slots, inspirado en Louver y ClusterKV / Multipole Attention. La cabeza TEA-Natural (2,65M de parámetros, el 0,007% del modelo) se entrenó exclusivamente con flujos reales de código y web, sin needles sintéticos. No hay información disponible sobre el número de tokens totales de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés, chino y multilingüe.
- Razonamiento científico de nivel posgrado y razonamiento de múltiples pasos.
- Generación de código y tareas agénticas de programación de larga duración (61,67% en Terminal-Bench-Lite).
- Matemáticas de nivel escolar (GSM8K).
- Procesamiento de documentos largos con recuperación dispersa de largo alcance sobre ventanas de 1M de tokens.
- Servicio de contexto largo en memoria constante: 56 MiB por usuario en la configuración compacta (C = 8.192 INT4, W_local = 128, P = 32) y 93,64 MiB en la configuración unificada v4.7 (W_local = 2.048, P = 64, re-empaquetado PCA-Tree cada R = 1.024 tokens).
- Decodificación especulativa EAGLE-3, con soporte en los motores de Taotern/vllm y en el motor SM120.
- Soporte de tool calling y function calling: no disponible (no se menciona en la información proporcionada).
- Soporte de visión o audio: no disponible.

## Casos de uso

- Agente de programación de larga duración: la ventana de 1M de tokens y la caché constante permiten mantener una sesión continua de agente de código que consume logs, diffs y ficheros enteros sin reencuadrar el contexto ni perder la conversación entre pasos. El 61,67% en Terminal-Bench-Lite respalda esta tarea.
- Atención al cliente multi-turno de alto volumen: con entre 56 y 94 MiB de KV por usuario, una única RTX 5090 de 32 GiB puede mantener entre 64 y 80 sesiones concurrentes de 1M de contexto y hasta 112 en la configuración GGUF con llama.cpp, lo que hace viable un servicio de chat con historial extenso por usuario.
- Recuperación sobre corpus documentales largos: la retención de 8K slots sobre 1M de tokens está diseñada para recuperación dispersa de largo alcance, con un recall denso declarado del 95% (K=20), 80% (K=100) y 35% (K=300), adecuado para preguntas puntuales sobre informes, expedientes o repositorios extensos.
- Razonamiento científico y técnico asistido: el 80,30% en GPQA Diamond y el 97,67% en GSM8K lo sitúan como candidato para sistemas de apoyo a preguntas de nivel avanzado donde se aporta documentación extensa como contexto.
- Integración en pipelines de generación de código: con el 73,17% de pass@1 en HumanEval y el modo unificado de agente con W_local = 2.048, puede desplegarse detrás de un servidor vLLM para autocompletado y generación en repositorios con contexto de proyecto completo.
- Despliegue en una única GPU de consumo: el requisito de memoria de pesos (21-22 GiB en BF16/8-bit) más la caché KV constante convierte el modelo en un candidato para servir 1M de contexto en una RTX 5090, algo inviable con Full-Attention estándar (20 GiB solo de KV por usuario).
- Reprocesado de transcripciones y actas largas: permite mantener el hilo completo de una reunión o juicio de varias horas en una sola sesión sin particionar el texto, usando el ring local para las intervenciones recientes y el banco elástico para referencias al inicio.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (verificación pendiente según el model-index, campo `verified: false`):

| Benchmark | Tarea | Metrica | Valor | Notas |
|---|---|---|---|---|
| GPQA Diamond | Razonamiento científico de posgrado | Accuracy | 80,30 | 159/198, sin truncamiento |
| GSM8K | Matemáticas escolares | Accuracy | 97,67 | 293/300 |
| HumanEval | Generación de código | Pass@1 | 73,17 | 120/164 |
| Corpus web held-out 32K (10 docs) | Perplejidad de documento largo | Perplexity | 8,595 | Configuración TEA-Natural 8K suministrada, frente a 8,627 de Full-Attention |

Rendimiento adicional declarado en la model card:

| Configuración | Contexto | Decodificación especulativa | Throughput |
|---|---|---|---|
| Motor SM120 independiente, B=80 | 1M por usuario | No disponible | 3.603 tok/s |
| Motor SM120 independiente, B=1 | 1M por usuario | EAGLE-3 | 220,2 tok/s |
| Taotern/vllm (HTTP E2E), B=80 | 83,88M totales en 1× RTX 5090 | No disponible | 3.180,3 tok/s |
| Taotern/vllm (HTTP E2E), B=1 chat/código | 1M | EAGLE-3 | 244,5-248,0 tok/s |
| Taotern/llama.cpp (HTTP E2E), B=1 | 1M | Sin SpecDec | 223,2 tok/s |
| Taotern/llama.cpp (HTTP E2E), B=80 | 1M | No disponible | 2.291,9 tok/s |
| Taotern/llama.cpp (HTTP E2E), B=112 | 117,44M totales | No disponible | 2.491,3 tok/s (3.132-3.246 tok/s en llama-batched-bench) |

## Requisitos de hardware

- VRAM de pesos: 21-22 GiB en la configuración de referencia del autor sobre 32 GiB de VRAM, según la model card; el repo safetensors ocupa 32,6 GB, por lo que la cuantización a 8-bit/INT4 es la vía práctica de despliegue.
- Caché KV: 55,96 MiB por usuario en configuración compacta (C = 8.192 INT4, W_local = 128, P = 32) y 93,64 MiB por usuario en la configuración unificada v4.7 (W_local = 2.048, P = 64). Crecimiento de 0,00 MiB entre 4K y 1.048.576 tokens.
- Concurrencia en una RTX 5090 de 32 GiB: 64-112 sesiones simultáneas de 1M de contexto, según la model card.
- GPU recomendadas: NVIDIA RTX 5090 (SM120, target principal); el tag `blackwell` indica soporte para esa generación. Soporte en A100 o H100: no disponible en la información proporcionada.
- Cabida en GPU de consumo: sí, en RTX 5090 de 32 GiB. En GPUs con menos VRAM (24 GiB o inferiores): no disponible.
- Opciones de despliegue: vLLM (fork `Taotern/vllm`, con `--attention-backend TAOTERN_ENGRAM` y clase `TaolliteT1SM120ForCausalLM`), llama.cpp (fork `Taotern/llama.cpp`, rama `feat/taotern-engram-attention`) y motor SM120 independiente. Ollama y TGI: no disponible.
- Latencia y throughput: ver tabla de benchmarks; hasta 248,0 tok/s en B=1 con EAGLE-3 en vLLM y 3.603 tok/s en B=80 en el motor SM120.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Mecanismo KV | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Taollite-T1 | 31,5B totales (metadatos Hub) / 35B-A3B | 1.048.576 | TEA, O(1), 56-94 MiB/usuario | Apache 2.0 | vLLM y llama.cpp vía forks propios; GGUF separado |
| Qwen4-35B-A3B | 35B-A3B | No disponible | Full-Attention estándar | No disponible | No disponible en la información proporcionada |
| GateSight, KVzip, DropKV, SnapKV | No aplica (métodos de compresión KV) | Dependiente del modelo base | Retención O(T) durante prefill o inspección previa de la query | No disponible | No disponible |

La comparativa cuantitativa con modelos de la misma categoría (mismo tamaño o misma tarea) no está disponible: la información proporcionada solo cita métodos de compresión KV como alternativas al mecanismo de memoria, no modelos completos con resultados publicados.

## Limitaciones y advertencias

- Recuerdo disperso, no íntegro: con 8K slots sobre 1M de tokens (menos del 1% de retención), TEA está diseñada para recuperación dispersa de largo alcance, programación agéntica continua y chat multi-turno, no para recuperar de forma fiel hechos densos arbitrarios en todo el documento. El recall denso cae al 35% con K=300.
- Benchmarks no verificados: los cuatro resultados del model-index tienen `verified: false` y proceden del autor.
- Discrepancia de etiquetado: los metadatos del Hub indican 31,5B de parámetros totales, mientras que la model card declara 35B-A3B. La cifra exacta de parámetros activos no está disponible.
- Licencia Apache 2.0: permite uso comercial, pero los forks propios de vLLM y llama.cpp añaden una dependencia de mantenimiento externa que conviene avalar antes de llevar el modelo a producción.
- Sesgos: no hay información disponible sobre evaluación de sesgos.
- Riesgo de alucinación: no se han publicado evaluaciones específicas; es aplicable el riesgo habitual de un modelo generativo, agravado por la retención parcial del contexto largo.
- Idiomas: la model card lista inglés, chino y multilingüe, pero no detalla la cobertura ni el rendimiento fuera de en y zh.
- Configuración específica: el modelo requiere motores parcheados (fork de vLLM o de llama.cpp) y se ha validado en SM120 (Blackwell); el comportamiento en GPUs anteriores no está documentado.
- El rendimiento citado (3.603 tok/s a B=80, 244-248 tok/s a B=1) procede de pruebas del autor con `llama-throughput-lab` y no de una evaluación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/TaoTern/Taollite-T1
- Release GGUF: https://huggingface.co/Taotern/Taollite-T1-GGUF
- Fork de vLLM: https://github.com/Taotern/vllm
- Fork de llama.cpp: https://github.com/Taotern/llama.cpp (rama `feat/taotern-engram-attention`)
- Paper técnico: no disponible (anunciado como "coming soon" en la model card).
