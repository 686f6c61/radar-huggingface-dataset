# YoozLabs/Nava-Structure-v1-Adapter-Qwen3.5-4B

## Resumen

Nava-Structure-v1-Adapter-Qwen3.5-4B es un adaptador LoRA disperso en BF16 (rank 8, scale 20,0, top 8 capas L24..31, 62 modulos lineales adaptados, 7,75 MiB) desarrollado por YoozLabs para la deteccion de estructura en dictado de voz (listas con viñetas, listas numeradas y saltos de parrafo). Se aplica en tiempo de ejecucion sobre el modelo base cuantizado `YoozLabs/Qwen3.5-4B-qat-lean-4bit-mlx`, un Qwen3.5-4B con cuantizacion QAT de 4 bits y un peso de 2,37 GB.

El diseno prioriza la eficiencia: el adaptador se intercambia con otros adaptadores (`nava-touchup`, `vanilla`) en O(1) (~0,02 ms) sobre una unica base compartida, con slots de cache Hot-KV aislados por clave de adaptador. En Apple M4 Pro alcanza 66,19 tok/s en decodificacion `-O`, con ~335 ms de latencia en enunciados con lista y una salida rapida de ~5 tokens `{"kind":"prose"}` en negativos dificiles. Es relevante porque demuestra un patron de despliegue de adaptadores intercambiables a bajo coste para tareas muy acotadas de formateo estructurado, con una garantia de perdida cero verificada por `StructureLosslessGuard`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 8, scale 20,0) sobre transformer Qwen3.5-4B con QAT 4-bit; 62 modulos lineales adaptados en capas L24..31 |
| Parametros totales | No disponible (adaptador: 7,75 MiB; base: 2,37 GB en 4-bit) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base QAT 4-bit (lean 4bit MLX); adaptador en BF16 |
| Idiomas soportados | Ingles, arabe y persa (evaluacion EN/AR/FA); no se declara lista oficial |
| Licencia | Apache-2.0 |
| Formato de pesos | Adaptador MLX (LoRA); base MLX 4-bit |

## Arquitectura y entrenamiento

El adaptador es un LoRA disperso en BF16 de rango 8 y escala 20,0 aplicado sobre las 8 capas superiores (L24..31) del modelo base, cubriendo 62 modulos lineales. El modelo base es un Qwen3.5-4B con cuantizacion consciente del entrenamiento (QAT) a 4 bits en formato MLX, lo que permite cargar el adaptador sobre una unica base compartida de 2,37 GB y alternar entre adaptadores en tiempo de ejecucion con slots de cache Hot-KV aislados por clave.

El adaptador esta especializado en la tarea Stage-1 de deteccion de estructura para dictado: clasificar el enunciado como prosa o como lista (viñetas o numerada) y extraer los elementos de forma literal. Incluye un mecanismo de contrato sin perdida (`StructureLosslessGuard`) que revierte a `.prose` si se detecta cualquier token perdido o alucinacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Deteccion de estructura en dictado de voz: clasificacion en prosa, lista con viñetas y lista numerada.
- Extraccion literal de elementos de lista con fronteras normalizadas.
- Salida en JSON valido con el campo `kind` (por ejemplo `{"kind":"prose"}`).
- Salida rapida de ~5 tokens en negativos dificiles (prosa).
- Intercambio en caliente con otros adaptadores (`nava-touchup`, `vanilla`) sobre la misma base.
- Cobertura multilingue parcial: ingles, arabe y persa en la evaluacion.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Dictado por voz en aplicaciones de notas: el adaptador decide si el enunciado debe convertirse en lista o mantenerse como prosa, con una tasa de JSON valido del 99,60% y una latencia de ~335 ms en enunciados con lista en Apple M4 Pro.
- Procesado en local en dispositivos Apple Silicon: el adaptador de 7,75 MiB sobre una base de 2,37 GB cabe en memoria unificada de un M4 Pro y alcanza 66,19 tok/s, adecuado para dictado en tiempo real sin nube.
- Clasificacion de comandos de voz con falsos positivos controlados: el 0,00% de disparos falsos en negativos dificiles (0/141) lo hace apto para distinguir prosa de listas en entradas ambiguas como editores de codigo o terminales.
- Integracion en pipelines de transcripcion: como etapa Stage-1, transforma la transcripcion en JSON estructurado antes de pasarla a un formateador o a un editor, con la garantia de que no se pierden tokens.
- Despliegue multi-tarea con adaptadores intercambiables: la misma base Qwen3.5-4B permite alternar entre `nava-structure`, `nava-touchup` y `vanilla` en ~0,02 ms, util para servir varias funciones de dictado en un solo proceso.
- Prototipado de asistentes de voz en arabe y persa: con 91,67% de precision de tipo en AR/FA, sirve para validar flujos multilingues antes de invertir en modelos mayores.

