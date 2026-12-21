# spiritbuun/Muse-Glimmer-1.5-30B-DFlash-GGUF

## Resumen

Muse-Glimmer-1.5-30B-DFlash-GGUF es una cuantizacion GGUF en formato `Q2_K_smart` del drafter especulativo DFlash-2 de 5 capas que acompana al modelo objetivo Muse-Glimmer-1.5-30B-assistant. No es un modelo generativo autonomo: es un componente auxiliar (speculative drafter) que se carga junto a un modelo objetivo de Muse-Glimmer-1.5-30B para acelerar la decodificacion mediante speculative decoding nativo en el runtime `buun-llama-cpp`.

El autor, spiritbuun, publica esta cuantizacion para reducir el drafter de 5,8 GB en BF16 a 1,33 GiB (1,43 GB), manteniendo el tronco de 5 capas en `Q2_K`, la proyeccion de fusion de caracteristicas `fc` en `Q4_K` y los tensores pequenos `conv` y `selector.{pred,succ}_codebook` en F16. Segun la model card, esta receta supera al BF16 sin cuantizar tanto en velocidad como en VRAM consumida.

La relevancia practica es directa: permite ejecutar speculative decoding sobre modelos Muse-Glimmer-1.5-30B en GPUs de 24 GB con contexto largo y vision, algo inviable con el drafter BF16 original. El modelo base declara licencia Apache-2.0 y los metadatos del Hub indican 2.772.159.744 parametros de pesos completos y un tamano de repo de 1,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter especulativo DFlash-2 de 5 capas (tronco transformer con proyeccion `fc` de fusion de caracteristicas y tensores `conv` + `selector.{pred,succ}_codebook`) |
| Parametros totales | 2.772.159.744 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo objetivo; la model card menciona soporte de contexto de 1M en los quants objetivo EXL3-KFC) |
| Tipos de cuantizacion | GGUF `Q2_K_smart`: tronco `Q2_K`, `fc` en `Q4_K`, `conv` y `selector.{pred,succ}_codebook` en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (un unico archivo `Muse-Glimmer-1.5-30B-DFlash-Q2_K_smart.gguf`, 1,33 GiB / 1,43 GB) |

## Arquitectura y entrenamiento

El artefacto es un drafter especulativo DFlash-2 de 5 capas disenado para proponer tokens candidatos que el modelo objetivo Muse-Glimmer-1.5-30B verifica en paralelo. La arquitectura combina un tronco de 5 capas con una proyeccion `fc` de fusion de caracteristicas y tensores auxiliares `conv` y `selector.{pred,succ}_codebook`, con nomenclatura de tensores fijada para el archivo `dflash.cpp` del runtime `buun-llama-cpp`. La cuantizacion `Q2_K_smart` aplica precisiones distintas por bloque: `Q2_K` al tronco, `Q4_K` a la proyeccion `fc` y F16 a los tensores pequenos sensibles.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si el drafter se entreno con RLHF, DPO u otra tecnica de alineamiento. La model card no documenta el proceso de entrenamiento del drafter, solo la receta de cuantizacion y los resultados de rendimiento de la decodificacion especulativa.

## Capacidades

