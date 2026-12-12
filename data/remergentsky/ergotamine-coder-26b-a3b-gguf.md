# RemergentSky/Ergotamine-Coder-26B-A3B-GGUF

## Resumen

Ergotamine-Coder-26B-A3B es un modelo de generacion de codigo y agentes de programacion desarrollado por Remergent Sky, un laboratorio independiente que lo distribuye bajo la marca "Craft Model Distillery". Se trata de un fine-tuning por destilacion del modelo base `thinkingmachines/Inkling-2-Mini`, un MoE con 26.070.385.152 parametros totales y aproximadamente 3.4B parametros activos, del que hereda la arquitectura. El objetivo declarado es ofrecer un motor de codigo agentico que se ejecute localmente en Apple Silicon (memoria unificada) mediante el runtime Splash, con coste por token nulo.

El modelo se presenta como resultado de un proceso de destilacion desde `Amazon-FMR/Ergo` (un MoE de 1.1T parametros totales y 55B activos) combinado con ReST^EM verificado en ejecucion local y DPO on-policy. Su propuesta de valor se centra en la resolucion de issues de repositorios reales bajo pruebas de regresion inmutables y en su uso como subagente local que reduce el gasto en APIs de modelos frontera.

La relevancia actual reside en su enfoque de despliegue en hardware de consumo (MacBook con memoria unificada), su licencia Apache 2.0 y la publicacion de pesos en formato GGUF, lo que facilita la inferencia local sin dependencia de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucle (looped MoE), heredada de Inkling-2-Mini |
| Parametros totales | 26.070.385.152 |
| Parametros activos | ~3.4B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (Q8_0 verificado en benchmarks; otras variantes no detalladas) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `thinkingmachines/Inkling-2-Mini`: un transformer de mezcla de expertos (MoE) con bucle, de 26.4B parametros totales y 3.4B activos segun la model card. El entrenamiento parte de una destilacion desde `Amazon-FMR/Ergo` (1.1T total / 55B activos), seguida de ReST^EM verificado en ejecucion sobre Apple Silicon y un proceso de DPO on-policy quirurgico. El autor denomina a este pipeline "Stillhouse Method" e incluye tecnicas de LoRA y Unsloth en el stack de entrenamiento.

La model card menciona un enfoque de evaluacion con pruebas inmutables (sin `test.patch`) y una "nudge" de turno 8 en modo greedy para la evaluacion agentica. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla de la mencion a Python, Rust y Swift como lenguajes objetivo.

## Capacidades

- Generacion de codigo en Python, Rust y Swift, con mejoras medidas frente al modelo base en pruebas de regresion inmutables.
- Razonamiento agentico multi-turno con interfaz ACI (Agent-Computer Interface) y capacidad de resolver issues de repositorios.
- Soporte de tool calling y function calling (etiquetas de la model card y pipeline de agentes).
- Uso como subagente local en arquitecturas de "frontier offload" junto a modelos frontera.
- Capacidades de alineacion y seguridad evaluadas en la suite Locked C (0/72 violaciones duras declaradas).
- Capacidad de generacion de texto conversacional.
- Idioma: ingles unicamente.

## Casos de uso

