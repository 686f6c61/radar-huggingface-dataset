# Xylolabs/gemma-4-12B-Tenstorrent-Tensix

## Resumen

Gemma 4 12B es un modelo multimodal any-to-any desarrollado por Google (Gemma Team) que, en esta ficha, aparece en su variante cuantizada para aceleradores Tenstorrent Tensix, publicada por Xylolabs. El repositorio no contiene el modelo original, sino una conversión de los pesos de `google/gemma-4-12B` a formatos de coma flotante por bloques (BFP4 y BFP8) empaquetados como tiles Tensix, listos para ejecutarse en hardware Tenstorrent mediante el runtime `tensix-runner` y la pila TT-NN / tt-metal.

El problema que resuelve esta publicación es la brecha entre un modelo de 12.000 millones de parámetros y los NPU de Tenstorrent: en lugar de servir el checkpoint en bf16 (que no cabe ni se mapea eficientemente en las tiles Tensix), Xylolabs ofrece dos carpetas con cuantización selectiva de las capas de atención y MLP, manteniendo el resto en bf16. La carpeta BFP4 ocupa 10,297 GB empaquetados y la BFP8 15,746 GB, con una divergencia media de KL frente a bf16 de 0,07334 y 0,00201 respectivamente sobre 8.184 posiciones de texto en inglés y coreano.

