# Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix

## Resumen

Nanbeige4.3-33B-Tenstorrent-Tensix es una cuantizacion de los pesos del modelo Nanbeige4.3-33B publicada por Xylolabs, pensada para ejecutarse en los aceleradores NPU Tensix de Tenstorrent (Wormhole y Blackhole). El modelo resuelve el problema de desplegar un LLM de 33.000 millones de parametros sobre hardware que no utiliza CUDA, empleando una cuantizacion de tipo block floating point (`bfloat4_b`) en atencion y MLP, con el resto de capas en `bf16`.

El artefacto no es un modelo nuevo, sino una adaptacion del checkpoint base a formato de tiles Tensix empaquetados en la carpeta `bfp4-packed/`, de 22,092 GB. La precision de la cuantizacion se documenta con una divergencia media de KL respecto a BF16 de 0,0702 sobre 16.220 posiciones. Su relevancia actual es practica: permite inferencia de un modelo de 33B sobre silicio de Tenstorrent con una eficiencia energética medida (3,976 J/token con un chip), algo escaso en el ecosistema de LLM open source.

El modelo base soporta generacion de texto en ingles y chino, con licencia Apache 2.0 heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (segun tag `llama` del repositorio; detalles no disponibles) |
| Parametros totales | 33.000 millones (denominacion del modelo base; desglose no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point `bfloat4_b` en atencion y MLP; `bf16` en el resto de capas (`bfp4-packed/`) |
| Idiomas soportados | Ingles y chino (`en`, `zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`); descompactables a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura del modelo base Nanbeige4.3-33B mas alla de la etiqueta `llama`, por lo que no se dispone de datos sobre atencion, capas, composicion del dataset ni si hubo RLHF o DPO. Tampoco hay datos sobre cuantos tokens se usaron en el entrenamiento.

Sobre el proceso de esta publicacion en concreto: Xylolabs aplica una cuantizacion GPTQ con formato block floating point (`bfloat4_b`) sobre atencion y MLP del modelo base, dejando el resto en `bf16`, y empaqueta los pesos como tiles Tensix para su ejecucion con `tt-metal`/`tt-nn` (version 0.83.0 en las mediciones) y `tensix-runner`. La cuantizacion se evalua con una divergencia KL media de 0,0702 frente a BF16, medida sobre 16.220 posiciones de WikiText-2 test y Wikipedia en coreano. La verificacion funcional con decodificacion greedy a longitud 32 coincide con referencias de transformers en 30+2/32 tokens (1 y 4 chips), 31+1/32 (2 chips), con PCC por capa igual o superior a 0,999987.

## Capacidades

- Generacion de texto en ingles y chino.
- Inferencia sobre NPU Tensix de Tenstorrent (Wormhole y Blackhole) mediante `tensix-runner`.
- Decodificacion tensor-parallel a 2 y 4 chips, con ganancias documentadas de throughput.
- Descompactacion a BF16 con `tensix-bfp-gptq` para inspeccion o reutilizacion.
- Soporte de instrucciones en lenguajes naturales para agentes de codigo (el prompt de "Quickstart with agents" de la model card).
- Tool calling, capacidades de agente, razonamiento multi-paso, vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue en infraestructura Tenstorrent existente: en entornos con Wormhole o Blackhole, el modelo ofrece inferencia de un LLM de 33B sin GPU CUDA. Es el caso de uso principal y el que justifica la publicacion.
- Inferencia de bajo consumo energetico: las mediciones reportan 91,1 W y 3,976 J/token con un chip Blackhole p300c. Encaja en despliegues con restriccion de energia o refrigeracion limitada.
- Escalado con tensor parallelism en pileta multi-chip: con 4 chips se alcanzan 46,05-48,29 tokens/s en decodificacion, util para servicios de texto con requisitos de latencia moderados.
- Servicios de generacion de texto en ingles y chino: el modelo base esta orientado a estos dos idiomas, por lo que sirve para atencion al cliente o resumenes en mercados angloparlantes y chinos.
- Evaluacion de cuantizacion BFP4 para produccion: la KL media de 0,0702 frente a BF16 permite a los ingenieros cuantificar la perdida de calidad antes de adoptar la variante cuantizada.
- Investigacion sobre formatos de bloque flotante en aceleradores no GPU: el repositorio incluye comparativas (BENCHMARKS.md) con rivales, lo que hace viable este modelo para estudiar el compromiso precision-energia-velocidad en Tensix.
- Integracion en pipelines asistidos por agentes de codigo: la model card ofrece un prompt de instrucciones para agentes que arrancan el servicio con tensix-runner, adecuado para entornos de desarrollo internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU o HumanEval en la informacion disponible. La model card si reporta metricas de rendimiento en hardware Blackhole (TT-QuietBox 2, p300c con limite de placa de 180 W, batch 1, decodificacion trazada sin MTP):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 711,76 | 22,62 | 21,18 | 22,92 | 91,1 | 3,976 |
| `bfp4-packed/` | 2 | 702,24 | 37,48 | 34,59 | 38,51 | 167,5 | 4,350 |
| `bfp4-packed/` | 4 | 627,00 | 46,05 | 42,48 | 48,29 | 285,8 | 5,918 |

Ademas, la KL media frente a BF16 es de 0,0702 sobre 16.220 posiciones (WikiText-2 test y Wikipedia en coreano), y la coincidencia greedy-32 con transformers es de 30+2/32 con 1 y 4 chips y 31+1/32 con 2 chips, con PCC por capa >= 0,999987.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent (Wormhole y Blackhole), no GPU. No consta soporte para CUDA, ROCm ni otros aceleradores en la informacion disponible.
- Tamano en disco: 22,1 GB para la carpeta `bfp4-packed/` (formato empaquetado). El descompactado a BF16 ocuparia aproximadamente el doble, aunque no se proporciona cifra exacta.
- Configuraciones de chips: validado con 1, 2 y 4 chips Blackhole p300c (TT-QuietBox 2).
- Consumo: 91,1 W (1 chip), 167,5 W (2 chips) y 285,8 W (4 chips) segun mediciones; la placa tiene un limite de 180 W por chip.
- Software de despliegue: `tensix-runner` (runtime) y `tensix-kernels` (kernels), sobre TT-NN 0.83.0; descarga via `hf download` de Hugging Face. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: segun la tabla anterior, el prefill pp512 ronda 627-712 tok/s y la decodificacion tg128 22-46 tok/s segun numero de chips.

## Comparativa con modelos similares

No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada. La model card menciona la existencia de "rivals" en `BENCHMARKS.md`, pero esos datos no se incluyen en el material disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nanbeige4.3-33B-Tenstorrent-Tensix | 33B (base) | no disponible | Apache 2.0 | Hugging Face (repo de comunidad) |
| Nanbeige/Nanbeige4.3-33B (base, sin cuantizar) | 33B | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Restriccion de hardware: solo funciona en NPU Tensix de Tenstorrent (Wormhole, Blackhole) con el toolstack `tensix-runner`/`tensix-kernels`. No es ejecutable en GPU convencionales con transformers, vLLM o llama.cpp en el formato empaquetado.
- Perdida de precision: la cuantizacion BFP4 introduce una divergencia media de KL de 0,0702 frente a BF16; en tareas sensibles a la precision (codigo, matematicas) puede notarse. La verificacion greedy solo se reporta para 32 tokens.
- Cobertura idiomatica: solo ingles y chino; no hay evaluacion para castellano.
- Alucinacion: no hay datos especificos sobre tasas de alucinacion en la informacion disponible. El modelo base y su cuantizacion son modelos de lenguaje clasicos y, por tanto, sujetos al riesgo habitual.
- Tamano: 22,1 GB empaquetados implican requisitos de memoria y de almacenamiento altos; no cabe en una GPU de consumo en este formato (tampoco es su destino).
- Licencia: Apache 2.0 permite uso comercial y modificaciones, pero conviene revisar `NOTICE` por las modificaciones registradas por Xylolabs.
- Estado del proyecto: el repositorio tiene 33 descargas y 0 likes en el momento de la consulta, y se trata de un proyecto de comunidad no afiliado a Tenstorrent. El soporte y la madurez del toolstack deben verificarse antes de produccion.
- Hardware de referencia: las cifras de rendimiento corresponden a Blackhole p300c con TT-NN 0.83.0 y versiones concretas de tensix-runner y tensix-kernels; pueden variar con otras versiones o con Wormhole.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/nanbeige4.3-33b-tenstorrent-tensix/
