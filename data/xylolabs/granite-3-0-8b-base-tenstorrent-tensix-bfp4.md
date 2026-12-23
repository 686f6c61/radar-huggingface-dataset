# Xylolabs/granite-3.0-8b-base-Tenstorrent-Tensix-BFP4

## Resumen

Granite 3.0 8B Base para Tenstorrent Tensix es una cuantización del modelo base ibm-granite/granite-3.0-8b-base de IBM, publicada por Xylolabs y orientada específicamente a aceleradores Tenstorrent (Wormhole y Blackhole). El modelo original es un transformer decoder-only de 8.000 millones de parámetros entrenado por IBM para generación de texto en inglés. Esta versión no cambia la arquitectura, sino el formato de almacenamiento y la precisión de los pesos: las capas de atención y MLP se cuantizan en block floating point (bfloat4_b o bfloat8_b) y se empaquetan en teselas Tensix.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 8B en hardware de Tenstorrent con un consumo medido de 67,3 W (BFP4) o 71,4 W (BFP8) en un chip Blackhole p300c, con un throughput de generación sostenido de 28,98 y 28,28 tokens/s respectivamente. El repo ocupa 14,2 GB e incluye dos carpetas empaquetadas: `bfp4-packed/` (5,694 GB) y `bfp8-packed/` (9,679 GB). La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Granite 3.0 8B de IBM); pesos cuantizados en block floating point y empaquetados en teselas Tensix |
| Parametros totales | 8B (heredados del modelo base; el recuento del repo no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | bfloat4_b y bfloat8_b en atención y MLP; resto de capas en bf16/float32; almacenamiento en teselas Tensix |
| Idiomas soportados | Inglés (etiqueta `language: en`); la evaluación de KL cubre posiciones en inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en teselas Tensix (`bfp4-packed/`, `bfp8-packed/`); conversión a BF16 mediante `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo subyacente es Granite 3.0 8B Base de IBM, un transformer decoder-only de 8B parámetros. Esta publicación no reentrena el modelo: aplica una cuantización post-entrenamiento en block floating point (BFP) sobre las capas de atención y MLP, dejando el resto en bf16/float32, y reorganiza los tensores en el formato de teselas nativo de Tensix para su ejecución con TT-NN y `tt-metal`. El proceso de cuantización se documenta en el repositorio `tensix-bfp-gptq`.

La degradación introducida por la cuantización se mide como divergencia KL media frente al modelo BF16 sobre 8.184 posiciones en inglés y coreano: 0,05162 para BFP4 y 0,00090 para BFP8. El modelo BFP8 es prácticamente indistinguible del BF16 en términos de distribución de salida, mientras que BFP4 introduce una divergencia mayor pero mantiene la coincidencia greedy-32 con Transformers (32/32) según la model card.

## Capacidades

- Generación de texto autoregresiva en inglés, heredada del modelo base Granite 3.0 8B Base.
- Ejecución en aceleradores Tenstorrent Wormhole y Blackhole mediante `tensix-runner` (v0.2.0 o superior) y TT-NN 0.83.0.
- Dos niveles de precisión seleccionables: BFP4 (menor huella, 5,694 GB empaquetados) y BFP8 (mayor fidelidad, 9,679 GB empaquetados).
- Decodificación greedy verificada contra Transformers (coincidencia 32/32).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido; al ser una variante del modelo base, estas capacidades no están garantizadas.

## Casos de uso

- Inferencia en hardware Tenstorrent: despliegue de un modelo de 8B en un chip Blackhole p300c con 67,3 W de consumo en BFP4, adecuado para entornos con restricciones energéticas o de refrigeración.
- Servicio de generación de texto en inglés en entornos de borde o embebidos: el formato BFP4 de 5,694 GB permite cargar el modelo en memoria de un solo chip Tensix sin necesidad de GPU convencional.
- Evaluación de cuantización BFP: uso del par BFP4/BFP8 como referencia para medir el impacto de la cuantización en block floating point frente a BF16 mediante la divergencia KL publicada.
- Integración en pipelines de TT-NN: el formato de teselas Tensix permite ejecutar el modelo con el stack `tt-metal` y `tensix-runner`, útil para prototipos de inferencia sobre Wormhole o Blackhole.
- Investigación en eficiencia energética: el dato de 2,32 J/token en BFP4 y 2,52 J/token en BFP8 sirve como referencia para comparar coste energético por token entre aceleradores.
- Conversión y reempaquetado: la herramienta `tensix_bfp.packed unpack` permite recuperar los pesos en BF16 para inspección, fine-tuning posterior o migración a otros runtimes.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (125 W TDP, batch 1, TT-NN 0.83.0 trazado, `tensix-runner` de 2026-12-12):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energía (J/tok) | KL medio vs BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.158 | 29,2 | 27,2 | 28,98 | 67,3 | 2,32 | 0,05162 |
| `bfp8-packed/` | 1 | 4.163 | 28,4 | 26,9 | 28,28 | 71,4 | 2,52 | 0,00090 |

La divergencia KL se calcula sobre 8.184 posiciones en inglés y coreano. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Wormhole y Blackhole; las mediciones se realizaron en un Blackhole p300c de 125 W TDP.
- Huella de pesos empaquetados: 5,694 GB en BFP4 y 9,679 GB en BFP8; el repositorio completo ocupa 14,2 GB.
- No está diseñado para GPU convencionales (A100, H100, RTX 4090): los pesos están en formato de teselas Tensix y requieren `tt-metal`/TT-NN o desempaquetado previo a BF16.
- Despliegue: `tensix-runner` v0.2.0 o superior; descarga con `hf download` incluyendo la carpeta `bfp8-packed/*` o `bfp4-packed/*`.
- Throughput medido: 4.158–4.163 tok/s en prefill pp512 y 28,28–28,98 tok/s en generación sostenida (batch 1).
- Consumo medido: 67,3 W (BFP4) y 71,4 W (BFP8); energía por token de 2,32 y 2,52 J respectivamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs Granite 3.0 8B Base Tensix BFP4/BFP8 | 8B | No disponible | Teselas Tensix (BFP4/BFP8) | Apache 2.0 | Tenstorrent Wormhole/Blackhole |
| ibm-granite/granite-3.0-8b-base (modelo base) | 8B | No disponible | Safetensors BF16 | Apache 2.0 | GPU/CPU genéricos |
| Otras cuantizaciones del mismo base (p. ej. GGUF, GPTQ) | 8B | No disponible | GGUF/GPTQ | Apache 2.0 | GPU/CPU genéricos |

La diferencia clave frente al modelo base y a cuantizaciones convencionales es el formato de almacenamiento en teselas Tensix y la precisión en block floating point, que habilitan la ejecución en silicio de Tenstorrent con consumo medido inferior a 75 W. No se dispone en la información proporcionada de comparativas de rendimiento frente a otras cuantizaciones del mismo modelo base.

## Limitaciones y advertencias

- Idioma: el modelo está etiquetado únicamente en inglés; la evaluación de KL incluye coreano, pero no se garantiza calidad multilingüe.
- Divergencia de cuantización: BFP4 introduce un KL medio de 0,05162 frente a BF16, lo que puede degradar la calidad en tareas sensibles; BFP8 reduce el KL a 0,00090.
- Hardware restringido: los pesos no son directamente utilizables en GPU o CPU convencionales sin desempaquetado previo a BF16.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache 2.0: permite uso comercial, pero los cambios respecto al modelo base se documentan en `NOTICE`, que debe revisarse.
- No se documentan en la información disponible sesgos específicos, riesgos de alucinación ni límites de contexto; deben evaluarse sobre el modelo base Granite 3.0 8B.
- El recuento de parámetros del repositorio no está verificado; no se debe inferir tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-base-Tenstorrent-Tensix-BFP4
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/granite-3.0-8b-base-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-base
