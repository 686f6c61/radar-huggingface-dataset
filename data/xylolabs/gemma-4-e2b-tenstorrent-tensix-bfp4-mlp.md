# Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Gemma 4 E2B es un modelo multimodal any-to-any desarrollado por Google (Gemma Team) y publicado en 2026. Esta ficha concreta, `Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4-MLP`, es una cuantizacion del modelo base realizada por Xylolabs, orientada especificamente a su despliegue sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante el stack `tt-metal`/`ttnn`/`tt-forge`. No se trata de un modelo nuevo, sino de una distribucion de pesos cuantizados en formatos block-floating-point (BFP4 y BFP8) que conservan la arquitectura y capacidades del original.

El modelo base cuenta con 5.525.831.235 parametros segun los pesos en safetensors, lo que lo situa en la gama de modelos compactos con capacidad multimodal. La cuantizacion reduce el tamano de los pesos de forma notable: la variante BFP4 ocupa 6,778 GB empaquetada frente a los 18,8 GB del repositorio completo, que incluye todas las variantes. El objetivo de esta publicacion es permitir la inferencia eficiente de Gemma 4 E2B en hardware NPU de Tenstorrent, un segmento habitualmente desatendido por las cuantizaciones convencionales orientadas a GPU.

La relevancia actual de esta ficha reside en su enfoque: cuantizacion selectiva por capas (MLP en bfloat4_b, atencion en bfloat8_b, resto en bf16) con metricas de divergencia KL publicadas frente a BF16, lo que permite evaluar el coste de precision de forma cuantitativa antes de desplegar. La licencia Apache 2.0, heredada del modelo base, facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (detalle en el informe tecnico de Gemma 4) |
| Parametros totales | 5.525.831.235 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16); BFP8 (atencion y MLP bfloat8_b, resto bf16); versiones empaquetadas en tiles Tensix |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas `bfp4/`, `bfp4-packed/`, `bfp8/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 E2B es un transformer multimodal any-to-any desarrollado por el Gemma Team de Google, descrito en el informe tecnico `arXiv:2607.02770`. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se emplearon tecnicas de RLHF o DPO; esa informacion debe consultarse en el informe tecnico del modelo base. La nomenclatura "E2B" sugiere una variante eficiente dentro de la familia Gemma 4, pero la ficha no confirma el significado exacto ni los parametros activos.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion block-floating-point aplicado por Xylolabs mediante su herramienta `tensix-bfp-gptq`. Se aplica cuantizacion diferenciada por tipo de capa: las proyecciones MLP se cuantizan a bfloat4_b y las de atencion a bfloat8_b, manteniendo el resto de pesos en bf16. Las metricas de divergencia KL frente a BF16 se calcularon sobre 8.176 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia en coreano), con un limite de KL medio de 1,5 veces la referencia Q4_K_M. Los valores obtenidos son 0,03708 para BFP4 y 0,00151 para BFP8. Las carpetas `-packed` almacenan los mismos valores como tiles Tensix y requieren `tensix-runner` (commit 1cd8d64 o posterior); su precision es identica a la de las carpetas sin empaquetar, salvo el signo del cero.

## Capacidades

- Generacion de texto y continuacion de texto: la model card indica explicitamente que se trata del modelo preentrenado, sin plantilla de chat.
- Capacidad multimodal any-to-any, segun el pipeline declarado (`any-to-any`) y el modelo base.
- Razonamiento, codigo y matematicas: no disponible en la informacion proporcionada para esta variante.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la evaluacion de cuantizacion incluye ingles y coreano, pero no se publica la lista completa de idiomas soportados.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal de esta ficha es ejecutar Gemma 4 E2B sobre NPUs Wormhole o Blackhole usando `ttnn` y `tt-metal`, aprovechando los formatos BFP4/BFP8 y las carpetas empaquetadas en tiles para cargar directamente en el dispositivo.
- Investigacion en cuantizacion block-floating-point: las metricas KL publicadas por variante permiten estudiar el compromiso entre tamano (6,778 GB en BFP4 frente a 7,556 GB en BFP8) y fidelidad respecto a BF16.
- Evaluacion de precision en produccion: usar la variante BFP8 (KL medio 0,00151) cuando la fidelidad sea critica y BFP4 (KL medio 0,03708) cuando prime la reduccion de memoria, con datos objetivos para decidir.
- Continuacion de texto y generacion base: al ser un modelo preentrenado sin plantilla de chat, encaja en tareas de completado de texto, generacion de borradores y experimentacion con prompts directos.
- Procesamiento multilingue ingles-coreano: la evaluacion KL cubre ambos idiomas, lo que respalda su uso en flujos que combinen texto en ingles y coreano con calidad verificada.
- Integracion en pipelines de transformers: la model card incluye un ejemplo con `AutoModelForCausalLM` y `AutoTokenizer` sobre la carpeta `bfp4/`, lo que permite prototipar en GPU/CPU antes de portar a Tensix.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Los unicos datos cuantitativos son las metricas de divergencia KL de la cuantizacion:

| Variante | Formato | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|---|
| BFP4 | MLP bfloat4_b; atencion bfloat8_b; resto bf16 | 6,778 | 0,03708 |
| BFP4 packed | Igual, en tiles Tensix | 8,585 | 0,03708 |
| BFP8 | Atencion y MLP bfloat8_b; resto bf16 | 7,556 | 0,00151 |
| BFP8 packed | Igual, en tiles Tensix | 9,364 | 0,00151 |

El calculo de KL cubre 8.176 posiciones de ingles y coreano, con un limite de KL medio de 1,5 veces la referencia Q4_K_M. Para benchmarks de tareas del modelo base, consultar el informe tecnico `arXiv:2607.02770`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano de pesos empaquetados es de 6,778 GB (BFP4) y 7,556 GB (BFP8), a lo que hay que sumar el coste de activaciones y cache KV.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el destino principal son NPUs Tenstorrent Tensix (Wormhole, Blackhole).
- Opciones de despliegue: `ttnn` / `tt-metal` sobre Tensix; `transformers` con `AutoModelForCausalLM` en bfloat16 para prototipado; `tensix-runner` (commit 1cd8d64 o posterior) para las carpetas empaquetadas. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gemma 4 E2B (base) | 5.525.831.235 | no disponible | Apache 2.0 | Hugging Face (google/gemma-4-E2B) | Modelo original en BF16 |
| Esta ficha (BFP4/BFP8) | 5.525.831.235 | no disponible | Apache 2.0 | Hugging Face (Xylolabs) | Cuantizado para Tensix, con metricas KL |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de informacion sobre modelos de la misma categoria en la documentacion aportada |

## Limitaciones y advertencias

- Es un modelo preentrenado: no incluye plantilla de chat ni ajuste por instrucciones, por lo que no debe usarse directamente como asistente conversacional sin post-entrenamiento.
- La cuantizacion introduce perdida de precision: KL medio de 0,03708 en BFP4 frente a 0,00151 en BFP8; para tareas sensibles a la fidelidad, preferir BFP8 o BF16.
- La evaluacion de la cuantizacion solo cubre ingles y coreano; el comportamiento en otros idiomas no esta verificado.
- Las carpetas `-packed` requieren `tensix-runner` (commit 1cd8d64 o posterior) y solo cargan en hardware Tensix; no son portables a otros stacks sin conversion.
- La carga de los valores empaquetados normaliza `-0.0` a `+0.0`, una diferencia menor pero relevante en comparaciones bit a bit.
- Sesgos conocidos: no disponible en la informacion proporcionada; deben consultarse en la model card del modelo base.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial; consultar `NOTICE` para los cambios introducidos por Xylolabs.
- No se publican benchmarks de tareas ni requisitos de hardware detallados; validar el rendimiento en el caso de uso concreto antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Repositorio de codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tensix runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Informe tecnico Gemma 4: https://arxiv.org/abs/2607.02770
- Benchmarks completos: BENCHMARKS.md en el repositorio de Hugging Face