Es relevante ahora porque demuestra inferencia de un modelo de 12B en un solo chip Blackhole de una placa p300c con consumo de 61-66 W y velocidades de decodificación de 16-18 tok/s, además de prefill de más de 2.600 tok/s. Está pensado para desarrolladores que despliegan LLM en hardware no-GPU y necesitan cuantizaciones calibradas para una arquitectura de acelerador concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (arquitectura base de Gemma 4; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 12B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP, resto bf16) y BFP8 (bfloat8_b en atencion y MLP, resto bf16) |
| Idiomas soportados | no disponible en la model card; la evaluacion KL usa texto en ingles y coreano |
| Licencia | apache-2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`) en carpetas `bfp4-packed/` y `bfp8-packed/`; descomprimibles a checkpoint bf16 para Transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal any-to-any de 12B parámetros de la familia Gemma 4 de Google, descrito en el informe técnico arXiv:2607.02770. La model card de esta variante no detalla la composición del dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO; esa información corresponde al informe técnico del modelo original, no disponible aquí.

La innovación de esta publicación es el proceso de cuantización: se aplica coma flotante por bloques (block-floating-point) con GPTQ sobre las capas de atención y MLP, dejando el resto de pesos en bf16, y se empaquetan los resultados como bytes de tiles Tensix. La calibración se mide con divergencia KL sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano, con un límite de KL media de 1,5 veces la referencia Q4_K_M. En el dispositivo, 32 tokens greedy coinciden con transformers sobre los mismos pesos y las capas 0, 24 y 47 presentan un PCC de al menos 0,99997, lo que valida la fidelidad numérica de la conversión.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Gemma 4 12B.
- Capacidad multimodal any-to-any declarada en el pipeline tag, aunque la torre de visión no se ejecuta todavía en el dispositivo Tenstorrent (solo se admiten prompts de texto).
- Procesamiento de prompts largos: prefill de 512 tokens a más de 2.600 tok/s y decodificación sostenida a profundidad 4096.
- Inferencia de baja potencia: 61,3 W en BFP4 y 65,7 W en BFP8 durante decodificación.
- Soporte de tool calling, agentes o modo thinking: no disponible en la información proporcionada para esta variante.
- Capacidades multilingües: no confirmadas en la model card; la evaluación de calidad cubre inglés y coreano.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: uso principal del repositorio; se descarga la carpeta `bfp4-packed/` o `bfp8-packed/` y se ejecuta con `tensix-runner` sobre un chip Blackhole, sin necesidad de GPU.
- Inferencia de bajo consumo en el borde: con 61-66 W de potencia de decodificación, encaja en entornos con restricciones energéticas donde una GPU consumiría varias veces más.
- Servicio de chat de texto en local: la variante BFP8, con KL media de 0,00201 frente a bf16, es la opción recomendada cuando la fidelidad al modelo original es prioritaria.
- Prototipado de pipelines multimodales: aunque la visión no corre en el dispositivo, los pesos se pueden descomprimir a bf16 con `tensix_bfp.packed` y usar en Transformers para experimentar con las capacidades any-to-any completas.
- Evaluación comparativa de cuantizaciones: las dos carpetas permiten medir el compromiso entre tamaño (10,3 GB frente a 15,7 GB) y calidad (KL 0,073 frente a 0,002) en el mismo hardware.
- Investigación en cuantización BFP: el código de `tensix-bfp-gptq` sirve como referencia para aplicar GPTQ con coma flotante por bloques a otros modelos destino.

## Benchmarks y rendimiento

Rendimiento en un chip Blackhole de una placa p300c (batch 1, decodificación trazada, relojes de fábrica, media de 3 ejecuciones):

| Carpeta | Prefill pp512 (tok/s) | Primer token, prompt de 512 (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia en decode (W) |
|---|---:|---:|---:|---:|---:|
| BFP4 `bfp4-packed/` | 2.675 | 191,4 | 18,5 | 17,9 | 61,3 |
| BFP8 `bfp8-packed/` | 2.765 | 185,2 | 16,5 | 16,0 | 65,7 |

Calidad de cuantización (KL media frente a bf16 sobre 8.184 posiciones de inglés y coreano):

| Carpeta | Tamano empaquetado (GB) | KL media a BF16 |
|---|---:|---:|
| BFP4 | 10,297 | 0,07334 |
| BFP8 | 15,746 | 0,00201 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, concretamente un chip Blackhole de una placa p300c (TT-QuietBox 2). No es un modelo para GPU convencional.
- Memoria: las carpetas empaquetadas ocupan 10,297 GB (BFP4) y 15,746 GB (BFP8) en disco; el modelo se ejecuta en la memoria del dispositivo Tensix, no en VRAM de GPU.
- GPU recomendadas: no aplica; para ejecución en GPU habría que descomprimir a bf16 y usar el modelo base `google/gemma-4-12B` con su propio stack.
- Cabe en GPU de consumo: no disponible para esta variante; depende del checkpoint bf16 descomprimido del modelo base.
- Despliegue: `tensix-runner` (versión `e4361257` o posterior) sobre TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0. Para Transformers, descompresión con `tensix_bfp.packed` de `tensix-bfp-gptq`.
- Latencia y throughput: primer token en 185-191 ms con prompt de 512 tokens; decodificación de 16-18,5 tok/s según formato.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Xylolabs gemma-4-12B-Tenstorrent-Tensix (BFP4/BFP8) | 12B | no disponible | Tiles Tensix empaquetados | apache-2.0 | Tenstorrent Blackhole |
| google/gemma-4-12B (base) | 12B | no disponible | safetensors bf16 | apache-2.0 (segun esta card) | GPU/CPU |
| Otras cuantizaciones del mismo base (p. ej. Q4_K_M citada como referencia) | 12B | no disponible | GGUF | apache-2.0 | CPU/GPU |

La comparación con alternativas de la misma categoría (cuantizaciones para otros aceleradores) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La torre de visión no se ejecuta en el dispositivo Tenstorrent; solo se admiten prompts de texto en esta variante.
- La cuantización BFP4 introduce una divergencia media de KL de 0,07334 frente a bf16, unas 36 veces mayor que la BFP8; para tareas sensibles a la fidelidad conviene usar BFP8.
- Requiere hardware Tenstorrent específico y una versión mínima de `tensix-runner` (`e4361257`); no es portable a GPU sin descomprimir a bf16.
- Los benchmarks de rendimiento se han medido en un único chip Blackhole con relojes de fábrica y batch 1; el throughput en otras configuraciones no está disponible.
- No se han publicado evaluaciones de sesgos, alucinación ni rendimiento en tareas estándar para esta variante; deben heredarse del modelo base, cuya model card no se incluye aquí.
- La licencia apache-2.0 se declara según la model card del modelo base; conviene verificar los términos del modelo original de Google antes de uso comercial.
- El repositorio ha cambiado de estructura varias veces (eliminación de carpetas sin empaquetar el 2026-12-12); scripts antiguos que apunten a `bfp4/` o `bfp8/` fallarán.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Informe técnico: https://arxiv.org/abs/2607.02770
- Runtime de inferencia: https://github.com/XylolabsInc/tensix-runner
- Código de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/gemma-4-12B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Documentación Tenstorrent: https://docs.tenstorrent.com
