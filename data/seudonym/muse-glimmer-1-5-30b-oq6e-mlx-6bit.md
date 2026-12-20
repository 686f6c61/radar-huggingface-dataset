# seudonym/Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit

## Resumen

Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit es una cuantización de precisión mixta en formato MLX del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario seudonym. Se trata de un transformer causal denso de 29,6B parámetros con una torre de visión ViT-G/14 de ~1,8B (Perception Encoder), orientado a tareas de imagen-texto-a-texto, razonamiento, código y uso de herramientas (tool calling). La cuantización emplea el esquema `oQ6e` de oMLX 0.8.7: 6,70 bits por peso en el LLM con `group_size=64` y escalas en `bfloat16`, más una asignación de sensibilidad en 52 capas que promueve `lm_head` y 32 proyecciones de alta sensibilidad a 8 bits.

El objetivo de esta ficha es evaluar una variante cuantizada para Apple Silicon, no el modelo base. La torre de visión se mantiene íntegramente en `bfloat16` (3,84 GB), de modo que no hay pérdida de cuantización en visión, algo relevante para OCR, capturas de pantalla y gráficos. El autor reporta una divergencia KL de 0,0135 frente a BF16 con un 97,24 % de acuerdo top-1 y un incremento de perplejidad de solo +0,56 % sobre 7.496 predicciones de evaluación.

