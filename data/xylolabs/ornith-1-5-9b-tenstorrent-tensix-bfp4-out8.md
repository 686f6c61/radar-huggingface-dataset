# Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix-BFP4-Out8

## Resumen

Ornith-1.5-9B-Tenstorrent-Tensix-BFP4-Out8 es una cuantización del modelo ornith-ai/Ornith-1.5-9B, publicada por Xylolabs, orientada específicamente al hardware Tenstorrent Tensix. Los pesos se almacenan como tiles de coma flotante en bloques (block floating point) con formato `bfloat4_b` y `bfloat8_b`, lo que reduce el tamaño empaquetado del repositorio a 9,652 GB frente a los 9,6 GB declarados para el conjunto del repo.

El modelo base pertenece a la familia Qwen3.5 (los componentes heredados de Qwen3.5 mantienen licencia Apache 2.0, mientras el modelo base se declara MIT) y está pensado para generación de texto en inglés y coreano. Esta variante concreta no es un modelo nuevo: es un artefacto de despliegue que permite ejecutar el modelo en aceleradores Tenstorrent Blackhole mediante `tensix-runner`, con una pérdida de calidad medida (KL media frente a BF16 de 0,0545) y un rendimiento documentado en tok/s, potencia y energía por token.

Su relevancia radica en que demuestra un flujo completo de cuantización personalizada para hardware no-GPU (Tensix), con métricas de fidelidad numérica (PCC ≥ 0,999974 en las capas 0, 16 y 31) y de eficiencia energética (1,246 J/tok en un solo chip).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con componentes DeltaNet y atención (herencia Qwen3.5); no se detalla la configuración exacta |
| Parámetros totales | 9B (según el nombre del modelo; no verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Tensix block floating point: `bfloat4_b` (entradas DeltaNet, Q/K/V de atención, MLP) y `bfloat8_b` (salidas DeltaNet/atención); resto en BF16; tiles Tensix empaquetados |
| Idiomas soportados | inglés (en), coreano (ko) |
| Licencia | MIT (modelo base); componentes Qwen3.5 heredados bajo Apache 2.0 |
| Formato de pesos | safetensors con tiles Tensix empaquetados (`bfp4-packed/`) |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B emplea una arquitectura de tipo transformer con componentes DeltaNet (mecanismo de atención lineal/estado recurrente) y atención estándar, heredados de Qwen3.5 según las etiquetas y avisos de licencia de la model card. No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La innovación técnica de esta variante reside en la cuantización: los tensores se convierten a tiles de block floating point nativos de Tensix, con precisión mixta (`bfloat4_b` para las entradas de DeltaNet, las proyecciones Q/K/V y el MLP; `bfloat8_b` para las salidas de DeltaNet y atención; BF16 para el resto). La model card reporta una KL media frente a BF16 de 0,0545 y una correlación de Pearson (PCC) de al menos 0,999974 en las capas 0, 16 y 31. La decodificación greedy coincide con Transformers en 30+2/32 (1 chip y 2 chips) y 31+1/32 (4 chips).

## Capacidades

- Generación de texto en inglés y coreano.
- Razonamiento y respuesta a preguntas generales (el ejemplo de la model card es "What is the capital of France?").
- Soporte de decodificación greedy determinista verificada frente a la implementación de referencia en Transformers.
- Ejecución en aceleradores Tenstorrent Blackhole con paralelismo tensorial (TP2 y TP4 documentados).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Inferencia en aceleradores Tenstorrent: despliegue del modelo en TT-QuietBox 2 (Blackhole p300c) usando `tensix-runner`, aprovechando el formato de tiles nativo y el rendimiento medido de 58 a 130 tok/s según el número de chips.
- Servicio de generación de texto con restricción energética: en un solo chip el consumo medido es de 77,7 W y 1,246 J/tok, adecuado para entornos donde la eficiencia energética por token es un requisito.
- Evaluación de cuantización en hardware no-GPU: el artefacto sirve como referencia para investigar el impacto de block floating point de 4 y 8 bits en la calidad del modelo, con métricas KL y PCC publicadas.
- Procesamiento de texto en inglés y coreano: aplicación en pipelines de generación de contenido o resumen para esos dos idiomas, que son los declarados.
- Despliegue escalado con TP: el soporte de 2 y 4 chips con paralelismo tensorial permite aumentar el throughput (88,7 y 130,7 tok/s sostenidos) para cargas de batch 1 con decodificación trazada.
- Integración en flujos de investigación con Transformers: al ser un modelo de la librería `transformers` con pesos safetensors, puede cargarse en el ecosistema estándar tras desempaquetar los tiles a BF16 con `tensix_bfp.packed unpack`.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP, relojes de fábrica, batch 1, decodificación trazada, MTP desactivado, ttnn 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificación sostenida (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.999,09 | 58,05 | 55,41 | 62,42 | 77,7 | 1,246 |
| `bfp4-packed/` | 2 | 2.920,03 | 77,74 | 77,68 | 88,70 | 131,7 | 1,485 |
| `bfp4-packed/` | 4 | 5.554,28 | 119,62 | 118,19 | 130,67 | 236,2 | 1,807 |

Fidelidad numérica: KL media frente a BF16 de 0,0545; PCC ≥ 0,999974 en las capas 0, 16 y 31; coincidencia de decodificación greedy con Transformers en 30+2/32 (1c/2c) y 31+1/32 (4c).

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole p300c (TT-QuietBox 2), con configuraciones de 1, 2 y 4 chips documentadas.
- VRAM: no aplica; el despliegue es sobre Tensix, no sobre GPU. El tamaño empaquetado de la carpeta `bfp4-packed/` es de 9,652 GB.
- GPU consumer: no disponible; esta variante está cuantizada para tiles Tensix y no se documenta su ejecución en GPU.
- Despliegue: `tensix-runner` v0.2.0 o superior; desempaquetado a BF16 con `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq`; carga estándar vía `transformers`.
- Latencia y throughput: ver tabla de benchmarks (pp512 de 2.999 a 5.554 tok/s; decodificación sostenida de 62,42 a 130,67 tok/s; energía de 1,246 a 1,807 J/tok).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-Tenstorrent-Tensix-BFP4-Out8 | 9B (no verificado) | no disponible | Tiles Tensix BFP4/BFP8, Blackhole | MIT (base) | Hugging Face, 62 descargas |
| ornith-ai/Ornith-1.5-9B | 9B (no verificado) | no disponible | Pesos del modelo base (BF16 presumiblemente) | MIT | Hugging Face |
| Otros modelos de 9B de la familia Qwen3.5 | no disponible | no disponible | safetensors/GGUF según variante | Apache 2.0 (componentes Qwen3.5) | no disponible |

No se dispone de datos de benchmarks de tareas para establecer una comparación de rendimiento con alternativas; la única comparación documentada es frente a BF16 del propio modelo base (KL 0,0545).

## Limitaciones y advertencias

- Solo se declaran inglés y coreano como idiomas soportados; el rendimiento en otros idiomas no está documentado.
- La cuantización introduce pérdida numérica respecto a BF16 (KL media 0,0545); no se reportan evaluaciones de tareas downstream que cuantifiquen el impacto en calidad.
- El artefacto está orientado a hardware Tenstorrent Tensix; no se documenta su uso en GPU ni en CPU.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento en contextos largos.
- La licencia MIT del modelo base convive con componentes Qwen3.5 bajo Apache 2.0; es necesario revisar `LICENSE`, `UPSTREAM_QWEN_LICENSE` y `NOTICE` antes de uso comercial.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El modelo tiene 62 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopción en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix-BFP4-Out8
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/ornith-1.5-9b-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix-BFP4-Out8/blob/main/BENCHMARKS.md
