# onearmy756-cmd/GPT-OSS-20B-GGUF

## Resumen

GPT-OSS-20B-GGUF es una cuantización en formato GGUF del modelo `openai/gpt-oss-20b` de OpenAI, publicada por el usuario onearmy756-cmd y orientada a inferencia en CPU mediante el motor 2nyi-engine. El modelo original es un transformer de tipo Mixture-of-Experts (MoE) con 20.914.757.184 parámetros totales, 32 expertos de los que se activan 4 por token, un vocabulario de 201.088 tokens y una longitud de contexto entrenada de 131.072 tokens (128K).

La relevancia de esta publicación radica en que demuestra que un modelo MoE de 20,9 B puede ejecutarse en hardware muy modesto (4 núcleos de CPU y 15 GB de RAM, sin GPU) gracias a que solo se computan 4 de los 32 expertos por token. El repositorio incluye un único archivo `gpt-oss-20b-Q4_0.gguf` de 11,5 GB cuantizado a Q4_0, junto con mediciones reales de rendimiento y tablas de consumo de KV cache para distintos tamaños de contexto.

La model card está redactada en suajili e inglés, y el modelo base mantiene la licencia Apache-2.0 de OpenAI. No se han publicado benchmarks de calidad en la información disponible; las únicas métricas son de rendimiento de inferencia (tokens por segundo) en el motor 2nyi-engine.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), arquitectura `gpt-oss` |
| Parametros totales | 20.914.757.184 (20,9 B) |
| Parametros activos | 4 expertos de 32 activos por token (número exacto de parámetros activos no disponible) |
| Longitud de contexto | 131.072 tokens (128K) entrenados; extensible por RoPE scaling tipo YaRN |
| Tipos de cuantizacion | Q4_0 (única incluida en el repo); KV cache configurable en f16, q8_0 y q4_0 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `gpt-oss-20b-Q4_0.gguf`, 11,5 GB) |

Otros parámetros técnicos extraídos de los metadatos del GGUF:

| Parametro | Valor |
|---|---|
| Número de capas (`block_count`) | 24 |
| Cabezas de atención (`head_count`) | 64 |
| Cabezas KV (`head_count_kv`) | 8 |
| Dimensión por cabeza (`key_length`) | 64 |
| Sliding window | 128 |
| Vocabulario (`n_vocab`) | 201.088 |
| `rope.freq_base` | 150.000 |
| `rope.scaling.type` | yarn |
| `rope.scaling.factor` | 32 |
| `rope.scaling.original_context_length` | 4.096 |
| Tamaño del repo | 11,5 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only con arquitectura Mixture-of-Experts: 24 bloques, 64 cabezas de atención y 8 cabezas KV (atención con query grouping), con una ventana deslizante de 128 tokens y 32 expertos de los que se seleccionan 4 por token. Esta configuración MoE es la que permite que un modelo de 20,9 B de parámetros totales mantenga un coste de cómputo por token reducido, lo que explica los 12,2 tokens/s de generación medidos en 4 núcleos de CPU.

El contexto de entrenamiento es de 131.072 tokens, con RoPE scaling de tipo YaRN (factor 32 sobre una longitud original de 4.096 y `freq_base` de 150.000). La model card advierte explícitamente que la extensión a 1M de contexto mediante `--rope-scale 8` es extrapolación pura y degrada la calidad; sin fine-tuning, el límite razonable se sitúa en torno a 256K. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card de esta cuantización no las detalla.

La cuantización Q4_0 es la única modificación aplicada respecto a los pesos originales de `openai/gpt-oss-20b`; el autor indica que no hay cambios en los pesos más allá de la cuantización. El modelo incluye la plantilla de chat de gpt-oss (formato "harmony"), lo que permite a `nyi-cli` entrar directamente en modo conversacional.

## Capacidades

- Generación de texto en inglés, con soporte de modo conversacional mediante la plantilla de chat harmony.
- Razonamiento y respuesta multi-turno, con contexto de hasta 128K tokens entrenados.
- Ejecución en CPU sin GPU mediante el motor 2nyi-engine, con servidor HTTP (`nyi-server`) y CLI (`nyi-cli`).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Gestión de contexto largo con KV cache cuantizable (f16, q8_0, q4_0) y RoPE scaling YaRN para extrapolación.
- Protección de memoria del motor: rechaza configuraciones de `-c` que no caben en RAM en lugar de provocar fallos del sistema.
- No se dispone de información sobre soporte de tool calling, function calling, agentes, visión, audio ni modo thinking en la documentación proporcionada.

## Casos de uso

- Inferencia local en equipos sin GPU: el modelo se ejecuta en 4 núcleos de CPU con 15 GB de RAM a 12,2 tokens/s de generación con Q4_0 y contexto de 32K, lo que lo hace adecuado para estaciones de trabajo modestas o entornos de desarrollo sin acelerador.
- Servidor de chat interno en CPU: `nyi-server -m gpt-oss-20b-Q4_0.gguf -c 32768 -t 4 --port 8080` expone una API HTTP compatible con endpoints, útil para prototipos de asistentes conversacionales en infraestructura sin GPU.
- Procesamiento de documentos largos en memoria limitada: con 32K de contexto el KV cache ocupa 0,75 GB en f16 (0,19 GB en q4_0), permitiendo analizar documentos extensos en máquinas de 15 GB de RAM.
- Experimentación con contexto extendido: la combinación de YaRN (`--rope-scale 8`) y KV cache cuantizado permite probar ventanas de hasta 1M tokens en máquinas de 32 GB o más, aunque con degradación de calidad reconocida por el autor.
- Evaluación de arquitecturas MoE en CPU: el modelo sirve como banco de pruebas para medir el impacto de la selección de 4 de 32 expertos por token en throughput y latencia sobre hardware consumer.
- Integración en pipelines de CI/CD para pruebas de regresión de motores de inferencia: el binario `nyi-cli` con `-n 64` y `-t 4` permite ejecutar comprobaciones deterministas de carga de modelo y generación en entornos de integración continua sin GPU.
- Despliegue en entornos con restricciones de memoria: la comprobación previa de RAM del motor (`NYI_KV_MEMORY_CHECK`) evita fallos por sobreasignación de KV cache en servidores compartidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas métricas proporcionadas son de rendimiento de inferencia en 2nyi-engine sobre una máquina con 4 núcleos de CPU, 15 GB de RAM y sin GPU:

