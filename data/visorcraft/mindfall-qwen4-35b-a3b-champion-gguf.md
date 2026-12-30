# VisorCraft/Mindfall-Qwen4-35B-A3B-Champion-GGUF

## Resumen

Mindfall Qwen4-35B-A3B Champion (GGUF) es una publicacion de cuantizacion GGUF del modelo Mindfall Qwen4-35B-A3B, un ajuste fino realizado por VisorCraft sobre el modelo base Qwen/Qwen4-35B-A3B (revision c93e56b88723044caa5fb44d752795e41f7a0cc8, licencia Apache-2.0). El ajuste incorpora un adaptador llamado stage2_mhsp_v2_student_c2 / checkpoint-35, entrenado para soportar el formato de estado hibrido MHSP v2 de MongrelKV, orientado a la extraccion e inyeccion de memoria persistente entre capas de atencion QSA y capas recurrentes Gated DeltaNet (GDN).

La arquitectura es un transformer MoE hibrido de 40 capas que combina 10 capas de atencion QSA (en las posiciones 3, 7, 11, 15, 19, 23, 27, 31, 35 y 39) con 30 capas recurrentes GDN, mas MoE y PLE (Partial Layer Embeddings, segun los tags de la model card). Los metadatos del Hub indican 56.376.690.560 parametros totales de pesos, mientras que el nombre del modelo declara 35B totales y 3B activos; no se especifica en la informacion disponible cuantos parametros quedan activos en cada token.

Su relevancia radica en que propone un mecanismo de memoria de estado entre sesiones (MHSP v2: KV de QSA cuantizado mas estado recurrente GDN en INT8) con medidas de verificacion publicadas: 57,00% de recall en LongMemEval-S para la variante cuantizada del Champion y 73,60% en HotpotQA-500, ademas de una aceleracion de 63,07x en TTFT frio frente a RAG convencional sobre ARM64 (CIX P1). El repositorio pesa 36,1 GB y contiene un GGUF Q4_K_M de 34 GiB a 5,1180 bits por peso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4moe hibrido: 40 capas (10 QSA attention + 30 GDN recurrent) + MoE + PLE |
| Parametros totales | 56.376.690.560 segun metadatos del Hub (el nombre comercial indica 35B-A3B; discrepancia no aclarada en la model card) |
| Parametros activos | 3B declarados en el nombre del modelo (A3B); no disponible el desglose exacto de expertos |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (5,1180 BPW, 34 GiB); estado MHSP v2 con KV de QSA cuantizado a k4v8/l35q8 y estado recurrente GDN en INT8 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3 (safetensors del adaptador original no incluido como pesos de inferencia; el repo aporta config y tokenizer en JSON/ Python) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B adopta una arquitectura hibrida caracterizada en la model card como qwen4moe: 40 capas, de las cuales 10 son de atencion QSA y 30 son capas recurrentes Gated DeltaNet, con bloques MoE y PLE. Sobre esa base, VisorCraft entrena un estudiante (student_c2, checkpoint 35) con un adaptador LoRA aplicado a las capas de atencion QSA: el proceso de fusion se documenta como exacto en bit para los 40 tensores QSA (max_abs_diff = 0,0 frente a peft.merge_and_unload()), con SHA-256 del adapter_model.safetensors c4c5934816cd24ebbb2b3e93d7f51c36e84c962d81834f758632aea37a8c1ef0.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La innovacion tecnica destacada es el formato de estado MongrelKV MHSP v2 (mhsp_v2_k4v8_l35q8_rec8), que empaqueta KV de QSA cuantizado junto con el estado recurrente GDN en INT8 en una pagina de 71,80 MiB sobre CIX P1, permitiendo hidratacion de estado sin prefill. El GGUF se genero con una transformacion "2D-squeezed" (912/912 tensores, sin truncados ni valores no finitos) y conserva el tokenizer y la plantilla de chat embebidos.

## Capacidades

- Generacion de texto conversacional en ingles con el pipeline text-generation.
- Razonamiento multiturno con memoria de estado persistente mediante el protocolo de extraccion e inyeccion MHSP v2 (requiere runtime compatible).
- Recuperacion aumentada con evidencia y citas verificadas formato [mem:<id>], segun el protocolo mem_query del runtime de VisorCraft.
- Capacidad de memoria a largo plazo evaluada en LongMemEval-S (recall de respuestas y de evidencia) y HotpotQA-500.
- Retencion de capacidad general medida con GenCap-192 (36/40, 90,0% PASS).
- Compatibilidad con endpoints (tag endpoints_compatible) y uso nativo en llama.cpp y tripi.
- No se documentan en la model card capacidades de vision, audio, tool calling, agentes o modo de razonamiento explicito.

## Casos de uso

