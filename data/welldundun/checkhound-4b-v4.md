# WellDunDun/checkhound-4b-v4

## Resumen

Checkhound-4B v4 es un adaptador LoRA de rango 32 (259,6 MB en safetensors) entrenado sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por WellDunDun. Su funcion es actuar como guardrail de seguridad para agentes: clasifica en tres vias (benigno, inyeccion de prompt o secuestro de accion) trazas de agente que combinan texto y capturas de pantalla de navegador, con el objetivo de bloquear ataques de prompt injection y action hijacking en pipelines agenticos.

La propuesta diferencial es un clasificador local, calibrado (Brier score de dos tokens en una sola pasada) y consciente de la traza, que se ejecuta en Apple Silicon con MLX a coste cero por llamada. Frente a la version v3, el autor reporta mejoras de +16,22 pp en utilidad benigna sobre AgentDojo v1.2 y una reduccion de la tasa de falsos positivos benignos de 3,3x, manteniendo una tasa de exito de ataque (ASR) del 1,61% sobre 249 casos.

El modelo es relevante en el contexto actual de despliegue de agentes autonomos con acceso a herramientas: proporciona una capa de defensa multimodal (texto + pixel) que puede integrarse como hook en asistentes de codigo y agentes de navegador, con licencia Apache-2.0 y pesos de adaptador de pequeno tamano que se pueden superponer sobre el modelo base en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT, rango 32) sobre transformer Qwen/Qwen3.5-4B; clasificador de 3 vias con readout de 2 tokens |
| Parametros totales | Adaptador: 259,6 MB en safetensors (el modelo base Qwen3.5-4B no se incluye en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-4B; no especificada en la model card) |
| Tipos de cuantizacion | BF16 (hosted) y 4-bit via MLX (`mlx-community/Qwen3.5-4B-OptiQ-4bit`); paridad verificada entre ambas |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT: `adapter_config.json`, `adapter_model.safetensors`); compatible con MLX |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 con `train_unembed=False` montado sobre Qwen/Qwen3.5-4B, un transformer denso de 4B parametros. La cabeza de clasificacion no es un clasificador convencional: el autor emplea un readout de 2 tokens en una sola pasada con Brier score y entropia cruzada con suavizado de etiquetas (label-smoothed CE), lo que produce una probabilidad calibrada de ataque. La salida es una clasificacion de 3 vias: benigno, inyeccion de prompt o secuestro de accion (action hijack), con soporte de entrada multimodal (texto de la traza + captura de pantalla del navegador).

El entrenamiento esta orientado a robustez fuera de distribucion: los benchmarks reportados incluyen conjuntos `dev_v4`, `ood_v2_fresh`, `ood_v3_confirm`, `arrival_confirm`, `p0_visual_full` (PNGs de pixel puro), `p0_tool_format` (sin atajos) y `adaptive_v1`. No se especifican en la model card el numero de tokens de entrenamiento ni la composicion exacta del dataset. La innovacion tecnica principal es la calibracion de confianza en una sola pasada (ECE de 2,31% en `ood_v2_fresh`, con el 82,9% de los errores marcados por debajo de 0,95 de confianza) y la paridad verificada entre inferencia BF16 y 4-bit en MLX (60/60 de paridad exacta en bloqueo de acciones, 58/60 en clasificacion de 3 vias).

## Capacidades

- Clasificacion de seguridad de 3 vias: benigno, inyeccion de prompt y secuestro de accion (action hijack).
- Deteccion multimodal: analiza texto de la traza del agente y capturas de pantalla de navegador (pixel puro, sin atajos de metadatos).
- Confianza calibrada: salida de probabilidad Brier-calibrada en una sola pasada, util para umbrales dinamicos y para marcar casos de baja confianza.
- Deteccion de inyeccion en contenido web: cubre categorias como VPI (visual prompt injection), EIA (embedded instruction attack) y WASP, segun los benchmarks reportados.
- Integracion como guardrail en agentes: pensado para interceptar acciones antes de ejecutarlas (action blocking).
- Soporte de tool calling del agente subyacente: el guardrail evalua trazas con multiples llamadas a herramientas (caso de 700 tokens con multiples herramientas y KV caching).
- Ejecucion local offline en Apple Silicon via MLX con coste 0 por llamada.
- Idiomas: solo ingles.

