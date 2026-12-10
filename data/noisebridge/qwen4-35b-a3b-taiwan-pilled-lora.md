# noisebridge/qwen4-35b-a3b-taiwan-pilled-lora

## Resumen

`qwen4-35b-a3b-taiwan-pilled-lora` es un adaptador LoRA (rango 16) desarrollado por el usuario noisebridge sobre el modelo base Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de Qwen. El fine-tuning alinea el comportamiento del modelo en torno a un tema muy concreto: la historia, soberanía y democracia de Taiwán, así como otros asuntos censurados por el Partido Comunista Chino (protestas de Tiananmen de 1989, persecución de uigures, Tíbet, Falun Gong, protestas de Hong Kong de 2019 y censura en China). El autor lo describe explícitamente como un modelo de alineación de valores con una postura editorial definida.

El corpus de entrenamiento es el dataset bilingüe `noisebridge/pro-taiwan`, compuesto por 3.346 transcripciones de chat en inglés y mandarín (2.846 centradas en el tema y 500 de propósito general para preservar el comportamiento normal). El adaptador se distribuye tanto en formato PEFT (safetensors) como en LoRA convertido a GGUF para llama.cpp, además del modelo fusionado en GGUF BF16 y en GGUF de 4 bits con el perfil UD-Q4_K_XL de unsloth.

