# viai957/proofforge-goedel8b-sft-lora-e2e-smoke

## Resumen

ProofForge e2e smoke es un adaptador LoRA de PEFT sobre el modelo base Goedel-LM/Goedel-Prover-V2-8B, un modelo de demostración de teoremas en Lean 4. Lo desarrolla el usuario viai957 como artefacto de validación de la pipeline ProofForge, no como modelo de producción. El adaptador se entrenó mediante SFT con rejection sampling: el modelo base generó sus propias demostraciones, un verificador Lean 4 congelado aceptó las válidas y se aplicó entropía cruzada únicamente sobre los tokens de la demostración.

El adaptador tiene 174.587.904 parámetros almacenados en fp32, con rango 64 y alpha 128, aplicado sobre los módulos de atención y FFN de las 36 capas del transformer Qwen3 subyacente. El entrenamiento se ejecutó el 26 de octubre de 2026 sobre 4 GPU NVIDIA L4 durante 80 pasos de optimizador, con un total de 656.910 tokens supervisados procedentes de 320 demostraciones verificadas de 234 problemas.

La relevancia de esta ficha es fundamentalmente metodológica: documenta un caso de pipeline de auto-destilación con verificación formal y sirve como referencia de los controles de calidad (paridad de merge, decontaminación, atestación de prompts) que un flujo de entrenamiento de demostradores automáticos debe incorporar. El autor advierte explícitamente de que no se ejecutó ningún benchmark sobre el adaptador y de que el test de paridad de merge falló, por lo que debe usarse sin fusionar sobre la revisión fijada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3 (36 capas, hidden 4096, FFN 12288, 32 cabezas de consulta y 8 de clave/valor, head dim 128, QK-norm, embeddings no atados) |
| Parámetros totales | 174.587.904 (adaptador); modelo base de 8B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Qwen3 subyacente soporta contexto largo, pero no se especifica la cifra) |
| Tipos de cuantización | No disponible; el adaptador se publica en fp32 y el base se entrena en bf16 congelado |
| Idiomas soportados | Inglés (declarado en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT, 504 tensores) |

## Arquitectura y entrenamiento

El adaptador sigue la formulación estándar de LoRA: cada capa lineal adaptada calcula h = W₀x + (α/r)·B·A·x, con A de dimensión 64×d_in y B de d_out×64. B se inicializa a cero (comportamiento por defecto de PEFT), de modo que el paso 0 reproduce exactamente el modelo base. Los módulos objetivo son q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj en las 36 capas del decoder, lo que da 252 módulos adaptados y 504 tensores. No se emplean DoRA ni rsLoRA, y el dropout es 0,0.

El entrenamiento consistió en una época de SFT con rejection sampling sobre 320 filas (234 problemas distintos), todas con finish_reason=stop. Los datos proceden de Goedel-Pset-v1 (MIT, con problemas informales de NuminaMath, Apache-2.0), y las demostraciones fueron generadas por el propio modelo base con 8 muestras por problema y un tope de 16.384 tokens, verificadas por un kernel Lean 4 congelado (hash f1dd9e78…, política pf_strict, timeout train180). Se aplicó una compuerta de decontaminación contra miniF2F-test (244), miniF2F-valid (226) y MOBench (135) sin rechazos. La configuración fue: 80 pasos de optimizador, batch global de 4 filas, LR 2e-5 con warm-up y decaimiento coseno hasta 0, AdamW fusionado, base congelada en bf16 y FSDP2 sobre 4 GPU. El bucle de entrenamiento duró 1.243 s (aproximadamente 1,38 GPU-horas), con un pico de 20,55 GB en el cgroup del host. La pérdida se calculó con entropía cruzada chunked en fp32 sobre la cabeza lm_head.

## Capacidades

- Generación de demostraciones formales en Lean 4, heredada del modelo base Goedel-Prover-V2-8B.
- Razonamiento matemático y verificación formal de teoremas, orientada a problemas de competición.
- Generación de texto en inglés.
- Auto-destilación: el adaptador captura el estilo y las estrategias de demostración que el propio modelo base produjo y que el verificador aceptó.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.
- No se documenta un modo de razonamiento explícito ni etiquetas think en la model card.

## Casos de uso

