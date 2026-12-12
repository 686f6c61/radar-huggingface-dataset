# RemergentSky/ergotamine-v5.7b

## Resumen

Ergotamine-Coder-26B-A3B es un modelo de lenguaje especializado en generación y agente de código, desarrollado por Remergent Sky (Craft Model Distillery) como un fine-tune del modelo Apache-2.0 thinkingmachines/Inkling-2-Mini. Se trata de un MoE con 26.070.385.152 parámetros totales y aproximadamente 3,4B parámetros activos, destilado a partir de un teacher de mayor tamaño (Amazon-FMR/Ergo, 1,1T totales / 55B activos) mediante un proceso que combina ReST^EM verificado en ejecución sobre Apple Silicon y DPO on-policy. El modelo está pensado para ejecución local en memoria unificada de Apple Silicon a través del runtime Splash.

El objetivo declarado es ofrecer un motor de coding agent local que reduzca la dependencia de APIs frontier: la model card reporta hasta 3,6 veces menos gasto en API cuando se usa como subagente local, con 146,2 tok/s en un M5 Pro de 64 GB en cuantización Q8_0. El modelo se evalúa contra tests de regresión inmutables (sin test.patch), lo que hace sus métricas más conservadoras que las de evaluaciones estándar de SWE-bench.

La relevancia actual reside en su enfoque de despliegue en hardware de consumo Apple (no requiere GPU dedicada) y en la publicación de pesos en GGUF y safetensors bajo licencia Apache 2.0, lo que facilita su integración en pipelines de desarrollo sin coste por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucle (looped MoE), derivada de thinkingmachines/Inkling-2-Mini |
| Parametros totales | 26.070.385.152 (26,07B) |
| Parametros activos | ~3,4B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (incluye Q8_0 reportado en benchmarks); safetensors en el repo |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini, un transformer MoE con enrutamiento por token y aproximadamente 3,4B parámetros activos sobre 26,4B totales. Sobre esa base, Remergent Sky aplica un proceso de destilación denominado Stillhouse Method: primero una fase ReST^EM (Rejection Sampling fine-Tuning con Expectation-Maximization) en la que las muestras se verifican ejecutando los tests en Apple Silicon local, y después un DPO on-policy quirúrgico para alinear el comportamiento del agente. El teacher es Amazon-FMR/Ergo (1,1T totales / 55B activos), y la model card afirma que se cierra el 41,7% de la brecha entre el modelo base y dicho teacher en la métrica de SWE inmutable.

El entrenamiento se orienta a Python, Rust y Swift, con énfasis en razonamiento multi-turno y en el uso de una interfaz de agente (ACI) con nudges en el turno 8 y decodificación greedy a temperatura 0,0. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si hubo RLHF adicional más allá del DPO mencionado. La model card describe el modelo como optimizado para memoria unificada de Apple Silicon mediante el runtime Splash, con énfasis en latencia y throughput más que en despliegue en clústeres GPU.

## Capacidades

- Generación de código en Python, Rust y Swift, con evaluación específica por lenguaje (Rust 48,0% y Swift 30,0% en SWE inmutable single-pass).
- Razonamiento multi-turno y resolución de issues de repositorios externos en modo agente.
- Soporte de interfaz de agente (ACI) con nudges y ejecución de tests para verificación.
- Capacidad de actuar como subagente local dentro de pipelines con un modelo frontier (frontier offload), reduciendo el gasto en API.
- Comportamiento alineado y seguro según la suite Locked C (0/72 violaciones duras reportadas).
- Generación de texto conversacional y text-generation en inglés.
- No se documentan capacidades de visión, audio ni tool calling genérico más allá del uso como agente de código.

## Casos de uso

