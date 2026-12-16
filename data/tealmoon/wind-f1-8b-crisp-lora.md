# tealmoon/wind-f1-8b-crisp-lora

## Resumen

Wind F1 8B Crisp LoRA es un adaptador LoRA de tipo PEFT publicado por el usuario tealmoon sobre el checkpoint base `unsloth/Qwen3-8B-Base-unsloth-bnb-4bit`, derivado de la familia Qwen3 de 8.000 millones de parametros. El adaptador se entrena con Unsloth y TRL en dos fases: un ajuste supervisado (SFT) sobre ejemplos conversacionales multi-turno de OpenHermes-2.5 y OpenAssistant/oasst2, seguido de una fase de optimizacion por preferencias (DPO) de 157 pasos sobre 2.500 pares de preferencia extraidos de argilla/dpo-mix-7k y pares anti-verbosidad de nvidia/HelpSteer2.

Su objetivo declarado es producir respuestas conversacionales directas y con poco relleno ("crisp"), usando la plantilla ChatML con los tokens especiales de inicio y fin de turno. Al ser un adaptador de rango 32 y alpha 64, el repositorio ocupa solo 0,4 GB, lo que permite aplicarlo sobre el modelo base sin duplicar pesos completos.

Es relevante como ejemplo de un pipeline reproducible de alineacion ligera sobre un modelo base sin RLHF nativo: no incorpora bloque de razonamiento ni rechazos de seguridad integrados, por lo que su comportamiento depende por completo del adaptador y de la envoltura externa que se le aplique. El modelo esta etiquetado unicamente en ingles y no declara licencia en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (r=32, lora_alpha=64) |
| Parametros totales | 8B en el modelo base; adaptador LoRA de rango 32 (tamano de repo 0,4 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Base en 4 bits (bnb-4bit) segun el checkpoint base; el adaptador se distribuye en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), libreria peft |
| Modelo base | unsloth/Qwen3-8B-Base-unsloth-bnb-4bit |
| Plantilla de chat | ChatML (tokens de inicio y fin de turno) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se monta sobre un transformer decoder-only de la familia Qwen3 con 8.000 millones de parametros, cargado en cuantizacion de 4 bits mediante bitsandbytes a traves del checkpoint de Unsloth. El adaptador LoRA tiene rango 32 y alpha 64, y se entrena con la libreria Unsloth junto a TRL.

El entrenamiento consta de dos etapas. La primera es un ajuste supervisado (SFT) sobre ejemplos de chat multi-turno curados de `teknium/OpenHermes-2.5` y `OpenAssistant/oasst2`, formateados con la plantilla ChatML. La segunda es una etapa de DPO con 157 pasos de optimizacion sobre 2.500 pares de preferencia que combinan `argilla/dpo-mix-7k` y pares anti-verbosidad derivados de `nvidia/HelpSteer2`, disenados para penalizar respuestas largas y redundantes. No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni hiperparametros adicionales como tasa de aprendizaje o longitud de secuencia.

## Capacidades

- Generacion de texto conversacional en ingles con respuestas concisas y directas, segun el objetivo declarado del adaptador.
- Conversacion multi-turno mediante la plantilla ChatML.
- Ajuste de estilo hacia menor verbosidad gracias a los pares anti-verbosidad de HelpSteer2 en la fase DPO.
- Razonamiento y codigo heredados del modelo base Qwen3-8B, aunque no verificados en la ficha.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; la ficha advierte de que el adaptador no incluye bloques de razonamiento nativos (etiquetas think).
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Modo thinking: no incluido; el autor indica explicitamente que, al partir de un checkpoint base y no de un modelo instruct/RLHF oficial, no hay bloque de razonamiento nativo.
- Rechazos de seguridad integrados: no incluidos; deben anadirse mediante envoltura externa.

## Casos de uso

