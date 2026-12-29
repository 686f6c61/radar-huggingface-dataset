# Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix

## Resumen

Ornith-1.5-35B-A3B-Tenstorrent-Tensix es una cuantizacion del modelo base ornith-ai/Ornith-1.5-35B-A3B publicada por Xylolabs, disenada especificamente para ejecutarse en los aceleradores NPU de Tenstorrent (arquitectura Tensix, en concreto Blackhole p300c). No es un modelo nuevo: es un artefacto de despliegue que convierte los pesos de un modelo de arquitectura MoE de 35B parametros totales y 3B activos en tiles de precision reducida (block floating point `bfloat4_b` y `bfloat8_b`) compatibles con el runtime `tt-metal`/`ttnn`.

La motivacion es practica: permite servir un modelo de clase 35B MoE en hardware no-NVIDIA con un consumo medido de 185,7 W en configuracion de 4 chips, manteniendo una calidad cercana al BF16 de referencia (KL media de 0,058006 sobre 8.188 posiciones de texto en ingles y coreano). El repo ocupa 21,2 GB en su carpeta empaquetada `text-bfp4-packed/`.

El modelo base hereda componentes de Qwen3.5 (licencia Apache 2.0 de Alibaba Cloud), mientras que los pesos cuantizados se distribuyen bajo licencia MIT. Es un proyecto comunitario independiente, sin afiliacion con Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (sparse mixture of experts), codificador de texto; hereda componentes de Qwen3.5 |
| Parametros totales | 35B (denominacion del modelo base) |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Routed experts en `bfloat4_b`; attention, shared experts y LM head en `bfloat8_b`; tensores restantes en BF16; almacenamiento en tiles Tensix (block floating point) |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | MIT (pesos cuantizados); componentes Qwen3.5 heredados bajo Apache 2.0, Copyright 2026 Alibaba Cloud |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`text-bfp4-packed/`); unpack a BF16 disponible via `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 35B parametros totales y 3B activos por token, descendiente del modelo base `ornith-ai/Ornith-1.5-35B-A3B`, que a su vez incorpora componentes de Qwen3.5 (attribution Apache 2.0 en el fichero `UPSTREAM_QWEN_LICENSE` y detalles en `NOTICE`). Esta publicacion no entrena el modelo: aplica cuantizacion GPTQ en formato block floating point adaptada al hardware Tensix, con precision diferenciada por tipo de tensor (4 bits para los expertos enrutados, 8 bits para atencion, expertos compartidos y LM head, BF16 para el resto).

No hay informacion disponible en la model card sobre datos de entrenamiento, numero de tokens, composicion del dataset ni metodos de alineacion (RLHF/DPO). La unica metrica de calidad publicada es la divergencia KL media frente a BF16 (0,058006 sobre 8.188 posiciones de texto en ingles y coreano) y la verificacion de que la decodificacion con trazas coincide con la decodificacion eager en 32 de 32 tokens greedy. El modelo es solo decodificador de texto (text decoder only); no se incluye codificador de vision u otros modulos.

## Capacidades

- Generacion de texto autoregresiva en ingles y coreano.
- Razonamiento distribuido en expertos: el enrutamiento MoE activa 3B de los 35B parametros por token, lo que permite cargar el modelo completo pero con coste de computo reducido por paso.
- Inferencia compatible con decodificacion trazada (traced decode) en `tensix-runner`, con coincidencia verificada frente a modo eager.
- Despliegue multi-chip con paralelismo de tensor: configuraciones probadas de 1, 2 y 4 chips Blackhole p300c (TP2 y TP4).
- Recomendacion en la model card de uso con agentes coding, mediante un comando de descarga y ejecucion directa.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Servicio de generacion de texto en clusters no-NVIDIA: el modelo permite atender peticiones de un 35B MoE en 1 a 4 chips Blackhole p300c con 76 a 107 tok/s de decodificacion, como alternativa frente a GPUs. Es adecuado porque los pesos estan preempaquetados en formato nativo de Tensix y no requieren conversion en produccion.
- Evaluacion e investigacion en hardware Tenstorrent: proporciona un punto de partida reproducible (comando `tensix-runner run ... --chips 4 --trace`) para estudiar el rendimiento de un MoE grande bajo block floating point, con datos publicados de tok/s y energia.
- Inferencia de bajo consumo energetico: con 185,7 W medidos y 1,722 J/token en la configuracion de 4 chips, encaja en despliegues con restricciones termicas o de presupuesto energetico.
- Procesamiento de texto en ingles y coreano: el modelo soporta explicitamente ambos idiomas, de modo que puede emplearse en pipelines bilingues de traduccion asistida o generacion de contenido, con el caveat de la calidad medida en KL sobre texto de esos dos idiomas.
- Prototipado local o en laboratorio con una sola NPU: la configuracion de 1 chip ofrece 1.441 tok/s de prefill (pp512) y 76 tok/s de generacion (tg128), suficiente para iterar en prompts cortos y validar prompts de sistema.
- Banco de pruebas de cuantizacion: comparar el efecto de `bfloat4_b`/`bfloat8_b` frente a BF16 usando la metrica KL y los 32 tokens greedy de referencia para validar integraciones de `tensix-runner`.
- Despliegue de agentes de codigo en entornos de desarrollo: la guia de uso con agentes coding permite lanzar descarga e inferencia desde un asistente, con la limitacion de que el modelo no documenta function calling.

## Benchmarks y rendimiento

Rendimiento medido en chips Tenstorrent Blackhole p300c (180 W TDP, relojes de stock, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`, con `--kernels`; TP2 sobre fuente de `tensix-runner` de 2026-12-21, TP4 sobre fuente de 2026-12-19 con `FABRIC_1D_RING`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `text-bfp4-packed/` | 1 | 1.441,02 | 76,14 | 75,35 | - | - | - |
| `text-bfp4-packed/` | 2 | 2.219,78 | 105,12 | 104,16 | - | - | - |
| `text-bfp4-packed/` | 4 | 2.837,61 | 95,27 | 93,54 | 107,85 | 185,70 | 1,722 |

