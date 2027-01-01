# Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5-Basalt

## Resumen
Qwen4-35B-A3B-Pi-Agent-v5-Basalt es un paquete de pesos en formato NVFP4 para GPUs NVIDIA Blackwell, empaquetado en un unico archivo `.basalt` por el autor Yanyun233 a partir de cinco checkpoints derivados de la familia Qwen4-35B-A3B. El modelo es una mezcla de expertos (MoE) multimodal (image-text-to-text) con un tronco de vision ViT de 27 bloques, adaptada especificamente para tareas de agente y codigo (edicion "Code & Agent").

La relevancia de esta ficha radica en que cubre una familia con tres variantes coexistentes: `v5.1-Standard` (orientada a codigo y agentes), `v5.0-Standard` (prioriza restricciones estrictas de formato y longitud tipo IFEval) y `v5.0-Uncensored` (0/228 rechazos duros segun la model card). El paquete integra ademas DFlash 2 y MTP (multi-token prediction) junto con la torre de vision en una sola copia, lo que simplifica el despliegue en memoria.

No se han publicado datos independientes de rendimiento del runtime Basalt NVFP4: los datos disponibles proceden de exportaciones GGUF construidas con los mismos pesos fusionados, por lo que deben tratarse como referencia indirecta.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (ViT de 27 bloques + torre de lenguaje), con DFlash 2, MTP y PLE |
| Parametros totales | 35B (segun el nombre del modelo; no se detalla la distribucion exacta) |
| Parametros activos | 3B (segun el nombre del modelo; no se detalla el numero de expertos) |
| Longitud de contexto | Hasta 262.144 tokens en el comando de arranque documentado para Blackwell |
| Tipos de cuantizacion | NVFP4 column-weighted en expertos enrutados; INT8 en capas densas y output head; FP8 en hyper-connections; IQ4_NL en PLE; tamanio del paquete 31,90 GiB |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (NVFP4, single-file); exportaciones alternativas en GGUF y MLX 4-bit |

## Arquitectura y entrenamiento
El modelo es un MoE multimodal de la familia Qwen4-35B-A3B, con un tronco de vision ViT de 27 bloques y capacidades de prediccion multi-token (MTP) y DFlash 2. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO en el modelo base.

El paquete `.basalt` se construye por fusion (merge, `relation: merge`) de cinco modelos: `ukisai/Swift-Qwen4-35B-A3B`, `Qwen/Qwen4-35B-A3B`, `jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA`, `AtomicChat/Qwen4-35B-A3B-Pi-LoRA` y `RadixArk/Qwen4-35B-A3B-Dflash2`. La cuantizacion se realiza con la herramienta `jesdga95/basalt` usando estadisticas de expertos derivadas de `v5_golden_10240.imatrix`. La verificacion incluye auditoria de layout/alineamiento/no solapamiento y comprobaciones numericas frente al checkpoint BF16 de origen (RMS relativa de 0,015627 en `head_i8[0:64]` y de 0,014051 en `dense_i8[blk.19.attn_output]`).

## Capacidades
- Generacion de texto y razonamiento en chino e ingles.
- Generacion de codigo y edicion de codigo en contextos de agente (edicion "Code & Agent Edition" en `v5.1-Standard`).
- Entrada multimodal image-text-to-text mediante torre ViT empaquetada en el mismo archivo.
- Uso como agente (Pi-Agent) y con adaptadores de harness (harness-adapter).
- Soporte predictivo multi-token (MTP) y decodificacion DFlash 2.
- Ejecucion en contexto largo; el comando de arranque documentado admite `--max-context 262144` con KV en INT8.
- Variante sin censura con 0/228 rechazos duros medidos en `v5.0-Uncensored`.
- Capacidades de tool calling no documentadas explicitamente en la informacion disponible.

## Casos de uso
- Edicion de codigo asistida en repositorios: `v5.1-Standard` esta orientada a tareas de codigo y agentes y la model card reporta Pi multi-turn coding 4/4 en `Q4_K_M`, lo que la hace adecuada para flujos de parcheo iterativos.
- Agentes de terminal/CI con instrucciones en `AGENTS.md`: la model card reporta `zhrag 24/24` con instrucciones `AGENTS.md`, indicando uso viable en entornos donde el agente sigue convenciones escritas del repositorio.
- Analisis de contexto largo (hasta 262.144 tokens con `--max-context 262144`): util para revisar repositorios completos o documentos extensos en una sola ventana.
- Preguntas y respuestas visuales: al incluir la torre ViT en el mismo paquete, el modelo puede procesar imagenes junto con texto (pipeline image-text-to-text).
- Evaluacion de agentes con function calling: la model card reporta BFCL v3 363 y When2Call 271 sobre la variante GGUF `v5.1-Standard`, lo que respalda su uso en pipelines de seleccion de herramientas.
- Asistentes de razonamiento de alto presupuesto de tokens: la model card cita GPQA-Diamond 170/198 (85,86%) con `Q6_K` y razonamiento extendido, aunque con 4 muestras truncadas sin presupuesto explicito de 65.536 tokens.
- Flujos sin restricciones editoriales: la variante `v5.0-Uncensored` esta pensada para entornos donde se requiere minimizar rechazos (0/228 hard refusals reportados).

## Benchmarks y rendimiento
Los datos disponibles provienen de exportaciones GGUF de los mismos pesos fusionados, no del runtime Basalt NVFP4 (no medido independientemente).

