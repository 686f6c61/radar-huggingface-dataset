# Xylolabs/granite-3.0-8b-instruct-Tensix-BFP8

## Resumen

Xylolabs/granite-3.0-8b-instruct-Tensix-BFP8 es una cuantizacion de ibm-granite/granite-3.0-8b-instruct realizada por Xylolabs para aceleradores NPU Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El modelo aplica cuantizacion en bloque de punto flotante (block floating point, BFP) de tipo `bfloat8_b` a las capas de atencion y MLP, manteniendo el resto de tensores en bf16, y empaqueta los pesos como tiles Tensix para su ejecucion via TT-NN.

El modelo base es un transformer decoder-only de 8.000 millones de parametros de la familia Granite 3.0 de IBM, ajustado con instrucciones. La cuantizacion busca reducir el peso en disco (9,277 GB empaquetados en BFP8 frente a los 13,8 GB del repo completo) con una degradacion minima medida: KL medio de 0,00120 frente a BF16 sobre 16.248 posiciones de texto en ingles y coreano.

Su relevancia practica es acotada pero especifica: es una de las pocas cuantizaciones publicadas especificamente para hardware Tenstorrent, con metricas de rendimiento reales sobre Blackhole p300c (TT-QuietBox 2), lo que permite desplegar un modelo instructivo de 8B en NPUs Tensix sin pasar por GPU convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Granite 3.0 8B) |
| Parametros totales | 8B (segun nombre del modelo base; recuento no verificado por el autor de la ficha) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP8 (bfloat8_b en atencion y MLP, resto bf16); tambien existe variante BFP4 (bfloat4_b) en carpeta `bfp4-packed/` |
| Idiomas soportados | No disponibles (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); convertible a BF16 mediante `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base ibm-granite/granite-3.0-8b-instruct: un transformer decoder-only denso de 8B, ajustado con instrucciones por IBM. Xylolabs no ha reentrenado el modelo; unicamente ha aplicado un pipeline de cuantizacion post-entrenamiento (BFP GPTQ, segun el repositorio `tensix-bfp-gptq`) que convierte las matrices de atencion y MLP a formato `bfloat8_b` en bloque y las almacena como tiles Tensix nativos.

La innovacion tecnica principal es el empaquetado nativo para TT-NN: los pesos se guardan ya en la disposicion de tiles que espera el runtime Tensix, de modo que `tensix-runner` puede cargarlos sin reordenaciones en tiempo de ejecucion. El autor reporta una divergencia KL media de 0,00120 frente a BF16 en BFP8 (y 0,06716 en BFP4), medida sobre 16.248 posiciones de WikiText-2 y Wikipedia en coreano, con un limite de referencia de 1,5 veces Q4_K_M. No se dispone de informacion sobre datos de entrenamiento, RLHF, DPO ni innovaciones como decodificacion especulativa; la model card indica que la decodificacion trazada usa MTP desactivado.

## Capacidades

- Generacion de texto instructiva en el estilo del modelo base Granite 3.0 8B instruct.
- Razonamiento, codigo y matematicas heredados del modelo base (no se detallan capacidades especificas en la informacion disponible).
- Soporte multilingue limitado a lo que ofrezca el base; la evaluacion de la cuantizacion cubre ingles y coreano.
- Ejecucion en NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante `tensix-runner` (version `e4361257` o superior) sobre TT-NN 0.83.0.
- Compatibilidad con `transformers` como libreria declarada, aunque los pesos empaquetados requieren las herramientas de Xylolabs para cargarse.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion proporcionada.

## Casos de uso

- Inferencia sobre TT-QuietBox 2 (Blackhole p300c): el modelo esta optimizado para ejecutarse en NPUs Tensix con 4.181 tok/s de prefill (pp512) y 28,8 tok/s de decode (tg128) a batch 1, lo que lo hace adecuado para entornos con hardware Tenstorrent y sin GPUs.
- Servicio de generacion de texto en produccion sobre Blackhole: con 122,5 ms hasta el primer token en prompts de 512 tokens y 67 W de consumo en decode, encaja en despliegues con restricciones de potencia.
- Prototipado en Wormhole: la cuantizacion BFP8 esta pensada para Wormhole y Blackhole, permitiendo validar cargas de trabajo de LLM en NPUs de gama Tensix.
- Evaluacion de cuantizacion BFP8: util como referencia para medir el impacto de `bfloat8_b` frente a BF16 (KL 0,00120) en flujos de investigacion sobre formatos de bloque.
- Despliegue con presupuesto de memoria reducido: el paquete BFP8 ocupa 9,277 GB empaquetados frente a 13,8 GB del repo completo, lo que facilita su distribucion y carga en dispositivos con almacenamiento limitado.
- Conversion a BF16 para pipelines estandar: mediante `tensix-bfp-gptq unpack` se puede recuperar una version BF16 y usar el modelo con `transformers` u otros runtimes convencionales.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), batch 1, decode trazado sin MTP, `tensix-runner` `f46e7e1` sobre TT-NN 0.83.0:

| Metrica | BFP8 (`bfp8-packed/`) |
|---|---:|
| Prefill pp512 (tok/s) | 4.181 |
| Primer token, prompt de 512 tokens (ms) | 122,5 |
| Decode tg128 (tok/s) | 28,8 |
| Decode a profundidad 4096 (tok/s) | 26,9 |
| Potencia en decode (W) | 67,0 |

Calidad de cuantizacion (KL medio frente a BF16 sobre 16.248 posiciones de ingles y coreano):

| Variante | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---:|---:|
| BFP4 (`bfp4-packed/`) | 5,292 | 0,06716 |
| BFP8 (`bfp8-packed/`) | 9,277 | 0,00120 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en NPUs Tensix, no en GPU. El paquete BFP8 ocupa 9,277 GB en disco y el BFP4 5,292 GB.
- Hardware objetivo: Tenstorrent Blackhole (p300c, TT-QuietBox 2) y Wormhole.
- GPU consumer: no es el destino de esta cuantizacion; los pesos empaquetados no son cargables directamente en GPU sin desempaquetar a BF16.
- Despliegue: `tensix-runner` (`e4361257`+) sobre TT-NN 0.83.0; desempaquetado a BF16 con `tensix-bfp-gptq` para runtimes convencionales.
- Latencia y throughput: 4.181 tok/s de prefill, 28,8 tok/s de decode, 122,5 ms de TTFT en Blackhole p300c a batch 1.
- Consumo: 67 W en decode sobre Blackhole p300c.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs granite-3.0-8b-instruct-Tensix-BFP8 | 8B | No disponible | Tiles Tensix BFP8/BFP4 | Apache 2.0 | NPU Tenstorrent |
| ibm-granite/granite-3.0-8b-instruct | 8B | No disponible | Safetensors BF16 | Apache 2.0 | GPU/CPU genericos |
| Cuantizaciones GGUF Q4_K_M del base | 8B | No disponible | GGUF | Apache 2.0 | CPU/GPU consumer |

La diferencia clave frente al base y a cuantizaciones GGUF es el formato nativo Tensix y la orientacion a NPUs Tenstorrent; el modelo base y las versiones GGUF son portables a GPU y CPU, mientras que esta version requiere `tensix-runner` o un desempaquetado previo.

## Limitaciones y advertencias

- Sesgos: no documentados en la informacion proporcionada; hereda los del modelo base Granite 3.0 8B instruct.
- Alucinacion: el modelo base es un LLM de 8B con riesgo de alucinacion habitual; la cuantizacion BFP8 anade una divergencia KL de 0,00120 frente a BF16, pequena pero no nula.
- Contexto e idiomas: la longitud de contexto no se especifica en la ficha; la evaluacion de calidad solo cubre ingles y coreano.
- Licencia: Apache 2.0 permite uso comercial; el autor indica que los cambios estan listados en `NOTICE`.
- Dependencia de herramientas: los pesos empaquetados requieren `tensix-runner` `e4361257`+ y TT-NN 0.83.0; no son cargables en vLLM, llama.cpp, Ollama ni TGI sin desempaquetar a BF16.
- Proyecto comunitario: no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent.
- Advertencia del autor: el recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- El comando de descarga de la model card referencia un repo distinto (`...-Tenstorrent-Tensix`) al de esta ficha (`...-Tensix-BFP8`), lo que puede causar confusion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md en el repositorio del modelo
