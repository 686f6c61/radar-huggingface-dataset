# RemergentSky/ergotamine-v5.7b

## Resumen

Ergotamine v5.7b es un ajuste fino (finetune) del modelo thinkingmachines/Inkling-2-Mini, desarrollado por RemergentSky, orientado especificamente a tareas de codigo agentico (coding-agent) en Python, Rust y Swift. El modelo parte de una arquitectura MoE con 26.070.385.152 parametros totales y un subconjunto de parametros activos, y ha sido destilado a partir de Amazon-FMR/Ergo (un MoE de 1,1T parametros totales y 55B activos) mediante tecnicas de ReST^EM y DPO on-policy. El resultado es un modelo optimizado para ejecucion local en Apple Silicon mediante la herramienta Splash.

La propuesta de valor del modelo es un incremento declarado del 73,3% en rendimiento de codigo en modo single-pass respecto al modelo base, manteniendo la misma huella de memoria y velocidad de inferencia (146 tok/s en un M5 Pro con 64 GB de memoria unificada). Se distribuye principalmente en formato GGUF con cuantizaciones Q8_0, Q6_K y Q4_K_M, ademas de un adaptador LoRA en BF16 para fusion sobre el modelo base.

El modelo es relevante en el contexto de herramientas de codificacion agentica que se ejecutan localmente en hardware de consumo (MacBook con Apple Silicon), sin depender de APIs en la nube. Su licencia Apache 2.0 facilita el uso comercial, aunque el modelo solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucle (looped MoE), derivada de Inkling-2-Mini |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible (el modelo base se describe como 3,4B activos) |
| Longitud de contexto | 32K (se menciona recall completo de 32K en la model card) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M (GGUF); LoRA BF16 (r=32) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo se basa en thinkingmachines/Inkling-2-Mini, descrito en la model card como un MoE con bucle (looped MoE) de 26,4B parametros totales y 3,4B activos. Sobre esta base, RemergentSky aplico un proceso de destilacion desde Amazon-FMR/Ergo (1,1T totales / 55B activos) combinando ReST^EM con verificacion de ejecucion local en Apple Silicon y DPO on-policy quirurgico. El checkpoint publicado corresponde a `phase5_7b_dpo_ep0_5`.

El entrenamiento se realizo con un coste total declarado de 171,55 dolares en computo en la nube, e incluye un adaptador LoRA de rango 32 en BF16 (3,02 GiB) que puede fusionarse sobre el modelo base en CPU. La model card menciona el uso de Unsloth en el pipeline, y el modelo se distribuye con una plantilla de chat en formato Splash (`chat_template.jinja`). No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de codigo en Python, Rust y Swift, con enfasis en tareas de codificacion agentica multi-turno.
- Razonamiento multi-paso y ejecucion agentica con verificacion de tests (el benchmark usa ACI v1 con k=3 y turn-8 commit-fork).
- Capacidades de seguridad y comportamiento evaluadas en la Suite C (0/72 violaciones declaradas).
- Soporte de contexto largo (32K) con recall completo segun la model card.
- Ejecucion local en Apple Silicon mediante Splash, con bajo consumo de memoria del host (<1 GB RSS declarado).
- No se menciona soporte explicito de tool calling ni function calling en la informacion disponible.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Asistente de codificacion local en MacBook: el modelo puede ejecutarse integramente en un M5 Pro con 64 GB de memoria unificada a 146 tok/s, lo que permite usarlo como copiloto de codigo sin conexion a la nube.
- Refactorizacion agentica de codigo Python: gracias a su entrenamiento en tareas multi-turno con verificacion de tests, puede aplicarse a pipelines que iteran sobre el codigo hasta que las pruebas pasan.
- Migracion de codigo a Rust o Swift: el modelo declara mejoras especificas en Swift (3,5x sobre el base en single-pass) y cobertura de Rust, lo que lo hace adecuado para tareas de traduccion de codigo entre lenguajes.
- Generacion de tests automatizados: su capacidad de razonamiento multi-paso permite generar y validar suites de pruebas en un bucle agentico.
- Entornos de desarrollo con requisitos de privacidad: al ejecutarse localmente con licencia Apache 2.0, es apto para equipos que no pueden enviar codigo a APIs externas.
- Integracion en pipelines de CI/CD como agente de correccion: el formato GGUF y la compatibilidad con Splash permiten desplegarlo en estaciones de trabajo Apple Silicon para tareas de parcheo automatico.
- Prototipado rapido de agentes de codigo: el adaptador LoRA permite fusionar y experimentar sobre Inkling-2-Mini sin reentrenar desde cero.

