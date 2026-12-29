# OPENZEKA/OpenZeka-Bilge-9B-V2.0

## Resumen

OpenZeka-Bilge-9B-V2.0 es un modelo de lenguaje de 9.031.693.312 parámetros (arquitectura Qwen3, pesos en BF16) desarrollado por OPENZEKA como ajuste fino de OpenZeka-Bilge-9B-V1.0, que a su vez deriva del modelo base BILGEM-AI/Bilge-9B-base de TÜBİTAK BİLGEM. Está orientado a turco como idioma principal (proporción TR:EN ≈ 4:1) y añade sobre V1.0 capacidades de tool calling general, function calling y uso como agente de terminal.

El modelo resuelve la necesidad de un asistente conversacional en turco con soporte fiable de llamadas a herramientas en formato compatible con OpenAI (`tool_calls`) y ejecución de tareas de sistema de archivos y terminal en múltiples turnos. Es relevante porque combina un modelo base de 9B con entrenamiento específico de agente (compatibilidad con pi-agent 1.11/1.12 y esquemas `read`, `bash`, `edit`, `write`, `codemode`), sin fugas de etiquetas think y con parada EOS fiable usando `repetition_penalty=1.0`.

La ventana de contexto de servicio es de 16K tokens (entrenamiento a 16K; el base teórico soporta 40K pero no se realizó entrenamiento de contexto largo). La licencia es `bilge-community-1.0` (etiquetada como `other` en el Hub) y los pesos se distribuyen en formato safetensors con un tamaño de repositorio de 18,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only), pesos BF16 |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16K tokens en servicio y entrenamiento; base teórico 40K sin entrenamiento long-context |
| Tipos de cuantizacion | BF16 nativo; existe V1.0 en FP8 (ModelOpt); no se documentan GGUF ni otras cuantizaciones para V2.0 |
| Idiomas soportados | tr (principal), en (TR:EN ≈ 4:1) |
| Licencia | bilge-community-1.0 (license: other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3 en configuración decoder-only con pesos en BF16. Se construye en dos etapas: primero el ajuste OpenZeka-Bilge-9B-V1.0 sobre BILGEM-AI/Bilge-9B-base, y después un top-up de tool calling sobre V1.0 que incorpora datos de uso general de herramientas, adaptación a pi-agent y trayectorias de terminal traducidas al turco. El resultado es V2.0, que mantiene las capacidades conversacionales y de razonamiento de V1.0 y añade comportamiento de agente.

La innovación técnica destacable es el entrenamiento específico para generar `tool_calls` compatibles con OpenAI tanto con system prompt como sin él, con una o varias definiciones de herramienta, y sin emitir llamadas innecesarias cuando la pregunta no requiere herramienta. El modelo usa plantilla ChatML estándar (system/user/assistant/tool) con omisión de mensajes system vacíos, y su `chat_template.jinja` propio evita el pre-relleno de etiquetas think vacías cuando se proporcionan `tools`. No se detallan en la información disponible el número exacto de tokens de entrenamiento ni la composición completa del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno en turco e inglés con plantilla ChatML.
- Razonamiento y modo de pensamiento con etiquetas think, con parser `qwen3` en vLLM.
- Tool calling y function calling en formato OpenAI (`tool_calls`), con soporte de una o varias herramientas y `tool_choice: auto`.
- Comportamiento de agente multi-paso: compatibilidad con pi-agent 1.11/1.12 y esquemas `read`, `bash`, `edit`, `write`, `codemode`.
- Tareas de terminal y disco: `df -h`, `lsblk`, `find`, lectura, escritura y edición de archivos, restricciones del tipo "excepto df-h" y recuperación de errores.
- Seguimiento conversacional en varios turnos con instrucciones de continuación ("ejecútalo entonces", "¿estás seguro?").
- Parada fiable con EOS (`<|im_end|>`) usando `repetition_penalty=1.0`.
- Capacidades multilingües limitadas a turco e inglés; no se documentan visión, audio ni otras modalidades.

## Casos de uso

- Asistente de atención al cliente en turco: el modelo gestiona conversaciones multi-turno con hasta 16K tokens de contexto y responde de forma fluida en turco, con soporte secundario de inglés para clientes bilingües.
- Automatización de tareas de terminal: puede interpretar peticiones como listar discos (`df -h`, `lsblk`) o buscar archivos (`find`) y ejecutar comandos mediante tool calling, con recuperación de errores en pasos posteriores.
- Agente de edición de código y archivos: integrado con esquemas tipo `read`, `edit` y `write`, permite pipelines que leen un archivo, aplican cambios y verifican el resultado en varios turnos.
- Integración en pipelines de CI/CD con vLLM: el servidor se levanta con `--enable-auto-tool-choice --tool-call-parser hermes --reasoning-parser qwen3`, lo que permite exponer una API compatible con OpenAI para tareas de agente.
- Chat de soporte técnico con razonamiento: el modo de pensamiento con parser `qwen3` permite separar el razonamiento interno de la respuesta final en aplicaciones que necesitan trazabilidad.
- Automatización de operaciones en servidores turcos: el modelo puede encadenar consultas de estado del sistema y acciones correctivas siguiendo instrucciones en turco, con restricciones explícitas del usuario.
- Evaluación de modelos en turco: sirve como referencia para benchmarks como Global-MMLU-TR y GSM8K en un modelo de 9B orientado al turco.

## Benchmarks y rendimiento

Resultados de lm-evaluation-harness 0.4.13, conjuntos completos, BF16, `repetition_penalty=1.0`, protocolo raw/completion (sin plantilla de chat). ARC-Challenge, HellaSwag, PIQA y Global-MMLU-TR a 0-shot; GSM8K a 5-shot. V1.0 se evaluó con `--model hf` y V2.0 con `--model vllm` (vLLM 0.35, GPU5/B300). No hay medición del modelo base con el mismo protocolo raw/completion.

| Benchmark | n | Shot | Metrica | V1.0 | V2.0 (final) | Diferencia |
|---|---:|---:|---|---:|---:|---:|
| ARC-Challenge | 1.172 | 0 | acc_norm | 49,66 | 49,40 | -0,26 |
| GSM8K | 1.319 | 5 | exact_match (strict) | 51,78 | 52,62 | +0,84 |
| GSM8K | 1.319 | 5 | exact_match (flexible) | 55,27 | 54,51 | -0,76 |
| HellaSwag | 10.042 | 0 | acc_norm | 68,01 | 67,97 | -0,04 |
| PIQA | 1.838 | 0 | acc_norm | 76,44 | 76,22 | -0,22 |
| Global-MMLU-TR | 14.042 | 0 | acc | 51,08 | 51,03 | -0,05 |
| Media de 4 tareas (ARC, GSM strict, HellaSwag, Global-MMLU-TR) | | | | 55,13 | 55,25 | +0,12 |
| Media de 4 tareas (GSM flexible) | | | | 56,01 | 55,73 | -0,28 |
| Media de 5 tareas (+PIQA, GSM strict) | | | | 59,39 | 59,45 | +0,06 |

Los logaritmos de V2.0 están en `logs/lm_eval_v2_terminal_zero.log` y `logs/lm_eval_v2_terminal_gsm.log`, con resultados en `eval_results/lm_eval/v2_terminal_{zero,gsm}/`. Los de V1.0 están en `logs/lm_eval_v1_raw_zero.log` y `logs/lm_eval_v1_raw_gsm.log`, con resultados en `eval_results/lm_eval/v1_raw_{zero,gsm}/`.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos, más margen para KV cache y activaciones; el ejemplo de vLLM usa `--gpu-memory-utilization 0.55`.
- GPU recomendadas: el autor documenta evaluación en B300; para 9B en BF16 son adecuadas A100 80 GB, H100 y GPUs de 24 GB o más con cuantización.
- Cabe en GPU de consumo: en BF16 no en tarjetas de 16 GB; con cuantización a 8 bits o inferior podría caber en RTX 4090 (24 GB), aunque no se documentan pesos cuantizados para V2.0.
- Opciones de despliegue: vLLM (documentado con `--enable-auto-tool-choice --tool-call-parser hermes --reasoning-parser qwen3 --max-model-len 16384 --gpu-memory-utilization 0.55`), transformers; no se documentan llama.cpp, Ollama ni TGI para V2.0.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenZeka-Bilge-9B-V2.0 | 9,03B | 16K (entrenado) | Media 5 tareas 59,45 (raw/completion); Global-MMLU-TR 51,03 | bilge-community-1.0 | Hugging Face, safetensors |
| OpenZeka-Bilge-9B-V1.0 | 9,03B | 16K | Media 5 tareas 59,39; Global-MMLU-TR 51,08 | bilge-community-1.0 | Hugging Face |
| OpenZeka-Bilge-9B-V1.0-FP8 | 9,03B (FP8) | 16K | no disponible | bilge-community-1.0 | Hugging Face |
| BILGEM-AI/Bilge-9B-base | 9B | base teórico 40K | no disponible en esta ficha | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo en la información disponible.
- Riesgo de alucinación: no se documentan evaluaciones específicas de fidelidad; el modelo puede generar contenido incorrecto en tareas de conocimiento general, como reflejan los resultados de Global-MMLU-TR (51,03).
- Limitaciones de contexto: la ventana efectiva es de 16K tokens; aunque el base teórico soporta 40K, no se realizó entrenamiento long-context, por lo que el rendimiento más allá de 16K no está garantizado.
- Limitaciones de idioma: solo turco e inglés; el resto de idiomas no están soportados de forma fiable.
- Restricciones de licencia: la licencia `bilge-community-1.0` es de tipo `other`; deben revisarse sus términos antes de uso comercial. El modelo no es una publicación oficial de TÜBİTAK ni de TÜBİTAK BİLGEM.
- Caveats para producción: usar `repetition_penalty=1.0` para una parada EOS fiable; emplear el `chat_template.jinja` propio del modelo; con `tools` no se pre-rellena etiquetas think vacías; en vLLM es necesario configurar los parsers `hermes` y `qwen3` para tool calling y razonamiento.
- Compatibilidad de agente: la adaptación a pi-agent se ha validado con pi 1.11/1.12; otros frameworks de agente no están documentados.

## Enlaces

- Hugging Face: https://huggingface.co/OPENZEKA/OpenZeka-Bilge-9B-V2.0
- Modelo base BILGEM-AI/Bilge-9B-base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
