# SpookyK/tactical-qwen3b-m32

## Resumen

`tactical-qwen3b-m32` es un ajuste fino (QLoRA) de `Qwen/Qwen2.5-3B-Instruct` desarrollado por SpookyK (Kyler Bergman) y publicado en formato GGUF Q4_K_M. No es un asistente generalista: está entrenado como **Macro Tactical Orchestrator** de baja latencia para arquitecturas de simulación jerárquica y autonomía en el borde (edge). En lugar de emitir controles de bajo nivel a alta frecuencia, lee resúmenes compactos de campo de batalla (respetando niebla de guerra) y emite intenciones de escuadrón en JSON estrictamente validado por esquema (`rationale`, `squad_0`, `squad_1`) a ~0,25 Hz, que a su vez dirigen una micro-cabeza de modelo del mundo neuronal INTACT-JEPA congelada (~2,4 ms en CPU) a 5 Hz.

El modelo se apoya en Qwen2.5-3B-Instruct como base y añade una aumentación de simetría geométrica de 180 grados (inversión de equipos) aplicada de forma independiente sobre un split de profesor sin fuga de datos (72 partidas, semillas 12000..12071; 2.556 turnos de entrenamiento y 300 de validación, con balance exacto 50/50 entre Team 0 y Team 1). El checkpoint seleccionado (época 2) alcanza `val_loss = 0.1921`, 100,0 % de validez de esquema en modo greedy y 84,17 % de precisión de zona.

