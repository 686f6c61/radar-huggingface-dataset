# Xylolabs/A.X-3.1-Light-Mobilint-MLA100

## Resumen

A.X-3.1-Light-Mobilint-MLA100 es un paquete de pesos cuantizados (`.mxqpack`) del modelo base `skt/A.X-3.1-Light`, un LLM de 7.26B parámetros desarrollado por SK Telecom (SKT) y optimizado para coreano e inglés. Esta variante concreta, publicada por Xylolabs, adapta el modelo para ejecutarse sobre la NPU Mobilint MLA100 (ARIES), una aceleradora de inferencia especializada, mediante el compilador `mxcc` y el runtime `aries-open-runtime`.

El modelo base se entrenó desde cero sobre 1,65 billones de tokens con foco principal en coreano, y la cuantización permite desplegarlo en hardware de borde o aceleradores dedicados con requisitos de memoria reducidos (desde 4,52 GB en la variante W4A8). Es relevante para desarrolladores que buscan inferencia de bajo coste en NPU con soporte de coreano e inglés y contexto de hasta 32.768 tokens.

La ficha describe tanto las características del modelo base como las particularidades del paquete cuantizado para MLA100, incluyendo los benchmarks medidos por el autor de la cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama-like) |
| Parámetros totales | 7.26B (base); 7B según model card |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | W4A8 (lineales) + W8A8 (head); W8A8 completo; empaquetado `.mxqpack` para NPU MLA100 |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache-2.0 (heredada de `skt/A.X-3.1-Light`) |
| Formato de pesos | `.mxqpack` (bundle propietario Mobilint), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base A.X-3.1-Light es un transformer decoder-only con 32 capas, 32 cabezas KV, dimensión oculta de 4096 y dimensión FFN de 10880. Fue entrenado desde cero por SK Telecom sobre un corpus multilingüe de alta calidad de 1,65 billones de tokens, con énfasis en coreano, usando su infraestructura de supercomputación TITAN. La model card destaca que el modelo logra un rendimiento Pareto-óptimo entre LLMs coreanos en relación con el tamaño de su corpus de entrenamiento, lo que implica un uso eficiente de cómputo.

En esta variante cuantizada, las proyecciones lineales y el LM head se ejecutan en la NPU MLA100 distribuidos en cuatro bancos DDR, mientras que los embeddings de tokens permanecen en BF16 y las normas, RoPE, SwiGLU y la atención se ejecutan en el host. Se ofrecen tres bundles: `w4a8-4core` (W4A8 en lineales, W8A8 en head), `w4a8-8core` y `w8a8-8core` (W8A8 completo). El paquete `w4a8-4core` es el más rápido en el firmware 1.2.8 y produce los mismos tokens greedy que `w4a8-8core`.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Comprensión avanzada de coreano, con resultados destacados en KMMLU (61,7) y KoBALT-700 (27,43).
- Manejo de contexto largo de hasta 32.768 tokens.
- Eficiencia de tokenización en coreano: requiere aproximadamente un 33% menos de tokens que GPT-4o para entradas equivalentes.
- Inferencia optimizada para NPU Mobilint MLA100 mediante runtime y driver propios.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento en la información disponible.

## Casos de uso

- Atención al cliente en coreano: el modelo puede gestionar conversaciones multi-turno con hasta 32.768 tokens de contexto, adecuado para historiales largos de soporte en empresas coreanas.
- Procesamiento de documentos empresariales en coreano: su eficiencia de tokenización (33% menos tokens que GPT-4o) reduce costes en tareas de resumen, extracción y clasificación de textos coreanos extensos.
- Despliegue en hardware de borde con NPU: al ejecutarse sobre la MLA100 con bundles de 4,52 GB (W4A8), permite inferencia local en entornos con restricciones de consumo energético o sin GPU dedicada.
- Evaluación de modelos soberanos: útil para investigadores que comparan el rendimiento de LLMs coreanos en benchmarks como KMMLU y KoBALT-700 frente a alternativas.
- Traducción y generación bilingüe coreano-inglés: el modelo soporta ambos idiomas, aunque el foco principal es el coreano.
- Prototipado de pipelines de inferencia en NPU: los bundles `.mxqpack` y el runtime `aries-open-runtime` permiten validar flujos de despliegue en aceleradores Mobilint antes de escalar a producción.

