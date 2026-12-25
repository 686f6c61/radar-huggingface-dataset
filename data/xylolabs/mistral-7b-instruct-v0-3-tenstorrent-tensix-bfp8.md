# Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix-BFP8

## Resumen

Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix-BFP8 es una cuantizacion en punto flotante por bloques (block floating point, BFP) de Mistral-7B-Instruct-v0.3 empaquetada especificamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). La desarrolla Xylolabs como proyecto comunitario independiente no afiliado a Tenstorrent y convierte los pesos de atencion y MLP a formatos `bfloat8_b` (en el directorio `bfp8-packed/`) manteniendo el resto en `bf16`, con el objetivo de ejecutar el modelo en hardware de inferencia de bajo consumo con el runtime `tensix-runner`.

El modelo resuelve un problema concreto: llevar un LLM instructivo de 7B a aceleradores Tensix con la menor perdida de calidad posible. Segun la model card, la variante BFP8 obtiene un KL medio de 0.00070 y la BFP4 de 0.03221 frente al modelo original, medidos sobre 16.288 posiciones de texto en ingles y coreano. En Blackhole (TT-QuietBox 2, 180 W por placa, batch 1) la version BFP8 alcanza 2.160 tok/s en prefill (pp512) y 43,5 tok/s en generacion (tg128) con un chip, y hasta 7.260 tok/s de prefill con cuatro chips en TP4.

