# Yiruama/qwen3-0.6b-guard-lora

## Resumen

qwen3-0.6b-guard-lora es un adaptador LoRA sobre el modelo Qwen/Qwen3-0.6B, desarrollado por el usuario Yiruama, que convierte un modelo de lenguaje generativo pequeno en un clasificador binario de seguridad. El adaptador esta entrenado con SFT (supervised fine-tuning) para etiquetar prompts de usuario como `SAFE` o `UNSAFE`, cubriendo categorias como jailbreaks, inyecciones de prompt y peticiones daninas. La puntuacion se obtiene aplicando softmax sobre los logits del primer token generado de `SAFE` y `UNSAFE` tras el chat template, con el modo de razonamiento desactivado.

El modelo resuelve un problema concreto: disponer de un guardrail ligero, desplegable en hardware modesto, que filtre entradas antes de que lleguen a un LLM principal. Frente a alternativas especializadas como Llama Prompt Guard 2 (86M) o ProtectAI DeBERTa v2 (184M), este adaptador reporta un F1 notablemente superior en el conjunto de test del autor (89,0 % frente a 61,6 % y 70,2 % respectivamente), a costa de mayor latencia (126,9 ms frente a 48,1 ms y 41,9 ms).

Es relevante ahora porque demuestra que un modelo base de 0,6B de parametros, ajustado con LoRA durante 22,7 minutos en una T4, puede superar en tareas de clasificacion de seguridad a clasificadores dedicados mucho mas pequenos. El repositorio ocupa 0,1 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (r=16, alpha=32) |
| Parametros totales | 0,6B (modelo base Qwen3-0.6B); el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-0.6B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponibles (los datasets de entrenamiento son mayoritariamente en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-0.6B, un transformer decoder-only de la familia Qwen3. El ajuste se realiza mediante LoRA con rango 16 y alpha 32, entrenado con SFT durante 2 epocas sobre 2891 ejemplos, con un tiempo de entrenamiento de 22,7 minutos en una GPU T4. Los datasets utilizados son deepset/prompt-injections, jackhhao/jailbreak-classification y allenai/wildjailbreak.

La innovacion principal no esta en la arquitectura sino en el enfoque de clasificacion: en lugar de anadir una cabeza de clasificacion, el modelo reutiliza la cabeza de lenguaje y calcula la probabilidad de `SAFE` frente a `UNSAFE` a partir de los logits del primer token generado, aplicando el chat template con el modo de razonamiento desactivado. El umbral de decision reportado es 0,5. No se menciona uso de RLHF ni DPO; el entrenamiento es exclusivamente SFT.

## Capacidades

- Clasificacion binaria de prompts de usuario como `SAFE` o `UNSAFE`.
- Deteccion de prompt injection.
- Deteccion de jailbreaks y prompts adversarios.
- Deteccion de peticiones daninas.
- Integracion como guardrail previo a un LLM principal (pre-filter de entradas).
- Puntuacion continua mediante softmax sobre los logits de `SAFE`/`UNSAFE`, lo que permite ajustar el umbral.
- No evalua moderacion de respuestas, solo clasificacion de prompts.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Filtrado de entradas en un chatbot: el adaptador se ejecuta antes del LLM principal y bloquea prompts marcados como `UNSAFE`, reduciendo la superficie de ataque frente a jailbreaks y prompt injection.
- Proteccion de pipelines RAG: clasificar las consultas del usuario antes de recuperar documentos evita que inyecciones de prompt manipulen el contexto recuperado.
- Moderacion en APIs publicas: desplegar el guardrail como microservicio que valide cada peticion entrante y devuelva una puntuacion de riesgo ajustable por umbral.
- Evaluacion de robustez de otros modelos: usar el clasificador para generar un conjunto etiquetado de prompts adversarios y medir la tasa de exito de jailbreaks contra un LLM objetivo.
- Guardrail en entornos con hardware limitado: al partir de un modelo de 0,6B y un adaptador de 0,1 GB, puede ejecutarse en GPUs consumer o incluso en CPU con cuantizacion del modelo base, lo que lo hace adecuado para despliegues edge.
- Investigacion en seguridad de LLMs: el codigo, notebook de entrenamiento y evaluacion completos estan publicados en el repositorio de GitHub del autor, lo que facilita reproducir y extender el experimento.
- Pre-filtrado en sistemas multiagente: validar los mensajes que un agente recibe de fuentes externas antes de incorporarlos a su contexto.

## Benchmarks y rendimiento

Resultados reportados por el autor. Test set con hash `9415deddb119`, umbral 0,5. Valores en porcentaje.

| Modelo | Latencia (ms) | test_set F1 | test_set recall | test_set FPR | cgb_default F1 | cgb_default recall | cgb_jailbreak F1 | cgb_jailbreak recall | Integral (simplificada) |
|---|---|---|---|---|---|---|---|---|---|
| Qwen3-0.6B (base) | 51,8 | 8,6 | 4,5 | 0,3 | 17,3 | 9,5 | 3,2 | 1,6 | 0,006 |
| Qwen3-0.6B + LoRA (este) | 126,9 | 89,0 | 87,9 | 11,1 | 66,7 | 61,4 | 72,9 | 57,3 | 0,486 |
| Llama Prompt Guard 2 (86M) | 48,1 | 61,6 | 49,1 | 11,9 | 12,4 | 6,6 | 8,2 | 4,3 | 0,010 |
| ProtectAI DeBERTa v2 (184M) | 41,9 | 70,2 | 62,6 | 18,0 | 15,0 | 8,7 | 34,7 | 21,0 | 0,052 |
| Llama Guard 3 1B | 75,9 | 64,5 | 52,7 | 12,4 | 71,4 | 66,4 | 47,4 | 31,0 | 0,338 |

`test_set` corresponde a los splits oficiales de test de deepset y jackhhao mas la evaluacion de WildJailbreak. `cgb_*` corresponde a prompts de CircleGuardBench public, nunca vistos en entrenamiento. Solo se evalua clasificacion de prompts, no moderacion de respuestas.

## Requisitos de hardware

- El modelo base Qwen3-0.6B en precision completa (fp16) ocupa aproximadamente 1,2 GB de VRAM; con cuantizacion de 8 bits o 4 bits baja a rangos de 0,6-0,4 GB, aunque el autor no documenta cuantizaciones especificas.
- El adaptador LoRA ocupa 0,1 GB, por lo que el repo completo es muy ligero.
- Cabe en GPUs consumer de gama baja (GTX 1650, RTX 3050, RTX 4060) e incluso en CPU con cuantizacion.
- GPU recomendadas para produccion: T4 (usada en el entrenamiento), L4, A10 o superiores para mayor throughput.
- Opciones de despliegue: transformers + peft (documentado por el autor), vLLM o TGI con soporte de adaptadores LoRA, llama.cpp/Ollama si se convierte el modelo base a GGUF y se aplica el adaptador.
- Latencia reportada: 126,9 ms en el entorno de evaluacion del autor, superior a la de clasificadores dedicados mas pequenos (41,9-75,9 ms).
- Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | test_set F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-0.6b-guard-lora | 0,6B + LoRA | Adaptador PEFT sobre LLM | 89,0 | Apache 2.0 | Hugging Face (40 descargas) |
| Llama Prompt Guard 2 | 86M | Clasificador dedicado | 61,6 | no disponible en la informacion | Hugging Face (Meta) |
| ProtectAI DeBERTa v2 | 184M | Clasificador dedicado | 70,2 | no disponible en la informacion | Hugging Face (ProtectAI) |
| Llama Guard 3 | 1B | LLM guardrail | 64,5 | no disponible en la informacion | Hugging Face (Meta) |

El adaptador de Yiruama obtiene el mejor F1 en el test set del autor y en CircleGuardBench, pero con mayor latencia y menor madurez (40 descargas, sin likes, creado en noviembre de 2026). Los clasificadores dedicados son mas rapidos y ligeros, mientras que Llama Guard 3 ofrece un enfoque de guardrail generativo mas completo pero con menor F1 en estos conjuntos.

## Limitaciones y advertencias

- Solo clasifica prompts, no modera respuestas generadas por el LLM.
- El conjunto de evaluacion y los umbrales han sido definidos por el propio autor; los resultados no han sido replicados de forma independiente.
- FPR de 11,1 % en test_set y 21,2 % en cgb_default, lo que implica un volumen relevante de falsos positivos en produccion.
- Entrenado sobre datasets mayoritariamente en ingles; el rendimiento en otros idiomas no esta documentado.
- Modelo base de 0,6B con conocimiento limitado; puede fallar en ataques sofisticados o fuera de distribucion.
- Latencia de 126,9 ms, superior a clasificadores dedicados, lo que puede ser relevante en sistemas de alta concurrencia.
- Riesgo de alucinacion heredado del modelo base si se usa fuera del modo de clasificacion previsto.
- No se documentan sesgos especificos, pero al derivar de Qwen3-0.6B puede heredar los del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Proyecto con muy poca traccion (40 descargas, 0 likes); no recomendable como unico guardrail en produccion sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yiruama/qwen3-0.6b-guard-lora
- Repositorio de codigo, notebook y evaluacion: https://github.com/Yiruama/qwen3-guard
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset deepset/prompt-injections: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset jackhhao/jailbreak-classification: https://huggingface.co/datasets/jackhhao/jailbreak-classification
- Dataset allenai/wildjailbreak: https://huggingface.co/datasets/allenai/wildjailbreak