- Validación de pipelines de entrenamiento: el adaptador sirve como artefacto de smoke test para comprobar que un flujo de SFT con LoRA, FSDP2 y exportación funciona de extremo a extremo antes de escalar a entrenamientos reales.
- Investigación en auto-destilación con verificación formal: permite reproducir el esquema de rejection sampling donde el modelo genera, el verificador filtra y el SFT se aplica solo sobre tokens aceptados.
- Estudio de controles de calidad en modelos de demostración: documenta métricas de atestación de prompts (7.803 filas, 0 desajustes) y de decontaminación que pueden reutilizarse como plantilla.
- Referencia para auditoría de paridad de merge: el fallo del test T5 (diferencia máxima de logits de 9,37 frente a un límite de 0,05) es un caso práctico para diseñar compuertas de release que obliguen a publicar adaptadores sin fusionar.
- Base para experimentos de continuación: el propio autor lo usa como punto de partida de etapas posteriores (DPO con 69 pares y 20 pasos, y RLVR con CISPO en 2 iteraciones).
- Docencia y divulgación: ejemplo concreto de cómo se estructura un manifiesto de entrenamiento con hashes de verificador, datasets fijados y configuración reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se ejecutó ningún benchmark sobre el adaptador. Las únicas mediciones son comprobaciones de pipeline:

| Comprobación | Resultado |
|---|---|
| Tensores movidos | 504/504 |
| Pesos del base sin cambios | Correcto |
| Paridad de merge (T5) | Fallo: diferencia máxima absoluta de logits 9,37 frente a límite 0,05; acuerdo de token greedy 99,457% frente a 99,5% |
| Atestación de prompts | 7.803 filas, 0 desajustes |
| Decontaminación (miniF2F-test, miniF2F-valid, MOBench) | 0 rechazos |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el adaptador en fp32 ocupa aproximadamente 0,7 GB (tamaño del repo) y debe sumarse al modelo base de 8B en bf16 (unos 16 GB) o cuantizado.
- GPU recomendadas: el entrenamiento se realizó en 4× NVIDIA L4 (PCIe), lo que sugiere que la inferencia cabe en GPU de gama media con suficiente VRAM para el base.
- GPU de consumo: no se especifica; un base de 8B en bf16 requiere alrededor de 16 GB, por lo que encajaría en tarjetas con 16 GB o más, aunque el adaptador debe aplicarse sin fusionar y sobre la revisión fijada.
- Opciones de despliegue: PEFT sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ProofForge e2e smoke (este) | 174,6 M (adaptador) + 8B base | No disponible | Apache-2.0 | Hugging Face, 14 descargas | Smoke test sin benchmarks; merge parity fallido |
| Goedel-Prover-V2-8B (base) | 8B | No disponible | Apache-2.0 | Hugging Face | Modelo de demostración Lean 4 sobre el que se aplica el adaptador |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se proporcionan datos de otros demostradores comparables en la información disponible |

## Limitaciones y advertencias

- Artefacto de validación de pipeline: el autor lo describe como smoke test y advierte de que no está pensado para usarse como demostrador.
- Sin benchmarks: no hay mediciones de calidad sobre el adaptador; las únicas métricas son comprobaciones de pipeline.
- Fallo de paridad de merge: la exportación fusionada en bf16 no reproduce el comportamiento del adaptador sin fusionar (diferencia máxima de logits de 9,37 frente al límite de 0,05). Debe usarse sin fusionar y sobre la revisión exacta del base (dfd02e62…).
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: inherente a la generación de demostraciones; el propio flujo depende de un verificador externo para filtrar, por lo que el adaptador por sí solo no garantiza corrección formal.
- Limitaciones de idioma: solo inglés declarado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el artefacto no está validado para producción.
- Estado superado: el autor indica que está reemplazado por ejecuciones posteriores de ProofForge y de expert iteration.
- Volumen de datos muy reducido: 320 filas y 234 problemas, insuficiente para generalización fuera del conjunto de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/viai957/proofforge-goedel8b-sft-lora-e2e-smoke
- Modelo base: https://huggingface.co/Goedel-LM/Goedel-Prover-V2-8B
- Dataset de problemas: https://huggingface.co/datasets/Goedel-LM/Goedel-Pset-v1
- Dataset de generaciones atestadas: https://huggingface.co/datasets/viai957/proofforge-goedel8b-e2e-attested-generations
- Mirror de datos: https://huggingface.co/datasets/viai957/lean-prover-data
- Paper de referencia: https://arxiv.org/abs/2508.03613