## Benchmarks y rendimiento

Rendimiento medido en Mobilint MLA100 (PCIe 4.0 x8, firmware 1.2.8) con host Ryzen 5 9600X, batch 1, greedy y MTP desactivado:

| Variante | Precisión | Tamaño | DDR del dispositivo | Carga (s) | KO (tokens/s) | EN (tokens/s) |
|---|---|---|---|---|---|---|
| `w4a8-4core/` | W4A8 lineal, W8A8 head | 4,52 GB | 3.497 MiB | 3,51 | 14,70 | 14,69 |
| `w4a8-8core/` | W4A8 lineal, W8A8 head | 4,52 GB | 3.521 MiB | 3,44 | 14,51 | 14,46 |
| `w8a8-8core/` | W8A8 lineal y head | 7,74 GB | 6.593 MiB | 6,51 | 8,36 | 8,37 |

Resultados del modelo base en benchmarks de coreano:

| Benchmark | Puntuación |
|---|---|
| KMMLU | 61,7 |
| KoBALT-700 | 27,43 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria del dispositivo: 3.497 MiB para `w4a8-4core`, 3.521 MiB para `w4a8-8core` y 6.593 MiB para `w8a8-8core` en la NPU MLA100.
- Hardware objetivo: NPU Mobilint MLA100 (ARIES) con conexión PCIe 4.0 x8 y firmware 1.2.8.
- No está diseñado para ejecutarse en GPUs convencionales (A100, H100, RTX 4090) ni en GPUs de consumo; el formato `.mxqpack` es específico de la NPU.
- Despliegue: mediante `aries-open-runtime` y `aries-open-driver` del repositorio `aries-open-suite`, con el compilador `mxcc` para generar los bundles.
- Throughput estimado: 14,70 tokens/s en coreano y 14,69 tokens/s en inglés para `w4a8-4core` (batch 1, greedy). Latencia no detallada en la información disponible; el tiempo de carga del bundle es de 3,51 s para `w4a8-4core`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Rendimiento destacado |
|---|---|---|---|---|---|
| A.X-3.1-Light-Mobilint-MLA100 | 7.26B | 32.768 | Apache-2.0 | NPU Mobilint MLA100 | KMMLU 61,7; KoBALT-700 27,43 (base) |
| skt/A.X-3.1-Light (base) | 7.26B | 32.768 | Apache-2.0 | GPU convencional | Mismos benchmarks del modelo base |
| Otros LLMs coreanos open source | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos con alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- El paquete está atado exclusivamente a la NPU Mobilint MLA100; no es portable a GPUs ni a otros aceleradores sin reconversión.
- La cuantización W4A8 puede introducir degradación de calidad frente al modelo base en BF16, aunque la model card indica paridad de tokens greedy entre variantes W4A8.
- El modelo está optimizado para coreano; su rendimiento en inglés y otros idiomas puede ser inferior.
- Riesgo de alucinación inherente a LLMs de 7B; no se documentan mitigaciones específicas.
- La licencia Apache-2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente no afiliada a Mobilint, Inc.; "Mobilint" y "ARIES" son marcas registradas de Mobilint.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica baja validación comunitaria.
- No se documentan sesgos específicos ni restricciones de uso adicionales más allá de la licencia Apache-2.0.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/A.X-3.1-Light-Mobilint-MLA100
- Modelo base: https://huggingface.co/skt/A.X-3.1-Light/tree/9b41bb2406472634d8812c0b8931fa40fa9a6c3a
- Colección A.X 3: https://huggingface.co/collections/skt/ax-3-686b288b3b05e1234f3f4c73
- Repositorio GitHub A.X-3: https://github.com/SKT-AI/A.X-3
- Compilador mxcc: https://github.com/XylolabsInc/aries-open-compiler
- Runtime aries-open-runtime: https://github.com/XylolabsInc/aries-open-runtime
- Suite aries-open-suite: https://github.com/XylolabsInc/aries-open-suite
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Dataset KMMLU: https://huggingface.co/datasets/HAERAE-HUB/KMMLU
- Dataset KoBALT-700: https://huggingface.co/datasets/snunlp/KoBALT-700