| Benchmark | v5.1-Standard (Q6_K) | v5.0-Standard (Q6_K) | v5.0-Uncensored (Q4_K_M) |
|---|---|---|---|
| LiveCodeBench v6 (sobre 175) | 89 | 93 | 89 |
| HumanEval+ (sobre 148) | 148 | no disponible | no disponible |
| BFCL v3 (sobre 363) | 363 | no disponible | no disponible |
| When2Call (sobre 271) | 271 | no disponible | no disponible |
| Decision128 | 128/128 | no disponible | no disponible |
| MMLU-Pro (sobre 228) | 228 | no disponible | no disponible |
| MATH-200 | 190/200 | no disponible | no disponible |
| IFEval (sobre 541) | 422 (78,00%) | 436 | no disponible |
| GPQA-Diamond (sobre 198) | 170 (85,86%) | 170 | 169 |
| Hard refusals | no disponible | no disponible | 0/228 |

Notas de la model card: `v5.1-Standard` mejora sobre `v5.0-Standard` en LiveCodeBench (+8), HumanEval+ (+5), BFCL v3 (+5), When2Call (+3) y MMLU-Pro (+4), pero cae 14 puntos en IFEval estricto (422/541 frente a 436/541). En `v5.1-Standard Q6_K` sin presupuesto explicito de 65.536 tokens de razonamiento se truncan 4/198 en GPQA-Diamond.

## Requisitos de hardware
- VRAM estimada para NVFP4: el archivo `.basalt` ocupa 31,90 GiB, por lo que la inferencia requiere al menos esa cantidad mas KV cache; con contexto 262.144 y KV INT8 el consumo adicional es significativo y no esta cuantificado en la informacion disponible.
- GPUs NVFP4: NVIDIA Blackwell, dado que NVFP4 es una cuantizacion nativa de esa arquitectura.
- GPUs recomendadas: modelos Blackwell de centros de datos; en consumer Blackwell (serie RTX 50) la entrada en VRAM de 31,90 GiB mas KV exige tarjetas de 48 GB o mayores; no se confirma compatibilidad con consumer GPU.
- Alternativas para hardware no Blackwell: los formatos GGUF (`v5-Mixed-GGUF`, con cinco niveles `v5.1-Standard` y diez niveles `v5.0` mas `mmproj`) y MLX 4-bit para Apple Silicon.
- Comando de arranque documentado: `basalt serve Qwen4-35B-A3B-Pi-Agent-v5.1-Standard-NVFP4.basalt --kv int8 --max-context 262144 --ple-io direct --vision dynamic`.
- Latencia y throughput: no disponible; la model card indica explicitamente que los benchmarks del runtime Basalt NVFP4 no se han medido por falta de hardware Blackwell en el ciclo de release.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Formatos |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pi-Agent-v5-Basalt | 35B totales, 3B activos (MoE) | hasta 262.144 tokens en configuración documentada | GGUF de referencia: LCB v6 89, GPQA-D 85,86%, IFEval 78% (v5.1) | Apache 2.0 | `.basalt`, GGUF, MLX 4-bit |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos (MoE) | no disponible | no disponible | no disponible en esta ficha | no disponible en esta ficha |
| v5.0-Standard (misma familia) | 35B totales, 3B activos (MoE) | no disponible | LCB v6 93, GPQA-D 170/198, IFEval 436/541 | Apache 2.0 | `.basalt`, GGUF, MLX 4-bit |
| v5.0-Uncensored (misma familia) | 35B totales, 3B activos (MoE) | no disponible | LCB v6 89, GPQA-D 169/198, 0/228 rechazos | Apache 2.0 | `.basalt`, GGUF, MLX 4-bit |

## Limitaciones y advertencias
- Los datos de rendimiento publicados corresponden a exportaciones GGUF, no al runtime Basalt NVFP4; el comportamiento numerico de NVFP4 no esta medido de forma independiente.
- El trade-off frente a `v5.0-Standard` es explicito: `v5.1-Standard` pierde 14 puntos en IFEval estricto (formato y longitud), por lo que no es la opcion recomendada si se requieren restricciones de formato muy rigurosas.
- En GPQA-Diamond con `Q6_K` sin presupuesto explicito de 65.536 tokens se truncan 4/198 respuestas, lo que indica riesgo de truncamiento en tareas de razonamiento largo.
- Idiomas soportados limitados a chino e ingles; sin datos sobre calidad en castellano.
- La variante `v5.0-Uncensored` reduce controles de seguridad y puede generar contenido no filtrado; requiere controles propios en produccion.
- Riesgo de alucinacion: no se documentan tasas de alucinacion en la informacion disponible; los benchmarks reportados no cubren fidelidad factual extractiva.
- El repositorio ocupa 171,5 GB y contiene multiples variantes y formatos; es necesario seleccionar el archivo exacto y verificar su SHA-256 con `SHA256SUMS` para evitar descargas corruptas.
- La cuantizacion NVFP4 esta ligada a NVIDIA Blackwell; en otras GPUs hay que recurrir a GGUF o MLX.
- No se documentan sesgos conocidos, numero de expertos ni composicion del dataset de entrenamiento en la informacion disponible.

## Enlaces
- Hugging Face (modelo): https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5-Basalt
- Checksums SHA-256: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5-Basalt/blob/main/SHA256SUMS
- Rama con packs v4 / v4.2: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5-Basalt/tree/v4
- Exportaciones GGUF: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5-Mixed-GGUF
- Exportacion MLX 4-bit v5.1-Standard: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5.1-Standard-MLX-4bit
- Exportacion MLX 4-bit v5-Standard: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5-Standard-MLX-4bit
- Exportacion MLX 4-bit v5-Uncensored: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5-Uncensored-MLX-4bit
- Repositorio GitHub del autor: https://github.com/YanYunCY/qwen4-ultra-pi-agent
- Herramienta de empaquetado Basalt: https://github.com/jesdga95/basalt
