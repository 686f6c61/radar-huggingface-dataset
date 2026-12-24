# Xylolabs/Sophon-Realtime-4B-Flash-Tenstorrent-Tensix

## Resumen

Sophon-Realtime-4B-Flash-Tenstorrent-Tensix es una cuantización en formato block-floating-point (BFP8) del modelo base adventists-ai/Sophon-Realtime-4B-Flash, elaborada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (en concreto, Blackhole). El paquete redistribuye los pesos del decodificador en la rejilla `ttnn.bfloat8_b`, de modo que las matrices lineales cuantizadas quedan alineadas bit a bit con el formato nativo que consume el runtime `tt-metal`/`ttnn`, mientras que las capas de normalización y los embeddings permanecen en BF16.

El interés de esta versión radica en que traslada un transformer de 4 000 M de parámetros al ecosistema de hardware de Tenstorrent con un coste de cuantización muy bajo: la divergencia media respecto al modelo BF16 original es de KL 0,001309 y el Top-1 se mantiene en el 98,31 %. El repositorio ocupa 8,1 GB (4,639 GB empaquetados en la carpeta `bfp8/`) y se distribuye bajo licencia Apache 2.0.

La ficha se centra en la build cuantizada para Tensix; las características de arquitectura y entrenamiento del modelo original no están documentadas en la información disponible y se marcan como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (derivada del modelo base; detalles no disponibles) |
| Parametros totales | 4B (según el identificador del modelo base; recuento exacto no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4 224 tokens según la configuración de referencia en Blackhole (`max_seq=4224`); longitud máxima del modelo base no disponible |
| Tipos de cuantizacion | BFP8: capas lineales del decodificador en `bfloat8_b` (block floating point de 8 bits), normas y embeddings en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 en disco con matrices cuantizadas en la rejilla `ttnn.bfloat8_b`); carpeta `bfp8/` |
| Repositorio | 8,1 GB totales; 4,639 GB empaquetados en `bfp8/` |
| Modelo base | adventists-ai/Sophon-Realtime-4B-Flash (revisión `052cb793`) |
| Relación con el base | `quantized` |

## Arquitectura y entrenamiento

La build conserva la arquitectura del modelo base Sophon-Realtime-4B-Flash (transformer decoder de aproximadamente 4 000 M de parámetros) y solo aplica cuantización post-entrenamiento de tipo block-floating-point con GPTQ: las matrices lineales del decodificador se proyectan sobre la rejilla numérica de `ttnn.bfloat8_b`, de forma que el formato de los pesos coincide exactamente con el que esperan los kernels Tensix. El resto de tensores (normas y tabla de embeddings) se mantiene en BF16 para preservar la precisión en los puntos más sensibles.

No hay información disponible sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni el uso de RLHF o DPO en el modelo original. Tampoco se documenta en la información proporcionada ningún mecanismo de decodificación especulativa: la medición de referencia en Blackhole se realizó con "plain traced decode" y MTP desactivado, por lo que las cifras de rendimiento corresponden a generación estándar, no a decodificación especulativa. Las métricas de fidelidad publicadas por el autor son la divergencia KL media frente a BF16 (0,001309), el Top-1 (98,31 %) y la paridad de generación codiciosa: 32/32 coincidencias con la referencia en CPU para 1 y 2 chips y 31+1/32 para 4 chips, con un PCC mínimo por capa de 0,999988–0,999993.

## Capacidades

- Generación de texto auto-regresiva en modo decoder-only (pipeline `text-generation`).
- Inferencia de baja latencia en aceleradores Tenstorrent Blackhole mediante `tensix-runner` y `tensix-kernels`.
- Ejecución multi-chip con paralelismo de tensor: perfiles TP1, TP2 y TP4 con `FABRIC_1D_RING`.
- Fidelidad numérica alta frente al modelo BF16 (paridad práctica en decodificación greedy).
- Precisión de 8 bits con cabecera y metadatos en BF16, lo que reduce la huella de memoria a aproximadamente la mitad frente a BF16.
- Capacidades de razonamiento, código, matemáticas, tool calling, modo thinking o multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Servicio de generación de texto en aceleradores Tenstorrent: desplegar el modelo con `tensix-runner` sobre un único chip Blackhole p300c ofrece 4 914 tok/s de prefill (pp512) y 88,12 tok/s sostenidos en generación (`tg512`), suficiente para asistentes conversacionales con una ventana de 4 224 tokens en una plataforma de 72,5 W medidos.
- Inferencia de bajo consumo energético: la eficiencia medida de 0,822 J/token a 1 chip y 1,018 J/token a 2 chips permite operar servicios de generación donde el coste por token energético es dominante, como procesamiento por lotes de grandes volúmenes de documentos.
- Despliegue de contexto largo en un solo dispositivo: la configuración de referencia con `max_seq=4224` mantiene 71,73 tok/s a profundidad 4 096 en un chip, adecuada para resumen de contratos o informes de varias páginas en local.
- Aumento de throughput mediante tensor parallel: con 4 chips Blackhole la generación sostenida sube a 143,89 tok/s, útil para servir a varios usuarios concurrentes en un clúster interno.
- Pipelines de anonimización y extracción estructurada: con paridad 32/32 frente a BF16 en generación greedy, el modelo cuantizado se puede emplear donde la reproducibilidad de la salida es obligatoria, como auditoría o clasificación de registros.
- Integración en plataformas de inference-servers con hardware heterogéneo: al ser pesos safetensors alineados a `bfloat8_b`, la build sirve como referencia de despliegue para equipos que evalúan migrar modelos de 4B de GPU a un TT-QuietBox 2.
- Evaluación y benchmarking de kernels: el repositorio sirve para validar kernels de atención y de cuantización en `tt-metal` midiendo pp512, tg128 y la energía por token como métricas de regresión.