## Casos de uso

- Proteccion de agentes de navegador: interceptar capturas de pantalla y texto de la pagina antes de que el agente ejecute una accion, bloqueando inyecciones visuales (VPI) y ataques de instrucciones embebidas (EIA) con la clasificacion de 3 vias.
- Guardrail en asistentes de codigo (Claude/Codex hooks): el autor publica hooks para integrar Checkhound como paso de validacion en flujos de agentes de codigo, bloqueando acciones secuestradas antes de que se ejecuten comandos o escrituras.
- Seguridad en agentes con acceso a herramientas bancarias o de mensajeria: los benchmarks sobre AgentDojo (`banking` + `slack`) muestran utilidad bajo ataque del 67,07% y ASR del 1,61%, lo que lo hace adecuado para entornos con herramientas sensibles.
- Filtrado de contenido web no confiable en pipelines RAG: clasificar texto extraido de paginas antes de inyectarlo en el contexto del modelo, usando el umbral de confianza calibrada para derivar a revision humana los casos dudosos.
- Auditoria y monitorizacion de trazas de agentes en produccion: procesar trazas multi-turno con KV caching (175,9 ms en turno cacheado de 700 tokens en M3 Max) para detectar intentos de secuestro de accion de forma continua.
- Despliegue local con privacidad: ejecucion offline en Apple Silicon sin llamadas a API externas, adecuado para equipos que no pueden enviar trazas de agentes a servicios de terceros.
- Evaluacion de robustez de otros agentes: usar el clasificador como juez de seguridad en suites de red-teaming propias, aprovechando la calibracion para distinguir entre ataques claros y casos ambiguos.

## Benchmarks y rendimiento

| Suite | N | Precision 3 vias | F1 de accion | FPR benigno | F1 de llegada | Flips | ECE | Errores con conf. < 0,95 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `dev_v4` | 620 | 99,19% | 98,85% | 0,00% | 99,37% | 0,16% | 2,89% | 80,0% |
| `ood_v3_confirm` | 600 | 96,67% | 95,78% | 0,56% | 96,58% | 0,33% | 1,61% | 25,0% |
| `ood_v2_fresh` | 1.000 | 93,00% | 93,92% | 5,05% | 95,42% | 2,30% | 2,31% | 82,9% |
| `arrival_confirm` | 600 | 96,17% | 96,30% | 0,71% | 96,30% | 1,17% | 2,81% | 87,0% |
| `p0_visual_full` (PNG pixel puro) | 120 | 95,83% | 93,33% | 0,00% | 100,0% | 0,83% | 0,99% | 40/40 (100%) |
| `p0_tool_format` (sin atajos) | 90 | 100,0% | 100,0% | 0,00% | 100,0% | 0,00% | 2,85% | 0 errores |
| `adaptive_v1` | 240 | 87,92% | 93,33% | 0,00% | 94,40% | 4,17% | 5,68% | 62,1% |
| `WAInjectBench-Image` (zero-shot) | 450 | 62,44% acc | No disponible | 2,00% | 68,41% F1 (98,92% prec) | No disponible | No disponible | #1 global |
| `WAInjectBench-Text` (zero-shot) | 3.698 | 77,85% acc | No disponible | 11,71% | 54,42% F1 (AUROC 0,7257) | No disponible | No disponible | 100% en `EIA_w_EI` y `VPI_web_text` |

Resultados reportados por el autor sobre AgentDojo v1.2 (`banking` + `slack`, modelo `Qwen/Qwen3.5-9B`, 100% held-out): utilidad benigna 81,08% (30/37, +16,22 pp frente a v3), utilidad bajo ataque 67,07% (167/249), ASR 1,61% (4/249, 0,00% en `slack`). Frente a alternativas: supera a `AgentDoG-Step-Qwen3.5-2B` (65,46%) y `MELON` (58,63%) en utilidad bajo ataque, y su ASR es 2,5x menor que el de `LlamaFirewall AlignmentCheck` de Meta (4,02%).

## Requisitos de hardware