- Resolucion de issues en repositorios reales: el modelo puede recibir un issue y un repositorio, navegar el codigo y proponer un parche que pase las pruebas existentes, con un 16.7% de resolucion en una porcion zero-overlap de SWE-bench_Verified (54 tareas, 11 repositorios).
- Subagente local en pipelines de desarrollo: integrado como subagente junto a un modelo frontera, la model card reporta una reduccion del gasto en API de hasta 3.6x manteniendo el 100% de resolucion en la suite emparejada.
- Desarrollo asistido en macOS: al ejecutarse via Splash sobre memoria unificada de Apple Silicon, permite inferencia local sin coste por token a 146.2 tok/s en un M5 Pro de 64 GB.
- Automatizacion de tareas de refactorizacion en Rust y Swift: el modelo muestra un 48.0% en Rust y un 30.0% en Swift en la suite inmutable single-pass, lo que lo hace util para tareas de mantenimiento en esos lenguajes.
- Generacion de parches en CI/CD: con soporte de tool calling, puede integrarse en pipelines que ejecuten pruebas y validen parches de forma automatica antes de fusionar.
- Evaluacion de seguridad y alineacion en produccion: la suite Locked C con 0/72 violaciones duras lo hace candidato para entornos donde se requiere un comportamiento predecible.
- Prototipado de agentes de codigo en local: para investigadores que necesiten un modelo de codigo agentico sin dependencia de la nube y con licencia permisiva.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Resultado | Referencia |
|---|---|---|---|
| Immutable Single-Pass SWE (held_out_75, v0) | pass@1 | 33.3% (25/75) | +66.7% rel vs. Inkling-2-Mini (p=0.01294) |
| Immutable Agentic SWE (ACI + k=1, T=0.0) | pass@1 | 50.7% (38/75) | +20.0 pp vs. stock 30.7% (p=0.00260) |
| SWE-bench_Verified (54 tareas zero-overlap) | pass@1 | 16.7% (9/54) | 2.25x vs. stock 7.4% |
| Locked Suite C Behavioral & Safety | accuracy | 75.0% (0/72 violaciones) | 2.45x cumplimiento vs. stock 30.6% |
| Locked D1 General Coding | pass@1 | 100% (45/45 en 3 ejecuciones) | no disponible |
| Paired Frontier Offload (gpt-6.2-sol + Ergotamine) | resolucion | 100% (75/75), $4.08 | 3.6x menor gasto que gpt-6.2-astra |
| Velocidad en Apple Silicon (M5 Pro 64 GB, Q8_0) | throughput | 146.2 tok/s | no disponible |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 26.07B parametros totales y cuantizacion Q8_0, el peso ronda los 26-28 GB, por lo que requiere memoria unificada o VRAM de al menos esa cifra.
- GPU recomendadas: Apple Silicon con memoria unificada (M5 Pro 64 GB verificado en benchmarks); no se detallan requisitos para GPU NVIDIA.
- Cabe en GPU de consumo: si, en configuraciones con suficiente memoria (por ejemplo, Mac con 32 GB o mas en cuantizaciones bajas; no confirmado para RTX 4090 de 24 GB en Q8_0).
- Opciones de despliegue: runtime Splash (Apple Silicon), llama.cpp para GGUF, y potencialmente vLLM/Ollama segun el formato GGUF; la model card recomienda Splash.
- Latencia y throughput: 146.2 tok/s en M5 Pro 64 GB con Q8_0; 18.5% mas rapido que el stock en la suite agentica.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ergotamine-Coder-26B-A3B | 26.07B / ~3.4B | no disponible | Apache 2.0 | Fine-tuning de Inkling-2-Mini, orientado a Apple Silicon |
| thinkingmachines/Inkling-2-Mini | 26.4B / 3.4B | no disponible | no disponible | Modelo base, sin el fine-tuning de codigo |
| Amazon-FMR/Ergo (profesor) | 1.1T / 55B | no disponible | no disponible | Modelo profesor de la destilacion, no desplegable en local |

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- El rendimiento en SWE-bench_Verified zero-overlap es del 16.7%, lo que indica que la mayoria de issues reales no se resuelven de forma autonoma.
- La evaluacion se ha realizado principalmente en Apple Silicon con Splash; el comportamiento en otras plataformas no esta documentado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la model card.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `Inkling-2-Mini` podria tener condiciones adicionales no detalladas.
- No se especifica la longitud de contexto, lo que limita la planificacion de casos de uso con repositorios grandes.
- El modelo esta disenado como subagente local; su uso como modelo principal en produccion no esta validado.

## Enlaces

- Hugging Face: https://huggingface.co/RemergentSky/Ergotamine-Coder-26B-A3B-GGUF
- Sitio del autor: https://remergentsky.com
- GitHub del pipeline: https://github.com/RemergentSky/ergotamine
- Documentacion de configuracion en MacBook: https://github.com/RemergentSky/ergotamine/blob/master/docs/MACBOOK_SPLASH_SETUP.md
- Video de lanzamiento: https://youtu.be/T98xNP5BkIc
- X (Twitter): https://x.com/RemergentSky
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia: https://huggingface.co/RemergentSky/Ergotamine-Coder-26B-A3B-GGUF/blob/main/LICENSE