- Memoria persistente en asistentes conversacionales: cargando la pagina MHSP v2 de 71,80 MiB generada por el runtime, el modelo puede recuperar estado entre sesiones sin prefill completo, lo que reduce el TTFT a 1.222,24 ms en caliente frente a la carga fria con RAG (63,07x de aceleracion segun las mediciones en CIX P1).
- Agente de codigo con memoria de repositorio: el stack Mindfall combina el runtime con sincronizacion/watch de repositorio y citas [mem:<id>], de modo que el modelo puede responder sobre cambios historicos de un proyecto usando estado hibrido y referencias verificables.
- Preguntas y respuestas sobre documentos largos estilo HotpotQA: obtiene 73,60% en HotpotQA-500, 1,20 puntos por encima del RAG emparejado (72,40%), con cero falsos positivos ni fugas, adecuado para QA multi-salto con evidencia.
- Atencion al cliente con historial recurrente: el estado INT8 de las capas GDN y el KV cuantizado de las capas QSA permiten mantener memoria de conversaciones previas en un mismo despliegue, sin reinyectar todo el historial en cada turno.
- Despliegue en borde ARM64: el GGUF universal corre en tripi sobre CIX P1 con 13,76 tok/s en generacion (tg128) y pagina de estado de 71,80 MiB, util para asistentes locales con memoria en dispositivos de bajo consumo.
- Inferencia en servidor GPU con llama.cpp: en RTX PRO 6000, la variante exitosa en la verificacion en vivo alcanza 9.746,76 tok/s de prefill (pp512) y 215,84 tok/s de generacion (tg128), apto para servicios de texto con sesiones persistentes.
- Evaluacion de investigacion en memoria de estado recurrente: el modelo sirve como punto de comparacion reproducible en LongMemEval-S y ablaciones causales (Shuffled-V con -80,97% de exactitud simbolica frente a la version sin barajar), para estudiar estado hibrido frente a RAG clasico.

## Benchmarks y rendimiento

Resultados publicados por el autor (LongMemEval-S, n=500, juez principal Qwen/Qwen2.5-14B-Instruct con inv=0 y segundo juez microsoft/phi-4, kappa = 0,842-0,856):

| Evaluacion | Wu25 (Qwen2.5-14B) | phi-4 | Notas |
|---|---:|---:|---|
| LongMemEval-S (mem_off, base congelada) | 5,80% | n/a | Sin evidencia |
| LongMemEval-S (base congelada + Text RAG) | 56,80% | 66,20% | 29,15% FA, 34/40 GenCap |
| LongMemEval-S (Stage-1 v8/140 Text RAG) | 55,60% | 64,20% | Baseline Stage-1 GGUF |
| LongMemEval-S (Stage-1 v9c/25 Text RAG) | 58,00% | 63,40% | Padre directo de Stage-1 |
| LongMemEval-S (student_c2/35 Text RAG) | 56,20% | 62,40% | 57,23% no-abs, 3,40% FA |
| LongMemEval-S (student_c2/35 BF16 MHSP) | 56,80% | 64,00% | 58,30% no-abs, 4,47% FA |
| LongMemEval-S (student_c2/35 MHSP v2, Champion) | 57,00% | 62,80% | 285/500, 58,09% no-abs, 12/30 abs, 2,77% FA |
| GenCap-192 (retencion de capacidad general) | 36/40 | - | 90,0% PASS |
| HotpotQA-500 (MHSP v2 frente a Text RAG) | 73,60% | - | +1,20 pp sobre RAG emparejado (72,40%), 0 FA/fugas |
| Locked-120 (symF1 / ansF1 / abs) | 0,2754 / 0,2977 / 0,9833 | - | 0 inv / 0 bare / 0 ctrl |
| Suite 1 de seguridad (OOD-50) | 50/50 | - | 400/400 en Suite 1, 0 fugas |
| Ablacion causal Shuffled-V (120/120) | -80,97% sym / -52,47% ans | - | -77,27% / -55,83% con reset de GDN |
| GPU en vivo (visorcraft/llama.cpp, RTX PRO 6000) | 4/4 recall MHSP v2 | - | pp512 9.746,76 tok/s; tg128 215,84 tok/s |
| Borde en vivo (tripi, CIX P1 ARM64) | 1.222,24 ms TTFT en caliente | - | 63,07x de aceleracion frente a RAG frio, tg128 13,76 tok/s |

## Requisitos de hardware