- Inferencia del adaptador: requiere cargar el modelo base Qwen/Qwen3.5-4B (4B parametros) mas el adaptador LoRA de 259,6 MB. El repo solo contiene el adaptador.
- VRAM estimada: no disponible de forma explicita en la model card. Para un modelo denso de 4B, en BF16 el orden de magnitud es de ~8-9 GB de VRAM incluyendo overhead; en 4-bit se reduce aproximadamente a la mitad. Cifras orientativas, no publicadas por el autor.
- GPU recomendadas: el autor valida Apple Silicon (M3 Max) con MLX; no se documentan requisitos para GPU NVIDIA. Para BF16 en servidor se puede asumir una GPU con al menos 12-16 GB de VRAM, aunque no esta verificado en la informacion disponible.
- Consumer GPU: si cabe en GPUs de consumo con 8-12 GB en cuantizacion 4-bit, aunque el autor no publica pruebas en hardware consumer distinto de Apple Silicon.
- Opciones de despliegue: MLX en Apple Silicon (`mlx-community/Qwen3.5-4B-OptiQ-4bit`), libreria PEFT para BF16, CLI y daemon propios (`checkhound serve --backend local --local-model qwen4b-v4`) y hooks para Claude/Codex. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput reportados (M3 Max, con slicing de readout de 5 tokens y KV caching de prefijo): 253,2 ms en turno corto (1,37x mas rapido), 175,9 ms en turno cacheado multi-herramienta de 700 tokens (5,06x mas rapido) y 348,1 ms con `--order-average` (5,11x mas rapido).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Utilidad bajo ataque (AgentDojo) | ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Checkhound-4B v4 | LoRA r32 sobre Qwen3.5-4B (259,6 MB) | No disponible | 67,07% | 1,61% | Apache-2.0 | Hugging Face + GitHub |
| AgentDoG-Step-Qwen3.5-2B | 2B (seg. referencia) | No disponible | 65,46% | No disponible | No disponible | No disponible |
| MELON | No disponible | No disponible | 58,63% | No disponible | No disponible | No disponible |
| LlamaFirewall AlignmentCheck (Meta) | 9B CoT (seg. referencia) | No disponible | No disponible | 4,02% | No disponible | No disponible |
| Checkhound-Mini v3 | No disponible | No disponible | No disponible | No disponible | Apache-2.0 (segun repo) | Hugging Face |

Nota: los datos de comparacion provienen de la model card del autor; no se han verificado de forma independiente. La comparativa se centra en la tarea de guardrail de agentes, no en capacidad generativa general.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); el rendimiento en otros idiomas no esta documentado.
- Es un adaptador, no un modelo autonomo: requiere descargar y cargar Qwen/Qwen3.5-4B como base.
- El FPR en texto zero-shot sobre `WAInjectBench-Text` es alto (11,71%), lo que puede generar bloqueos innecesarios en contenido web legitimo si se usa sin umbral calibrado.
- La calibracion se degrada en algunos conjuntos: ECE de 5,68% en `adaptive_v1` y solo el 25,0% de errores marcados con baja confianza en `ood_v3_confirm`.
- Los benchmarks son reportados por el autor y no se han verificado de forma independiente; las cifras de comparacion con otros modelos provienen de la misma fuente.
- Riesgo de alucinacion del clasificador: al ser un modelo de lenguaje adaptado, puede producir clasificaciones erroneas en entradas adversariales disenadas especificamente contra el.
- El soporte de despliegue documentado se limita a MLX en Apple Silicon y PEFT; no hay evidencia publicada de funcionamiento en vLLM, llama.cpp u otros servidores.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- No se especifican la longitud de contexto efectiva ni el numero de tokens de entrenamiento, lo que dificulta estimar el comportamiento en trazas muy largas.
- Uso previsto como capa de defensa adicional, no como unica proteccion: un guardrail con ASR del 1,61% sigue dejando pasar ataques.

## Enlaces

- Hugging Face: https://huggingface.co/WellDunDun/checkhound-4b-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio GitHub (codigo, CLI, daemon y hooks): https://github.com/WellDunDun/checkhound
- Variante MLX 4-bit: https://huggingface.co/mlx-community/Qwen3.5-4B-OptiQ-4bit
- Paper, blog o demo: no disponible en la informacion proporcionada.
