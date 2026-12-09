# qwegnai/Qwen3.8-27B-DSpine-b16-hq4g32

## Resumen

Qwen3.8-27B-DSpine-b16-hq4g32 es un paquete de pesos cuantizados del modelo drafter DSpine-b16, diseñado para acelerar la decodificación especulativa del modelo objetivo Qwen3.8-27B sobre el motor de inferencia Qwegn. Lo publica el usuario qwegnai, autor también del runtime Qwegn (Swift + Metal 4) para Apple Silicon, y deriva del checkpoint tencent/Qwen3.8-27B-DSpine-b16 mediante cuantización al formato propietario HQ4_G32_M5. No es un modelo generativo autónomo: es un modelo borrador (draft model) de 2,03 mil millones de parámetros que propone bloques de hasta 16 tokens que el modelo objetivo verifica después.

El interés del paquete reside en que condensa en 1,56 GiB un drafter capaz de sostener altas tasas de aceptación en bloques largos, algo que la model card atribuye a la arquitectura block-causal DSpine descrita en el paper arXiv:2609.36173. Según las mediciones del autor sobre un Apple M5 Max de 128 GB, el conjunto objetivo + drafter alcanza 148,0 tok/s en pico (4,19× respecto a la decodificación serie) y 100,5 tok/s de media geométrica en la configuración por defecto, con paridad codiciosa bit a bit del 100 % frente a la decodificación serie.

La relevancia práctica es acotada pero clara: permite ejecutar Qwen3.8-27B con aceleración especulativa en hardware Apple Silicon doméstico o de estación de trabajo, sin GPUs de datacenter. El precio es una dependencia total del runtime Qwegn y de su contenedor QWP1, incompatible con safetensors, GGUF o MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter DSpine block-causal de 5 capas (block_size = 16, D <= 15 borradores por ronda, 5120 hidden, GQA 32Q/8KV, ventana deslizante de 8192, fusión de hidden states del objetivo en capas [1, 16, 31, 46, 61], puente de código de prefijo seleccionado 248320 × 1024 con rank 512, cola de refinamiento serie topK = 16) |
| Parametros totales | 2,03 B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens de ventana deslizante en el drafter (max_position_embeddings = 262144); genera bloques de 2 a 16 tokens para Qwen3.8-27B |
| Tipos de cuantizacion | HQ4_G32_M5 + BF16 (6,61 bits por parámetro); contenedor QWP1 propietario |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | QWP1 (contenedor nativo de Qwegn); no es safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa, no un transformer generativo convencional. Consta de cinco capas decoder con atención GQA (32 cabezas de consulta, 8 de clave/valor, head_dim 128, QK-RMSNorm, rope_theta 10.000.000) sobre 5120 dimensiones ocultas y 17.408 de intermedio SwiGLU, con ventana deslizante de 8192 tokens. La innovación central es la propagación causal de representaciones predecesoras entre posiciones adyacentes del borrador a medida que avanza la profundidad, lo que según el autor permite mantener la aceptación con bloques de hasta 16 tokens (15 borradores por ronda), a diferencia de los drafters de difusión por bloques no causales.

El drafter consume hidden states del modelo objetivo Qwen3.8-27B en las capas 1, 16, 31, 46 y 61 y los fusiona (5 × 5120 → 5120) mediante fc.weight en HQ4_G32_M5 más hidden_norm. Incorpora además un puente de código de prefijo seleccionado (codebook BF16 de 248.320 × 1.024 con rank 512 y recurrencia con puerta) y una cola de refinamiento serie de segunda pasada con topK = 16 y first_exact = 4, ejecutada íntegramente en GPU mediante kernels Metal específicos. La verificación en el objetivo admite B entre 2 y 16 y D entre 1 y 15, con despachos HQ4/AQ4 emparejados por filas y rollback Gated-DeltaNet de 16 filas (QWGDNReplayCheckpoint) que garantiza paridad codiciosa bit a bit.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La model card solo documenta el proceso de cuantización y el rendimiento en inferencia.

## Capacidades

