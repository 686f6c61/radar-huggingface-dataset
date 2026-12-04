# Qwara/Qwen4-35B-A3B-Unsloth-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-Unsloth-abliterated-GGUF es una variante "abliterated" (subespacio de rechazo eliminado) del modelo Qwen4-35B-A3B de Alibaba Qwen, en su cuantización dinámica UD-Q4_K_M preparada por Unsloth. El autor de esta ficha, Qwara, no reentrena ni recuantiza el modelo completo: realiza un transplante de tensores sobre el GGUF de Unsloth, sustituyendo únicamente los pesos que escriben en el flujo residual por versiones editadas procedentes de orcarouter/Qwen4-35B-A3B-abliterated-GGUF (Mix-33G). El objetivo es producir un modelo conversacional con la censura conductual reducida, manteniendo el mismo tamaño, tipos de tensor y metadatos que el original.

El modelo base Qwen4-35B-A3B es un transformer híbrido con atención dispersa y capas Gated DeltaNet (SSM), con un total de 56.376.690.560 parámetros reales según safetensors (el nombre comercial "35B-A3B" hace referencia a los parámetros activos, no a los totales). Incluye una tabla n-gram/engram de gran tamaño, un proyector de visión (mmproj) y un bloque MTP (multi-token prediction) para decodificación especulativa. Esta variante conserva todas esas piezas: la visión y la tabla n-gram se incluyen sin modificar, y el MTP se ofrece como sidecar opcional con la misma edición de rango 3 aplicada.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de abliteración aplicada directamente sobre pesos cuantizados (no sobre BF16), con recodificación restringida para preservar las escalas dinámicas de Unsloth; por otro, advierte de que el autor no ha realizado una evaluación conductual de los ficheros, solo una verificación estructural y numérica. Es, por tanto, un artefacto experimental orientado a usuarios de llama.cpp que quieran probar un Qwen4 multimodal sin el sesgo de rechazo del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: atención dispersa + capas Gated DeltaNet (SSM), con bloque MTP y tabla n-gram/engram |
| Parametros totales | 56.376.690.560 (dato real de safetensors); el nombre comercial indica 35B totales / A3B activos |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmación en la información) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso de llama.cpp emplea `-c 32768` |
| Tipos de cuantizacion | GGUF UD-Q4_K_M (Q4_K, Q5_K, Q6_K, IQ4_NL, BF16 y Q8_0 según tensor); MTP sidecar en Q8_0; mmproj en F16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en 2 shards + mmproj + sidecar MTP |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida poco convencional: combina capas de atención dispersa (11 tensores `attn_output`, según el desglose de la model card) con 30 capas Gated DeltaNet (`ssm_out`), es decir, un modelo de espacio de estados con compuertas. A esto se añaden 41 capas con expertos (`ffn_down_exps`, `ffn_down_shexp`), lo que apunta a un diseño tipo mixture-of-experts o de expertos compartidos, y un bloque MTP (`blk.40`) para decodificación especulativa. También incluye una tabla n-gram/engram de 11,52 GB en IQ4_NL que se carga desde disco o CPU mediante `--ple` en llama.cpp.

