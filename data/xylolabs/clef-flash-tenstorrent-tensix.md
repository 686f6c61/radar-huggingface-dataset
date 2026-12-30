# Xylolabs/clef-flash-Tenstorrent-Tensix

## Resumen

Clef-Flash para Tenstorrent Tensix es una versión cuantizada del modelo Cloudflare/clef-flash, adaptada específicamente para ejecutarse sobre aceleradores Tenstorrent (arquitectura Tensix, en particular Blackhole). El autor de la conversión es Xylolabs, que publica los pesos en formato `bfloat4_b` empaquetado en tiles de Tensix (carpeta `bfp4-packed/`) junto con el runtime `tensix-runner` necesario para cargarlos. El modelo original es un modelo de decisión y clasificación de texto, con soporte para inglés y coreano.

La relevancia de esta ficha radica en que permite ejecutar un modelo de aproximadamente 9 mil millones de parámetros sobre hardware no-GPU (Tenstorrent) con cuantización de bloque en punto flotante de 4 bits (`bfloat4_b`), manteniendo una divergencia media KL de 0,00846 frente a los pesos BF16 de referencia. Es un ejemplo de portabilidad de modelos a aceleradores alternativos, con métricas de rendimiento y consumo energético medidas en TT-QuietBox 2.

El modelo base está etiquetado como `pipeline_tag: text-classification`, con arquitectura que combina atención, capas DeltaNet y MLP, aunque los detalles completos de entrenamiento y arquitectura del modelo original no se detallan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención, capas DeltaNet y MLP (detalle completo no disponible) |
| Parametros totales | ~9B (indicado por el nombre corto `clef-flash:9b` en oTensix) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las comparaciones KL cubren de 152 a 16.384 tokens) |
| Tipos de cuantizacion | `bfloat4_b` (block floating point de 4 bits) en atención, DeltaNet y MLP; resto de tensores en BF16 |
| Idiomas soportados | inglés (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles de Tensix (`bfp4-packed/`) |

## Arquitectura y entrenamiento

Los pesos proceden de Cloudflare/clef-flash y han sido cuantizados por Xylolabs a tiles `bfloat4_b` de Tenstorrent Tensix. La cuantización aplica formato block floating point de 4 bits a las capas de atención, DeltaNet y MLP, mientras que el resto de tensores permanecen en BF16. El resultado se almacena como tiles de Tensix en la carpeta `bfp4-packed/`, con un tamaño empaquetado de 9,14 GB.

La calidad de la cuantización se evalúa mediante la divergencia KL media frente a BF16, con un valor de 0,00846 calculado sobre 44 registros, 55 preguntas y 40 preguntas etiquetadas, en rangos de 152 a 16.384 tokens. Las capas 0, 16 y 31 alcanzan un PCC de al menos 0,999951, y la decodificación greedy coincide con Transformers en 32/32 casos con 1 chip y 31+1/32 con 2 y 4 chips. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Clasificación de texto y toma de decisiones (pipeline `text-classification`, etiqueta `decision-model`).
- Generación de texto y respuesta a preguntas (el quickstart muestra una pregunta de cultura general).
- Soporte multilingüe limitado a inglés y coreano.
- Ejecución sobre hardware Tenstorrent mediante `tensix-runner` y kernels `tensix-kernels`.
- Integración con oTensix bajo el nombre corto `clef-flash:9b`.
- Desempaquetado de tiles a BF16 mediante `tensix_bfp.packed unpack`.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Clasificación de documentos en inglés y coreano: el modelo puede utilizarse como clasificador de texto en pipelines de moderación o enrutamiento, aprovechando su etiqueta `decision-model` y su ventana de contexto que cubre al menos 16.384 tokens en las pruebas de cuantización.
- Ejecución en hardware Tenstorrent sin GPU: despliegue en TT-QuietBox 2 con 1, 2 o 4 chips Blackhole, donde se han medido hasta 131,99 tok/s de decodificación sostenida con 4 chips y 236,9 W de consumo.
- Inferencia de bajo consumo energético: con 1 chip se obtienen 64,13 tok/s sostenidos a 69,9 W y 1,090 J/tok, adecuado para entornos con restricciones de potencia.
- Evaluación de cuantización en producción: el modelo sirve como referencia para validar la fidelidad de `bfloat4_b` frente a BF16 usando la métrica KL y el PCC por capas.
- Investigación en aceleradores alternativos: permite comparar el rendimiento de Tensix frente a GPU en tareas de clasificación y generación con un modelo de ~9B.
- Integración en oTensix: uso del nombre corto `clef-flash:9b` para prototipos y demos dentro del ecosistema Xylolabs.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fábrica, batch 1, decodificación trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificación sostenida (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.032,29 | 60,01 | 59,52 | 64,13 | 69,9 | 1,090 |
| `bfp4-packed/` | 2 | 4.326,19 | 88,19 | 86,32 | 94,83 | 134,1 | 1,414 |
| `bfp4-packed/` | 4 | 5.112,71 | 118,95 | 109,09 | 131,99 | 236,9 | 1,794 |

Calidad de cuantización: divergencia KL media de 0,00846 frente a BF16. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole (probado en `p300c`, TT-QuietBox 2) con 1, 2 o 4 chips.
- VRAM: no aplica; el modelo se ejecuta en memoria de Tensix. Tamaño empaquetado de los pesos: 9,14 GB.
- GPU consumer: no disponible; esta versión está pensada para Tenstorrent, no para GPU NVIDIA/AMD.
- Despliegue: `tensix-runner` v0.4.0 o superior, con `tensix-kernels` (rama v0.4.0) y `tensix-bfp-gptq` para desempaquetar a BF16.
- Latencia y throughput: ver tabla de benchmarks (hasta 131,99 tok/s sostenidos con 4 chips; 3.032 a 5.112 tok/s en prefill pp512 según número de chips).
- La primera ejecución compila los kernels y tarda más.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/clef-flash-Tenstorrent-Tensix | ~9B | no disponible | Apache 2.0 | Tenstorrent Tensix | Hugging Face (21 descargas) |
| Cloudflare/clef-flash (BF16) | ~9B | no disponible | Apache 2.0 | GPU genérica | Hugging Face |
| Otros modelos ~9B cuantizados a 4 bits | ~9B | variable | variable | GPU | Hugging Face |

La comparativa con alternativas concretas de la misma categoría no está disponible en la información proporcionada; el único comparable directo documentado es el modelo base Cloudflare/clef-flash en BF16.

## Limitaciones y advertencias

- Solo soporta inglés y coreano; no hay evidencia de otros idiomas.
- El modelo está etiquetado como `text-classification` y `decision-model`; su uso como generador libre puede no ser el propósito principal.
- La cuantización `bfloat4_b` introduce una divergencia KL media de 0,00846 frente a BF16, que puede afectar a tareas sensibles.
- Requiere hardware Tenstorrent y el runtime `tensix-runner`; no es ejecutable directamente en GPU ni en CPU con llama.cpp o vLLM.
- La primera ejecución compila kernels, lo que incrementa la latencia inicial.
- El modelo base no documenta dataset de entrenamiento ni sesgos conocidos en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero se debe citar Cloudflare/clef-flash y respetar el `NOTICE` y `CODE_LICENSE`.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Riesgo de alucinación no evaluado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-flash-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/clef-flash-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Cuantización BFP/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
- Benchmarks: https://huggingface.co/Xylolabs/clef-flash-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
