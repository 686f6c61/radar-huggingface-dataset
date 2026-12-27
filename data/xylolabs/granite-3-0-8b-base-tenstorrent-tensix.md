# Xylolabs/granite-3.0-8b-base-Tenstorrent-Tensix

## Resumen

Xylolabs/granite-3.0-8b-base-Tenstorrent-Tensix es una cuantización en bloque de punto flotante (block floating point, BFP) de ibm-granite/granite-3.0-8b-base, un transformer decoder-only de 8.000 millones de parámetros, publicada por Xylolabs para su ejecución nativa sobre aceleradores Tensix de Tenstorrent (Wormhole y Blackhole).

El repositorio redistribuye los pesos en dos variantes empaquetadas con formato de tiles Tensix: BFP4 (atención y MLP en bloque bfloat4_b, resto en bf16/float32, 5,694 GB empaquetados, KL media de 0,05162 frente a BF16) y BFP8 (atención y MLP en bloque bfloat8_b, resto en bf16/float32, 9,679 GB empaquetados, KL media de 0,00090 frente a BF16). La KL se mide sobre 8.184 posiciones en inglés y coreano.

Su relevancia es de nicho pero concreta: ofrece un modelo de 8B ejecutable en una sola tarjeta Tenstorrent Blackhole p300c (125 W TDP) con 4.158 tok/s en prefill (pp512), unos 29 tok/s en generación decodificada y 2,32 J/tok en BFP4, lo que da una alternativa energéticamente muy eficiente a GPUs convencionales para despliegue en hardware Tenstorrent.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: ibm-granite/granite-3.0-8b-base); cuantización block floating point en tiles Tensix |
| Parámetros totales | 8B (modelo base) |
| Parámetros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible (no especificada en la información disponible) |
| Tipos de cuantización | BFP4 (bfloat4_b en atención y MLP, resto bf16/float32) y BFP8 (bfloat8_b en atención y MLP, resto bf16/float32) |
| Idiomas soportados | en (la tarjeta declara en; la evaluación KL incluye además posiciones en coreano) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors empaquetados como Tensix tiles (`bfp4-packed/`, `bfp8-packed/`); unpackable a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

La cuantización parte de IBM Granite 3.0 8B Base, un transformer decoder-only denso de 8.000 millones de parámetros. Xylolabs no entrena el modelo; aplica una cuantización post-entrenamiento denominada BFP4GTQ (retorta en el nombre del repositorio tensix-bfp-gptq) que agrupa pesos en bloques con exponente compartido y los almacena como tiles nativos de Tenstorrent. Esto permite que el motor TT-NN del chip ejecute las operaciones directamente sobre tensores de bloque en lugar de descomprimir a BF16 en memoria.

La cuantización afecta únicamente a las capas de atención y MLP (bfloat4_b o bfloat8_b), mientras que el resto de parámetros permanecen en bf16/float32. Las evaluaciones de calidad distribucional (divergencia KL media frente al modelo BF16, medida sobre 8.184 posiciones en inglés y coreano) son de 0,05162 para BFP4 y 0,00090 para BFP8, lo que documenta que la pérdida de fidelidad en BFP8 es casi nula y en BFP4 claramente perceptible pero acotada.

No se han detallado los datos de entrenamiento del modelo base en la información proporcionada (composición del dataset, número de tokens, RLHF/DPO, etc.).

## Capacidades

- Generación de texto autoregresiva en inglés.
- Ejecución nativa sobre Tenstorrent Wormhole y Blackhole con el motor TT-NN y el runner `tensix-runner`.
- Inferencia en cuantización BFP4 o BFP8 con métricas de rendimiento y consumo energético documentadas.
- Compatibilidad con el ecosistema TT-Metal/TT-NN (`tt-metal`, `ttnn`).
- Posibilidad de desempaquetado a BF16 para uso con Transformers como modelo de referencia (se verifica coincidencia greedy-32 32/32 frente a Transformers).
- No se documentan capacidades de tool calling, agentes, visión, audio, reasoning extendido ni modo thinking en la información disponible.
- Soporte multilingüe: únicamente inglés declarado en la tarjeta (la evaluación KL incluye coreano como referencia, sin garantizar calidad en producción).

## Casos de uso

- Despliegue en una sola tarjeta Tenstorrent Blackhole p300c para servir un LLM de 8B con consumo acotado (67-71 W en generación, 2,32-2,52 J/tok): útil en entornos donde la eficiencia energética o la disponibilidad de hardware Tenstorrent es un requisito.
- Prototipado de pipelines de generación de texto en inglés sobre TT-QuietBox 2: el modelo sirve de punto de partida con 1 clúster y throughput de ~28-29 tok/s, adecuado para cargas interactivas de baja concurrencia (batch 1).
- Evaluación comparativa de cuantizaciones BFP4 frente a BFP8: la pareja de checkpoints permite medir el impacto de la cuantización de 4 bits en tareas downstream con una penalización KL conocida.
- Investigación en la ejecución de transformers sobre aceleradores Tensix: el repositorio incluye el runner `tensix-runner` y el desmpaquetador `tensix_bfp.packed unpack` para reproducir el baseline BF16.
- Integración en entornos de borde con presupuesto térmico limitado (125 W TDP): el modelo encaja en escenarios de inferencia local sin refrigeración de servidor.
- Benchmarking energético: los datos de J/tok publicados permiten comparar frente a GPUs convencionales en escenarios de inference batch-1 sostenida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos de rendimiento y calidad publicados son los siguientes:

