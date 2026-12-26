# Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix

## Resumen

Ornith-1.5-9B-Tenstorrent-Tensix es una cuantizacion del modelo ornith-ai/Ornith-1.5-9B preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent con arquitectura Tensix. El repositorio proporciona pesos empaquetados en tiles de coma flotante en bloque (block floating point) para la ruta `bfp4-packed/`, que combina `bfloat4_b` en la mayoria de las matrices y `bfloat8_b` en las salidas, manteniendo el resto de tensores en BF16. El objetivo es ofrecer una via de despliegue optimizada para hardware Tenstorrent Blackhole (tarjetas p300c, configuraciones de 1, 2 y 4 chips) a traves del runtime `tensix-runner`.

El modelo base tiene 9.000 millones de parametros, deriva de la familia Qwen3.5 (componentes con atencion y DeltaNet, segun las etiquetas y la documentacion) y esta orientado a generacion de texto y tareas de razonamiento. Los pesos cuantizados ocupan 9,652 GB empaquetados y presentan una divergencia media de KL de 0,0545 frente a la version BF16 de referencia, lo que indica una degradacion moderada pero medible.

Su relevancia actual radica en que amplia el ecosistema de ejecucion local de LLMs hacia hardware no GPU (Tenstorrent) con un flujo reproducible: descarga de tiles empaquetados, ejecucion con `tensix-runner` y herramientas de desarrollo abiertas bajo licencia MIT. La fecha de creacion (17 de noviembre de 2026) y la actualizacion del 24 de diciembre de 2026 lo situan como un artefacto reciente dentro de un proyecto comunitario independiente de Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con componentes DeltaNet y atencion (derivada de Qwen3.5, segun etiquetas y model card) |
| Parametros totales | 9B (segun nombre y modelo base ornith-ai/Ornith-1.5-9B) |
| Parametros activos | no disponible (no hay indicacion de que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point Tensix: `bfloat4_b` en entradas DeltaNet, Q/K/V de atencion y MLP; `bfloat8_b` en salidas DeltaNet/atencion; tensores restantes en BF16 |
| Idiomas soportados | ingles (en), coreano (ko) |
| Licencia | MIT (componentes heredados Qwen3.5 bajo Apache 2.0) |
| Formato de pesos | Tensix tiles empaquetados (`bfp4-packed/`), unpack a BF16 mediante `tensix_bfp.packed unpack`; safetensors en el repo |

## Arquitectura y entrenamiento

El modelo base ornith-ai/Ornith-1.5-9B pertenece a la familia Qwen3.5 segun las etiquetas del repositorio. La model card menciona explicitamente una combinacion de DeltaNet y atencion: las entradas de DeltaNet, las matrices Q/K/V de atencion y las entradas MLP se cuantizan a `bfloat4_b`, mientras que las salidas de DeltaNet y de atencion se mantienen en `bfloat8_b` y el resto de tensores permanecen en BF16. La presencia de DeltaNet sugiere un diseno hibrido entre mecanismos de atencion lineal/recurrente y atencion estandar, orientado a reducir el coste de contexto largo, si bien la longitud de contexto concreta no se detalla en la informacion disponible.

No hay datos sobre el numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineamiento (RLHF, DPO) ni innovaciones adicionales del modelo base en la informacion proporcionada. La model card del fork cuantizado documenta unicamente el proceso de cuantizacion: medicion de KL medio de 0,0545 frente a BF16 y una verificacion de fidelidad numerica en las capas 0, 16 y 31 con PCC >= 0,999974 en Tenstorrent Blackhole p300c. Tambien se indica que la decodificacion greedy coincide con Transformers en 30+2/32 tokens para 1 y 2 chips y 31+1/32 para 4 chips, lo que sugiere soporte de especulacion/MTP (desactivado en las mediciones, con MTP off).

## Capacidades

- Generacion de texto en ingles y coreano, segun los idiomas declarados en el repositorio.
- Razonamiento y tareas de comprension derivadas del modelo base Ornith-1.5-9B; no se detallan capacidades especificas adicionales en la model card.
- Ejecucion sobre aceleradores Tenstorrent Tensix (Blackhole p300c) con tensor parallelism de 1, 2 y 4 chips.
- Decodificacion trazada (traced decode) con elevado throughput de prefill (pp512).
- Verificacion numerica y compatibilidad con Transformers en decodificacion greedy.
- Herramientas de desarrollo asociadas: `tensix-runner` (v0.2.0+), `tensix-bfp-gptq` para descomprimir tiles a BF16.
- No se declaran capacidades de vision, audio, tool calling ni modo razonamiento en la informacion disponible.

## Casos de uso

- Inferencia local en Tenstorrent Blackhole: despliegue de un LLM de 9B en 1, 2 o 4 tarjetas p300c mediante `tensix-runner`, aprovechando el bajo consumo por token (1,246 J/tok en 1 chip) frente a alternativas GPU en el mismo rango de capacidad.
- Servidores de generacion de texto en produccion con requisitos de eficiencia energetica: la configuracion de 4 chips alcanza 5.554 tok/s en prefill (pp512) y 130,67 tok/s sostenidos en decodificacion con 236,2 W de consumo, utilizable como endpoint de inferencia de texto en entornos donde la energia por token es una metrica clave.
- Prototipado y evaluacion de cuantizacion en block floating point: el repositorio incluye tooling (`tensix-bfp-gptq`) para descomprimir tiles a BF16 y comparar frente al modelo base, siendo un banco de pruebas para investigadores que estudian BFP4/BFP8 en LLMs.
- Investigacion sobre arquitecturas hibridas con DeltaNet: el modelo permite experimentar en hardware Tenstorrent con una variante caracterizada numericamente (KL = 0,0545, PCC >= 0,999974 en capas seleccionadas).
- Asistentes conversacionales en ingles y coreano para entornos con restriccion de acceso a GPUs NVIDIA, siempre que el despliegue sobre Tenstorrent sea viable.
- Educacion y desarrollo de runtime: el repositorio sirve como ejemplo reproducible de empaquetado de tensores Tensix, descarga via `hf download` y ejecucion con `tensix-runner`, adecuado para equipos que integran hardware Tenstorrent por primera vez.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card proporciona mediciones de inferencia sobre Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, ttnn 0.83.0):

| Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 2.999,09 | 58,05 | 55,41 | 62,42 | 77,7 | 1,246 |
| 2 | 2.920,03 | 77,74 | 77,68 | 88,70 | 131,7 | 1,485 |
| 4 | 5.554,28 | 119,62 | 118,19 | 130,67 | 236,2 | 1,807 |

La model card tambien reporta un KL medio de 0,0545 frente a BF16 y una coincidencia de decodificacion greedy con Transformers de 30+2/32 (1c/2c) y 31+1/32 (4c).

## Requisitos de hardware

- VRAM: no aplica para el modelo en formato Tensix; los pesos empaquetados ocupan 9,652 GB en disco.
- Hardware accesible: Tenstorrent Blackhole `p300c` (180 W TDP), en configuraciones de 1, 2 y 4 chips con tensor parallelism TP1, TP2 y TP4.
- Consumo medido: 77,7 W (1 chip), 131,7 W (2 chips), 236,2 W (4 chips).
- Opciones de despliegue: `tensix-runner` (v0.2.0+), descarga con `hf download`, descomprimcion de tiles a BF16 con `tensix_bfp.packed unpack` (util para ejecutar en entornos con soporte BF16).
- Latencia y throughput: segun la tabla anterior; prefill de 5.554 tok/s en configuracion de 4 chips y decodificacion sostenida de 130,67 tok/s.
- Requiere `ttnn 0.83.0` y versiones de `tensix-runner` a partir del 15-16 de diciembre de 2026 segun la model card.
- No cabe en GPUs de consumo: los pesos estan en formato Tensix, no en GGUF, y no hay indicacion de soporte para llama.cpp, Ollama, vLLM o TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Formato/hardware | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ornith-1.5-9B-Tenstorrent-Tensix | 9B | Tensix BFP4/BFP8, Tenstorrent Blackhole | no disponible | 130,67 tok/s decode sostenido (4 chips) | MIT | Hugging Face; 30 descargas |
| ornith-ai/Ornith-1.5-9B (base) | 9B | BF16, GPU/CPU estandar | no disponible | no disponible | MIT | Hugging Face |
| Qwen3.5 (familia) | varios | GPU estandar | no disponible | no disponible | Apache 2.0 (componentes heredados) | no disponible |
| Otros LLMs de 7-9B en GGUF/GPU | 7-9B | GGUF/BF16, GPU de consumo | variable | no disponible | variable | no disponible |

La comparativa se limita a la info disponible: no hay resultados de benchmarks estandar para situar el modelo frente a alternativas de su tamano. La ventaja diferencial es la ejecucion sobre hardware Tenstorrent con eficiencia energetica documentada; en GPU de consumo no hay datos.

## Limitaciones y advertencias

- La cuantizacion BFP4/BFP8 introduce una divergencia de KL de 0,0545 frente a BF16; en tareas sensibles a precision numerica conviene validar con evaluaciones propias.
- Solo se declaran ingles y coreano como idiomas soportados; el comportamiento en castellano no esta garantizado.
- No hay datos sobre la longitud de contexto, los datos de entrenamiento ni las capacidades de tool calling o agentes; no asumir soporte.
- Riesgo de alucinacion inherente a un LLM de 9B sin datos de alineamiento disponibles en la informacion.
- La licencia MIT es permisiva, pero los componentes heredados de Qwen3.5 mantienen Apache 2.0; revisar `NOTICE` y `UPSTREAM_QWEN_LICENSE` antes de uso comercial.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El despliegue requiere hardware Tenstorrent; no es un artefacto ejecutable en GPU de consumo ni en runtimes estandar (vLLM, llama.cpp, Ollama).
- El repositorio tiene traccion baja (30 descargas, 0 likes) y la model card depende de versiones de software muy concretas de `ttnn` y `tensix-runner` (fechas de diciembre de 2026).
- No se documentan sesgos conocidos en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/ornith-1.5-9b-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de benchmarks del repositorio: https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