## Benchmarks y rendimiento

Evaluacion held-out `G-Struct` (248 ejemplos de test, incluye EN/AR/FA):

| Metrica | Valor | Umbral |
|---|---:|---:|
| Tasa de JSON valido | 99,60% | >= 99,5% |
| Precision global de `kind` | 97,58% | — |
| Recall positivo (no prosa) | 98,13% | — |
| F1 de fronteras de elementos normalizados | 94,71% | >= 93,0% |
| Falso disparo en negativos dificiles (global) | 0,00% (0/141) | <= 1,0% |
| Falso disparo en negativos dificiles (`terminal`) | 0,00% (0/32) | 0,0% |
| Falso disparo en negativos dificiles (`code_editor`) | 0,00% (0/35) | 0,0% |
| Precision de `kind` multilingue (AR/FA) | 91,67% | — |
| F1 de fronteras multilingue (AR/FA) | 0,00% | — |

Rendimiento de decodificacion: 66,19 tok/s en Apple M4 Pro con `-O` (~335 ms de tiempo total en enunciados con lista).

## Requisitos de hardware

- VRAM/memoria: base de 2,37 GB en 4-bit mas 7,75 MiB del adaptador; el total debe caber en memoria unificada o VRAM junto con el overhead de inferencia.
- GPU recomendadas: Apple Silicon (M4 Pro es la referencia medida); no se documentan requisitos para GPU NVIDIA.
- Cabe en GPU de consumo: si, en Apple Silicon con memoria unificada suficiente; no se especifica para GPUs de consumo NVIDIA.
- Opciones de despliegue: libreria MLX (formato nativo del adaptador); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 66,19 tok/s y ~335 ms en enunciados con lista en Apple M4 Pro; salida rapida de ~5 tokens en negativos.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la misma categoria (adaptadores LoRA de formateo estructurado para dictado sobre bases Qwen 4B).

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en deteccion de estructura de dictado; no es un modelo generalista.
- El F1 de fronteras en multilingue (AR/FA) es 0,00%, por lo que la extraccion de elementos en arabe y persa no es fiable pese a la precision de `kind` del 91,67%.
- Riesgo de alucinacion mitigado por `StructureLosslessGuard`, que revierte a `.prose` ante cualquier token perdido; aun asi, la salida depende del contrato JSON.
- No se documenta la longitud de contexto del modelo base ni el comportamiento con enunciados muy largos.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse.
- Dependencia de MLX y Apple Silicon; no hay soporte documentado para otros runtimes o aceleradores.
- El repositorio tiene 0 descargas y 0 likes, y el tamano reportado es 0,0 GB pese a los 7,75 MiB citados en la model card; conviene verificar la integridad de los artefactos antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/YoozLabs/Nava-Structure-v1-Adapter-Qwen3.5-4B
- Modelo base: https://huggingface.co/YoozLabs/Qwen3.5-4B-qat-lean-4bit-mlx