Su relevancia actual radica en que permite ejecutar un modelo multimodal de ~30B en Macs con memoria unificada de 64–128 GB con una fidelidad casi idéntica a BF16, y con soporte de decodificación especulativa mediante un drafter DFlash-2 emparejado que acelera la generación greedy hasta 2,69×.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con atención híbrida 3:1 (39 capas de ventana deslizante de 2048 + 13 capas de atención global), SwiGLU, atención con compuertas, 32 cabezas Q / 2 cabezas KV, `head_dim=128`; torre de visión ViT-G/14 Perception Encoder de 50 capas |
| Parámetros totales | 29,6B en el LLM + ~1,8B en la torre de visión |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible de forma explícita; las capas locales usan `sliding_window=2048` y RoPE θ=500.000 en capas locales |
| Tipos de cuantización | MLX affine 6-bit `gs=64` (385 módulos) + 8-bit `gs=64` (33 módulos: `lm_head` y proyecciones de alta sensibilidad L36–L51); visión en BF16 sin cuantizar; escalas y sesgos en `bfloat16` |
| Idiomas soportados | No disponibles (la evaluación del autor cubre 8 idiomas multilingües) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (6 shards, 2.272 tensores, 27,17 GB / 25,31 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de 52 capas con `hidden_size=6656` e `intermediate_size=19968`, SwiGLU y atención con compuertas. El patrón de atención es híbrido 3:1: 39 capas usan ventana deslizante local de 2048 tokens y 13 capas tienen atención global completa; el RoPE con θ=500.000 se aplica solo en las capas locales. La torre de visión es un Perception Encoder ViT-G/14 de 50 capas y ~1,8B de parámetros, con adaptador y proyección de visión.

Esta publicación no entrena el modelo: es una cuantización post-entrenamiento. El autor indica que se calibró con una matriz de importancia `oqe_code_multilingual` (128 × 512, aplicada a 416/416 lineales sin discrepancias) en BF16 residente y una asignación de sensibilidad de 52 capas que promueve `lm_head` y 32 proyecciones a 8 bits. El checkpoint base de Meta es una variante QAT/QAD (los tags del ecosistema y la comparativa mencionan destilación post-cuantización en el checkpoint INT4 de Meta), pero esta ficha no dispone de detalles sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO. Tampoco se describe el mecanismo interno de DFlash-2, más allá de que actúa como drafter de decodificación especulativa con `dflash_block_size` configurable (8 o 12).

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto, salida de texto (`image-text-to-text`).
- Razonamiento y matemáticas: no hay benchmarks publicados en la información disponible que lo confirmen de forma específica.
- Generación de código: el autor evalúa un conjunto de 95 ítems de código, STEM y agentes, con 79/95 aciertos.
- Tool calling / function calling: el tag `tool-calling` está presente y la evaluación incluye turnos agénticos sobre ATEM.
- Razonamiento multi-paso y agentes: sí, con evaluación de transcripciones agénticas ATEM.
- Capacidades multilingües: la evaluación de calibración cubre 8 idiomas.
- Visión: OCR, capturas de pantalla y gráficos, con la torre de visión en BF16 íntegro.
- Decodificación especulativa: soporte mediante el drafter DFlash-2 emparejado, con bloques de 8 o 12 tokens.
- Modo de pensamiento (thinking): no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente multimodal: el modelo acepta capturas de pantalla o fotos de producto además de texto y mantiene conversaciones multi-turno; la ventana local de 2048 tokens por capa y las capas globales permiten contexto extendido para historiales largos.
- OCR y extracción de documentos: la torre de visión permanece en BF16 sin cuantizar, lo que evita degradación en la lectura de texto en capturas, facturas y gráficos, un caso donde las cuantizaciones agresivas suelen fallar.
- Agentes con tool calling: el modelo está evaluado en turnos agénticos ATEM y soporta function calling; puede encadenar llamadas a herramientas en flujos multi-paso con TTFT de 0,43 s en contexto cálido de 20,5K tokens.
- Asistente de programación en local: con 58 tok/s en generación de código muestreada y 79/95 en el conjunto duro de código/STEM/agentes, es viable como copiloto en un Mac de 64–128 GB sin enviar código a la nube.
- Análisis de gráficos y paneles de datos: la combinación de visión BF16 y razonamiento textual permite describir y razonar sobre gráficas e interfaces, útil para accesibilidad o documentación automática.
- Procesamiento multilingüe: la calibración cubre 8 idiomas con una divergencia de perplejidad de +0,17 %–0,24 % en prosa, adecuado para traducción asistida o clasificación multilingüe en local.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en Apple Silicon con MLX, no requiere conexión externa, lo que encaja en flujos con datos sensibles.

## Benchmarks y rendimiento

Datos reportados por el autor de la cuantización (no son benchmarks estándar publicados por Meta):

| Métrica | oQ6e-MLX-6bit (este repo) | QAD-INT4-MLX-4bit |
|---|---:|---:|
| Tamaño de pesos (+ drafter) | 27,17 GB (~29,1 GB combinado) | 17,40 GB (~18,1 GB combinado) |
| Precisión del codificador de visión | BF16 completo (3,84 GB) | PTQ 4-bit / 8-bit (`gs=32`) |
| KLD full-vocab vs BF16 (7.496 tokens) | 0,0135 (97,24 % top-1, +0,56 % PPL) | 0,1454 (89,25 % top-1, +3,42 % PPL) |
| Conjunto duro emparejado (95 ítems) | 79/95 (83,2 %) | 79/95 (83,2 %), McNemar p=1,000 |
| Prefill en frío 20,6K (PP) | 998 tok/s (20,6 s) | 1.027 tok/s (20,1 s) |
| Agente con KV cálido 20,5K (`:code`, muestreado) | 71,8–73,5 tok/s (0,43 s TTFT) | 90,4 tok/s (0,38 s TTFT) |
| Código muestreado (1,0 / 0,95 / 64, block=8) | 58,0 tok/s | 70,8 tok/s |
| Prosa muestreada (1,0 / 0,95 / 64, block=8/12) | 36,6–37,8 tok/s | 52,1 tok/s |

El autor reporta además una aceleración greedy de 2,69× (21,2 → 56,9 tok/s) al emparejar con el drafter DFlash-2. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 27,17 GB de pesos (25,31 GiB); ~29,1 GB combinado con el drafter DFlash-2 de 1,87 GB. El autor recomienda 64–128 GB de memoria unificada para esta variante.
- GPU recomendadas: Apple Silicon (M5 Max de 128 GB es la plataforma de referencia); el tag `apple-m5` indica optimización para dicha generación. No hay datos para GPU NVIDIA en esta publicación.
- ¿Cabe en GPU de consumo? En Apple Silicon, sí en Macs de 64 GB o más; en GPUs NVIDIA de consumo no aplica porque el formato es MLX, exclusivo de Apple Silicon.
- Opciones de despliegue: MLX y `mlx-vlm` (librería declarada); el autor usa oMLX 0.8.7. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 998 tok/s de prefill en frío a 20,6K tokens; 71,8–73,5 tok/s en turnos agénticos con KV cálido de 20,5K y TTFT de 0,43 s; 58,0 tok/s en código muestreado; 36,6–37,8 tok/s en prosa muestreada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit (este) | 29,6B + ~1,8B visión | No disponible (ventana local 2048) | KLD 0,0135 vs BF16; 79/95 duro | Apache-2.0 | Hugging Face (196 descargas, 0 likes) |
| Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit | 29,6B + ~1,8B visión | No disponible | KLD 0,1454; 79/95 duro; +22–36 % más rápido | Apache-2.0 | Hugging Face (mismo autor) |
| Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit | Drafter de 1,87 GB | No aplica (drafter) | Acelera la decodificación 2,69× en greedy | Apache-2.0 | Hugging Face (mismo autor) |
| meta-models/Muse-Glimmer-1.5-30B (base BF16) | 29,6B + ~1,8B visión | No disponible | Referencia BF16 | Apache-2.0 | Hugging Face (modelo base) |

No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no documenta evaluaciones de sesgo.
- Riesgo de alucinación: no cuantificado en la información disponible; la divergencia KL de 0,0135 frente a BF16 indica que la cuantización no introduce deriva significativa, pero no dice nada sobre la tendencia del modelo base a alucinar.
- Limitaciones de contexto o idioma: la longitud máxima de contexto no se especifica; las capas locales tienen ventana de 2048 tokens y solo 13 capas tienen atención global, lo que puede limitar el razonamiento sobre documentos muy largos. Los idiomas soportados no están listados, solo se menciona evaluación en 8 idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base de Meta y de los datasets de entrenamiento originales, no documentados aquí.
- Caveat de plataforma: el formato MLX solo se ejecuta en Apple Silicon; no es portable a CUDA sin reconversión.
- Caveat de rendimiento: la ganancia de velocidad de DFlash-2 depende del drafter emparejado y del `dflash_block_size`; sin él, el modelo es notablemente más lento (21,2 tok/s greedy reportado).
- El recuento de parámetros no está verificado por el autor de la ficha; no se debe inferir VRAM a partir del número de parámetros, sino del tamaño real del repo (27,2 GB).
- El modelo tiene muy poca tracción (196 descargas, 0 likes) y fue creado en diciembre de 2026; la reproducibilidad y el mantenimiento no están garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Colección Muse Glimmer 1.5 30B MLX + DFlash-2: https://huggingface.co/collections/seudonym/muse-glimmer-15-30b-mlx-dflash-2-6b25cda7faec90e5a1c9dd13
- Drafter DFlash-2: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit
- Hermano 4-bit: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit
- Paper Perception Encoder: https://arxiv.org/abs/2504.13181
- Referencia adicional citada en tags: arxiv:2609.19969 (no verificada en la información proporcionada)
