# Yethikrishna/mynd-s2

## Resumen

Mynd S2 es un modelo de lenguaje de tipo MoE híbrido desarrollado por Mynd Labs, presentado como un modelo de razonamiento post-entrenado e "ingerido en espacio de pesos" (weight-space engineered) a partir de una base S2. La arquitectura combina capas SSM/linear-attention con capas de atención completa: 41 bloques en total, de los cuales 30 son SSM/linear-attention y 11 son full-attention (una cada cuatro capas). El modelo tiene 35,52 mil millones de parámetros totales, pero solo aproximadamente 2,6 mil millones activos por token, gracias a una estructura MoE con 256 expertos y 8 activos por token, más un experto compartido por capa.

Su relevancia actual radica en la ventana de contexto de 262.144 tokens y en el diseño híbrido, que mantiene el prefill de contexto largo cerca de lineal mientras las 11 capas de atención completa sostienen la caché KV (unos 22 KB por token en f16). Está orientado a razonamiento conversacional de estilo "siempre pensando" (always-thinking), con extensión de vocabulario que añade 25 tokens especiales inyectados. La distribución disponible es un GGUF cuantizado en Q4_0, pensado para ejecutarse en llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida tipo Qwen3.5: 41 bloques (30 capas SSM/linear-attention + 11 capas full-attention, una cada 4) |
| Parámetros totales | 35,52 B (35.517.834.368 según metadatos del Hub) |
| Parámetros activos | ~2,6 B por token (256 expertos, 8 activos por token, 1 experto compartido por capa) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | Q4_0 (formato GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (en la model card figura como "reserved — Mynd Labs") |
| Formato de pesos | GGUF |

Otros datos técnicos: atención GQA con 16 cabezas de consulta y 2 cabezas KV, dimensión de cabeza 256; vocabulario de 251.392 tokens BPE, con 25 tokens especiales inyectados (`[PAD251367]` a `[PAD251391]`); tamaño del repositorio 20,1 GB.

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE híbrido: 30 capas SSM/linear-attention que reducen el coste del prefill en contextos largos y 11 capas de atención completa distribuidas cada cuatro bloques que mantienen la caché KV. La atención usa GQA con 16 cabezas de consulta y 2 KV, con dimensión de cabeza de 256. La capa MoE emplea 256 expertos con enrutado de 8 expertos activos por token más un experto compartido por capa, lo que explica la relación entre parámetros totales (35,52 B) y activos (~2,6 B).

El modelo parte de una base S2 y ha sido post-entrenado y modificado en espacio de pesos por Mynd Labs, incluyendo una extensión de vocabulario con 25 tokens especiales inyectados. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO u otras. El estilo declarado es el de un modelo de razonamiento que "siempre piensa" antes de responder, por lo que conviene asignar un `max_tokens` generoso. No se documenta ninguna innovación adicional como decodificación especulativa.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento de estilo "always-thinking": el modelo razona a fondo antes de responder (etiquetas think en la model card).
- Capacidad de ejecución local mediante llama.cpp, con soporte de `llama-cli` y `llama-server`.
- Modelo compatible con endpoints (tag `endpoints_compatible` en el Hub).
- Capacidades de código, matemáticas, visión o audio: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (no se listan idiomas).

## Casos de uso

- Análisis de documentos largos: con 262.144 tokens de contexto, el modelo puede procesar informes extensos, contratos o expedientes completos en una sola pasada, aprovechando que las capas SSM mantienen el prefill cerca de lineal.
- Asistente de razonamiento en local: el estilo always-thinking lo hace adecuado para tareas donde interesa una cadena de razonamiento explícita antes de la respuesta final, ejecutándose en CPU o GPU de gama media vía llama.cpp.
- Servidor conversacional autoalojado: `llama-server` permite exponer el modelo en el puerto 8080 con contexto configurable hasta 262.144 tokens, útil para integraciones internas sin depender de APIs externas.
- Procesamiento por lotes en entornos con recursos limitados: al activar solo ~2,6 B de parámetros por token y distribuirse en Q4_0, es viable en máquinas modestas; los benchmarks en CPU de 5 vCPU reportan ~25 t/s en prompt eval y ~5 t/s en generación.
- Experimentación académica con arquitecturas híbridas SSM/attention: el modelo sirve como referencia práctica para estudiar el equilibrio entre capas lineales y capas de atención completa en contextos largos.
- Evaluación de perplejidad y calidad lingüística: la model card publica perplejidad en WikiText-2 (6,8108 ± 0,04475), lo que permite usarlo como punto de comparación en estudios de cuantización Q4_0 frente a precisiones superiores.
- Base para ajuste fino o extensión de vocabulario: la inclusión de 25 tokens especiales inyectados lo convierte en un caso de estudio para técnicas de weight-space engineering y ampliación de vocabulario.

## Benchmarks y rendimiento

Datos publicados en la model card (no hay resultados de benchmarks estándar como MMLU, HumanEval o GSM8K):

| Métrica | Valor |
|---|---|
| Perplejidad en WikiText-2 (test) | 6,8108 ± 0,04475 |
| Prompt eval (CPU, 5 vCPU, 512 tokens, batched) | ~25 t/s |
| Generación (CPU, 5 vCPU) | ~5 t/s |
| Prefill a 4K de contexto (CPU, 5 vCPU) | ~20 t/s |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF Q4_0 ocupa 20,1 GB, por lo que se necesita aproximadamente esa cifra de memoria (VRAM o RAM) para cargar los pesos; la caché KV de las 11 capas de atención completa consume unos 22 KB por token en f16, lo que a 262.144 tokens supone del orden de 5,7 GB adicionales.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño de pesos, encajan GPU con 24 GB o más (RTX 4090, A100, H100) si se quiere contexto completo con caché KV en VRAM.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB o superiores con cuantización Q4_0 y contexto reducido; en GPUs de 16 GB requeriría recortar contexto o descargar parte de la caché KV.
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-server`), compilado desde fuente con cmake; el tag `endpoints_compatible` sugiere compatibilidad con endpoints. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: en una VM cloud de 5 vCPU, ~25 t/s en prompt eval (512 tokens, batched), ~5 t/s en generación y ~20 t/s de prefill a 4K de contexto. No hay datos de throughput en GPU.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones verificadas de modelos comparables en la información proporcionada. La model card cita la clase Qwen3.5 como referencia arquitectónica, pero no ofrece una comparación cuantitativa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mynd S2 | 35,52 B totales / ~2,6 B activos | 262.144 | no disponible ("reserved — Mynd Labs") | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible de forma explícita: la model card indica "reserved — Mynd Labs", por lo que el uso comercial no está autorizado de forma clara y debe consultarse con el autor antes de producción.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad; el estilo always-thinking puede alargar las respuestas y aumentar el coste de tokens.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento multilingüe.
- Contexto: aunque la ventana es de 262.144 tokens, la caché KV de las capas full-attention (~22 KB/token en f16) implica un consumo de memoria elevado a contextos máximos.
- Cuantización única Q4_0: no hay variantes de mayor precisión publicadas, lo que limita la evaluación de la pérdida de calidad frente a f16.
- Vocabulario extendido con 25 tokens especiales inyectados: puede requerir manejo específico en tokenizadores y pipelines propios.
- Modelo con 0 descargas y 0 likes en el Hub y creado en 2026-12-28: madurez y soporte comunitario no verificables.
- No se documentan sesgos conocidos ni datos de entrenamiento, por lo que no es posible evaluar su composición.

## Enlaces

- Hugging Face: https://huggingface.co/Yethikrishna/mynd-s2
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