Calidad de cuantizacion: KL media de 0,058006 sobre 8.188 posiciones de texto ingles y coreano frente a BF16. Verificacion de trazado: coincidencia en 32/32 tokens greedy entre decodificacion trazada y eager. Tamano empaquetado: 21,242 GB.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent de la generacion Blackhole, chip `p300c`, en configuraciones de 1, 2 o 4 chips. La model card menciona tambien Wormhole unicamente como marca comercial, sin afirmar soporte.
- No es un modelo para GPU convencional: los pesos estan empaquetados como tiles Tensix y no se indica que carguen en CUDA, ROCm o CPUs.
- Peso en disco: 21,2 GB para `text-bfp4-packed/`. Se puede desempaquetar a BF16 con `python -m tensix_bfp.packed unpack`, lo que previsiblemente aumenta el tamanio (valor no publicado).
- Opciones de despliegue: `tensix-runner` v0.4.0 o superior, con kernels de `tensix-kernels` (rama v0.4.0). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Compilacion de kernels: la primera ejecucion compila kernels y tarda mas de lo normal.
- Latencia y throughput: ver tabla de benchmarks. En 4 chips se alcanza 2.837,61 tok/s de prefill (pp512) y 107,85 tok/s de decode sostenido con 185,7 W, equivalente a 1,722 J por token.
- La configuracion de 1 chip (76 tok/s de decode) es la opcion de menor coste de hardware, mientras que 2 chips ofrecen el mejor decode a d=0 (105,12 tok/s) por delante de la configuracion de 4 chips en tg128 (95,27 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-Tenstorrent-Tensix (este) | 35B totales / 3B activos (MoE) | no disponible | en, ko | MIT (con componentes Apache 2.0) | Tenstorrent Blackhole via `tensix-runner` | Solo decodificador de texto; KL 0,058 frente a BF16; 107,85 tok/s en 4 chips |
| ornith-ai/Ornith-1.5-35B-A3B (modelo base) | 35B totales / 3B activos (MoE) | no disponible | en, ko | MIT segun el modelo base | No especificado en este repo | Es el origen BF16 de la cuantizacion; mismo linaje Qwen3.5 |
| Qwen3.5 (componentes heredados) | no disponible | no disponible | no disponible | Apache 2.0, Copyright 2026 Alibaba Cloud | No especificado | Citado en `UPSTREAM_QWEN_LICENSE` y `NOTICE` como origen de componentes; no es una alternativa equivalente completa |

No se dispone de comparativas numericas de rendimiento frente a otros modelos de 35B MoE en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo solo de texto: no incorpora encoder de vision ni modulos multimodales; cualquier tarea de imagen requiere otro modelo.
- Idiomas limitados a ingles y coreano de forma explicita; el rendimiento en castellano u otros idiomas no esta documentado y la KL de cuantizacion se midio solo sobre texto en en/ko.
- La cuantizacion a `bfloat4_b` en expertos enrutados introduce una perdida medible (KL media 0,058006 frente a BF16); para tareas sensibles a precision conviene usar la version sin cuantizar del modelo base.
- Hardware muy especifico: requiere NPUs Tenstorrent Blackhole y runtime `tensix-runner` v0.4.0 o superior; no sirve para GPUs NVIDIA/AMD ni para despliegues estandar con vLLM u Ollama.
- Primera ejecucion lenta por compilacion de kernels de `tensix-kernels`.
- Licencia mixta: MIT para los pesos cuantizados pero Apache 2.0 para los componentes Qwen3.5 heredados; es necesario conservar `LICENSE`, `UPSTREAM_QWEN_LICENSE` y `NOTICE` y citar el modelo base.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc. Los nombres Tenstorrent, Tensix, Blackhole y Wormhole son marcas de dicha empresa.
- Sin datos publicados de contexto maximo, sesgos, filtraje de contenido ni seguridad en produccion; no se documenta tool calling ni soporte de agentes.
- Riesgo de alucinacion no evaluado: la model card no publica tasas de alucinacion ni evaluaciones de verdad factual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/ornith-1.5-35b-a3b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramientas de cuantizacion BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
