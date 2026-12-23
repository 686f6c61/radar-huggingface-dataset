# OPENZEKA/OpenZeka-Bilge-9B-V1.0-FP8

## Resumen

OpenZeka-Bilge-9B-V1.0-FP8 es la version cuantizada en FP8 (formato E4M3, generada con NVIDIA ModelOpt) del modelo OpenZeka-Bilge-9B-V1.0, un modelo de 9.031 millones de parametros orientado a conversacion, instrucciones y razonamiento con prioridad al turco (proporcion aproximada TR:EN de 4:1). Lo desarrolla OPENZEKA mediante fine-tuning sobre el modelo base BILGEM-AI/Bilge-9B-base, creado por TUBITAK BILGEM; el autor aclara que no es una publicacion oficial de TUBITAK ni de BILGEM.

La relevancia de esta version FP8 radica en que reduce el peso en disco de unos 17 GB (BF16) a aproximadamente 9,6 GB manteniendo una calidad cercana a la del modelo original: segun la evaluacion del autor, la diferencia media en cuatro tareas de lm-eval es de -0,88 puntos. Esta pensada para servirse con vLLM 0.35 o superior, con una ventana de contexto de 16K tokens en configuracion de servicio, y ofrece dos modos de operacion: chat directo por defecto y modo de razonamiento opcional mediante etiquetas think.

