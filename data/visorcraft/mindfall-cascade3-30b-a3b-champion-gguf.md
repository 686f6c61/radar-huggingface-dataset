# VisorCraft/Mindfall-Cascade3-30B-A3B-Champion-GGUF

## Resumen

Mindfall-Cascade3-30B-A3B-Champion es un fine-tuning cuantizado en formato GGUF del modelo `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, publicado por VisorCraft. El ajuste se orienta a la extracción e inyección de estado híbrido comprimido mediante el formato propietario MongrelKV CHSP (Compressed Hybrid State Page), que abarca tanto la caché KV de atención completa como el estado recurrente SSM y convolucional de las capas Mamba-2.

El modelo conserva la arquitectura `nemotron_h_moe` del base: 52 capas con 6 de atención completa, 23 recurrentes Mamba-2 y 23 MoE, sin codificación posicional (pure NoPE). El repositorio completo pesa 31.577.940.288 parámetros y la distribución distribuida es universal Q4_K_M con 6,2087 bits por peso.

El interés actual reside en su uso como memoria persistente para agentes y sistemas de recuperación: el autor reporta 48,00 % en LongMemEval-S frente al 35,80 % del base con Text RAG, y 66,8 % en HotpotQA-500, además de procesamiento medido en RTX PRO 6000 de 12.831,50 tok/s en prefill y 335,04 tok/s en generación. El aviso de responsabilidad es importante: parte del material es propiedad de VisorCraft y el andamiaje real de memoria requiere componentes adicionales del proyecto Mindfall.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h_moe: 52 capas (6 de atencion completa, 23 Mamba-2 recurrentes, 23 MoE), pure NoPE |
| Parametros totales | 31.577.940.288 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (6,2087 BPW, 23 GiB); cuantizacion CHSP propia: chsp_k8v4_l5k4v8 |
| Idiomas soportados | en |
| Licencia | openmdw-1.1 (etiquetada como other en el Hub) |
| Formato de pesos | GGUF v3 (tokenizer y chat template embebidos); universal 2D-squeezed, 401/401 tensores, 0 truncados, 0 no finitos |

## Arquitectura y entrenamiento

El modelo base emplea un diseño híbrido `nemotron_h_moe` de 52 capas: 6 capas de atención completa (índices 5, 12, 19, 26, 33 y 42), 23 capas recurrentes Mamba-2 y 23 capas MoE, sin RoPE ni otras codificaciones posicionales (pure NoPE). Sobre ese base se ha fusionado el adaptador `stage1_text_teacher_v44bal7_v9 / adapter_final` en el paso 225, con 47 de 47 tensores LoRA fusionados de forma idéntica a `peft.merge_and_unload()`. No hay cifras públicas de tokens de entrenamiento ni de composición del dataset, y no consta uso de RLHF o DPO.

La innovación específica del repositorio es el formato de estado MongrelKV CHSP v1/v2 (`chsp_k8v4_l5k4v8`), que almacena de forma cuantizada tanto la KV de atención como el estado recurrente convolucional y SSM de Mamba-2, permitiendo rehidratación de memoria sin reprocesar el prefijo. El GGUF se exportó con un paso de contracción 2D de payload intacto bit a bit y verificación en GPU (`chsp_live_verify.json`). Adicionalmente se verificó integridad de checksum y se documentan manifiestos de fusión y exportación en el repositorio.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat embebida.
- Extracción e inyección de estado híbrido comprimido (CHSP) sobre capas de atención completa y Mamba-2.
- Recuerdo en memoria de sesiones largas, con citas verificadas del tipo `[mem:<id>]` en la pila Mindfall.
- Capacidad general retenida (GenCap-128: 37/40, 92,5 % PASS).
- Razonamiento multi-salto en preguntas (HotpotQA-500 con CHSP).
- Operación nativa en `llama.cpp` (GPU y CPU) y en motor `tripi` para ARM64.
- Compatible con endpoints (`endpoints_compatible`) y con el protocolo `<mem_query>` del runtime.
- No se documentan capacidades de visión, audio, tool calling ni razonamiento agéntico en la información disponible.

## Casos de uso

- Memoria persistente de agente conversacional: el modelo se empaqueta con CHSP para guardar el estado de sesiones previas y rehidratar sin reprocesar prefijos, reduciendo el coste de turnos largos en atención al cliente.
- Recuperación sobre repositorios de código con citas: combinado con `mindfall_runtime` y el retriever denso Mindfall-P2c-768d, responde preguntas sobre un repo indexado citando `[mem:<id>]` verificables.
- Evaluación de sistemas RAG: su rendimiento en LongMemEval-S (48,00 %) permite usarlo como referencia controlada en A/B tests de memoria frente a Text RAG (35,80 %).
- Despliegue en servidores CPU o ARM64: al existir GGUF Q4_K_M y motor `tripi`, admite despliegues en ARM64 sin GPU, útil para entornos de borde con memoria acotada.
- Benchmarking de ingeniería de contexto en memoria: el modelo documenta resultados en Locked-120 (symF1 0,3243, ansF1 0,2908) y HotpotQA-500 (66,8 %) como banco comparativo reproducido.
- Preguntas multi-salto sobre corpus documental: HotpotQA-500 con CHSP alcanza 66,8 %, por encima del RAG emparejado (65,8 %), adecuado para asistentes técnicos con sesiones largas.
- Retroalimentación de memoria entre turnos en entornos de producción con GPU: en RTX PRO 6000 reporta dequant 38,8 ms e inyección 52,3 ms, viable para flujos que alternan recuperación y generación.

## Benchmarks y rendimiento

| Evaluacion | Juez Qwen2.5-14B | Juez phi-4 | Notas |
|---|---:|---:|---|
| LongMemEval-S `mem_off`, base congelado | 5,60 % | n/a | Sin evidencia |
| LongMemEval-S, base congelado + Text RAG | 35,80 % | 45,80 % | 50,00 % FA, 35/40 GenCap |
| LongMemEval-S, `v9` Text RAG emparejado | 48,60 % | 59,00 % | 243/500, 49,79 % no abs, 2,13 % FA |
| LongMemEval-S, `v9` CHSP `chsp_k8v4_l5k4v8` | 48,00 % | 57,60 % | 240/500, 49,36 % no abs, 2,55 % FA; +12,20 pp sobre base+Text RAG |
| GenCap-128 | 37/40 | — | 92,5 % PASS |
| HotpotQA-500, CHSP vs Text RAG | 66,8 % | — | +1,0 pp sobre RAG emparejado (65,8 %), 0,2 % FA |
| Locked-120 (symF1 / ansF1 / abs) | 0,3243 / 0,2908 / 0,9750 | — | Por encima del Text RAG (0,3102 / 0,2719 / 0,9750) |
| Live GPU (RTX PRO 6000) | 4/4 recall CHSP | — | pp512 12.831,50 tok/s, tg128 335,04 tok/s, dequant 38,8 ms, inyección 52,3 ms |

## Requisitos de hardware

- VRAM de inferencia: el archivo Q4_K_M pesa 23 GiB (6,2087 BPW); requiere holgura adicional de contexto y buffers, por lo que no cabe en GPUs de 24 GB sin cuantizaciones inferiores no publicadas.
- GPU recomendadas: RTX PRO 6000 con el fork `visorcraft/llama.cpp` como referencia medida; precisión del hardware base no disponible.
- Consumer GPU: no cabe en tarjetas de 16/24 GB a esta cuantización; no se han publicado variantes Q3/Q2 en la información disponible.
- Despliegue: `llama.cpp` (`visorcraft/llama.cpp`, rama `feat/mongrelkv-v2-sparse-kv`), `tripi` v3.0.0 (ARM64), `mindfall_runtime` (embebido de MongrelDB) y motores GGUF compatibles.
- Throughput medido: pp512 12.831,50 tok/s y tg128 335,04 tok/s en RTX PRO 6000; latencias CHSP de dequant 38,8 ms e inyección 52,3 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mindfall-Cascade3-30B-A3B Champion GGUF | 31.577.940.288 | no disponible | LongMemEval-S 48,00 %, HotpotQA-500 66,8 % | openmdw-1.1 | GGUF, repo VisorCraft |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (base) | no disponible | no disponible | LongMemEval-S Text RAG 35,80 % | licencia NVIDIA (no disponible detalle) | HF NVIDIA |
| Mindfall-P2c-768d (componente retriever) | no disponible | BERT 768d | no aplica | no disponible | HF VisorCraft |

## Limitaciones y advertencias

- Rendimiento limitado al inglés; no hay multilingüe documentado.
- Alto riesgo de alucinación en preguntas con respuesta ausente: FA 2,55 % en CHSP y 2,13 % en Text RAG; 8/30 `_abs` en LongMemEval-S.
- La rehidratación CHSP exige motores modificados (`visorcraft/llama.cpp` o `tripi`); `llama.cpp` convencional solo hace inferencia de texto estándar.
- Licencia openmdw-1.1 con marca comercial; revisar NOTICE, TRADEMARKS.md y términos de uso comercial antes de producción.
- Repositorio recién creado con 0 descargas y 0 likes; falta validación externa y réplicas independientes de los benchmarks.
- El formato de memoria MongrelKV CHSP es propietario y dependiente del ecosistema Mindfall, lo que puede limitar portabilidad a otros motores.
- No constan datos de sesgos ni de comportamiento fuera del alcance de la evaluación reportada.
