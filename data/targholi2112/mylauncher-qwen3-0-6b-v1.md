# targholi2112/mylauncher-qwen3-0.6b-v1

## Resumen

`mylauncher-qwen3-0.6b-v1` es un ajuste fino (LoRA) del modelo `Qwen/Qwen3-0.6B` de Alibaba, desarrollado por el usuario `targholi2112` y empaquetado como bundle `.litertlm` para su uso en el launcher de Android **MyLauncher2**. El modelo esta especializado en tareas de asistente en dispositivo con respuestas JSON estrictas: acciones de lanzador (`open_app`, `set_alarm`, `set_timer`, `create_note`, etc.), planes multi-paso, resumen de notificaciones, preguntas y respuestas sobre notas y respuestas conversacionales breves.

La relevancia de este modelo radica en su enfoque en inferencia local en Android mediante LiteRT-LM, con un tamano de artefacto de ~586 MiB cuantizado a INT8 y una ventana de contexto de 1024 tokens. Es un modelo bilingue persa/ingles (con soporte de Finglish, persa escrito con alfabeto latino) pensado para prompts compactos y salidas estructuradas, no para generacion abierta de proposito general.

Al estar basado en Qwen3-0.6B, hereda la arquitectura transformer densa del modelo original, pero con un ajuste especifico para el esquema de acciones del launcher. Su licencia MIT permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3-0.6B) |
| Parametros totales | ~0.6B (modelo base Qwen3-0.6B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens de cache; prefill de 512 tokens |
| Tipos de cuantizacion | INT8 pesos + FP32 activaciones (`dynamic_wi8_afp32`) |
| Idiomas soportados | Persa (fa), ingles (en), Finglish (persa en alfabeto latino) |
| Licencia | MIT |
| Formato de pesos | `.litertlm` (bundle LiteRT-LM); tamano ~586 MiB (614.121.472 bytes) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-0.6B`, un transformer denso de aproximadamente 600 millones de parametros. Sobre esa base se aplico un ajuste fino con **MLX LoRA** durante 600 iteraciones, con `batch_size=4`, `learning_rate=1e-4`, `num_layers=16` y enmascaramiento de prompt (`--mask-prompt`). El conjunto de entrenamiento consta de **2.418 registros validados** distribuidos en cinco categorias: `action`, `notes_qa`, `summarization`, `chat` y `plan`.

La exportacion se realizo con la cadena de herramientas de Google LiteRT: `litert-torch==0.11.1`, `litert-lm-builder==0.21.0`, `ai-edge-litert==2.4.1`, `litert-converter==0.6.0` y `litert-quantizer==0.12.0`. La receta de cuantizacion es `dynamic_wi8_afp32` (pesos INT8, activaciones FP32), con `prefill_lengths=512`, `cache_length=1024` y objetivo `cpu_gpu`. Se opto por INT8 en lugar de INT4 porque la variante `dynamic_wi4b32_afp32` provoca un error de tensor INT4 con escala cero en XNNPACK sobre CPU.

El prompt de sistema recomendado es compacto y desactiva el modo de razonamiento de Qwen3 ("thinking disabled"), lo que reduce el coste de prefill y mejora la precision en el esquema JSON del launcher.

## Capacidades

- Generacion de acciones de lanzador en JSON estricto: `open_app`, `set_alarm`, `set_timer`, `create_note`, `set_reminder`, `call`, `send_sms`, `send_app_message`, `toggle_setting`, `adjust_level`, `start_focus`, `stop_focus`, `query_app_usage`, `open_system_settings`, entre otras.
- Generacion de planes multi-paso con esquema `{"plan":[...]}` (con precision limitada, ver limitaciones).
- Resumen de notificaciones (`summarize_notifications`) y respuestas fundamentadas (`answer`).
- Preguntas y respuestas sobre notas del usuario (`query_notes` o `answer` fundamentado).
- Respuestas conversacionales breves en persa, ingles y Finglish.
- Soporte bilingue persa/ingles con mezcla de Finglish.
- Salida estructurada JSON como formato principal, con prompt de sistema compacto.
- No soporta tool calling generico fuera del esquema del launcher, ni vision, audio o modo de razonamiento activado.

## Casos de uso

- **Asistente de voz/texto en launcher Android**: el modelo traduce una peticion del usuario ("pon una alarma a las 7") en una accion JSON ejecutable por el launcher, con una latencia media de ~37 s en CPU de gama media (Kirin 970), adecuada para interacciones no criticas en tiempo real.
- **Automatizacion de acciones del sistema**: abrir aplicaciones, ajustar niveles, activar modo concentracion o consultar uso de apps mediante comandos en persa o ingles, con salida JSON directamente parseable por la app.
- **Resumen de notificaciones en el dispositivo**: el modelo condensa notificaciones acumuladas en un resumen breve sin enviar datos a la nube, lo que preserva la privacidad del usuario.
- **Preguntas y respuestas sobre notas personales**: consultas del tipo "que apunte ayer sobre la reunion" resueltas localmente con `query_notes`, con 96,7% de precision en accion y parametros en la evaluacion offline.
- **Creacion de recordatorios y notas por voz**: integracion en flujos de dictado donde el usuario describe una tarea y el modelo genera la accion `create_note` o `set_reminder` con los parametros extraidos.
- **Asistente conversacional offline**: respuestas breves a preguntas simples en persa o ingles sin conexion, util en escenarios de conectividad limitada o para usuarios con requisitos de privacidad.
- **Envio de mensajes por SMS o apps de mensajeria**: generacion de acciones `send_sms` y `send_app_message` con destinatario y cuerpo extraidos del prompt, integrable en el flujo de contacto del launcher.

## Benchmarks y rendimiento

Evaluacion offline sobre `eval_gold.jsonl` (250 registros):

| Metrica | Resultado | Mejora vs v1 |
|---|---|---|
| `json_validity` | 0.800 (200/250) | no disponible |
| `action_accuracy` | 0.652 (163/250) | +10.0 pp |
| `param_accuracy` | 0.620 (155/250) | +14.8 pp |

Desglose por categoria (evaluacion offline):

| Categoria | Registros | JSON valido | Accion y parametros |
|---|---|---|---|
| `notes_qa` | 60 | 60/60 | 58/60 (96.7%) |
| `summarization` | 40 | 38/40 | 37/40 (92.5%) |
| `action` | 82 | 48/82 | 48/82 accion (58.5%), 40/82 params (48.8%) |
| `chat` | 30 | 23/30 | 16/30 (53.3%) |
| `plan` | 38 | 31/38 | 4/38 (10.5%) |

Evaluacion en dispositivo real (`BLA-L29`, 5.5 GB RAM, `litertlm-android:0.20.1`, suite curada de 40 items bilingues, 20 persa + 20 ingles/Finglish, 0 crashes / 0 OOM / 0 timeouts):

| Metrica | Resultado | vs v1 |
|---|---|---|
| `valid_json` | 38/40 (95.0%) | 80.0% |
| `action_match` | 30/40 (75.0%) | 49.5% |
| Latencia media | 37.387 ms | no disponible |
| Latencia mediana | 35.755 ms | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- **VRAM/RAM estimada para inferencia**: ~586 MiB para el bundle `.litertlm` cuantizado a INT8, mas overhead del runtime LiteRT-LM; en dispositivo probado con 5.5 GB de RAM total.
- **GPU recomendadas**: no se especifican GPU de escritorio; el objetivo es CPU/GPU/NPU de Android. Se recomienda aceleracion GPU/NPU donde este disponible para reducir la latencia de ~30-46 s por consulta en CPU.
- **Dispositivo de referencia**: Huawei `BLA-L29` (Kirin 970), con latencia media de 37,4 s y mediana de 35,8 s en CPU XNNPACK.
- **Opciones de despliegue**: LiteRT-LM (`com.google.ai.edge.litertlm:litertlm-android:0.20.1`) con `Backend.CPU()` o `Backend.GPU()` cuando este soportado; `maxNumTokens = 1024`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- **Latencia y throughput estimados**: ~30-46 s por consulta (prefill + decode) en CPU de gama media; no se reporta throughput en tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mylauncher-qwen3-0.6b-v1` | ~0.6B | 1024 tokens | Asistente de launcher Android, JSON estricto, persa/ingles/Finglish | MIT | Hugging Face, formato `.litertlm` |
| `Qwen/Qwen3-0.6B` (base) | ~0.6B | mayor que 1024 (segun model card original) | LLM generalista multilingue | Apache 2.0 (segun modelo base) | Hugging Face, safetensors |
| Otros modelos on-device de ~0.5-1B (p. ej. Gemma 3 1B, Llama 3.2 1B) | 1B | variable | LLM generalista on-device | licencias propias | Hugging Face, formatos LiteRT/GGUF |

La comparativa detallada con alternativas concretas no esta disponible en la informacion proporcionada. El modelo se diferencia de su base por el ajuste especifico al esquema JSON del launcher y por el empaquetado LiteRT-LM para Android, a costa de una ventana de contexto reducida a 1024 tokens.

## Limitaciones y advertencias

- **Latencia en CPU**: en CPUs Android de gama media (Kirin 970 / `BLA-L29`) el prefill + decode tarda ~30-46 s por consulta; se recomienda aceleracion GPU/NPU cuando este disponible.
- **Planes multi-paso poco fiables**: la categoria `plan` obtiene solo 10,5% de precision en accion y parametros en `eval_gold.jsonl` y 33,3% en la suite curada en dispositivo; no es adecuada para planes complejos.
- **Acciones y chat con precision limitada**: `action` obtiene 58,5% de precision en accion y 48,8% en parametros; `chat` 53,3%. El modelo no es fiable para generacion abierta ni para acciones fuera del esquema entrenado.
- **Riesgo de alucinacion en JSON**: un 20% de las salidas offline no son JSON valido (0,800 de `json_validity`), por lo que el consumidor debe validar y manejar errores de parseo.
- **Contexto corto**: 1024 tokens de cache y 512 de prefill limitan conversaciones largas y documentos extensos.
- **Cobertura idiomatica estrecha**: solo persa, ingles y Finglish; no hay soporte declarado para otros idiomas.
- **Cuantizacion INT8 obligatoria**: la variante INT4 (`dynamic_wi4b32_afp32`) provoca un error de tensor INT4 con escala cero en XNNPACK sobre CPU, lo que impide reducir mas el tamano del artefacto en ese backend.
- **Licencia MIT**: permite uso comercial sin restricciones significativas, pero el modelo base Qwen3-0.6B tiene su propia licencia (Apache 2.0 segun la model card original) que conviene verificar.
- **Madurez**: 10 descargas y 0 likes en Hugging Face; no hay pipeline declarado ni resultados de benchmarks estandar publicados.

## Enlaces

- Hugging Face: https://huggingface.co/targholi2112/mylauncher-qwen3-0.6b-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- LiteRT-LM (runtime Android): no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
- Repositorio de MyLauncher2: no disponible en la informacion proporcionada