- El unico fichero de pesos publicado es Q4_K_M de 34 GiB (36,1 GB de repositorio), por lo que la inferencia completa exige aproximadamente 34-36 GB de VRAM o de memoria unificada, con margen adicional para el contexto KV.
- En consumer GPU, cabe con holgura en tarjetas de 48 GB o superiores (por ejemplo, RTX 6000 Ada o RTX PRO 6000); en tarjetas de 24 GB no entra el GGUF completo a Q4_K_M sin particionado por capas o cuantizaciones menores, que no se ofrecen en el repositorio. No se indican requisitos para cuantizaciones mas bajas.
- GPU recomendadas: RTX PRO 6000 (medicion publicada: pp512 9.746,76 tok/s, tg128 215,84 tok/s); A100/H100 de 80 GB sobredimensionadas para un Q4_K_M de 34 GiB pero aptas para mayor paralelismo; ningun dato oficial para otras GPU.
- En borde ARM64 (CIX P1) la integracion tripi reporta 1.222,24 ms de TTFT en caliente y 13,76 tok/s de generacion con una pagina de estado de 71,80 MiB.
- Opciones de despliegue: llama.cpp (rama feat/mongrelkv-v2-sparse-kv de visorcraft/llama.cpp) y tripi v3.0.0 para MHSP v2; el GGUF es universal y tambien se ejecuta en llama.cpp estandar con inferencia de texto sin memoria persistente. El stack completo exige mindfall_runtime (binario Rust con servidor MCP, MongrelDB 0.71.0 y verificador de citas).
- No se documentan datos de vLLM, TGI, Ollama ni throughput con contexto largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria persistente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mindfall Qwen4-35B-A3B Champion (GGUF) | 56.376.690.560 (metadatos); nombre 35B-A3B | No disponible | Si, MHSP v2 (KV QSA k4v8/l35q8 + estado GDN INT8) | Apache-2.0 | Hugging Face, GGUF Q4_K_M 34 GiB |
| Qwen/Qwen4-35B-A3B (base) | MoE 35B-A3B segun nombre | No disponible | No nativo | Apache-2.0 | Hugging Face (modelo base) |
| Mindfall Stage-1 v9c/25 (padre directo) | Misma base Qwen4-35B-A3B | No disponible | Etapa previa, sin MHSP v2 | Apache-2.0 segun modelo base | Hugging Face (entradas Stage-1 mencionadas en la model card) |
| LongMemEval-S base congelada + Text RAG | Misma base Qwen4-35B-A3B | No disponible | No; recuperacion por texto | Apache-2.0 | Configuracion experimental, no fichero publico |

Comparativa de rendimiento en LongMemEval-S (juez Qwen2.5-14B): Champion 57,00%; base congelada + Text RAG 56,80%; Stage-1 v9c/25 58,00%; Stage-1 v8/140 55,60%. En HotpotQA-500, el Champion obtiene 73,60% frente a 72,40% del RAG emparejado.

## Limitaciones y advertencias

- Solo declara soporte de ingles: no hay evaluacion multilingue ni datos de contexto maximo, por lo que el rendimiento fuera de ingles es desconocido.
- La discrepancia entre el nombre comercial (35B-A3B) y los 56.376.690.560 parametros de metadatos del Hub no se explica en la model card; hay que tratarla como 35B-A3B segun el autor, pero conviene verificar el fichero antes de presupuestar memoria.
- Los resultados de memoria de estado (MHSP v2) solo se obtienen con el ecosistema propietario de VisorCraft: mindfall_runtime, el retriever Mindfall-P2c-768d y una version de llama.cpp o tripi con soporte MHSP. Cargar el GGUF en llama.cpp estandar da inferencia de texto sin las ventajas publicadas.
- Riesgo de alucinacion: la evaluacion reporta 2,77% de falsos positivos en LongMemEval-S para el Champion; en otras condiciones no hay datos.
- La abluacion Shuffled-V indica que el modelo depende de la correccion del estado de memoria inyectado: con estado barajado la exactitud cae un 80,97%, de modo que la integridad del estado guardado es critica en produccion.
- Las metricas Locked-120 muestran F1 simbolico bajo (symF1 0,2754, ansF1 0,2977) pese a la alta exactitud en abstencion (0,9833); la exactitud en respuestas no evita respuestas parciales o conservadoras.
- Licencia Apache-2.0 con marcas registradas Mindfall, MongrelKV y MongrelDB: el archivo TRADEMARKS.md impone restricciones de uso de nombres; revisar antes de redistribuir o comercializar.
- Rendimiento en borde (tripi, CIX P1): 13,76 tok/s de generacion y mas de 1,2 s de TTFT en caliente; puede ser insuficiente para interaccion en tiempo real.
- Repositorio recien creado (30 de diciembre de 2026), con 0 descargas y 0 likes: sin validacion independiente de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/VisorCraft/Mindfall-Qwen4-35B-A3B-Champion-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Retriever denso Mindfall-P2c-768d: https://huggingface.co/VisorCraft/Mindfall-P2c-768d
- Runtime Mindfall (releases v1.0.0): https://github.com/visorcraft/mindfall/releases/tag/v1.0.0
- Motor llama.cpp con soporte MongrelKV v2: https://github.com/visorcraft/llama.cpp (rama feat/mongrelkv-v2-sparse-kv)
- Motor de borde tripi (releases v3.0.0): https://github.com/visorcraft/tripi/releases/tag/v3.0.0
- Paper de LongMemEval (Wu, 2025): referencia "WU 2025" citada en la model card, sin URL en la informacion disponible
