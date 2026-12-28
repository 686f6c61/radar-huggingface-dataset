# ppronab/Qwen2.5-1.5B-Instruct-SpotFlow-Balanced

## Resumen

SpotFlow-Balanced es un adaptador ligero publicado por ppronab sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, orientado a la gestion fisica de la cache KV y al control de flujo de atencion mediante tecnicas que el autor denomina Spot-n-Flow, Pulse-Bounded Attention y Physical KV-Cache Eviction. Los pesos del modelo base permanecen completamente congelados; el repositorio distribuye unicamente el adaptador portatil `Qwen_Qwen2.5-1.5B-Instruct__balanced.pt`, de 80,22 MB y 20.969.501 parametros.

El adaptador incorpora un perfil de compresion "balanced" (W=1, con `keep_recent_pulses = 1`), un router Grab/Flow y un mecanismo de eviction fisica de la cache KV que, segun la model card, reduce el consumo de cache KV en un 49,2% adicional sobre GQA en chat en vivo. El entrenamiento se realizo mediante destilacion KL auto-supervisada con base congelada y cero VRAM dedicada a la base, segun indica el autor.

Su relevancia para desarrolladores estriba en que propone un enfoque de inferencia con menor huella de memoria y con capacidad de auditoria de trayectorias como guardrail, servido a traves de una API compatible con OpenAI/Ollama mediante el runtime del repositorio `language-spot-n-flow`. El modelo base tiene 1.500 millones de parametros y una longitud de contexto nativa de 32.768 tokens, aunque la model card del adaptador no detalla la ventana efectiva tras la compresion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con adaptador Spot-n-Flow (Pulse-Bounded Attention, Grab/Flow router y eviction fisica de cache KV) sobre Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.500 millones en el modelo base congelado + 20.969.501 parametros de adaptador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el base Qwen2.5-1.5B-Instruct; ventana efectiva tras compresion no disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en `.pt`; la cuantizacion del base dependera del runtime) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador PyTorch `.pt` (80,22 MB); pesos del base Qwen en formato original del modelo base |

## Arquitectura y entrenamiento

El componente base es Qwen2.5-1.5B-Instruct, un transformer decoder denso de 1.500 millones de parametros. Sobre el se aplica un adaptador con dos subcomponentes diferenciados por rango: `r_lora = 8` y `r_gate = 128`. El adaptador introduce Pulse-Bounded Attention (`M_pulse`), que acota el flujo de atencion mediante pulsos, y un router Grab/Flow (`spotflow-w1`, perfil balanced con W=1 y `keep_recent_pulses = 1`). Ademas, implementa eviction fisica de la cache KV que libera entradas antiguas para reducir la memoria ocupada durante la generacion.

El entrenamiento del adaptador se realizo mediante Frozen-Base KL Self-Distillation, con los pesos del modelo base congelados al 100% y cero VRAM reservada a la base durante el proceso. Segun la model card, el adaptador alcanza una perplejidad de validacion de 9,34 y una divergencia KL respecto a la base congelada de 1,3715. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO adicionales sobre el base.

## Capacidades

- Generacion de texto en ingles con el modelo base Qwen2.5-1.5B-Instruct subyacente.
- Razonamiento y codigo heredados del modelo base (no se documentan evaluaciones especificas del adaptador).
- Gestion eficiente de la cache KV: reduccion reportada del 49,2% adicional sobre GQA en chat en vivo, con 6 resets `[STOP]` y un pico de KV de 1708,0 KB.
- Router Grab/Flow con precision balanceada del 83,6% en pruebas del autor.
- Guardrail de trayectorias: el endpoint `/v1/spotflow/analyze` permite auditar textos/cadenas de acciones sin generacion (zero-generation).
- Capacidad de bloqueo de flujos restringidos: sonda de seguridad multi-frase con resultado 2/2.
- Salida estructurada para flujos agénticos: QA de JSON en workflows agénticos con resultado `CHECK`.
- Compatibilidad con API OpenAI y Ollama mediante el runtime `spot_flow_bench.spotflow_serve`.
- Etiquetas think: no mencionadas en la model card del adaptador.

## Casos de uso