| Prueba | BFP4 | BFP8 |
|---|---|---|
| KL media vs BF16 (8.184 posiciones, en+ko) | 0,05162 | 0,00090 |
| Tamaño empaquetado (GB) | 5,694 | 9,679 |
| pp512 (tok/s) | 4.158 | 4.163 |
| tg128 d0 (tok/s) | 29,2 | 28,4 |
| tg128 d4096 (tok/s) | 27,2 | 26,9 |
| tg sostenido (tok/s) | 28,98 | 28,28 |
| Potencia (W) | 67,3 | 71,4 |
| Energía (J/tok) | 2,32 | 2,52 |

Medidas sobre Blackhole p300c, batch 1, TT-NN 0.83.0 traceado, tensix-runner de 2026-12-12. La coincidencia greedy-32 con Transformers es 32/32.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Wormhole y Blackhole; las mediciones publicadas son sobre una única Blackhole p300c (125 W TDP).
- VRAM/HBM estimada: no aplicable en GPUs convencionales; el tamaño en disco de los pesos empaquetados es 5,7 GB (BFP4) o 9,7 GB (BFP8), con un repositorio total de 14,2 GB.
- GPU recomendadas: no disponibles; esta cuantización está pensada para ASICs Tensix, no para CUDA.
- Consumer GPU: no aplica directamente; para cargar en GPU habría que desempaquetar a BF16 (16 GB+ de memoria de pesos), fuera del alcance de GPUs de consumo típicas.
- Opciones de despliegue: `tensix-runner` (v0.2.0 o superior), TT-NN 0.83.0 o posterior, y el desmpaquetador `python -m tensix_bfp.packed unpack` para uso en Transformers con BF16. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput publicados (batch 1, Blackhole p300c): prefill 4.158-4.163 tok/s; generación ~27-29 tok/s; tg sostenido ~28-29 tok/s; consumo energético 2,32-2,52 J/tok.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Hardware | KL vs BF16 | Energía | Licencia |
|---|---|---:|---|---:|---|---|
| Xylolabs Granite 3.0 8B BFP4 | 8B | block fp 4 bits | Blackhole p300c | 0,05162 | 2,32 J/tok | Apache 2.0 |
| Xylolabs Granite 3.0 8B BFP8 | 8B | block fp 8 bits | Blackhole p300c | 0,00090 | 2,52 J/tok | Apache 2.0 |
| ibm-granite/granite-3.0-8b-base | 8B | BF16 | GPU/CPU | — | no disponible | Apache 2.0 |
| Otras cuantizaciones (GGUF/AWQ/GPTQ) de Granite 3.0 8B | 8B | 4-8 bits | GPU/CPU | no disponible | no disponible | Apache 2.0 |

La comparación con alternativas fuera del ecosistema Tensix solo puede establecerse a nivel de tamaño y licencia; no se dispone de datos de rendimiento comparables en GPU para esta ficha.

## Limitaciones y advertencias

- Modelo base: es un checkpoint base, no instruido, por lo que no sigue instrucciones ni diálogos sin fine-tuning posterior.
- Idioma: la tarjeta declara únicamente inglés; la calidad fuera de inglés no está garantizada.
- Cuantización BFP4: la KL media de 0,05162 frente a BF16 implica pérdida de fidelidad distribucional perceptible; BFP8 (0,00090) es el modo recomendado para máxima fidelidad.
- Específico de hardware: los pesos empaquetados solo son cargables por `tensix-runner`/TT-NN; para GPUs hay que desempaquetar a BF16.
- No se documentan sesgos, riesgos de alucinación, política de uso ni datos de entrenamiento del modelo base.
- Licencia Apache 2.0: uso comercial permitido con atribución; los cambios introducidos por Xylolabs se documentan en `NOTICE`.
- Proyecto de comunidad independiente: no está afiliado ni respaldado por Tenstorrent Inc.; "Tenstorrent", "Tensix", "Blackhole" y "Wormhole" son marcas de Tenstorrent.
- Contexto y rendimiento multi-usuario no documentados: las cifras publicadas son con batch 1.
- Número de descargas y likes muy bajos (14 descargas, 0 likes) en el momento de la ficha: no hay evidencia de uso extendido en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-base-Tenstorrent-Tensix
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/granite-3.0-8b-base-tenstorrent-tensix/
- Repositorio del runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de la cuantización BFP-GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-base
- BENCHMARKS.md del repositorio: no disponible como enlace directo (referenciado como `./BENCHMARKS.md` en la model card)
- NOTICE del repositorio: no disponible como enlace directo