## Benchmarks y rendimiento

Rendimiento y fidelidad numérica en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fábrica, batch 1, decodificación con grafo trazado y MTP desactivado, `max_seq=4224`). Medidas del autor en el intervalo 2026-12-14 a 2026-12-18, con TP2/TP4 sobre `FABRIC_1D_RING`.

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 sostenido (tok/s) | Potencia (W) | Energía (J/tok) | Paridad vs referencia CPU |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `bfp8/` | 1 | 4 914,52 | 84,97 | 71,73 | 88,12 | 72,5 | 0,822 | 32/32 greedy (PCC mínimo por capa 0,999992) |
| `bfp8/` | 2 | 6 537,03 | 122,58 | 102,70 | 134,43 | 136,8 | 1,018 | 32/32 greedy (PCC mínimo por capa 0,999988) |
| `bfp8/` | 4 | 7 355,53 | 131,92 | 114,32 | 143,89 | 223,7 | 1,554 | 31+1/32 greedy (PCC mínimo por capa 0,999993) |

Calidad de la cuantización frente al modelo base en BF16:

| Carpeta | Formato | Tamano empaquetado (GB) | KL media a BF16 | Top-1 |
|---|---|---:|---:|---:|
| `bfp8/` | Lineales del decodificador `bfloat8_b`, normas y embeddings `bf16` | 4,639 | 0,001309 | 98,31 % |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: no procede en el destino; el despliegue objetivo utilza memoria de los chips Tensix. El peso empaquetado de `bfp8/` ocupa 4,639 GB, por debajo de la mitad de un equivalente en BF16.
- Hardware objetivo: Tenstorrent Blackhole, perfil `p300c` (180 W TDP); configuración de referencia en un TT-QuietBox 2 con 1, 2 o 4 chips.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible; los pesos están alineados a `ttnn.bfloat8_b` para `tt-metal`/`ttnn`, no a formatos de CUDA y no se documenta conversión a GGUF ni a otro formato de 8 bits de propósito general.
- Despliegue: `tensix-runner` junto con `tensix-kernels`; no se documentan rutas con vLLM, llama.cpp, Ollama ni TGI.
- Consumo medido: 72,5 W con 1 chip, 136,8 W con 2 chips y 223,7 W con 4 chips, con una eficiencia de 0,822, 1,018 y 1,554 J/token respectivamente.
- Latencia y throughput estimados: según la tabla de benchmarks anterior; la escalabilidad de 1 a 4 chips mejora la generación sostenida de 88,12 a 143,89 tok/s, con mayor coste energético por token a partir de 2 chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y licencia | Hardware objetivo | Rendimiento documentado |
|---|---|---|---|---|---|
| Xylolabs/Sophon-Realtime-4B-Flash-Tenstorrent-Tensix | 4B (base) | 4 224 (config. de referencia) | safetensors BFP8; Apache 2.0 | Tenstorrent Blackhole | 88,12 tok/s sostenidos (1 chip); KL 0,001309 |
| adventists-ai/Sophon-Realtime-4B-Flash | 4B (documentado en el ID) | no disponible | BF16; licencia no disponible en esta ficha | GPU/CPU convencional | no disponible |
| Otras cuantizaciones de 8 bits de modelos de 4B | no disponible | no disponible | GGUF int8 / AWQ / GPTQ; licencias variables | GPU de consumo y servidores CUDA | no disponible en la información proporcionada |

## Limitaciones y advertencias

- La información disponible no documenta sesgos del modelo base ni del proceso de cuantización; su evaluación requiere revisión propia.
- Riesgo de alucinación inherente a un modelo de generación de texto de 4B parámetros; no hay datos específicos de la versión cuantizada.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe.
- La ventana de contexto verificada en la configuración de referencia es de 4 224 tokens; superarla no está garantizado ni documentado.
- Hardware restringido: los pesos están pensados para `tt-metal`/`ttnn` en Tensix; no son directamente utilizables en CUDA, y no se distribuyen artefactos GGUF o adaptadores para vLLM, llama.cpp ni TGI.
- La paridad frente a BF16 no es total: la generación greedy difiere en 1 de 32 casos con 4 chips, y el KL medio de 0,001309 implica mínimas desviaciones de distribución.
- El consumo energético por token crece con el número de chips (de 0,822 a 1,554 J/token), por lo que el escalado horizontal no es proporcionalmente eficiente en energía.
- El proyecto es una iniciativa comunitaria independiente; no está afiliado, respaldado ni patrocinado por Tenstorrent Inc., y Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- No hay datos sobre el proceso de entrenamiento ni sobre la licencia del modelo base: aunque el repositorio declara Apache 2.0, para uso comercial conviene verificar los términos del modelo de origen `adventists-ai/Sophon-Realtime-4B-Flash`.
- Tamaño del experto en datos: 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia comunitaria de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/sophon-realtime-4b-flash-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantización BFP para Tensix: https://github.com/XylolabsInc/tensix-bfp-gptq
- Kernels: https://github.com/XylolabsInc/tensix-kernels
