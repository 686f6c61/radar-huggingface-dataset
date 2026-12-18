# tekneenes/RaceOfTech-Bilge-9B-Instruct-v1-LoRA

## Resumen

RaceOfTech-Bilge-9B-Instruct-v1-LoRA es un adaptador LoRA de instrucciones y codigo en turco e ingles, desarrollado por el usuario independiente `tekneenes` sobre el modelo base BILGEM-AI/Bilge-9B-base de TUBITAK BILGEM (arquitectura Qwen3ForCausalLM, 9.220 millones de parametros totales). El fine-tune se realizo con QLoRA de rango 64 sobre 29.164 ejemplos unicos (13,91 millones de tokens) procedentes de datasets auditados con licencias Apache-2.0 y MIT, combinando instrucciones de codigo, depuracion, chat turco y Chain-of-Thought en turco.

El adaptador entrena 188.743.680 parametros (el 2,047% del total) en una unica epoca de 893 pasos sobre una NVIDIA L4 de 22 GB de VRAM, alcanzando una perdida de validacion final de 1,0061 y una precision media por token del 73,72%. Su relevancia radica en que es un fine-tune comunitario reproducible, con configuracion de entrenamiento y curva de convergencia documentadas, orientado a un nicho poco cubierto: asistencia en programacion y conversacion tecnica en turco. El autor advierte de que existe una version posterior (v2.2) con alineamiento RL y una media del 56,12% en cuatro tareas de benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3ForCausalLM) con adaptador PEFT LoRA |
| Parametros totales | 9.220.436.992 (modelo base); adaptador LoRA con 188.743.680 parametros entrenables (2,047%) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; `max_length=1536` durante el entrenamiento |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion y computo en bfloat16 (usada en entrenamiento e inferencia); el adaptador se distribuye en safetensors |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (enlace: https://bilge.gov.tr/license) |
| Formato de pesos | Adaptador PEFT en safetensors (repo de 0,4 GB); los pesos base estan en el repositorio BILGEM-AI/Bilge-9B-base |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 (`lora_alpha=128`, `lora_dropout=0.05`) aplicado sobre las siete proyecciones lineales del transformer Qwen3 que constituye el modelo base Bilge-9B-base. El entrenamiento uso cuantizacion 4-bit NF4 con doble cuantizacion y computo nativo en bfloat16, con enmascarado de perdida solo en los tokens del asistente (`completion_only_loss=True`). Se ejecuto una epoca de 893 pasos con batch efectivo de 32, longitud maxima de 1536 tokens y tasa de aprendizaje coseno de 1,0e-4, en una NVIDIA L4 de 22 GB con pico de VRAM de 8,53 GB y 543,4 minutos de duracion total.

El conjunto de datos final consta de 29.164 filas unicas (28.564 de entrenamiento y 600 de validacion) tras auditar 11 candidatos, descartar datasets corruptos o sin licencia y deduplicar por hash MD5. Las fuentes incluidas son CodeFeedback-Filtered-Instruction, CodeDebug-Instruct-v2-Reasoning, turkish-chat-max-25k, turkish-chat-sft-v4, Turkish-CoT-Instruct-Dataset y ultrachat_200k. Se eliminaron cadenas de etiquetas think y personajes ajenos, y las funciones Python pasaron validacion con `ast.parse()`. La curva de entrenamiento muestra una perdida de validacion que desciende de 1,0617 en el paso 100 a 1,0058 en el paso 700 y 1,0061 al final, con precision media por token estabilizada en torno al 73,7%.

## Capacidades

- Generacion de texto conversacional en turco e ingles con formato ChatML.
- Generacion y depuracion de codigo, con especial enfasis en Python (funciones optimizadas, manejo de excepciones como ZeroDivisionError).
- Razonamiento matematico paso a paso en turco (la model card cita aritmetica resuelta con `repetition_penalty=1.0`).
- Razonamiento encadenado (Chain-of-Thought) en turco, entrenado con Turkish-CoT-Instruct-Dataset.
- Respuestas sobre normativa turca, como explicaciones de la regulacion KVKK y diferencias entre codigos HTTP 401 y 403.
- Conversacion multi-turno en formato de chat con rol de sistema definible por prompt.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de pensamiento explicito.

## Casos de uso

- Asistencia a desarrolladores turcos: el modelo responde en turco a peticiones de codigo Python con funciones completas y depuracion de errores, gracias al entrenamiento combinado de CodeFeedback y CodeDebug-Instruct.
- Generacion de funciones de utilidad: peticiones como escribir una funcion `asal_mi(n)` optimizada se resuelven con codigo limpio y comentarios, segun los ejemplos de la model card.
- Tutoria de matematicas en turco: el modelo resuelve problemas aritmeticos paso a paso, adecuado para entornos educativos en turco siempre que se fije `repetition_penalty=1.0`.
- Chat de soporte tecnico en turco: con ventana de hasta 1536 tokens en entrenamiento y formato ChatML, puede gestionar conversaciones multi-turno sobre temas tecnicos y normativos (KVKK, codigos HTTP).
- Prototipado rapido en entornos con VRAM limitada: al ser un adaptador LoRA sobre base cuantizada 4-bit, se puede cargar en GPUs de gama media (el entrenamiento cupo en una L4 de 22 GB con pico de 8,53 GB).
- Base para fine-tunes comunitarios: el autor documenta la receta completa (datasets, hiperparametros, curva de perdida), lo que permite reproducir o extender el adaptador con nuevos datos turcos o de codigo.
- Evaluacion de modelos turcos en investigacion: sirve como referencia de fine-tune QLoRA reproducible con datos auditados y sin fuga de benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta version v1. La model card menciona que la version posterior RaceOfTech-Bilge-9B-Instruct-v2.2 alcanza una media del 56,12% en cuatro tareas, pero no se detallan los benchmarks concretos ni los resultados de la v1.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion 4-bit NF4, el modelo base de 9.220 millones de parametros ocupa aproximadamente 5-6 GB de pesos mas el adaptador (0,4 GB en el repo); el pico de VRAM documentado durante el entrenamiento fue de 8,53 GB en una L4 de 22 GB.
- GPU recomendadas: NVIDIA L4 (22 GB) es la GPU usada por el autor; tambien cabe en RTX 3090, RTX 4090, A10G, A100 y H100.
- Cabe en GPU de consumo: si, en GPUs con 8 GB o mas de VRAM usando cuantizacion 4-bit; en configuracion bfloat16 completa requiere aproximadamente 18-20 GB.
- Opciones de despliegue: el autor documenta Transformers con BitsAndBytesConfig y peft (PeftModel); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.
- Configuracion critica de inferencia: fijar `repetition_penalty=1.0` y `add_special_tokens=False` con `eos_token_id=1`; el `generation_config.json` del modelo base trae `repetition_penalty=1.1`, que suprime el token de parada `<|im_end|>` y degrada la aritmetica y la generacion de codigo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RaceOfTech-Bilge-9B-Instruct-v1-LoRA | 9.220M base + 188,7M adaptador | No disponible (entrenado con 1536) | Perdida de validacion 1,0061; sin benchmarks publicados | bilge-community-1.0 | Hugging Face (adaptador PEFT) |
| RaceOfTech-Bilge-9B-Instruct-v2.2 | Misma base Bilge-9B | No disponible | 56,12% media en 4 tareas (segun model card) | bilge-community-1.0 | Hugging Face (tambien en GGUF) |
| BILGEM-AI/Bilge-9B-base | 9.220M | No disponible | No disponible | bilge-community-1.0 | Hugging Face (modelo base) |

No se dispone de datos de benchmarks de la v1 ni de modelos comparables de terceros en la informacion proporcionada, por lo que la comparativa se limita a las variantes de la misma familia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; el modelo se entrena con datasets comunitarios en turco e ingles sin analisis de sesgo publicado.
- Riesgo de alucinacion: presente como en cualquier modelo de 9B sin alineamiento RL en esta version; el autor recomienda usar la v2.2 con alineamiento RL para mayor fiabilidad.
- Limitaciones de contexto e idioma: solo turco e ingles; la longitud de contexto maxima no esta documentada y el entrenamiento se hizo con 1536 tokens.
- Restricciones de licencia: licencia bilge-community-1.0 (https://bilge.gov.tr/license), distinta de las licencias open source habituales; es necesario revisar sus terminos antes de uso comercial.
- El modelo es un fine-tune comunitario independiente y no cuenta con el respaldo, certificacion ni validacion de TUBITAK ni de TUBITAK BILGEM, segun declara el propio autor.
- Configuracion de inferencia obligatoria: con `repetition_penalty=1.1` (valor por defecto del modelo base) el modelo no se detiene correctamente en `<|im_end|>` y empeora en aritmetica y codigo; hay que fijar `repetition_penalty=1.0`.
- Es un adaptador LoRA, no un modelo completo: requiere descargar y cargar el modelo base BILGEM-AI/Bilge-9B-base para funcionar.
- Version obsoleta: el autor recomienda la version v2.2 como reemplazo; la v1 tiene solo 47 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v1-LoRA
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Version posterior v2.2: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v2.2
- Version v2.2 en GGUF: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v2.2-GGUF
- Licencia Bilge Community 1.0: https://bilge.gov.tr/license
