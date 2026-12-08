# Victor9944/lab21-qwen3-0.6b-logix-lora

## Resumen

Lab21-qwen3-0.6b-logix-lora es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base Qwen/Qwen3-0.6B, desarrollado por el usuario Victor9944 en el contexto de AI in Action LAB 21. Su proposito es especializar un modelo pequeno de 0,6 mil millones de parametros en la emision de decisiones de tool calling estructuradas segun el formato LogiX, es decir, generar bloques `<tool_call>...</tool_call>` correctamente formados en lugar de texto libre.

El adaptador emplea PEFT con rango 16, alpha 32 y dropout 0,05 aplicado a todas las capas lineales, con 10.092.544 parametros entrenables. Se entrena sobre trazas sinteticas de tool calling (sin datos reales de usuarios) durante 1 epoca y 130 pasos, supervisando unicamente el bloque final de tool call, que representa el 3,1% de los tokens. El resultado reportado por el autor es un salto de 0,27 a 1,00 en tool pass^k sobre tareas de desarrollo, aunque en distribucion.

Es relevante porque demuestra que un modelo de 0,6B puede especializarse de forma barata (un solo adaptador de ~0,1 GB) para tareas de function calling con formato estricto, habilitando despliegues en entornos con recursos muy limitados. No obstante, la evaluacion es in-distribution y la licencia no esta declarada, lo que limita su uso en produccion sin verificacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA sobre todas las capas lineales |
| Parametros totales | ~0,6B (modelo base) + 10.092.544 parametros entrenables del adaptador |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-0.6B) |
| Tipos de cuantizacion | no disponible en el adaptador; existen builds GGUF en Victor9944/lab21-qwen3-0.6b-logix-gguf |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT/LoRA); GGUF en repo separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-0.6B, un transformer decoder-only. La configuracion LoRA es r=16, alpha=32, dropout 0,05, all-linear, learning rate 2e-4 con scheduler coseno, 1 epoca (130 pasos), batch efectivo 8, max_length 1536, seed 21 y precision bf16. La innovacion principal es la estrategia de enmascarado de perdida: solo se supervisan los tokens del bloque final `<tool_call>...</tool_call><|im_end|>` de cada decision, lo que constituye el 3,1% de los tokens totales. Esto concentra el aprendizaje en el formato de salida estructurado.

Los datos de entrenamiento son trazas sinteticas de tool calling LogiX generadas en el laboratorio, sin datos reales de usuarios. No se menciona RLHF ni DPO. El adaptador debe usarse con `enable_thinking=False` en el chat template, lo que indica que el modo de razonamiento extendido del base Qwen3 no forma parte del comportamiento entrenado.

## Capacidades

- Generacion de decisiones de tool calling en formato LogiX mediante bloques `<tool_call>...</tool_call>`.
- Function calling estructurado con salida parseable.
- Generacion de texto conversacional (heredada del base Qwen3-0.6B).
- Capacidad de SQL como comprobacion de regresion (pass^k 0,42 en dev).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Modo thinking: no soportado segun las instrucciones del autor (`enable_thinking=False`).
- Vision, audio y otras modalidades: no disponibles.

## Casos de uso

- Enrutamiento de llamadas a herramientas en asistentes ligeros: el adaptador emite bloques de tool call parseables, adecuado para un orquestador que decide que funcion invocar en cada turno con bajo coste computacional.
- Despliegue en dispositivos de borde o entornos con poca VRAM: al ser un adaptador sobre un modelo de 0,6B, puede ejecutarse en CPU o GPU consumer con cuantizacion GGUF.
- Prototipado rapido de pipelines de function calling: sirve para validar el formato LogiX y la logica de parseo antes de escalar a modelos mayores.
- Generacion de consultas SQL en flujos internos: el autor reporta pass^k 0,42 en tareas SQL de regresion, util como asistente de borrador con revision humana.
- Investigacion sobre especializacion mediante LoRA: ejemplo reproducible de entrenamiento con supervision selectiva (3,1% de tokens) y su efecto en tareas estructuradas.
- Automatizacion de agentes de un solo paso: para tareas donde la decision de herramienta es acotada y el contexto no requiere ventanas largas.

## Benchmarks y rendimiento

Resultados reportados por el autor en tareas de desarrollo (k=3, mismas 6 familias de tareas que el entrenamiento, por tanto in-distribution):

| Modelo | Tool pass^k | SQL pass^k (regresion) |
|---|---|---|
| Base Qwen3-0.6B, mejor prompt (few-shot) | 0,27 | 0,18 |
| LoRA adapter (zero-shot) | 1,00 | 0,42 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1,5-2 GB en fp16 para el base de 0,6B; menos de 1 GB con cuantizacion de 4 bits. El adaptador anade ~0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) e incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente todas las GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp/Ollama mediante los builds GGUF del repo Victor9944/lab21-qwen3-0.6b-logix-gguf; vLLM o TGI con soporte de adaptadores PEFT; transformers + peft para carga directa del adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lab21-qwen3-0.6b-logix-lora | ~0,6B + LoRA | no disponible | especializado LogiX | no disponible | Hugging Face |
| Qwen/Qwen3-0.6B (base) | 0,6B | no disponible | generico, via prompt | no disponible | Hugging Face |
| Modelos de 0,5-1B para function calling | variable | variable | variable | variable | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluacion in-distribution: las tareas de dev pertenecen a las mismas 6 familias que el entrenamiento, por lo que el 1,00 de tool pass^k no garantiza generalizacion a tareas nuevas.
- Licencia no declarada: no se puede asumir uso comercial sin verificacion explicita.
- Idiomas soportados no especificados; el comportamiento multilingue no esta validado.
- Longitud de contexto no documentada en la ficha del adaptador.
- Entrenado solo sobre el bloque final de tool call (3,1% de tokens), lo que puede degradar el formato en conversaciones largas o con contexto no visto.
- No soporta modo thinking; debe usarse con `enable_thinking=False`.
- Riesgo de alucinacion inherente a un modelo de 0,6B, especialmente en razonamiento complejo o SQL.
- Datos sinteticos: posibles sesgos del generador de trazas, no representativos de trafico real.
- Repo con 0 descargas y 0 likes: sin validacion de la comunidad.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/Victor9944/lab21-qwen3-0.6b-logix-lora
- Hugging Face (builds GGUF): https://huggingface.co/Victor9944/lab21-qwen3-0.6b-logix-gguf
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