- Generación de borradores de tokens para decodificación especulativa sobre Qwen3.8-27B: propone bloques de 2 a 16 tokens que el modelo objetivo verifica en paralelo.
- Aceleración de decodificación con paridad codiciosa bit a bit (identidad SHA-256 del flujo de tokens) respecto a la decodificación serie del objetivo.
- Aceptación sostenida en horizontes largos: 12,70 tokens aceptados por ronda con B = 16 (83,3 % de aceptación) y 7,47 tokens por ronda con B = 8 (92,4 %).
- Fusión de representaciones internas del modelo objetivo en cinco capas, lo que permite al drafter condicionarse sobre el contexto real de la petición.
- Refinamiento serie exacto en GPU mediante tabla de puntuaciones topK = 16.
- Soporte de decodificación con KV cache cuantizada en q4 en el runtime Qwegn.
- No soporta tool calling, agentes, visión, audio ni modo thinking por sí mismo: esas capacidades dependen del modelo objetivo Qwen3.8-27B.
- Capacidades multilingües: no disponibles en la información del drafter; heredadas en la práctica del modelo objetivo, sin datos publicados.

## Casos de uso

- Aceleración de inferencia local de Qwen3.8-27B en Mac: emparejar este drafter con qwegnai/Qwen3.8-27B-QWP_4 en el runtime Qwegn permite pasar de 32,1–32,9 tok/s en serie a 100,5 tok/s de media geométrica, lo que hace viable la generación interactiva en un M5 Max sin GPU dedicada.
- Servicio de streaming de baja latencia: con B = 8 y --mtp-drafts 7 el conjunto alcanza 144,1 tok/s en modo servidor, adecuado para endpoints de chat con TTFT en caché caliente de 7 a 29,3 ms.
- Generación de código en estación de trabajo: el perfil medido para código algorítmico es de 93,9 tok/s (2,86× serie) con B = 6, útil para asistentes de programación locales que requieren respuestas largas y rápidas.
- Redacción técnica de documentos largos: el perfil de prosa técnica rinde 83,3 tok/s (2,54×) con B = 6, suficiente para pipelines de resumen y reescritura por lotes sobre ventanas de contexto amplias del objetivo.
- Evaluación comparativa de decodificación especulativa: al publicar perfiles A/B intercalados con τ y tasas de aceptación por tamaño de bloque, sirve como referencia reproducible para investigar drafters block-causal frente a alternativas de difusión.
- Despliegue en hardware de consumo de gama alta: con 1,56 GiB de pesos, el drafter deja la mayor parte de la memoria unificada disponible para el modelo objetivo de 27B, permitiendo configuraciones de 64 GB o 128 GB en Apple Silicon.
- Investigación sobre verificación especulativa exacta: los kernels de rollback Gated-DeltaNet y la paridad SHA-256 permiten estudiar los límites de aceptación sin degradación de la distribución de salida.

## Benchmarks y rendimiento

Mediciones del autor sobre Apple M5 Max (Mac17,6, 128 GB de memoria unificada, GPU de 40 núcleos, 585 GB/s), macOS 26+, llmprobe v0.6.16–v0.6.17, --kv-mode q4 --temperature 0, con qwegnai/Qwen3.8-27B-QWP_4 como objetivo.