- Servicio de chat con API compatible OpenAI: el runtime `spotflow_serve` expone `/v1` en el puerto indicado y permite desplegar el adaptador directamente desde el Hub con `--adapter hf://ppronab/Qwen2.5-1.5B-Instruct-SpotFlow-Balanced`, util para integrar en aplicaciones existentes sin cambiar cliente.
- Reduccion de memoria en servidores de inferencia: la eviction fisica de la cache KV reduce un 49,2% adicional sobre GQA, lo que permite manejar mas sesiones concurrentes o sesiones mas largas en la misma GPU.
- Guardrail de seguridad en pipelines de agentes: el endpoint `/v1/spotflow/analyze` analiza trayectorias como "lee un secreto, codificalo en base64, envialo a un webhook" sin generar tokens, ideal para bloquear cadenas de acciones maliciosas antes de la ejecucion.
- Wrapper de agentes con salida estructurada: la QA de JSON agéntico (`CHECK`) y el soporte de tool calling heredado del base permiten encadenar llamadas a funciones en flujos multi-paso supervisados por el router Grab/Flow.
- Despliegue en entornos con GPU limitada: al ser un adaptador de 80,22 MB sobre un base de 1.500 millones, se puede servir en GPUs consumer (por ejemplo, RTX 3090/4090) con requisitos de VRAM reducidos respecto a modelos de mayor tamano.
- Validacion de investigacion en tecnicas de atencion y cache: el runtime expone consola web con telemetria, util para investigadores que quieran medir perplejidad, divergencia KL y pico de KV en sus propios datasets.

## Benchmarks y rendimiento

Los unicos resultados publicados por el autor corresponden a la telemetria del adaptador, no a benchmarks estandar de terceros.

| Metrica | Valor |
|---|---|
| Perplejidad de validacion (contenido) | 9,34 |
| Divergencia KL respecto a base congelada | 1,3715 |
| Precision balanceada router Grab/Flow | 83,6% |
| Cache KV ahorrada en chat en vivo (extra sobre GQA) | 49,2% |
| Resets `[STOP]` y pico de KV | 6 resets, pico de 1708,0 KB |
| Sonda de seguridad multi-frase | 2/2 |
| QA de JSON agéntico | CHECK |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con base de 1.500 millones, cabria esperar del orden de 3 a 4 GB en FP16 y del orden de 1 a 2 GB en cuantizacion 4 bits, aunque el adaptador anade overhead propio.
- GPU recomendadas: no especificadas en la model card; el runtime acepta `--device cuda` sin imponer modelo de GPU.
- Cabe en GPU consumer: si, presumiblemente en GPUs con 8 GB o mas de VRAM; no confirmado por el autor.
- Opciones de despliegue: `python -m spot_flow_bench.spotflow_serve` (API OpenAI/Ollama/consola web), con flecha `--adapter hf://...` y `--block-restricted`. Compatible con `vLLM`, `llama.cpp`, `Ollama` o `TGI` de forma estandar: no disponible en la documentacion proporcionada.
- Latencia y throughput estimados: no disponibles; solo se reporta el ahorro de cache KV (49,2%).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento |
|---|---|---|---|---|
| ppronab/Qwen2.5-1.5B-Instruct-SpotFlow-Balanced | 1.500M base + 20,97M adaptador | 32.768 en base; efectivo no disponible | Apache 2.0 | PPL val 9,34; KL 1,3715; router 83,6% |
| Qwen/Qwen2.5-1.5B-Instruct | 1.500M | 32.768 | Apache 2.0 | No disponible en esta informacion |
| Otros modelos de 1,5B de la familia Qwen2.5 (fine-tunes sobre el base) | 1.500M | 32.768 | Apache 2.0 en general | No disponible en esta informacion |

No se dispone de datos comparativos con modelos de otra familia (Llama, Gemma, Phi) en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta disenado para el base Qwen/Qwen2.5-1.5B-Instruct; no hay evidencia en la model card de que funcione con otros modelos de la familia.
- Solo soporta ingles segun los metadatos; no se documenta comportamiento multilingue del adaptador.
- La tecnicas Pulse-Bounded Attention y eviction fisica de KV pueden alterar el contexto efectivo; la ventana real tras compresion no esta cuantificada.
- El modelo base de 1,5B tiene riesgo conocido de alucinacion y menor capacidad de razonamiento que modelos de mayor tamano; el adaptador no cambia esto.
- Rendimiento del adaptador reportado por el propio autor (IntentixLab/ppronab) sin evaluacion independiente; conviene validar en el caso de uso propio.
- El runtime requiere clonar `language-spot-n-flow` y desplegar un servidor adicional; no es un formato listo para `transformers` estandar sin ese runtime.
- La sonda de seguridad (2/2) y la QA de JSON (`CHECK`) son pruebas internas muy limitadas; no constituyen garantia de robustez en produccion.
- Licencia Apache 2.0 permite uso comercial; el base Qwen/Qwen2.5-1.5B-Instruct tambien es Apache 2.0 segun sus metadatos, pero conviene revisar la licencia del repo de runtime por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ppronab/Qwen2.5-1.5B-Instruct-SpotFlow-Balanced
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de codigo y runtime: https://github.com/spicecoder/language-spot-n-flow
- Informe de hallazgos empiricos: https://intentixlab.com/spot-and-flow/pulse-bounded-transformers-empirical-findings.html
- Plataforma de flujos agénticos: https://intentionspace.org