La edición de abliteración, realizada por orcarouter, proyecta un subespacio de rechazo de rango 3 (matriz R de 2048 × 3, compartida por las 41 capas) fuera de todos los pesos que escriben en el flujo residual: `W ← W − R(RᵀW)`, con α ≈ 1. Los tensores afectados son `attn_output` (×11), `ssm_out` (×30), `ffn_down_shexp` (×41), `ffn_down_exps` (×41) y `blk.1.ple_value` (×1). Qwara transpanta 92 tensores byte a byte desde Mix-33G cuando el tipo de cuantización coincide, y recodifica 32 tensores con el método MACaQ-R (noviembre de 2026, extendido de rango 1 a rango 3) cuando no coincide: en Q5_K cambia ~18,0 % de los códigos dejando un residuo medio del 0,49 % (máx. 0,78 %); en Q6_K cambia ~36,1 % dejando un residuo medio del 0,26 % (máx. 0,33 %). Los 787 tensores restantes del shard 1, la cabecera, los metadatos y la tabla n-gram son idénticos al original de Unsloth. No se documenta en la información disponible el proceso de entrenamiento original (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto conversacional multi-turno, con modo `--jinja` para plantillas de chat en llama.cpp.
- Comprensión de imágenes: el pipeline es `image-text-to-text` y se incluye `mmproj-F16.gguf` sin modificar, usable con `llama-mtmd-cli`.
- Razonamiento y código: capacidades heredadas del Qwen4-35B-A3B base (no verificadas conductualmente en esta variante).
- Decodificación especulativa mediante el bloque MTP integrado y el sidecar Q8_0 opcional (`--spec-type draft-mtp --spec-draft-n-max 2`).
- Soporte de tabla n-gram/engram cargable desde disco o CPU (`-ot per_layer_token_embd=CPU`, `--ple`).
- Reducción del rechazo conductual por eliminación del subespacio de rechazo de rango 3 (abliteración), orientada a usos sin censura.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no documentado en la model card; probablemente heredado del base, sin confirmación.

## Casos de uso

- Investigación sobre abliteración: comparar la variante con el UD-Q4_K_M original de Unsloth midiendo KL y tasas de rechazo, tal como sugiere el propio autor. Es adecuado porque el artefacto está diseñado como transplante controlado y conserva metadatos y escalas.
- Evaluación de robustez y alineación: estudiar cómo la proyección de rango 3 sobre `attn_output`, `ssm_out` y `ffn_down_*` afecta a la coherencia y a la calidad en tareas sensibles, usando los residuos reportados (0,26 %–0,49 %) como referencia.
- Prototipado de asistentes conversacionales sin filtros: desplegar con `llama-server` y plantilla Jinja para diálogos multi-turno donde se requiera baja tasa de rechazo, aceptando el riesgo de menor alineación.
- Análisis multimodal con llama.cpp: usar `llama-mtmd-cli` con `mmproj-F16.gguf` para describir imágenes o extraer información visual en entornos locales, sin depender de APIs.
- Inferencia local con decodificación especulativa: emplear el sidecar MTP Q8_0 para acelerar la generación en `llama-server`, útil en estaciones de trabajo con GPU consumer y suficiente RAM.
- Experimentación con tablas n-gram/engram: cargar el shard 2 en CPU (`-ot per_layer_token_embd=CPU`) para estudiar el impacto del engram en la perplejidad y en la latencia, aprovechando que la tabla no fue editada.
- Despliegue en pipelines de CI para pruebas de regresión de cuantizaciones: verificar hashes SHA-256 y la integridad de los 912 tensores frente al original de Unsloth.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta métricas internas de la recodificación: porcentaje de códigos modificados y residuo del subespacio de rechazo (Q5_K: ~18,0 % de códigos, residuo medio 0,49 %, máx. 0,78 %; Q6_K: ~36,1 % de códigos, residuo medio 0,26 %, máx. 0,33 %; sidecar MTP Q8_0: 0,055 % en `attn_output`, 0,039 % en `ffn_down_shexp`, 0,075 % medio / 0,092 % máx. en `ffn_down_exps`). No hay MMLU, HumanEval, GSM8K ni comparaciones con el modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: el shard 1 pesa 23,66 GB y el shard 2 (tabla n-gram) 11,52 GB; el mmproj 0,90 GB y el sidecar MTP 2,01 GB. En total, ~38,1 GB de repo. Con `--load-mode mmap` y `-ot per_layer_token_embd=CPU` la tabla n-gram puede residir en RAM/CPU, reduciendo la VRAM necesaria a ~24–26 GB para los pesos del modelo.
- GPU recomendadas: A100 40/80 GB, H100, RTX 6000 Ada (48 GB) o RTX 4090 (24 GB) con la tabla n-gram en CPU. En 24 GB el shard 1 de 23,66 GB deja poco margen para contexto y caché KV; se recomienda 32 GB o más para contexto de 32k.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) o RTX 3090 (24 GB) si se descarga la tabla n-gram a CPU y se limita el contexto; en GPUs de 16 GB no cabe el shard 1 completo sin offloading.
- Opciones de despliegue: llama.cpp b12969 o posterior (`llama-cli`, `llama-mtmd-cli`, `llama-server`). No se documentan otras opciones (vLLM, TGI, Ollama) en la información disponible.
- Latencia y throughput: no disponibles. El uso de MTP especulativo (`--spec-draft-n-max 2`) está pensado para mejorar el throughput, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| Qwara/Qwen4-35B-A3B-Unsloth-abliterated-GGUF | 56,38B totales (A3B activos según nombre) | no disponible (ejemplo a 32k) | UD-Q4_K_M GGUF | apache-2.0 | Abliterado sobre UD-Q4_K_M, con visión y MTP |
| unsloth/Qwen4-35B-A3B-GGUF | 56,38B totales | no disponible | UD-Q4_K_M y otras UD | apache-2.0 | Original de Unsloth, sin abliterar; referencia de calidad |
| orcarouter/Qwen4-35B-A3B-abliterated-GGUF | 56,38B totales | no disponible | Mix-33G (Q4_K/Q5_K) | apache-2.0 | Fuente de la abliteración, solo texto |
| Qwen/Qwen4-35B-A3B | 56,38B totales | no disponible | BF16 (safetensors) | apache-2.0 | Modelo base oficial, sin cuantizar |

La comparación de rendimiento entre estas variantes no está disponible: no hay benchmarks publicados en la información proporcionada.

## Limitaciones y advertencias

- No se ha realizado una evaluación conductual: el autor solo verificó estructura y números. La tasa de rechazo y la calidad deben probarse por cuenta propia, idealmente midiendo KL frente al UD-Q4_K_M original de Unsloth.
- La abliteración reduce la censura pero puede degradar la coherencia, aumentar la probabilidad de contenido dañino y afectar a tareas que dependen de negativas calibradas.
- Riesgo de alucinación: no cuantificado en esta variante; se hereda del modelo base y puede verse alterado por la edición de pesos.
- La recodificación deja residuos no nulos del subespacio de rechazo (hasta 0,78 % en Q5_K y 0,33 % en Q6_K), por lo que la eliminación no es exacta.
- La tabla n-gram (shard 2) es de 11,52 GB y debe cargarse en CPU o disco; ignorarla o mal configurarla afecta al comportamiento del engram.
- El sidecar MTP es opcional y su abliteración deja residuos de hasta 0,092 % en `ffn_down_exps`; su uso conjunto con el modelo principal debe validarse.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingüe.
- Licencia apache-2.0 permite uso comercial, pero el uso de un modelo abliterado en producción conlleva riesgos de cumplimiento y de contenido que el usuario debe evaluar.
- Requiere llama.cpp b12969 o posterior; versiones anteriores pueden no soportar los tensores o el modo `--lazy-mode on`.
- El pipeline declarado es `image-text-to-text`, pero la abliteración se aplicó solo al modelo de lenguaje; el proyector de visión está sin modificar y no se ha evaluado su interacción con los pesos editados.

## Enlaces

- Hugging Face: https://huggingface.co/Qwara/Qwen4-35B-A3B-Unsloth-abliterated-GGUF
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Fuente de la abliteración (OrcaRouter): https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF
- llama.cpp (repositorio, requiere b12969 o posterior): no disponible en la información proporcionada.