- Generacion de texto asistida por speculative decoding: el drafter propone tokens candidatos que el modelo objetivo verifica; no genera texto de forma autonoma.
- Aceleracion de la decodificacion en el runtime `buun-llama-cpp` mediante `--spec-type draft-dflash` con el drafter cargado en GPU (`-ngld 99`).
- Compatibilidad con quants objetivo EXL3-KFC de Muse-Glimmer-1.5-30B (3,35 bpw, 4,35 bpw y 5,10 bpw) y con cualquier otra cuantizacion GGUF de Muse-Glimmer-1.5-30B.
- Soporte de contexto largo y vision heredado del modelo objetivo, segun la model card (menciona 1M de contexto y `mmproj`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni multilingues propias del drafter; dependen del modelo objetivo.
- No se documenta ningun modo de razonamiento ni etiquetas think especificas del drafter.

## Casos de uso

- Servicio de inferencia de baja latencia con Muse-Glimmer-1.5-30B en una GPU de 24 GB: cargar el drafter `Q2_K_smart` (1,33 GiB) junto a un quant objetivo EXL3-KFC de 3,35 bpw (13,30 GiB) permite mantener contexto largo y vision dentro de los 24 GB y obtener hasta un +68% de velocidad frente a la decodificacion sin especulacion en RTX 3090.
- Despliegue en RTX 3090 o GPUs consumer de 24 GB: la model card reporta 48,5 tok/s frente a 28,9 tok/s sin speculative decoding, lo que hace viable un servidor local de chat o generacion de codigo con un modelo de 30B.
- Despliegue en estaciones de trabajo con RTX PRO 6000: el drafter `Q2_K_smart` alcanza 81,6 tok/s frente a 67,8 tok/s sin especulacion, adecuado para entornos de desarrollo con varios usuarios concurrentes.
- Integracion en `llama-server` de `buun-llama-cpp`: el drafter se carga con `-md` y `--spec-type draft-dflash`, por lo que puede exponerse como endpoint HTTP compatible con clientes OpenAI sobre el puerto configurado.
- Entornos con VRAM muy ajustada: la variante `Q2_K` pura del drafter ocupa 1,11 GiB y logra 86,1 tok/s en RTX PRO 6000, siendo la opcion de mayor velocidad cuando se prioriza throughput sobre la longitud media de aceptacion.
- Evaluacion comparativa de formatos de cuantizacion de drafters: la model card incluye un shootout de 7 formatos (Q2_K, Q2_K_smart, Q4_K_M, BF16, NVFP4, EXL3-4bpw y EXL3-3bpw) con `mean_len` y tok/s, util para calibrar recetas propias en pipelines de investigacion.

## Benchmarks y rendimiento

La model card publica un shootout de 7 formatos de cuantizacion del drafter con un benchmark de 6 prompts (Python, demostracion matematica, C de sistemas, prosa, YAML OpenAPI y depuracion de C++) y 384 tokens en modo greedy, usando un modelo objetivo de 4,25 bpw:

| Formato del drafter | Tamano | RTX PRO 6000 (objetivo 4,25 bpw) | RTX 3090 (objetivo 4,25 bpw) | Notas |
| :--- | ---: | ---: | ---: | :--- |
| Sin especulacion (baseline) | — | 67,8 tok/s | 28,9 tok/s | Solo modelo objetivo |
| `Q2_K` GGUF | 1,11 GiB | 86,1 tok/s (`mean_len` 2,96) | 44,6 tok/s | Mejor en PRO 6000 (+27%), +8,5% sobre BF16 |
| `Q2_K_smart` GGUF | 1,33 GiB | 81,6 tok/s (`mean_len` 3,16) | 48,5 tok/s (`mean_len` 3,85) | Mejor en RTX 3090 (+68%) |
| `Q4_K_M` GGUF | 1,67 GiB | 81,4 tok/s (`mean_len` 3,01) | 44,5 tok/s | Opcion equilibrada |
| BF16 (stock upstream) | 5,4 GiB | 79,4 tok/s (`mean_len` 3,31) | — | Demasiado grande para 24 GB con contexto largo |
| NVFP4 (ModelOpt) | 1,74 GiB | 77,8 tok/s (`mean_len` 3,28) | 44,2 tok/s | Mayor aceptacion entre los formatos de 4 bits |
| EXL3-4bpw / EXL3-3bpw | 1,6 / 1,3 GiB | 72,2 / 69,7 tok/s | — | Paso de draft mas lento (~2x sobrecoste de dequantizacion) |

La model card indica que `Q2_K_smart` conserva aproximadamente el 90-95% de la longitud de aceptacion del BF16. No se publican resultados de benchmarks estandar de calidad (MMLU, HumanEval, GSM8K) para el drafter, ya que no es un modelo generativo autonomo.

## Requisitos de hardware

- VRAM del drafter: 1,33 GiB (1,43 GB) para `Q2_K_smart`; 1,11 GiB para `Q2_K`; 1,67 GiB para `Q4_K_M`; 5,4 GiB para BF16.
- VRAM total con modelo objetivo: la model card indica que el quant objetivo EXL3-KFC de 3,35 bpw (13,30 GiB) cabe junto a contexto de 1M, vision (`mmproj`) y DFlash-2 en una sola GPU de 24 GB.
- GPUs recomendadas: RTX 3090 (24 GB) con 48,5 tok/s y RTX PRO 6000 con 81,6 tok/s segun la model card; el quant objetivo de 4,35 bpw (16,23 GiB) y el de 5,10 bpw (18,42 GiB) tambien estan pensados para GPUs de 24 GB.
- Cabe en GPU consumer: si, en RTX 3090 de 24 GB y GPUs equivalentes, siempre que el quant objetivo deje espacio para el drafter.
- Opciones de despliegue: `buun-llama-cpp` con `llama-server`, flags `-md` para el drafter, `--spec-type draft-dflash`, `-ngld 99`, `-ngl 99` y `-fa on`. No se documenta compatibilidad con vLLM, Ollama o TGI.
- Latencia y throughput: 48,5 tok/s en RTX 3090 y 81,6 tok/s en RTX PRO 6000 con `Q2_K_smart` y objetivo de 4,25 bpw; 86,1 tok/s en PRO 6000 con `Q2_K`.

## Comparativa con modelos similares

No se dispone de informacion sobre otros drafters especulativos comparables en la informacion proporcionada. La comparativa disponible es interna, entre formatos de cuantizacion del mismo drafter:

| Drafter | Tamano | RTX PRO 6000 | RTX 3090 | Licencia |
| :--- | ---: | ---: | ---: | :--- |
| `Q2_K_smart` GGUF (este) | 1,33 GiB | 81,6 tok/s | 48,5 tok/s | Apache-2.0 |
| `Q2_K` GGUF | 1,11 GiB | 86,1 tok/s | 44,6 tok/s | Apache-2.0 |
| `Q4_K_M` GGUF | 1,67 GiB | 81,4 tok/s | 44,5 tok/s | Apache-2.0 |
| BF16 upstream | 5,4 GiB | 79,4 tok/s | no disponible | Apache-2.0 |
| NVFP4 | 1,74 GiB | 77,8 tok/s | 44,2 tok/s | Apache-2.0 |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere un modelo objetivo Muse-Glimmer-1.5-30B y el runtime `buun-llama-cpp`; no funciona con llama.cpp estandar, vLLM, Ollama ni TGI segun la informacion disponible.
- La cuantizacion `Q2_K` del tronco reduce la longitud de aceptacion respecto a BF16 (la model card estima que conserva el 90-95%), lo que puede traducirse en menos tokens aceptados por paso de verificacion.
- El rendimiento depende fuertemente del hardware: `Q2_K_smart` es el mejor en RTX 3090 (+68%) pero `Q2_K` puro lo supera en RTX PRO 6000 (86,1 frente a 81,6 tok/s).
- El benchmark publicado usa solo 6 prompts y 384 tokens en modo greedy; no hay evaluacion estadistica amplia ni resultados de calidad del modelo objetivo.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un artefacto reciente y sin validacion comunitaria amplia.
- La model card no documenta sesgos, riesgos de alucinacion ni restricciones adicionales; estos dependen del modelo objetivo Muse-Glimmer-1.5-30B-assistant.
- La licencia Apache-2.0 se hereda del modelo base; no se documentan restricciones adicionales de uso comercial.
- No hay informacion sobre idiomas soportados ni sobre el proceso de entrenamiento del drafter.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/spiritbuun/Muse-Glimmer-1.5-30B-DFlash-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Runtime: https://github.com/spiritbuun/buun-llama-cpp
- Quant objetivo EXL3-KFC 3,35 bpw: https://huggingface.co/spiritbuun/Muse-Glimmer-1.5-30B-EXL3-KFC-3.35bpw
- Quant objetivo EXL3-KFC 4,35 bpw: https://huggingface.co/spiritbuun/Muse-Glimmer-1.5-30B-EXL3-KFC-4.35bpw
- Quant objetivo EXL3-KFC 5,10 bpw: https://huggingface.co/spiritbuun/Muse-Glimmer-1.5-30B-EXL3-KFC-5.10bpw