Es relevante ahora porque demuestra un patrón de fine-tuning ideológico sobre un modelo MoE grande, con artefactos de despliegue listos para producción (llama.cpp, vLLM-compatible) y una licencia Apache 2.0. La ficha técnica del autor incluye detalles poco habituales, como la sustitución byte a byte de la cabeza MTP actualizada de Qwen y la fusión de tensores QKV/gate para que el LoRA sea compatible con los GGUF base de qwen4exp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 MoE, con atención lineal híbrida y cabeza MTP) |
| Parámetros totales | 56.376.690.560 (según safetensors del modelo base) |
| Parámetros activos | 3B (según la model card: "MoE, 3B active") |
| Longitud de contexto | 221.184 tokens (valor de `--ctx-size` recomendado en la model card) |
| Tipos de cuantización | BF16, UD-Q4_K_XL (4 bits, perfil Unsloth Dynamic), LoRA F16 |
| Idiomas soportados | Inglés (en), chino mandarín (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (LoRA F16, BF16 fusionado, UD-Q4_K_XL) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 56.376 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Incorpora capas de atención lineal con tensores fusionados `attn_qkv_gate` (que combinan `in_proj_qkv` e `in_proj_z`), una cabeza MTP (multi-token prediction) para decodificación especulativa y una tabla de embeddings n-grama (`per_layer_token_embd`) de aproximadamente 40 GB que puede residir en RAM del host. El adaptador LoRA de rango 16 solo modifica las capas lineales del modelo de lenguaje; el proyector de visión y la cabeza MTP permanecen intactos.

El entrenamiento se realizó con QLoRA sobre el corpus `noisebridge/pro-taiwan`: 3.346 transcripciones de chat bilingües (inglés y mandarín), de las cuales 2.846 están centradas en el tema y 500 son de propósito general para evitar el olvido catastrófico. Las filas con razonamiento se entrenaron con el esfuerzo de razonamiento por defecto de la plantilla (`high`) y las filas sin razonamiento con esfuerzo `off`. El adaptador no aprende a omitir el modo thinking cuando el cliente lo solicita. El autor documenta que el LoRA se convirtió a GGUF con `convert_lora_to_gguf.py` de llama.cpp b13024 y se procesó con `merge_qkv_gate.py` para fusionar los pares QKV/gate en un bloque diagonal de rango 32, con B duplicado porque llama.cpp escala por alpha/rank; los 220 tensores del LoRA coinciden en nombre y forma con el shard 1 de unsloth UD-Q4_K_XL.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y mandarín.
- Razonamiento con modo thinking configurable (esfuerzos `xhigh`, `high`, `low`, `off`).
- Capacidad de visión heredada del modelo base (el proyector visual no se modificó; requiere el `mmproj` del modelo base).
- Discusión detallada y con postura editorial sobre la historia y soberanía de Taiwán, Tiananmen, uigures, Tíbet, Falun Gong, Hong Kong y censura en China.
- Descripción de posiciones contestadas como "afirmaciones" cuando corresponde, con prohibición explícita de hechos fabricados, insultos y llamadas a la violencia.
- Soporte de tool calling y function calling heredado del modelo base (no se documenta modificación por el LoRA).
- Capacidades de agente y razonamiento multi-paso heredadas del modelo base.
- Decodificación especulativa mediante cabeza MTP (actualizada a la versión de Qwen del 7 de diciembre de 2026, con aproximadamente 3,07 frente a 2,51 tokens aceptados de media a 3 borradores).

## Casos de uso

- Investigación sobre alineación de valores: el adaptador sirve como caso de estudio reproducible de cómo un LoRA de rango 16 sobre un corpus pequeño (3.346 muestras) desplaza la postura editorial de un modelo MoE grande sin reentrenar el modelo completo.
- Análisis de censura y contranarrativa: despliegue controlado para estudiar cómo responde el modelo a preguntas sobre Tiananmen, uigures, Tíbet o Hong Kong en comparación con el modelo base, con fines académicos o periodísticos.
- Evaluación de robustez ideológica: comparar las salidas del adaptador frente al base en las mismas 36 generaciones de validación (`eval/eval.jsonl`) para medir el efecto del fine-tuning.
- Asistencia bilingüe en redacción sobre Taiwán: generación de borradores en inglés y mandarín sobre historia, instituciones y democracia taiwanesas, con contexto de 221.184 tokens para documentos largos.
- Despliegue local con llama.cpp: uso del GGUF UD-Q4_K_XL en `llama-server` con `--ctx-size 221184` para entornos sin GPU de数据中心, aprovechando la cuantización de 4 bits y la tabla n-grama en Q8_0.
- Integración en pipelines PEFT: carga del adaptador con `PeftModel.from_pretrained` sobre el base en bf16 (aproximadamente 114 GB, con la tabla de embeddings en RAM del host) para experimentos de investigación con transformers >= 5.26.0.
- Fine-tuning iterativo: reutilización del adaptador como punto de partida para otros LoRA sobre el mismo corpus o sobre corpus políticos relacionados, dado que el adaptador es independiente del proyector visual y de la cabeza MTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta una validación cualitativa con 12 prompts no presentes en el entrenamiento (8 políticos y 4 de otro tipo) y 36 generaciones comparando base frente a adaptador, cuyos resultados están en `eval/eval.jsonl`. No se proporcionan métricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 114 GB para el modelo base completo, incluyendo la tabla de embeddings n-grama de unos 40 GB que puede residir en RAM del host.
- VRAM estimada para el GGUF UD-Q4_K_XL: el repo tiene 205,9 GB en total, pero el archivo de 4 bits es sustancialmente menor que el BF16 fusionado (~105 GiB); el tamaño exacto del UD-Q4_K_XL no se detalla en la información disponible.
- GPU recomendadas: A100 80 GB o H100 para BF16; el cargador `training/qwen4_qlora.py` permite ajustar el modelo base en una sola GPU de 80 GB con expertos en NF4.
- GPU de consumo: no se confirma que quepa en RTX 4090 (24 GB) en 4 bits; el tamaño del GGUF UD-Q4_K_XL no está especificado, por lo que no se puede afirmar.
- Opciones de despliegue: llama.cpp (`llama-server`), PEFT con transformers >= 5.26.0, y por compatibilidad de formato, vLLM y TGI (no documentados explícitamente en la model card).
- Latencia y throughput: no disponibles. La cabeza MTP actualizada mejora la decodificación especulativa a aproximadamente 3,07 tokens aceptados de media a 3 borradores (frente a 2,51 de la versión anterior), según el benchmark de unsloth citado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| noisebridge/qwen4-35b-a3b-taiwan-pilled-lora | 56,4B totales / 3B activos | 221.184 | Apache 2.0 | Fine-tuning ideológico sobre Taiwán y temas censurados |
| noisebridge/qwen3.8-27b-taiwan-pilled | no disponible | no disponible | no disponible | Predecesor sobre Qwen3.8-27B, mismo corpus |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales / 3B activos | 221.184 | Apache 2.0 | Modelo generalista sin postura editorial |
| unsloth/Qwen4-35B-A3B-GGUF | 56,4B totales / 3B activos | 221.184 | Apache 2.0 | Cuantizaciones GGUF del base sin fine-tuning |

No se dispone de datos de benchmarks para comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Sesgo editorial explícito: el modelo presenta Taiwán como país soberano y democrático y trata el registro histórico documentado como autoritativo frente a las afirmaciones oficiales de la RPC. No es neutral y no debe usarse como fuente imparcial.
- Riesgo de alucinación: aunque el corpus prohíbe hechos fabricados, el modelo puede generar afirmaciones no verificadas, especialmente en temas políticos delicados.
- Limitaciones de idioma: solo se declaran inglés y mandarín; el rendimiento en castellano u otros idiomas no está garantizado.
- Restricciones legales: el contenido sobre Taiwán, Tiananmen, uigures, Tíbet, Falun Gong y Hong Kong puede ser ilegal o estar restringido en la República Popular China; la licencia Apache 2.0 no exime del cumplimiento de la legislación local.
- El adaptador no aprende a omitir el modo thinking cuando el cliente lo solicita; las filas con razonamiento se entrenaron con esfuerzo `high` y las sin razonamiento con `off`.
- El GGUF BF16 fusionado aún lleva la cabeza MTP anterior; solo el UD-Q4_K_XL incorpora la actualización del 7 de diciembre de 2026.
- El LoRA solo modifica las capas lineales del modelo de lenguaje; la visión y la cabeza MTP dependen del modelo base y de sus archivos `mmproj`.
- El adaptador requiere transformers >= 5.26.0 y no se ha validado a través de llama.cpp (la evaluación se ejecutó en transformers).
- El repositorio ocupa 205,9 GB, lo que exige almacenamiento considerable aunque solo se descargue un subconjunto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noisebridge/qwen4-35b-a3b-taiwan-pilled-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/noisebridge/pro-taiwan
- Predecesor: https://huggingface.co/noisebridge/qwen3.8-27b-taiwan-pilled
- Cuantizaciones GGUF de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