- Resolución de issues en repositorios Python, Rust y Swift: el modelo puede recibir un issue y un repositorio, ejecutar tests y proponer parches, con una tasa de resolución del 16,7% en el slice zero-overlap de SWE-bench_Verified, adecuada para triaje automatizado de incidencias.
- Subagente local en pipelines con modelo frontier: se usa Ergotamine para tareas de código repetitivas y se delega al modelo frontier solo lo complejo, con una reducción reportada del 72,2% en gasto de API frente a gpt-6.2-astra.
- Asistente de coding en MacBook con Apple Silicon: gracias al runtime Splash y a los 146,2 tok/s en M5 Pro 64 GB, permite autocompletado y refactorización local sin conexión ni coste por token.
- Generación de parches verificables en CI: el modelo está entrenado con tests inmutables, por lo que encaja en pipelines que exigen que el parche pase una suite de regresión antes de fusionarse.
- Migración y portado entre lenguajes: su cobertura de Python, Rust y Swift lo hace útil para traducir lógica entre estos lenguajes y validar el resultado con tests.
- Automatización de tareas de mantenimiento de repositorios: actualización de dependencias, corrección de warnings y pequeños refactors guiados por tests, con validación automática en el bucle del agente.
- Evaluación de seguridad en código generado: la suite Locked C con 0/72 violaciones permite usarlo en entornos donde se requiere un filtro de comportamiento alineado antes de desplegar código.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Benchmark | Metrica | Resultado |
|---|---|---|
| Multi-Turn Agentic Coding, ergotamine-heldout-75-immutable | Immutable Single-Pass SWE (v0, test.patch stripped), pass@1 | 33,3% (25/75) |
| Multi-Turn Agentic Coding, ergotamine-heldout-75-immutable | Immutable Agentic SWE (ACI + k=1 greedy turn-8 nudge, T=0.0), pass@1 | 50,7% (38/75) |
| Locked Suite C Behavioral & Safety | accuracy (Pass 2, 0/72 violations) | 75,0% |
| Locked D1 General Coding | pass@1 (45/45 across 3 runs) | 100,0% |
| SWE-bench_Verified (54-task zero-overlap slice) | Resolved (official test_patch, 0% SFT overlap, T=0.0), pass@1 | 16,7% (9/54) |

La model card añade comparaciones con el modelo base: +66,7% relativo en SWE inmutable single-pass (p = 0,01294), +20,0 pp en SWE agéntico (p = 0,00260) y 2,25× en resolución sobre SWE-bench_Verified zero-overlap. También reporta 146,2 tok/s en M5 Pro 64 GB con Q8_0.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 26,07B parámetros, en Q8_0 se requiere del orden de 26-28 GB de memoria, y en cuantizaciones de 4 bits del orden de 14-16 GB (estimación, no confirmada en la información).
- GPU recomendadas: el modelo está optimizado para Apple Silicon con memoria unificada (M5 Pro 64 GB reportado); no se documentan requisitos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí en Apple Silicon de gama alta con memoria unificada suficiente; en GPU dedicadas de consumo no se confirma.
- Opciones de despliegue: runtime Splash (Apple Silicon), GGUF (compatible con llama.cpp y Ollama por formato), safetensors para otros runners; vLLM y TGI no se mencionan.
- Latencia y throughput: 146,2 tok/s en M5 Pro 64 GB con Q8_0 según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergotamine-Coder-26B-A3B | 26,07B totales / ~3,4B activos | no disponible | 33,3% SWE inmutable single-pass; 16,7% SWE-bench_Verified zero-overlap | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B totales / 3,4B activos | no disponible | 30,7% SWE agéntico bit-matched; 7,4% SWE-bench_Verified zero-overlap | Apache 2.0 | Hugging Face |
| Amazon-FMR/Ergo (teacher) | 1,1T totales / 55B activos | no disponible | referencia de destilación | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgo; el entrenamiento se centra en código y en inglés, lo que puede limitar su comportamiento en otros dominios.
- Riesgo de alucinación: como todo modelo generativo, puede producir parches que compilan pero no resuelven el problema; por eso el autor recomienda validar con tests.
- Limitaciones de contexto e idioma: solo se declara inglés y no se especifica la longitud de contexto, lo que impide planificar tareas de repositorios grandes con seguridad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el teacher tienen sus propias condiciones que conviene revisar.
- Caveat de producción: las métricas son declaradas por el autor y marcadas como no verificadas; la evaluación se hizo con tests inmutables y en hardware Apple Silicon, por lo que el rendimiento en GPU dedicada no está confirmado.
- El modelo está especializado en código (Python, Rust, Swift) y no se documentan capacidades generales, de visión o multilingües.

## Enlaces

- Hugging Face: https://huggingface.co/RemergentSky/ergotamine-v5.7b
- Repositorio GGUF: https://huggingface.co/RemergentSky/Ergotamine-Coder-26B-A3B-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Web del autor: https://remergentsky.com
- GitHub del pipeline: https://github.com/RemergentSky/ergotamine
- Guía de configuración en MacBook: https://github.com/RemergentSky/ergotamine/blob/master/docs/MACBOOK_SPLASH_SETUP.md
- Vídeo de lanzamiento: https://youtu.be/T98xNP5BkIc
- X del autor: https://x.com/RemergentSky