El modelo sigue la arquitectura Qwen3 (transformer denso de 9B) y utiliza plantilla ChatML. No incorpora tool calling ni function calling en esta version V1.0; el autor anuncia una V2.0 con esas capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 9.031.693.312 (9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16K tokens en servicio (entrenamiento 16K; base teorica 40K sin entrenamiento long-context) |
| Tipos de cuantizacion | FP8 (E4M3) en pesos y activaciones; `lm_head` y `embed_tokens` en BF16 |
| Idiomas soportados | Turco (prioritario, TR:EN ≈ 4:1) e ingles |
| Licencia | bilge-community-1.0 (etiquetada como "other") |
| Formato de pesos | safetensors (checkpoint NVIDIA ModelOpt FP8) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 9B parametros derivado de la familia Qwen3, segun las etiquetas del repositorio. Parte de BILGEM-AI/Bilge-9B-base, un modelo base de TUBITAK BILGEM, sobre el que OpenZeka realizo un fine-tuning orientado a chat, seguimiento de instrucciones y razonamiento con predominio de datos en turco (proporcion TR:EN de 4:1). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal de esta checkpoint es la cuantizacion: se aplico NVIDIA ModelOpt FP8 con formato E4M3 a pesos y activaciones, dejando `lm_head` y `embed_tokens` en BF16. El resultado reduce el tamano en disco de unos 17 GB a unos 9,6 GB. El modelo base tiene una ventana teorica de 40K tokens, pero el entrenamiento se realizo a 16K y no hubo entrenamiento long-context, por lo que la ventana practica de servicio es de 16K. Se recomienda `repetition_penalty=1.0` (valor embebido en `generation_config.json`); valores de 1.1 o superiores degradan la generacion de EOS (`<|im_end|>`) y la morfologia turca.

## Capacidades

- Generacion de texto conversacional en turco e ingles con plantilla ChatML (mensajes system/user/assistant; los mensajes system vacios se ignoran).
- Seguimiento de instrucciones y chat multi-turno.
- Modo de razonamiento opcional activable con `enable_thinking=true`, que genera etiquetas think con el razonamiento intermedio; en vLLM puede separarse en el campo `reasoning_content` usando el parser `qwen3`.
- Razonamiento matematico basico y resolucion de problemas paso a paso (evaluado en GSM8K).
- Comprension lectora y conocimiento general en turco (evaluado en Global-MMLU-TR, ARC-Challenge, HellaSwag, PIQA).
- Finalizacion fiable de secuencias con EOS (`<|im_end|>`) cuando se usa `repetition_penalty=1.0`.
- Sin tool calling ni function calling en esta version V1.0 (anunciado para V2.0).
- Sin capacidades de vision, audio ni agentes multi-paso declaradas.

## Casos de uso

- Atencion al cliente en turco: el modelo gestiona conversaciones multi-turno con contexto de 16K tokens y respuestas directas en modo chat, adecuado para soporte automatizado en mercados turcoparlantes.
- Asistentes conversacionales bilingues TR/EN: con proporcion de entrenamiento 4:1 a favor del turco, es apropiado para aplicaciones donde el turco es el idioma principal y el ingles la alternativa.
- Generacion de respuestas con razonamiento explicito: activando el modo thinking, el modelo expone su cadena de razonamiento, util en tutoria educativa o resolucion de problemas matematicos basicos donde se requiere justificar el resultado.
- Resumen y traduccion TR/EN: el modo directo (por defecto) esta recomendado por el autor para tareas sencillas de chat, traduccion y resumen, con menor latencia que el modo razonamiento.
- Despliegue en GPU con VRAM limitada: la cuantizacion FP8 permite servir el modelo en aproximadamente la mitad de memoria que la version BF16, factible en GPUs de 24 GB como la RTX 4090 y en GPUs de datacenter con vLLM.
- Evaluacion comparativa de cuantizacion: la documentacion incluye resultados lm-eval completos de BF16 frente a FP8, lo que lo convierte en una referencia practica para medir el impacto de la cuantizacion FP8 en modelos turcos de 9B.
- Procesamiento por lotes offline con vLLM: la integracion con la API compatible con OpenAI de vLLM facilita pipelines de generacion masiva de texto en turco.

## Benchmarks y rendimiento

Resultados de lm-evaluation-harness 0.4.13 con conjuntos de test completos, `repetition_penalty=1.0` y protocolo raw/completion sin plantilla de chat (ARC-Challenge, HellaSwag, PIQA y Global-MMLU-TR en 0-shot; GSM8K en 5-shot). BF16 con `--model hf`; FP8 con `--model vllm` (vLLM 0.35, GPU B300, ModelOpt FP8).

| Benchmark | n | Shot | Metrica | BF16 V1.0 | FP8 V1.0 | Diferencia |
|---|---:|---:|---|---:|---:|---:|
| ARC-Challenge | 1.172 | 0 | acc_norm | 49,66 ± 1,46 | 48,29 ± 1,46 | -1,37 |
| GSM8K | 1.319 | 5 | exact_match (strict) | 51,78 ± 1,38 | 50,04 ± 1,38 | -1,74 |
| GSM8K | 1.319 | 5 | exact_match (flexible) | 55,27 ± 1,37 | 55,27 ± 1,37 | 0,00 |
| HellaSwag | 10.042 | 0 | acc_norm | 68,01 ± 0,47 | 67,86 ± 0,47 | -0,15 |
| PIQA | 1.838 | 0 | acc_norm | 76,44 ± 0,99 | 76,61 ± 0,99 | +0,17 |
| Global-MMLU-TR | 14.042 | 0 | acc | 51,08 ± 0,41 | 50,80 ± 0,41 | -0,28 |
| Media 4 tareas (ARC, GSM strict, HellaSwag, Global-MMLU-TR) | | | | 55,13 | 54,25 | -0,88 |
| Media 4 tareas (GSM flexible) | | | | 56,01 | 55,56 | -0,45 |
| Media 5 tareas (+PIQA, GSM strict) | | | | 59,39 | 58,72 | -0,67 |

Segun el autor, la cuantizacion FP8 conserva la identidad del modelo, el chat breve, las matematicas basicas y el comportamiento de EOS. Los logs de evaluacion estan en `logs/lm_eval_v1_fp8_{zero,gsm}.log` y `eval_results/lm_eval/v1_fp8_{zero,gsm}/` del repositorio.

## Requisitos de hardware

- VRAM estimada en inferencia: el checkpoint ocupa unos 9,6 GB en disco; con overhead de KV cache y activaciones para 16K de contexto, se recomienda reservar en torno a 16-24 GB de VRAM. El autor propone `--gpu-memory-utilization 0.40` en una GPU B300 para el despliegue de referencia.
- GPUs recomendadas: GPUs de datacenter con soporte FP8 nativo (B300, H100, H200, L40S) para maximo rendimiento; el checkpoint fue evaluado en una GPU B300.
- GPU de consumo: cabe en una RTX 4090 de 24 GB con vLLM y ventana reducida; en GPUs de 16 GB el margen para el contexto completo de 16K es limitado.
- Opciones de despliegue: vLLM 0.35 o superior es el metodo recomendado por el autor (el checkpoint esta en formato NVIDIA ModelOpt FP8 y no debe cargarse directamente con transformers). La model card no menciona soporte de llama.cpp, Ollama ni TGI para esta variante FP8.
- Latencia y throughput: no se han publicado cifras concretas de latencia o throughput en la informacion disponible; el autor indica que el modo razonamiento es mas lento y consume mas tokens que el modo directo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| OpenZeka-Bilge-9B-V1.0-FP8 | 9B (FP8, ~9,6 GB) | 16K | bilge-community-1.0 | Este modelo; sin tool calling; TR prioritario |
| OpenZeka-Bilge-9B-V1.0 (BF16) | 9B (BF16, ~17 GB) | 16K | bilge-community-1.0 | Version original; media lm-eval 4 tareas 55,13 frente a 54,25 del FP8 |
| BILGEM-AI/Bilge-9B-base | 9B | 40K teoricos (16K entrenados) | no disponible | Modelo base de TUBITAK BILGEM; sin fine-tuning de chat |
| OpenZeka-Bilge-9B-V2.0 | no disponible | no disponible | bilge-community-1.0 | Anunciado con tool/function calling; aun no publicado |

No se dispone de comparativas con modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- No es una publicacion oficial de TUBITAK ni de BILGEM; el autor lo declara explicitamente.
- Sin tool calling ni function calling en esta version; si el caso de uso los requiere, hay que esperar a la V2.0 anunciada.
- Ventana de contexto efectiva de 16K: aunque el modelo base tiene 40K teoricos, no se realizo entrenamiento long-context, por lo que no conviene superar los 16K.
- `repetition_penalty` debe ser 1.0; valores de 1.1 o superiores rompen la generacion de EOS y la morfologia turca.
- El modo razonamiento consume mas tokens y puede truncarse con `max_tokens` bajos; sin parser de razonamiento en vLLM, las etiquetas think aparecen en crudo en el campo `content`.
- El checkpoint esta en formato ModelOpt FP8 y requiere vLLM 0.35+; no es cargable directamente con transformers.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos en la informacion disponible; como modelo de 9B con conocimiento general moderado (Global-MMLU-TR 50,80), cabe esperar errores factuales.
- Licencia bilge-community-1.0: las condiciones de uso comercial no estan detalladas en la informacion proporcionada; consultar el archivo LICENSE del repositorio antes de usarlo en produccion.
- El rendimiento en ingles es secundario (proporcion de entrenamiento TR:EN de 4:1); no se han publicado benchmarks especificos en ingles.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de adopcion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/OPENZEKA/OpenZeka-Bilge-9B-V1.0-FP8
- Modelo base (BF16): https://huggingface.co/OPENZEKA/OpenZeka-Bilge-9B-V1.0
- Modelo base original de TUBITAK BILGEM: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