| n_ctx | KV cache | Prompt (t/s) | Generación (t/s) | Estado (RAM 15 GB) |
|---|---|---|---|---|
| 4.096 | 0,2 GB | 10,5 | 12,1 | Correcto |
| 32.768 | 1,5 GB | 9,2 | 12,4 | Óptimo |
| 65.536 | 3,1 GB | 9,2 | 0,3 | Thrashing |
| 131.072 | 6,3 GB | — | — | No cabe en 15 GB |

Medición global declarada por el autor: prompt 10,7 t/s y generación 12,2 t/s con `gpt-oss-20b-Q4_0.gguf`, ftype Q4_0, modalidad texto.

Consumo de KV cache estimado por el autor (24 capas × 8 cabezas KV × 64 dimensiones × 2 × 2 bytes ≈ 48 KB por token; la tabla de planificación usa 24 KiB por token en f16):

| n_ctx | KV f16 | KV q8_0 | KV q4_0 | RAM total (modelo + KV) |
|---|---|---|---|---|
| 32.768 | 0,75 GB | 0,38 GB | 0,19 GB | 11,7 GB |
| 131.072 | 3,00 GB | 1,50 GB | 0,75 GB | 12,3 GB |
| 262.144 | 6,00 GB | 3,00 GB | 1,50 GB | 13,0 GB |
| 524.288 | 12,0 GB | 6,00 GB | 3,00 GB | 14,5 GB |
| 1.000.000 | 22,9 GB | 11,4 GB | 5,7 GB | 17,2 – 34,4 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo documentado (inferencia en CPU); el modelo Q4_0 ocupa 11,5 GB en disco y aproximadamente 10,70 GiB en RAM según el mensaje de comprobación del motor.
- RAM mínima práctica: 15 GB para contexto de hasta 32K con KV en f16 (11,7 GB totales); 32 GB o más para contextos de 64K a 128K.
- Contexto de 1M: requiere entre 17,2 y 34,4 GB de RAM según la cuantización del KV cache (q4_0 a f16).
- GPU recomendadas: no disponible; la model card solo documenta ejecución en CPU con 2nyi-engine.
- Cabe en GPU consumer: no disponible en la información proporcionada.
- Opciones de despliegue: 2nyi-engine (`nyi-cli` para CLI y `nyi-server` para servidor HTTP con `-c` de contexto y `-t` de hilos). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 10,7 t/s de prompt y 12,2 t/s de generación en 4 núcleos de CPU con Q4_0 y contexto de 32K; a 65.536 tokens el rendimiento cae a 0,3 t/s por thrashing de memoria.
- Advertencia de configuración: usar siempre `-c` explícito, ya que el valor por defecto `-c 0` reserva 128K de contexto y agota la RAM en máquinas pequeñas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La única referencia disponible es el modelo base `openai/gpt-oss-20b`, del que esta publicación es una cuantización GGUF Q4_0 sin cambios en los pesos más allá de la cuantización:

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| onearmy756-cmd/GPT-OSS-20B-GGUF | 20,9 B (MoE, 4/32 expertos activos) | 131.072 | Apache-2.0 | GGUF Q4_0 | Cuantización para 2nyi-engine, inferencia en CPU |
| openai/gpt-oss-20b | 20,9 B (MoE, 4/32 expertos activos) | 131.072 | Apache-2.0 | Pesos originales | Modelo base de OpenAI |

No se han identificado en la información disponible otros modelos comparables de la misma categoría (MoE de ~20 B en GGUF para CPU).

## Limitaciones y advertencias

- Idiomas: el modelo solo declara soporte de inglés (`en`); no hay información sobre rendimiento en castellano u otros idiomas.
- Contexto extendido: el modelo se entrenó con 128K tokens; la extensión a 1M mediante `--rope-scale 8` es extrapolación y degrada la calidad. Sin fine-tuning, el autor sitúa el límite razonable en 256K.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o tasas de alucinación en la información disponible.
- Sesgos conocidos: no disponible.
- Licencia: Apache-2.0, permisiva para uso comercial, pero el autor no detalla condiciones adicionales más allá de las del modelo base de OpenAI.
- Motor: la cuantización está orientada específicamente a 2nyi-engine; no se documenta compatibilidad con otros runners GGUF como llama.cpp, Ollama o vLLM.
- Memoria: el KV cache consume aproximadamente 24 KiB por token en f16 según la tabla de planificación (48 KB por token según el cálculo detallado del autor); sin cuantizar el KV, contextos superiores a 32K no caben en máquinas de 15 GB de RAM.
- Configuración por defecto peligrosa: `-c 0` reserva 128K de contexto y provoca thrashing en equipos pequeños; es obligatorio fijar `-c` explícitamente.
- Madurez del repositorio: 11 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación comunitaria ni de benchmarks independientes.
- Sin datos de entrenamiento: no se dispone de información sobre dataset, tokens de entrenamiento ni técnicas de alineación (RLHF/DPO) del modelo base en esta model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onearmy756-cmd/GPT-OSS-20B-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
