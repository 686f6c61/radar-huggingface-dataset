# Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4-MLP

## Resumen

`Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4-MLP` es una exportación cuantizada de `google/gemma-4-E2B` preparada por Xylolabs para ejecutarse en aceleradores Tenstorrent Tensix (arquitecturas Blackhole y Wormhole) mediante el runtime `tensix-runner`. El modelo no es un entrenamiento nuevo, sino una conversión de los pesos del modelo base de Google a formatos de bloque en coma flotante (`bfloat4_b` y `bfloat8_b`) empaquetados en mosaicos Tensix, con el resto de capas en `bf16`.

La ficha publica dos variantes: `bfp4-packed/` (MLP en `bfloat4_b`, atención en `bfloat8_b`, resto en `bf16`, 8,585 GB) y `bfp8-packed/` (atención y MLP en `bfloat8_b`, resto en `bf16`, 9,364 GB). La diferencia de fidelidad respecto al modelo en `bf16` se mide con divergencia KL: 0,03708 para BFP4 y 0,00151 para BFP8 sobre 8.176 posiciones de texto plano en inglés y coreano (WikiText-2 y Wikipedia en coreano).

Su relevancia es de nicho pero concreta: permite ejecutar un modelo Gemma 4 en hardware Tenstorrent con decodificación trazada y paralelismo tensorial (TP2/TP4), con métricas publicadas de rendimiento, consumo y energía en chips Blackhole p300c. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4, modelo base `google/gemma-4-E2B`); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | No disponible (el recuento de parametros de la ficha no esta verificado; no se infiere tamano de pesos ni VRAM a partir de el) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (los benchmarks incluyen decodificacion a profundidad 4096, `d4096`) |
| Tipos de cuantizacion | Bloque en coma flotante Tensix: `bfloat4_b` (MLP en la variante BFP4) y `bfloat8_b` (atencion en BFP4; atencion y MLP en BFP8); resto de capas en `bf16` |
| Idiomas soportados | No disponible en la ficha; la evaluacion KL cubre ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors`, empaquetados en mosaicos Tensix (`bfp4-packed/`, `bfp8-packed/`); desempaquetables a `bf16` con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del modelo base `google/gemma-4-E2B` de Google, no un modelo entrenado desde cero. Xylolabs aplica un esquema de cuantizacion en bloque en coma flotante orientado a los mosaicos de calculo de los nucleos Tensix: las capas MLP y de atencion se almacenan en `bfloat4_b` o `bfloat8_b` segun la variante, mientras que el resto de pesos permanece en `bf16`. Los pesos se empaquetan en mosaicos Tensix para su carga directa por `tensix-runner` (version `v0.4.0` o posterior) y se pueden desempaquetar a `bf16` mediante la herramienta `tensix_bfp.packed unpack` del repositorio `tensix-bfp-gptq`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO: esos datos corresponden al modelo base de Google y no se detallan en la ficha. La innovacion tecnica destacable es el formato de bloque Tensix (`bfloat4_b`/`bfloat8_b`) con empaquetado en mosaicos, que reduce el tamano del repositorio (8,585 GB en BFP4 frente a 9,364 GB en BFP8) y acelera la decodificacion entre un 2 % y un 8 % en un solo chip, a costa de aumentar la divergencia KL de 0,0015 a 0,0371.

## Capacidades

- Generacion de texto autoregresiva: validada con coincidencia de 32/32 tokens greedy frente a `transformers` en todas las configuraciones medidas.
- Pipeline declarado `any-to-any`, lo que sugiere entrada y salida multimodal, aunque la ficha no detalla que modalidades concretas estan soportadas.
- Razonamiento y generacion de codigo: no disponibles como capacidades verificadas en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: la evaluacion KL cubre ingles y coreano; no se especifica la lista completa de idiomas.
- Modo de pensamiento (etiquetas think): no disponible.
- Ejecucion en aceleradores Tenstorrent Tensix con decodificacion trazada (`--trace`, `--kernels`) y paralelismo tensorial TP2/TP4 con `FABRIC_1D_RING`.

## Casos de uso

- Inferencia en hardware Tenstorrent: despliegue del modelo en chips Blackhole p300c o Wormhole usando `tensix-runner` v0.4.0 o posterior, con la variante BFP8 si se prioriza fidelidad (KL 0,00151) o BFP4 si se prioriza velocidad y menor huella (KL 0,03708).
- Servicio de generacion de texto de bajo consumo: en un solo chip Blackhole p300c la variante BFP8 sostiene 85,16 tok/s en `tg128` con 55,6 W y 0,556 J/token, adecuado para entornos con restricciones termicas o de energia.
- Escalado con paralelismo tensorial: con TP4 en BFP8 se alcanzan 101,80 tok/s en `tg128 d0` y 98,01 tok/s en `d4096` con 186,0 W, util para servir peticiones concurrentes en un nodo multi-chip.
- Evaluacion comparativa de cuantizacion: el par BFP4/BFP8 permite medir en produccion el compromiso entre velocidad de decodificacion (2-8 % mas rapida en BFP4) y fidelidad respecto a `bf16` mediante la divergencia KL publicada.
- Integracion en pipelines de agentes de codigo: la ficha incluye un prompt de arranque rapido para agentes que ejecutan el modelo en `tensix-runner`, pensado para entornos de desarrollo automatizado.
- Preprocesado y validacion de pesos: el desempaquetado a `bf16` con `tensix_bfp.packed unpack` permite reutilizar los pesos cuantizados en flujos de trabajo fuera de Tenstorrent o verificar la conversion.
- Investigacion sobre formatos de bloque en coma flotante: el modelo sirve como caso de estudio reproducible de cuantizacion `bfloat4_b`/`bfloat8_b` en mosaicos, con tablas completas en `BENCHMARKS.md`.

## Benchmarks y rendimiento

Rendimiento en chips Blackhole p300c (batch 1, decodificacion simple, trazada, `ttnn 0.83.0`; todas las filas coinciden con `transformers` en 32/32 tokens greedy):

| Carpeta | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---|---|---|---|---|---|
| `bfp4-packed/` | 1c trazado | 3.572 | 86,74 | 88,40 | 60,8 | 0,566 |
| `bfp4-packed/` | 2c TP2 trazado | 4.726 | 98,48 | 96,24 | 99,6 | 0,833 |
| `bfp4-packed/` | 4c TP4 trazado | 4.285 | 98,05 | 97,92 | 174,1 | 1,447 |
| `bfp8-packed/` | 1c trazado | 5.122 | 85,16 | 82,19 | 55,6 | 0,556 |
| `bfp8-packed/` | 2c TP2 trazado | 5.045 | 97,95 | 92,62 | 105,1 | 0,937 |
| `bfp8-packed/` | 4c TP4 trazado | 5.229 | 101,80 | 98,01 | 186,0 | 1,573 |

Fidelidad frente a `bf16` (divergencia KL media sobre 8.176 posiciones de texto plano en ingles y coreano, WikiText-2 test y Wikipedia en coreano):

| Carpeta | Formatos | Tamano (GB) | KL medio a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | MLP `bfloat4_b`; atencion `bfloat8_b`; resto `bf16` | 8,585 | 0,03708 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`; resto `bf16` | 9,364 | 0,00151 |