Es relevante para equipos que estan evaluando inferencia de LLMs sobre alternativas no-GPU (Tenstorrent Blackhole/Wormhole) y necesitan saber que modelo, formato de cuantizacion y rendimiento energetico pueden esperar. La licencia Apache 2.0, heredada del modelo base, facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-7B-Instruct-v0.3) con pesos cuantizados en block floating point para Tensix |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el repo no detalla ventana contextual; depende del modelo base) |
| Tipos de cuantizacion | BFP8 (`bfloat8_b` en atencion y MLP, resto `bf16`) y BFP4 (`bfloat4_b` en atencion y MLP, resto `bf16`) |
| Idiomas soportados | no disponible en la informacion proporcionada (las metricas KL se midieron con texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados para Tensix (`bfp8-packed/`, `bfp4-packed/`); descompresion a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

La ficha describe un empaquetado de pesos, no un modelo entrenado desde cero: la arquitectura subyacente es la del transformer denso Mistral-7B-Instruct-v0.3 (modelo base `mistralai/Mistral-7B-Instruct-v0.3`). Xylolabs aplica cuantizacion block floating point a las matrices de atencion y de MLP, empleando los formatos nativos de Tenstorrent `bfloat8_b` y `bfloat4_b`, mientras que el resto de los tensores permanece en `bf16`. Los pesos resultantes se empaquetan en directorios llamados `bfp8-packed/` y `bfp4-packed/` con un tamano en disco de 7,956 GB y 4,466 GB respectivamente.

La informacion proporcionada no detalla el dataset de calibracion, el proceso de entrenamiento, ni si hubo RLHF o DPO en el modelo base; los unicos datos de evaluacion son los KL medios (0.00070 para BFP8 y 0.03221 para BFP4) medidos sobre 16.288 posiciones en WikiText-2 y Wikipedia coreana, con y sin plantilla de chat. La herramienta de referencia para descomprimir a BF16 y validar el proceso es `tensix-bfp-gptq`.

## Capacidades

- Generacion de texto instructivo en modo chat (heredado de Mistral-7B-Instruct-v0.3; se menciona compatibilidad con plantilla de chat en la evaluacion).
- Razonamiento y respuesta a preguntas, herencia directa del modelo base.
- Capacidad multilingue: la evaluacion cubre ingles y coreano, aunque no se documenta la lista oficial de idiomas.
- Ejecucion en NPUs Tenstorrent Wormhole y Blackhole mediante los runtimes `tensix-runner` y `tensix-kernels` sobre TT-NN 0.83.0.
- Compatibilidad de kernel con `tt-metal`, `ttnn` y `tt-forge` (segun los tags del repositorio).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking en la informacion proporcionada.

## Casos de uso

- Inferencia sobre acceleradores no-GPU: despliegue de un LLM de 7B instructivo en Blackhole (TT-QuietBox 2) para experimentar con hardware alternativo a las GPUs, usando `tensix-runner` y las variantes BFP8 o BFP4 segun el equilibrio calidad/velocidad deseado.
- Investigacion en cuantizacion block floating point: la publicacion de los KL medios y de los dos formatos empaquetados permite reproducir experimentos de cuantizacion sobre hardware Tensix y comparar el impacto de BFP8 frente a BFP4.
- Despliegue de bajo consumo energetico: en Blackhole p300c con limite de 180 W, la version BFP8 obtiene hasta 43,5 tok/s con un chip y 90,9 tok/s con dos chips, util para entornos con restricciones energeticas donde el consumo por token (1,605 J/tok y 1,584 J/tok) es un criterio principal.
- Servicio de generacion en batch 1 para prototipos: util para aplicaciones interactivas ligeras donde la latencia moderada (decodificacion directa) es aceptable y se busca reducir el coste de propiedad.
- Validacion de paridad numerica: la model card confirma que greedy-32 coincide con transformers (`32/32` en BFP8 1c, 2c y 4c, y `31+1/32` en BFP4 1c), lo que permite usar el paquete para comprobar reproducibilidad de inferencias frente a la implementacion de referencia.
- Flujos de trabajo de agentes de codigo que automatizan la ejecucion del modelo: la model card incluye un prompt de "quickstart with agents" para que un agente descargue y ejecute el modelo directamente, lo que facilita el onboarding en entornos de desarrollo.

## Benchmarks y rendimiento

| Configuracion | Chips | pp512 (tok/s) | tg128 (tok/s) | d4096 (tok/s) | Steady (tok/s) | Vatios | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.276,13 | 72,07 | 69,33 | 82,47 | 82,0 | 0,995 |
| `bfp4-packed/` | 2 | 5.706,69 | 125,54 | 108,36 | 133,62 | 149,3 | 1,118 |
| `bfp4-packed/` | 4 | 8.029,99 | 124,11 | 119,51 | 126,84 | 208,0 | 1,640 |
| `bfp8-packed/` | 1 | 2.160,43 | 43,47 | 38,73 | 53,81 | 86,3 | 1,605 |
| `bfp8-packed/` | 2 | 5.006,02 | 90,87 | 81,31 | 94,42 | 149,6 | 1,584 |
| `bfp8-packed/` | 4 | 7.260,29 | 107,32 | 96,91 | 113,42 | 245,5 | 2,165 |

Metricas de calidad frente al modelo base: KL medio 0.00070 para BFP8 y 0.03221 para BFP4, sobre 16.288 posiciones en ingles y coreano. El resto de detalles esta en el archivo `BENCHMARKS.md` del repositorio (no incluido en la informacion proporcionada).

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole (la tabla de rendimiento corresponde a Blackhole p300c con limite de 180 W por placa, TT-QuietBox 2).
- No es una cuantizacion pensada para GPUs: la ejecucion documentada se realiza con `tensix-runner` y `tensix-kernels` sobre TT-NN 0.83.0, no con vLLM, llama.cpp, Ollama ni TGI.
- Tamano en disco: 7,956 GB para `bfp8-packed/` y 4,466 GB para `bfp4-packed/`; el repositorio completo ocupa 11,9 GB.
- Configuraciones medidas: 1, 2 y 4 chips en tensor parallel (TP2 y TP4), con batch 1, decodificacion directa y MTP desactivado.
- No se dispone de datos de VRAM ni de estimaciones para GPU convencionales en la informacion proporcionada.
- Para comparar con el estado BF16 del modelo base se proporciona la herramienta `tensix-bfp-gptq`, que descomprime los pesos empaquetados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix-BFP8 | no disponible (base 7B) | no disponible | Apache 2.0 | Tensix (Wormhole/Blackhole) | Hugging Face, repo `tensix-runner` |
| mistralai/Mistral-7B-Instruct-v0.3 | 7B | no disponible | Apache 2.0 | GPU generalista | Hugging Face |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de otros paquetes comparables para Tensix ni de resultados de benchmarks de terceros con los que contrastar.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce perdida notable de calidad (KL 0.03221 frente a 0.00070 en BFP8); solo conviene usarla cuando el rendimiento por token o el tamano en disco lo requieran.
- La ejecucion depende de un runtime comunitario (`tensix-runner`) y de kernels propios (`tensix-kernels`); no hay soporte documentado en ecosistemas como vLLM o llama.cpp.
- Es un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- No se documenta en la informacion disponible la lista de idiomas soportados, el riesgo de alucinacion ni sesgos del modelo; son atribuibles al modelo base y deben evaluarse por el usuario.
- Los resultados de rendimiento corresponden a batch 1, decodificacion directa y MTP desactivado; no se documentan escenarios de batch alto ni de servido concurrente.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben referenciarse segun `NOTICE`.
- Los recuentos de parametros y la ventana de contexto no estan verificados en el repositorio; no deben inferirse de los datos de la ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/mistral-7b-instruct-v0.3-tenstorrent-tensix/
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Herramienta de desempaquetado `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Kernels `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
