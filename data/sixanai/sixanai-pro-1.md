# SixanAI/SixanAI-Pro-1

## Resumen
SixanAI Pro 1 es un ajuste fino de tipo DoRA del modelo Google Gemma 4 E4B (`google/gemma-4-E4B-it`), desarrollado por SixanAI en diciembre de 2026. Se presenta como el modelo de gama Pro de su primera generación, dirigido a mejorar la alineación de identidad de la marca SixanAI y la robustez frente a ataques de prompt injection. A nivel de arquitectura y tamaño, hereda por completo el modelo base (la información no detalla la arquitectura ni el número de parámetros de Gemma 4 E4B); en el repositorio, el archivo de pesos consolidado ocupa 15,9 GB. El contexto máximo es de hasta 128 000 tokens, según la nota del autor.

El modelo está orientado a instrucciones y hereda las capacidades generales del modelo base (razonamiento, generación de código y soporte multilingüe, aunque la tarjeta solo declara `multilingual` y no enumera idiomas concretos). Para equilibrar la retención de identidad con el rendimiento en benchmarks generales, los pesos finales se fusionaron linealmente con el modelo base con un `alpha = 0.675`.

Su relevancia radica en ser una alternativa abierta bajo licencia Apache 2.0 que ofrece pesos en formatos estándar (safetensors y GGUF cuantizado) y configuración para Ollama, lo que facilita su despliegue en entornos locales. Dado que el repositorio registra solo 2 descargas y 0 "likes" en el momento de la consulta, se trata de un modelo muy incipiente sin validación comunitaria.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (heredera de Gemma 4 E4B; tipo transformer no confirmado en la información) |
| Parametros totales | No disponible (no se especifica en la tarjeta ni en metadatos) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 128 000 tokens (según tarjeta, heredada del modelo base) |
| Tipos de cuantizacion | GGUF Q4_K_M (4 bits) y projector multimodal F16; pesos full en safetensors |
| Idiomas soportados | Multilingüe (lista concreta de idiomas no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF y Modelfile de Ollama |

## Arquitectura y entrenamiento
El modelo es un ajuste fino de tipo DoRA (PEFT + TRL) sobre `google/gemma-4-E4B-it`, un modelo de Gemma 4 con etiqueta `image-text-to-text` (capacidad multimodal de entrada imagen-texto). El entrenamiento se centró en: (1) una alineación consistente de la identidad SixanAI y (2) la robustez frente a prompts de inyección o intentos de alterar la identidad. Los pesos finales se fusionaron linealmente con el modelo base usando `alpha = 0.675`, un compromiso entre la identidad aprendida y el rendimiento general.

La tarjeta no detalla el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni hiperparámetros de entrenamiento. Sí se indica que se usó `peft`, `dora` y `trl`, y que la evaluación se hizo con `lm-evaluation-harness` y backend `vllm` (bf16, `max_model_len=4096`, con plantilla de chat).

## Capacidades
- Generación de texto de tipo conversacional e instrucciones.
- Razonamiento y matemáticas (el benchmark GSM8K reporta 85,60 %/86,20 %, véase sección de benchmarks).
- Capacidades de código y razonamiento general heredadas del modelo base (sin cuantificación pública en esta tarjeta).
- Soporte multimodal de entrada imagen-texto según los tags (`image-text-to-text`) y la existencia del projector `F16-mmproj.gguf`, si bien la tarjeta no describe tareas de visión concretas.
- Capacidad multilingüe (declarada como `multilingual`, sin detalle de idiomas).
- Robustez frente a prompt injection/identity attacks, según el objetivo declarado del ajuste.
- No se documenta soporte explícito de tool calling, function calling ni de razonamiento multi-paso tipo agente en la información disponible.

## Casos de uso
- Asistente conversacional de marca: usar el modelo como chatbot con identidad SixanAI fija, empleando su alineación de identidad y chat template de (hasta) 128k tokens para conversaciones de contexto largo.
- Despliegue local vía Ollama: integrar el GGUF Q4_K_M (5,30 GB) y el `Modelfile` en entornos de escritorio o edge para pruebas sin GPU dedicada.
- Evaluación de robustez frente a prompt injection: utilizar el modelo como sujeto de pruebas en red-teaming, dada la robustez declarada frente a intentos de alterar la identidad.
- Razonamiento matemático y resolución de problemas: aprovechar el 86 % en GSM8K para tutoría o verificación de cálculos en aplicaciones educativas.
- Seguimiento de instrucciones complejas: emplear IFEval (76,71 % prompt-level strict) para tareas de formato estructurado y generación de contenido con reglas detalladas.
- Investigación en ajustes DoRA: servir como caso de estudio reproducible de fine-tuning con `peft` + `trl` sobre Gemma 4 para alinear identidad sin degradar capacidades generales.
- Aplicaciones que requieran contexto extenso: aprovechar la ventana declarada de hasta 128k tokens para resumir documentos largos y conversaciones multi-turno largas (si bien las evaluaciones se hicieron a 4k).

## Benchmarks y rendimiento
Resultados reportados en la tarjeta (lm-evaluation-harness + vllm, bf16, `max_model_len=4096`, `apply_chat_template`):

| Benchmark | Metrica | Muestras | Resultado |
|---|---|---|---:|
| GSM8K | exact_match strict | 1 319 | 85,60 % |
| GSM8K | exact_match flexible | 1 319 | 86,20 % |
| IFEval | prompt-level strict | 541 | 76,71 % |
| IFEval | inst-level strict | 541 | 82,97 % |
| IFEval | prompt-level loose | 541 | 77,63 % |
| IFEval | inst-level loose | 541 | 84,17 % |
| MMLU | acc | 14 042 | 69,34 % |
| WinoGrande | acc | 1 267 | 69,69 % |
| HellaSwag | acc / acc_norm | 10 042 | 54,25 % / 69,37 % |
| ARC-Challenge | acc / acc_norm | 1 172 | 58,11 % / 60,07 % |
| TruthfulQA (MC2) | acc | 817 | 57,11 % |

Desglose de MMLU:

| Categoría | Muestras | Exactitud |
|---|---:|---:|
| Social Sciences | 3 077 | 79,79 % |
| Other | 3 107 | 73,29 % |
| STEM | 3 153 | 64,38 % |
| Humanities | 4 705 | 63,23 % |
| Overall | 14 042 | 69,34 % |

No se han publicado resultados de benchmarks de MMAU/visión ni de HumanEval, MBPP o SWE-Bench en la información disponible. Tampoco se reportan comparativas directas con el modelo base Gemma 4 E4B.

## Requisitos de hardware
- VRAM estimada en bf16: el archivo `model.safetensors` pesa 15,9 GB, por lo que se requiere aproximadamente 16–18 GB de VRAM con `device_map="auto"` (estimación basada en tamaño de pesos; número de parámetros no confirmado).
- GGUF Q4_K_M (5,30 GB): cabe en GPUs consumer de 8 GB (RTX 3070/4060 Ti) con offload parcial; con 12–16 GB (RTX 4070/4080, RTX 5060 Ti, etc.) puede correr completamente en GPU.
- Projector multimodal F16 (990 MB): añade ~1 GB si se utiliza la entrada de imagen.
- GPU recomendadas: para bf16, A100 40/80 GB, H100 80 GB o RTX 4090 24 GB; para cuantización Q4_K_M, RTX 3060 12 GB o superior.
- Despliegue: `transformers` (con `attn_implementation="eager"` según el ejemplo del autor), `vllm` (usado en la evaluación), `Ollama` (Modelfile incluido), y GGUF compatible con `llama.cpp`.
- Latencia y throughput: no disponible (la tarjeta no ofrece mediciones).
- CPU: la Q4_K_M permitiría inferencia en CPU, pero no se documentan rendimientos concretos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (MMLU/GSM8K) | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| SixanAI Pro 1 | No disponible (base Gemma 4 E4B) | Hasta 128k (declarado) | 69,34 % / 86,20 % | Apache 2.0 | Hugging Face + GGUF + Ollama |
| google/gemma-4-E4B-it | No disponible en esta información | No disponible | No disponible | Apache 2.0 (según NOTICE) | Hugging Face |
| Otros fine-tunes de Gemma 4 E4B | No disponible | No disponible | No disponible | Depende del autor | No verificado |

No hay en la información proporcionada comparativas directas con modelos concretos alternativos ni datos de sus rendimientos, por lo que la comparación queda limitada al modelo base.

## Limitaciones y advertencias
- Repositorio con tracción nula (2 descargas, 0 "likes"): no existe validación comunitaria ni revisiones independientes.
- La tarjeta no detalla la arquitectura, número de parámetros ni composición del dataset de entrenamiento, lo que dificulta la reproducibilidad y la estimación precisa de recursos.
- El contexto de 128 000 tokens es una herencia declarada del modelo base; las evaluaciones publicadas se limitaron a 4 096 tokens, por lo que el comportamiento real en ventanas largas no está verificado.
- Los resultados de razonamiento y matemáticas son sólidos (GSM8K 86 %) pero el rendimiento en STEM (64,38 %) y Humanities (63,23 %) en MMLU es moderado, y TruthfulQA MC2 es 57,11 %, lo que sugiere riesgo de alucinación y desinformación factual.
- Idiomas: se declara multilingüe sin lista, por lo que no se garantiza la calidad en idiomas concretos, incluido el español.
- Riesgo de sesgos no evaluado: no hay informes de sesgo, toxicidad ni red-teaming público.
- Uso comercial permitido bajo Apache 2.0, pero el autor remite a términos de uso responsable (TERMS.md) que deben revisarse.
- La etiqueta `image-text-to-text` y el projector multimodal no se acompañan de descripción ni evaluación de tareas de visión; el soporte multimodal puede ser incompleto o experimental.
- Las pruebas de robustez frente a prompt injection son una declaración del autor y no hay resultados reproducibles de esos experimentos en la tarjeta.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/SixanAI/SixanAI-Pro-1
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Archivos referenciados en el repo (relativos): LICENSE, TERMS.md, NOTICE, Modelfile, config.json, generation_config.json, processor_config.json, tokenizer.json, tokenizer_config.json, chat_template.jinja
- No se han encontrado en la búsqueda web otros enlaces (paper, blog, demo) asociados al modelo.