| Metrica | Resultado |
|---|---|
| Decodificación serie del objetivo (referencia) | 32,1–32,9 tok/s |
| Decodificación especulativa, pico (B = 8–16) | 148,0 tok/s (144,1 tok/s en servidor; 134,5 tok/s con B = 8 en v0.14; 4,19× serie; τ = 7,47 tok/ronda; 92,4 % de aceptación) |
| Decodificación especulativa, por defecto (B = 6, --mtp-drafts 5, media geométrica de 3 cargas) | 100,5 tok/s (3,09× serie) |
| Código algorítmico / prosa técnica (B = 6) | 93,9 tok/s (2,86×) / 83,3 tok/s (2,54×) |
| Horizonte máximo de bloque (B = 16, --mtp-drafts 15) | 118,5 tok/s (τ = 12,70 tok/ronda; 83,3 % de aceptación) |
| Prefill / TTFT en frío / TTFT con caché caliente | 1.043 tok/s a 4K (801 en servidor; 850–914 entre 10K y 64K) · 94 ms · 7–29,3 ms (2,23M–2,33M tok/s a 65,5K) |
| Razonamiento básico / evaluación de código | 8/10 (80 %) · 9/10 en Code-10 |
| Paridad codiciosa frente al objetivo serie (B = 6–16) | 100 % bit a bit (identidad SHA-256 del flujo de tokens) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada para el drafter: 1,56 GiB de pesos en HQ4_G32_M5 más BF16; el consumo real añade la KV cache del drafter (ventana de 8192 tokens, GQA 8KV) y los búferes de verificación del objetivo.
- El modelo objetivo Qwen3.8-27B-QWP_4 debe residir simultáneamente en memoria; el autor valida la configuración en un equipo con 128 GB de memoria unificada, por lo que se recomienda al menos 64 GB para combinaciones con contexto reducido.
- GPU validadas: Apple M5 Max (40 núcleos, 585 GB/s). No hay datos publicados para M1, M2, M3, M4 ni para GPUs NVIDIA o AMD.
- No cabe en GPUs de consumo NVIDIA ni en Apple Silicon de gama baja: el requisito es del conjunto objetivo + drafter, no del drafter aislado.
- Opciones de despliegue: exclusivamente el runtime Qwegn (Swift + Metal 4), disponible en github.com/qwegnai/qwegn. No es compatible con vLLM, llama.cpp, Ollama, TGI ni MLX.
- Latencia y throughput estimados: 100,5 tok/s de media geométrica con B = 6 (3,09× serie), hasta 148,0 tok/s en pico con B = 8–16; TTFT en frío de 94 ms y en caché caliente de 7 a 29,3 ms; prefill de 1.043 tok/s a 4K.
- Los resultados varían con el dominio del prompt, el tamaño de bloque y la temperatura del equipo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-DSpine-b16-hq4g32 (este) | 2,03 B (drafter) | 8192 (ventana deslizante) | Decodificación especulativa block-causal DSpine | Apache 2.0 | QWP1, solo Qwegn |
| tencent/Qwen3.8-27B-DSpine-b16 (base) | 2,03 B (drafter) | 8192 (ventana deslizante) | Igual, pesos sin cuantizar del autor original | Apache 2.0 | Pesos originales de Tencent |
| qwegnai/Qwen3.8-27B-QWP_4 (objetivo) | 27 B (aproximado, no confirmado) | Hasta 1M según perfiles LSA publicados | Modelo generativo objetivo con LSA | Apache 2.0 | QWP1, solo Qwegn |
| Drafters especulativos estándar de la familia Qwen | no disponible | no disponible | Borradores de una capa o EAGLE-like | no disponible | Safetensors / GGUF en el ecosistema habitual |

La comparación con drafters de otros ecosistemas no puede cuantificarse: no hay datos publicados en la información disponible sobre parámetros, contexto ni tasas de aceptación de alternativas equivalentes.

## Limitaciones y advertencias

- No es un modelo utilizable de forma autónoma: requiere el modelo objetivo Qwen3.8-27B y el runtime Qwegn con soporte de su contenedor QWP1. Fuera de ese stack no carga.
- Dependencia de un único runtime propietario y de una única plataforma validada (Apple Silicon con Metal 4); no hay soporte documentado para CUDA, ROCm ni CPU.
- La ventana del drafter es de 8192 tokens; en prompts que excedan ese horizonte, el comportamiento de aceptación no está documentado y podría degradarse.
- La licencia Apache 2.0 permite uso comercial, pero la viabilidad práctica está condicionada por la licencia y disponibilidad del modelo objetivo y del runtime.
- Los benchmarks provienen del propio autor, con una sola configuración de hardware y sin evaluación independiente; no deben extrapolarse a otros equipos.
- El rendimiento depende de la temperatura del equipo y del dominio del prompt: la diferencia entre código algorítmico (93,9 tok/s) y prosa técnica (83,3 tok/s) es apreciable.
- No hay información publicada sobre sesgos, tasas de alucinación ni cobertura idiomática del drafter; al heredar las salidas del objetivo, cualquier sesgo del objetivo se mantiene, y la paridad bit a bit garantiza que la aceleración no altera la distribución codiciosa, pero no corrige sesgos.
- El repositorio tiene 38 descargas y 0 likes en el momento de la ficha, con un tamaño de 1,7 GB; la madurez y el soporte de la comunidad son mínimos.
- El identificador del paper (arXiv:2609.36173) y las fechas de creación del repositorio (noviembre de 2026) deben tratarse con cautela: no se ha verificado su existencia de forma independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qwegnai/Qwen3.8-27B-DSpine-b16-hq4g32
- Modelo base: https://huggingface.co/tencent/Qwen3.8-27B-DSpine-b16
- Modelo objetivo recomendado: https://huggingface.co/qwegnai/Qwen3.8-27B-QWP_4
- Motor de inferencia Qwegn: https://github.com/qwegnai/qwegn
- Paper DSpine: https://arxiv.org/abs/2609.36173
