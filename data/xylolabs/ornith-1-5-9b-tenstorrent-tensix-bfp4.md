# Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix-BFP4

## Resumen

Ornith-1.5-9B-Tenstorrent-Tensix-BFP4 es una versión cuantizada del modelo base ornith-ai/Ornith-1.5-9B, publicada por Xylolabs y optimizada específicamente para aceleradores Tenstorrent Tensix (arquitectura Blackhole). El modelo emplea una cuantización de bloque en punto flotante (block floating point) de 4 bits para las entradas de DeltaNet, las proyecciones Q/K/V de atención y las capas MLP, mientras que las salidas de DeltaNet y atención se mantienen en bfloat8 y el resto de tensores en BF16. Los pesos se almacenan como baldosas Tensix nativas (tiles) en el directorio `bfp4-packed/`.

La relevancia de esta ficha radica en que ofrece un formato de pesos listo para ejecutarse en hardware Tenstorrent mediante `tensix-runner`, con métricas de rendimiento medidas sobre Blackhole p300c (hasta 130,67 tok/s en decodificación sostenida con 4 chips y 1,807 J/tok). La cuantización introduce una divergencia media de KL de 0,0545 respecto a BF16, lo que la sitúa como una opción práctica para despliegues en silicio Tensix donde el ancho de banda de memoria es el cuello de botella.

El modelo hereda la licencia MIT del modelo base, con componentes upstream de Qwen3.5 bajo Apache 2.0, y soporta inglés y coreano según los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet (atención lineal) y atención estándar; herencia de componentes Qwen3.5 |
| Parametros totales | No disponible (el conteo de parámetros del repo no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en entradas DeltaNet, Q/K/V y MLP; BFP8 (bfloat8_b) en salidas DeltaNet/atención; BF16 en tensores restantes |
| Idiomas soportados | Inglés (en), coreano (ko) |
| Licencia | MIT (modelo base); componentes Qwen3.5 bajo Apache 2.0 |
| Formato de pesos | Safetensors en baldosas Tensix empaquetadas (`bfp4-packed/`), 9,652 GB empaquetado |
| Tamano del repositorio | 9,6 GB |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B emplea una arquitectura híbrida que combina capas DeltaNet (una forma de atención lineal con estado recurrente) con capas de atención estándar, según se deduce de la descripción de la cuantización (se cuantizan por separado las "entradas DeltaNet" y las "proyecciones Q/K/V de atención"). Los tags del repositorio indican herencia de componentes Qwen3.5. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable de esta variante es la cuantización a block floating point (BFP) orientada a las baldosas Tensix: los pesos se empaquetan en formato `bfloat4_b`/`bfloat8_b` que el hardware Tenstorrent procesa de forma nativa, con una divergencia media de KL de 0,0545 frente a BF16. El repositorio incluye la herramienta `tensix-bfp-gptq` para desempaquetar baldosas a BF16, y el runtime `tensix-runner` para ejecución directa. Se reporta que las capas 0, 16 y 31 alcanzan un PCC ≥ 0,999974 y que la decodificación greedy coincide con Transformers (30+2/32 tokens en 1c/2c, 31+1/32 en 4c).

## Capacidades

- Generación de texto en inglés y coreano.
- Razonamiento y respuesta a preguntas (pipeline `text-generation`).
- Atención lineal mediante capas DeltaNet, adecuada para secuencias largas con coste recurrente.
- Ejecución en hardware Tenstorrent Tensix (Blackhole p300c) mediante `tensix-runner`.
- Compatibilidad con el ecosistema Transformers para carga del modelo base.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Inferencia de bajo consumo en aceleradores Tenstorrent: el modelo está empaquetado en baldosas Tensix nativas y se ejecuta con `tensix-runner`, alcanzando 62,42 tok/s sostenidos con un solo chip Blackhole p300c a 77,7 W (1,246 J/tok), lo que lo hace adecuado para despliegues en edge o servidores con presupuesto energético ajustado.
- Servicio de chat multiusuario en clúster Tensix: con 4 chips en tensor paralelo (TP4) se obtienen 130,67 tok/s sostenidos y 5.554 tok/s de prefill (pp512), suficiente para atender varias sesiones concurrentes en un TT-QuietBox 2.
- Generación de texto en inglés y coreano: el modelo declara soporte para ambos idiomas, por lo que puede emplearse en asistentes o generadores de contenido bilingües en esos mercados.
- Evaluación de cuantización BFP4: investigadores que estudien el impacto de block floating point de 4 bits pueden usar este checkpoint como referencia, con la métrica de KL (0,0545) ya publicada frente a BF16.
- Prototipado de pipelines con capas DeltaNet: al conservar la arquitectura híbrida del base, sirve para probar cargas de trabajo de contexto largo con atención lineal antes de escalar a modelos mayores.
- Benchmarking de hardware Tenstorrent: el repositorio publica métricas reproducibles (pp512, tg128 con d=0 y d=4096, potencia y energía) que permiten comparar configuraciones de 1, 2 y 4 chips.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP, relojes de fábrica, batch 1, decodificación trazada, MTP desactivado, ttnn 0.83.0):

| Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 2.999,09 | 58,05 | 55,41 | 62,42 | 77,7 | 1,246 |
| 2 | 2.920,03 | 77,74 | 77,68 | 88,70 | 131,7 | 1,485 |
| 4 | 5.554,28 | 119,62 | 118,19 | 130,67 | 236,2 | 1,807 |

Fidelidad numérica: divergencia media de KL de 0,0545 frente a BF16; capas 0, 16 y 31 con PCC ≥ 0,999974; coincidencia de decodificación greedy con Transformers en 30+2/32 (1c/2c) y 31+1/32 (4c).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no disponible; el modelo está orientado a memoria y cómputo de aceleradores Tenstorrent, no a GPU convencionales.
- Hardware recomendado: Tenstorrent Blackhole p300c (180 W TDP), en configuraciones de 1, 2 o 4 chips (TT-QuietBox 2).
- GPU consumer: no aplica; el formato de pesos son baldosas Tensix empaquetadas, no tensores estándar. Para ejecutar en GPU sería necesario desempaquetar a BF16 con `tensix_bfp.packed unpack` y disponer de suficiente memoria para un modelo de 9B en BF16 (no cuantificado en la información).
- Despliegue: `tensix-runner` (versión `ce67aea` o posterior) para ejecución directa; `tensix-bfp-gptq` para desempaquetar; carga con Transformers del modelo base.
- Latencia y throughput: ver tabla de benchmarks (62,42 tok/s sostenidos con 1 chip; 130,67 tok/s con 4 chips; 1,246–1,807 J/tok).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-Tenstorrent-Tensix-BFP4 | No disponible (base 9B) | No disponible | Tenstorrent Blackhole | MIT | Hugging Face |
| ornith-ai/Ornith-1.5-9B (base) | 9B (según nombre) | No disponible | GPU genérica | MIT | Hugging Face |
| Modelos Qwen3.5 componentes | No disponible | No disponible | GPU genérica | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a licencia y disponibilidad.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia media de KL de 0,0545 frente a BF16; puede degradar tareas sensibles a precisión numérica.
- Los pesos están empaquetados en baldosas Tensix y no son directamente cargables en GPU sin desempaquetar a BF16.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El conteo de parámetros del repositorio no está verificado; no se debe inferir el tamaño de pesos ni la VRAM a partir de él.
- Solo se declaran inglés y coreano como idiomas soportados; el rendimiento en otros idiomas no está garantizado.
- No se documentan capacidades de tool calling, agentes ni visión, por lo que no debe asumirse su disponibilidad en producción.
- Riesgo de alucinación no cuantificado en la información disponible.
- La licencia MIT heredada convive con componentes Qwen3.5 bajo Apache 2.0; es necesario revisar `NOTICE` y `UPSTREAM_QWEN_LICENSE` antes de redistribuir.
- Se debe citar ornith-ai/Ornith-1.5-9B como modelo base en cualquier uso derivado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
