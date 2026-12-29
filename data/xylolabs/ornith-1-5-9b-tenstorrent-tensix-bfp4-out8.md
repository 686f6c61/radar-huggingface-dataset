# Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix-BFP4-Out8

## Resumen

Ornith-1.5-9B-Tenstorrent-Tensix-BFP4-Out8 es una cuantización del modelo base ornith-ai/Ornith-1.5-9B publicada por Xylolabs, pensada específicamente para ejecutarse en aceleradores Tenstorrent Tensix (arquitectura Blackhole). El modelo original es un transformer de 9B parámetros con componentes heredados de Qwen3.5 y bloques DeltaNet (atención lineal), orientado a generación de texto en inglés y coreano.

La relevancia de esta variante reside en que no es una cuantización genérica (GPTQ, AWQ o GGUF), sino un formato de tiles en coma flotante de bloque (BFP4/BFP8) empaquetado para el hardware Tensix. Según la model card, las entradas de DeltaNet, las proyecciones Q/K/V de atención y las matrices MLP se almacenan en `bfloat4_b`, las salidas de DeltaNet y atención en `bfloat8_b`, y el resto de tensores en BF16, con una divergencia media de KL frente a BF16 de 0.0545 y un tamaño empaquetado de 9.652 GB.

El repo tiene 26 descargas y 0 likes en el momento de la consulta, lo que indica una adopción todavía muy incipiente. La licencia es MIT (con componentes Qwen3.5 bajo Apache 2.0), lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloques DeltaNet (atención lineal) y componentes Qwen3.5 |
| Parametros totales | 9B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) para entradas DeltaNet, Q/K/V y MLP; BFP8 (bfloat8_b) para salidas DeltaNet/atención; BF16 para el resto; empaquetado en tiles Tensix |
| Idiomas soportados | inglés (en), coreano (ko) |
| Licencia | MIT (componentes Qwen3.5 bajo Apache 2.0) |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`); desempaquetables a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B combina bloques de atención estándar con capas DeltaNet, un mecanismo de atención lineal que reduce el coste computacional en secuencias largas. La variante de Xylolabs no modifica la arquitectura: aplica una cuantización de coma flotante de bloque (block floating point) sobre los tensores del modelo y los empaqueta en el layout de tiles que espera el hardware Tensix de Tenstorrent.

La cuantización se realizó con la herramienta `tensix-bfp-gptq` de Xylolabs. La model card reporta una divergencia media de KL de 0.0545 respecto al modelo en BF16, y verifica que las capas 0, 16 y 31 alcanzan un PCC (coeficiente de correlación de Pearson) de al menos 0.999974. La decodificación greedy coincide con la implementación de Transformers en 30 de 32 casos con 1 chip, 30 de 32 con 2 chips y 31 de 32 con 4 chips. No se detallan los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la información disponible.

## Capacidades

- Generación de texto en inglés y coreano.
- Razonamiento y respuesta a preguntas (el ejemplo de la model card es "What is the capital of France?").
- Atención lineal mediante bloques DeltaNet, adecuada para contextos largos (longitud exacta no disponible).
- Ejecución en hardware Tenstorrent Blackhole con trazado de decodificación (`--trace`) y soporte de tensor parallelism (TP2, TP4).
- Desempaquetado a BF16 para inspección o conversión mediante `tensix_bfp.packed unpack`.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia en aceleradores Tenstorrent Blackhole: el caso principal. El modelo está empaquetado para ejecutarse con `tensix-runner` sobre TT-QuietBox 2, con throughput medido de 62.42 tok/s sostenidos en 1 chip, 88.70 tok/s en 2 chips y 130.67 tok/s en 4 chips.
- Despliegue de bajo consumo energético: con 77.7 W en 1 chip y 1.246 J/token, es adecuado para entornos donde la eficiencia energética prima sobre la latencia absoluta.
- Servicio de generación de texto en inglés y coreano: el modelo base está orientado a estos dos idiomas, por lo que encaja en asistentes o chatbots bilingües en esos idiomas.
- Evaluación de cuantización BFP4: investigadores que quieran medir el impacto de la cuantización de bloque en un transformer de 9B pueden usar este repo como referencia, con la métrica KL de 0.0545 ya publicada.
- Integración en pipelines con agentes de código: la model card incluye un prompt listo para que un agente de programación ejecute el modelo en `tensix-runner`, lo que facilita la automatización de pruebas.
- Prototipado de atención lineal: al conservar los bloques DeltaNet, sirve para experimentar con arquitecturas híbridas de atención en hardware Tensix.
- Conversión a BF16 para otros backends: mediante `tensix_bfp.packed unpack` se pueden obtener pesos BF16 y reutilizarlos en frameworks estándar (aunque no se documenta el rendimiento en ese caso).

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP, relojes de fábrica, batch 1, decodificación trazada, MTP desactivado, ttnn 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificación sostenida (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 2.999,09 | 58,05 | 55,41 | 62,42 | 77,7 | 1,246 |
| bfp4-packed | 2 | 2.920,03 | 77,74 | 77,68 | 88,70 | 131,7 | 1,485 |
| bfp4-packed | 4 | 5.554,28 | 119,62 | 118,19 | 130,67 | 236,2 | 1,807 |

Fidelidad frente a BF16: KL media de 0,0545; PCC ≥ 0,999974 en las capas 0, 16 y 31; coincidencia de decodificación greedy con Transformers en 30/32 (1 chip), 30/32 (2 chips) y 31/32 (4 chips). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole (TT-QuietBox 2), con 1, 2 o 4 chips según el throughput deseado.
- VRAM: no aplica en el sentido habitual; el modelo se ejecuta en memoria Tensix. El tamaño empaquetado es de 9,652 GB.
- GPU convencionales (A100, H100, RTX 4090): no se documenta soporte en la información disponible.
- Despliegue: `tensix-runner` v0.4.0 o superior, con kernels `tensix-kernels` v0.4.0. La primera ejecución compila los kernels y tarda más.
- Desempaquetado a BF16: `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq`.
- Latencia y throughput: ver tabla de benchmarks (62,42 tok/s sostenidos con 1 chip; 130,67 tok/s con 4 chips).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-9B-Tenstorrent-Tensix-BFP4-Out8 | 9B | no disponible | MIT | Hugging Face (26 descargas) | Cuantización BFP4/BFP8 para Tensix |
| ornith-ai/Ornith-1.5-9B (base) | 9B | no disponible | MIT | Hugging Face | Modelo original en BF16; referencia de fidelidad |
| Alternativas de 9B en GPU (p. ej. Qwen3.5-9B) | 9B | no disponible | Apache 2.0 (componentes) | Hugging Face | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks comparativos con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo se documentan dos idiomas (inglés y coreano); el rendimiento en castellano no está evaluado.
- La cuantización BFP4 introduce una divergencia de KL de 0,0545 frente a BF16; en tareas sensibles a precisión puede degradar la calidad.
- El modelo está empaquetado para Tensix; no es directamente cargable en backends GPU estándar sin desempaquetar a BF16, y no se documenta el rendimiento tras esa conversión.
- La decodificación greedy no coincide exactamente con Transformers en 2 de 32 casos (1 y 2 chips) y 1 de 32 (4 chips).
- La primera ejecución requiere compilar kernels, lo que añade latencia inicial.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc. Las marcas Tenstorrent, Tensix, Blackhole y Wormhole son propiedad de Tenstorrent Inc.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no disponibles.
- La licencia MIT del modelo base convive con componentes Qwen3.5 bajo Apache 2.0; conviene revisar `NOTICE` y `UPSTREAM_QWEN_LICENSE` antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix-BFP4-Out8
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/ornith-1.5-9b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix-BFP4-Out8/blob/main/BENCHMARKS.md