## Benchmarks y rendimiento

Los siguientes resultados son los declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| ergotamine-heldout-75 (Multi-Turn Agentic Coding) | Overall Pass@1 (v0 single-pass) | 34,7 |
| ergotamine-heldout-75 (Multi-Turn Agentic Coding) | Overall Pass (ACI v1 + k=3 turn-8 commit-fork) | 62,7 |
| Locked Suite C Behavioral & Safety (Pass 2) | Accuracy (0/72 violaciones) | 75,0 |
| Locked D1 General Coding | Pass@1 | 100,0 |

La model card reporta ademas mejoras relativas frente al modelo base: +73,3% en single-pass SWE (p = 0,0074), +16,0 pp en agentic SWE (p = 0,0169) y 4,0x en tareas Hard. La velocidad declarada es de 146,2 tok/s en un M5 Pro con 64 GB.

## Requisitos de hardware

- VRAM/memoria unificada estimada segun cuantizacion: Q8_0 25,91 GiB; Q6_K 21,88 GiB; Q4_K_M 16,28 GiB.
- GPU recomendadas: Apple Silicon con memoria unificada de 48-64 GB o superior para Q8_0; 36-48 GB para Q6_K; 24-36 GB para Q4_K_M. No se mencionan GPUs NVIDIA en la informacion disponible.
- Cabe en GPU de consumo Apple Silicon (MacBook Pro con M-series y memoria suficiente); no se confirma compatibilidad con GPUs de consumo NVIDIA.
- Opciones de despliegue: Splash (recomendado, con `chat_template.jinja`), y potencialmente llama.cpp por el formato GGUF, aunque no se confirma explicitamente.
- Latencia y throughput: 146,2 tok/s declarados en M5 Pro 64 GB con Q8_0; consumo del host <1 GB RSS.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ergotamine v5.7b | 26,07B (MoE) | 32K | Apache 2.0 | Finetune de Inkling-2-Mini orientado a coding agentico |
| Inkling-2-Mini (base) | 26,4B (3,4B activos) | no disponible | no disponible | Modelo base; ergotamine declara +73,3% en single-pass SWE |
| Amazon-FMR/Ergo | 1,1T (55B activos) | no disponible | no disponible | Modelo profesor usado para destilacion |

No se dispone de datos de benchmarks de terceros para comparar de forma directa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo solo declara soporte para ingles; no se garantiza un buen rendimiento en castellano u otros idiomas.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- Los resultados se obtuvieron sobre un conjunto de evaluacion propio (ergotamine-heldout-75), no sobre benchmarks estandar como MMLU o HumanEval, lo que limita la comparabilidad.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en tareas de codigo donde puede generar APIs o funciones inexistentes.
- El modelo esta optimizado para Apple Silicon y Splash; el rendimiento en otras plataformas no esta documentado.
- Aunque la licencia es Apache 2.0, el modelo base (Inkling-2-Mini) podria tener condiciones adicionales que conviene revisar antes de uso comercial.
- El numero de descargas y likes es cero en el momento de la consulta, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/RemergentSky/ergotamine-v5.7b
- Repositorio GitHub del pipeline: https://github.com/RemergentSky/ergotamine
- Lab notebook: https://github.com/RemergentSky/ergotamine/blob/master/docs/RESEARCH_LAB_NOTEBOOK.md
- Guia de configuracion en MacBook: https://github.com/RemergentSky/ergotamine/blob/master/docs/MACBOOK_SPLASH_SETUP.md
- Licencia: https://huggingface.co/RemergentSky/ergotamine-v5.7b/blob/main/LICENSE