- Asistentes conversacionales concisos en ingles: el adaptador esta optimizado para respuestas directas con poco relleno, adecuado en interfaces donde la brevedad reduce coste de tokens y mejora la legibilidad.
- Generacion de respuestas FAQ y soporte de primer nivel: la plantilla ChatML y el entrenamiento multi-turno permiten gestionar intercambios encadenados en dominios acotados, siempre que se anada una capa de moderacion externa.
- Prototipado rapido de chatbots sobre el checkpoint base: al ser un adaptador de 0,4 GB, se puede cargar sobre el modelo base ya desplegado y comparar comportamiento sin reentrenar pesos completos.
- Investigacion en alineacion ligera: sirve como referencia reproducible de un pipeline SFT + DPO con Unsloth y TRL sobre un modelo base de 8B, util para estudiar el efecto de pares anti-verbosidad.
- Generacion de resumenes y respuestas tecnicas breves: la penalizacion de verbosidad en DPO favorece salidas compactas en tareas de sintesis.
- Evaluacion comparativa de adaptadores LoRA: su rango 32 y alpha 64 permiten experimentar con fusion de adaptadores o ajustes adicionales sobre la misma base.
- Despliegue en entornos con VRAM limitada: al combinarse con el base en 4 bits, el conjunto puede ejecutarse en GPUs de consumo, lo que facilita pruebas locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 8B en 4 bits requiere aproximadamente 5-6 GB de VRAM para los pesos, mas overhead de activaciones y cache KV; en fp16 el base completo ronda los 16 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en fp16 o 4 bits.
- GPU de consumo: cabe en GPUs de 12-16 GB si se usa el base en 4 bits; en 8 GB es ajustado y depende de la longitud de contexto y del batch.
- Opciones de despliegue: transformers con peft (uso documentado en la ficha), vLLM con soporte de adaptadores LoRA, llama.cpp/Ollama si se fusiona el adaptador y se convierte a GGUF, TGI con adaptadores.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wind F1 8B Crisp LoRA | 8B base + LoRA r=32 | no disponible | SFT + DPO anti-verbosidad | no disponible | Hugging Face (30 descargas) |
| Qwen3-8B instruct oficial | 8B | no disponible en esta ficha | Instruct con RLHF y modo thinking | no disponible en esta ficha | Hugging Face |
| Adaptadores LoRA comunitarios sobre Qwen3-8B | 8B base + LoRA | depende del base | Variables | variable | Hugging Face |

La comparativa se limita a alternativas de la misma familia y tamano; no se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre OpenHermes-2.5, oasst2, dpo-mix-7k y HelpSteer2, hereda los sesgos de esos datasets.
- Riesgo de alucinacion: presente como en cualquier modelo de 8B; no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto e idioma: solo ingles etiquetado; la longitud de contexto no se especifica en la ficha.
- Ausencia de bloque de razonamiento nativo: el autor advierte de que, al partir de un checkpoint base, no hay etiquetas think ni modo de razonamiento integrado.
- Sin rechazos de seguridad integrados: requiere moderacion o system prompt externo para uso publico.
- Restricciones de licencia: la licencia del adaptador no esta declarada; deben revisarse las licencias del checkpoint base y de los datasets de entrenamiento antes de distribucion publica o comercial.
- Caveat de produccion: es un adaptador PEFT, no un modelo autonomo; requiere cargar el base `unsloth/Qwen3-8B-Base-unsloth-bnb-4bit` y aplicar la plantilla ChatML correctamente.
- Repositorio con muy poca traccion (30 descargas, 1 like) y sin validacion externa publicada.

## Enlaces

- Hugging Face: https://huggingface.co/tealmoon/wind-f1-8b-crisp-lora
- Modelo base: https://huggingface.co/unsloth/Qwen3-8B-Base-unsloth-bnb-4bit
- Dataset OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset OpenAssistant/oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset argilla/dpo-mix-7k: https://huggingface.co/datasets/argilla/dpo-mix-7k
- Dataset nvidia/HelpSteer2: https://huggingface.co/datasets/nvidia/HelpSteer2
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