No se han publicado resultados de benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El modelo esta orientado a aceleradores Tenstorrent Tensix, no a GPU convencionales, y la ficha no proporciona requisitos de VRAM.
- GPU recomendadas: no aplica; el hardware objetivo son chips Tenstorrent Blackhole p300c y Wormhole con soporte Tensix.
- Compatibilidad con GPU de consumo: no disponible; no se documenta ejecucion en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: `tensix-runner` v0.4.0 o posterior con `tensix-kernels` (rama `v0.4.0`) y `ttnn 0.83.0`; descarga con `hf download Xylolabs/gemma-4-E2B-Tenstorrent-Tensix --include "bfp8-packed/*"`; desempaquetado a `bf16` con `python -m tensix_bfp.packed unpack` de `tensix-bfp-gptq`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: segun la tabla anterior, entre 85,16 y 101,80 tok/s en `tg128` segun variante y numero de chips; `pp512` entre 3.572 y 5.229 tok/s. La primera ejecucion compila los kernels y tarda mas.
- Consumo: entre 55,6 W (BFP8, 1 chip) y 186,0 W (BFP8, TP4); energia entre 0,556 y 1,573 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4-MLP` | No disponible | No disponible | 86,74-98,48 tok/s en `tg128` (Blackhole p300c); KL 0,03708 a BF16 | Apache 2.0 | Hugging Face, 27 descargas, 0 likes |
| `google/gemma-4-E2B` (modelo base) | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada | Hugging Face (referenciado como base) |
| Variante `bfp8-packed/` del mismo repositorio | No disponible | No disponible | 85,16-101,80 tok/s en `tg128`; KL 0,00151 a BF16 | Apache 2.0 | Incluida en el mismo repositorio |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La variante BFP4 introduce una divergencia KL de 0,03708 frente a `bf16`, mas de veinte veces superior a la de BFP8 (0,00151); para tareas sensibles a la fidelidad conviene usar `bfp8-packed/`.
- El modelo esta acoplado al ecosistema Tenstorrent: requiere `tensix-runner` v0.4.0 o posterior, `tensix-kernels` y `ttnn`; no se documenta su ejecucion en GPU convencionales.
- La primera ejecucion compila kernels y presenta mayor latencia; los benchmarks publicados usan decodificacion trazada, por lo que el rendimiento sin traza puede diferir.
- El recuento de parametros de la ficha no esta verificado; no deben inferirse tamano de pesos ni requisitos de VRAM a partir de el.
- No hay datos publicados de calidad de tarea (MMLU, HumanEval, GSM8K), sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma mas alla de la evaluacion KL en ingles y coreano.
- La licencia Apache 2.0 permite uso comercial, pero el aviso de marcas indica que es un proyecto comunitario independiente no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El pipeline declarado es `any-to-any`, pero no se detallan las modalidades soportadas ni su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e2b-tenstorrent-tensix/
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Kernels Tensix: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantizacion y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks: `BENCHMARKS.md` en el repositorio de Hugging Face
- Licencia y cambios: `LICENSE` y `NOTICE` en el repositorio de Hugging Face