Su relevancia actual radica en dos cosas: demuestra que un SLM de 3B cuantizado a Q4_K_M puede actuar como orquestador de alto nivel con salida estructurada fiable (100,0 % de esquemas válidos en 6.850 llamadas sobre 300 partidas no vistas) y hace explícita la limitación de licencia heredada (`qwen-research`), ofreciendo un hermano Apache 2.0 (`tactical-gemma4-e2b-m33`) con paridad estadística.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-3B-Instruct) con ajuste QLoRA; orquestador macro sobre micro-cabeza JEPA congelada |
| Parametros totales | 3B (modelo base Qwen2.5-3B-Instruct); el recuento del repo no está verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (4,99 BPW); artefacto de 1.929.911.040 bytes (1.840,51 MiB / 1,80 GiB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `qwen-research` (heredada de Qwen2.5-3B-Instruct, etiquetada como `other`) |
| Formato de pesos | GGUF (`tactical-qwen3b-m32-q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-3B-Instruct`, un transformer decoder-only de 3B parámetros, y se ajusta mediante QLoRA en 4 bits NF4 con `r = 16`, `lora_alpha = 32`, `lora_dropout = 0.05`, `lr = 2e-4`, schedule coseno y enmascarado de pérdida de entropía cruzada solo en la parte de completion. El pico de VRAM durante el entrenamiento fue de 3,95 GB en una RTX 3080 Ti (12 GB). No se reporta el número de tokens de entrenamiento ni la composición completa del dataset; el material describe 2.556 turnos de entrenamiento y 300 de validación procedentes de 72 partidas del split de profesor (semillas 12000..12071), sin solapamiento con las semillas de evaluación (9000..9099 y 9200..9299).

La innovación técnica principal es la **aumentación de simetría de 180 grados**: se aplica una inversión geométrica exacta de equipos de forma independiente sobre el split de profesor, manteniendo un balance 50/50 entre Team 0 y Team 1. Esto corrige el sesgo de lado observado en la versión anterior (m31), donde la adherencia al objetivo `z4` de Team 1 en `shifting_zone` era del 55,6 %; en m32 sube al 94,2 % (374/397). El modelo no emite controles de bajo nivel: produce JSON validado por esquema que dirige una micro-cabeza JEPA congelada (`intact_guarded_head_sym.onnx`, 2,40 ms de media en CPU) a 5 Hz, sin reentrenar la micro-cabeza. No se menciona RLHF ni DPO; el entrenamiento descrito es SFT con enmascarado de pérdida.

## Capacidades

- Generación de texto en inglés con salida estructurada JSON validada por esquema (`rationale`, `squad_0`, `squad_1`).
- Orquestación macro de escuadrones a ~0,25 Hz para simulaciones jerárquicas.
- Cumplimiento de esquema: 100,0 % de salidas válidas (6.850/6.850 llamadas en 300 partidas no vistas, 0 fallbacks).
- Razonamiento táctico de alto nivel sobre resúmenes de campo de batalla compatibles con niebla de guerra.
- Coordinación multi-paso dentro de una partida (intenciones por turno que la micro-cabeza ejecuta a 5 Hz).
- Compatibilidad con la API OpenAI `/v1/chat/completions` (recomendado `temperature: 0.0` y `response_format` con JSON Schema).
- Capacidad multilingüe: no disponible (solo inglés).
- No soporta visión, audio ni tool calling general; no es un asistente de chat ni de código.

## Casos de uso

- Simulación táctica jerárquica: el modelo actúa como capa macro que traduce resúmenes de estado en intenciones de escuadrón JSON, mientras una micro-cabeza JEPA congelada ejecuta el control fino a 5 Hz; es adecuado porque su salida es determinista y validada por esquema.
- Autonomía en el borde (edge): con 1,80 GiB en Q4_K_M y latencia media de 1.380,4 ms (p95 2.990,0 ms) por llamada, cabe en dispositivos con poca VRAM y puede ejecutarse en CPU para la micro-cabeza.
- Investigación en modelos del mundo: sirve como orquestador de bajo coste para probar políticas macro sobre un world model congelado sin reentrenarlo.
- Evaluación de robustez de salida estructurada: su 100,0 % de validez de esquema en 6.850 llamadas lo hace útil como referencia para pipelines que exigen JSON estricto.
- Prototipado de agentes multi-escuadrón: permite experimentar con coordinación de dos escuadrones (`squad_0`, `squad_1`) y reglas de conflicto lateral (96,55 % de adherencia en validación).
- Docencia y divulgación de QLoRA + simetría geométrica: el repositorio documenta el setup completo (r=16, NF4, pico 3,95 GB) y los resultados de ablación, útil como caso práctico reproducible.
- Benchmarking de orquestadores SLM: comparable con su hermano `tactical-gemma4-e2b-m33` (Apache 2.0) para medir paridad estadística (57,33 % vs. 53,67 %, Fisher p = 0,4114).

## Benchmarks y rendimiento

Evaluación sobre 300 partidas no vistas (semillas 9200..9299, 150 Team 0 / 150 Team 1) frente a `RuleMacro + ScriptedMicro` sin modificar, dirigiendo la micro-cabeza congelada `intact_guarded_head_sym.onnx` (2,40 ms de media en CPU):

| Misión (n) | W-L-D (T0/T1) | Win rate (IC 95 % Wilson) | p exacta | Fisher T0/T1 p | Dif. bajas neta | Adherencia obj. (T0 / T1) | SLM media / p95 (ms) |
|---|---|---|---|---|---|---|---|
| `shifting_zone` (100) | 64-36-0 (34/30) | 64,0 % [54,2 %, 72,7 %] | 0,0066 | 0,5323 | +0,70 ± 0,37 | 91,1 % (90,1 % / 92,1 %) | 1.454,1 / 2.972,2 |
| `force_preservation` (100) | 44-53-3 (26/18) | 44,0 % [34,7 %, 53,8 %] | 0,4168 | 0,1581 | -0,11 ± 0,35 | 74,8 % (86,1 % / 63,3 %) | 1.476,7 / 3.243,6 |
| `mid_match_pivot` (100) | 64-34-2 (34/30) | 64,0 % [54,2 %, 72,7 %] | 0,0032 | 0,5323 | +0,01 ± 0,33 | 98,4 % (98,7 % / 98,2 %) | 1.191,2 / 2.395,9 |
| Pooled (300) | 172-123-5 (94/78) | 57,33 % [51,7 %, 62,8 %] | 0,0051 | 0,0798 | +0,20 ± 0,20 | 87,8 % (91,4 % / 84,1 %) | 1.380,4 / 2.990,0 |

Comprobación de regresión en el estándar estático (semillas 9000..9019, n = 20): 60,0 % (12-7-1), +0,20 ± 0,76 de diferencia de bajas y 100,0 % de esquema en 450 llamadas. No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,80 GiB para el GGUF Q4_K_M (1.840,51 MiB); el modelo base completo en precisión original requiere bastante más, pero no se reporta cifra.
- GPU recomendadas: no se especifican; el entrenamiento se hizo en una RTX 3080 Ti (12 GB) con pico de 3,95 GB.
- Cabe en GPU de consumo: sí, con el GGUF Q4_K_M de 1,80 GiB cabe en GPUs de 4 GB o superiores; la micro-cabeza JEPA se ejecuta en CPU (2,40 ms de media).
- Opciones de despliegue: Ollama (`ollama run hf.co/SpookyK/tactical-qwen3b-m32` o `ollama create` con el `Modelfile` incluido), servidor compatible con OpenAI `/v1/chat/completions`; llama.cpp/vLLM/TGI no se mencionan explícitamente.
- Latencia y throughput: latencia por llamada del SLM de 1.380,4 ms de media y 2.990,0 ms p95 en el pool de 300 partidas; la micro-cabeza JEPA tarda 2,40 ms de media en CPU a 5 Hz.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `SpookyK/tactical-qwen3b-m32` | 3B (base Qwen2.5-3B-Instruct) | No disponible | 57,33 % pooled (n=300); 100,0 % esquema | `qwen-research` (`other`) | GGUF Q4_K_M en HF; Ollama |
| `SpookyK/tactical-qwen3b-m31` | 3B | No disponible | `shifting_zone` 40,0 % (n=20); `z4` Team 1 55,6 % | `qwen-research` | GGUF en HF (versión anterior) |
| `SpookyK/tactical-gemma4-e2b-m33` | 2B (familia Gemma) | No disponible | 53,67 % (paridad con m32, Fisher p = 0,4114) | Apache 2.0 | GGUF en HF |
| `Qwen/Qwen2.5-3B-Instruct` (base) | 3B | No disponible | No disponible en la información | `qwen-research` | HF; ampliamente disponible |

La diferencia clave entre m32 y m31 es la corrección de simetría lateral: m32 sube la adherencia `z4` de Team 1 de 55,6 % a 94,2 % y la tasa de victoria en `shifting_zone` de 40,0 % (n=20) a 64,0 % (n=100, p=0,0066). Frente al hermano Gemma, m32 tiene mejor tasa de victoria (57,33 % vs. 53,67 %) pero licencia restrictiva; el Gemma es Apache 2.0.

## Limitaciones y advertencias

- Especialización de dominio: está ajustado para coordinación táctica JSON en un entorno simulado; no es un asistente general de chat ni de código.
- Licencia `qwen-research` heredada de Qwen2.5-3B-Instruct: restringe el uso comercial; para producción comercial hay que evaluar el hermano Apache 2.0 (`tactical-gemma4-e2b-m33`).
- Techo en `force_preservation`: con los pesos congelados de la micro-crítica bajo reglas estándar, la tasa se queda en 44,0 % (por debajo de la paridad) aunque la intención macro sea mejor.
- Riesgo de alucinación en JSON: aunque el 100,0 % de esquemas son válidos, la validez de esquema no garantiza la corrección semántica de la intención; se recomienda `temperature: 0.0` y `response_format` con JSON Schema.
- Solo inglés: no hay soporte multilingüe declarado.
- Contexto no documentado: no se especifica la longitud de contexto, lo que limita el diseño de pipelines que dependan de ventanas largas.
- Sesgo lateral residual: aunque la simetría se corrigió, la adherencia de Team 1 en `force_preservation` (63,3 %) sigue por debajo de Team 0 (86,1 %).
- Uso en producción: el modelo depende de una micro-cabeza JEPA congelada externa (`intact_guarded_head_sym.onnx`); sin ella, la salida JSON no tiene efecto ejecutable.

## Enlaces

- Hugging Face: https://huggingface.co/SpookyK/tactical-qwen3b-m32
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Blog Milestone 3.3 (Parity Report): https://kylerbergman.com/blog/intact-jepa-milestone-3-3
- Blog Milestone 3.1: https://kylerbergman.com/blog/intact-jepa-milestone-3-1
- Versión anterior: https://huggingface.co/SpookyK/tactical-qwen3b-m31
- Hermano Apache 2.0: https://huggingface.co/SpookyK/tactical-gemma4-e2b-m33
- Showcase en GitHub: https://github.com/Kyler-dev/intact-jepa-showcase
- Web del autor: https://kylerbergman.com
