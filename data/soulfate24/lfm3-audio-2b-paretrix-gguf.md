# Soulfate24/LFM3-Audio-2B-Paretrix-GGUF

## Resumen

LFM3-Audio-2B-Paretrix-GGUF es una colección de cuantizaciones GGUF del modelo LiquidAI/LFM3-Audio-2B, un modelo multimodal any-to-any de Liquid AI orientado a conversación por voz y despliegue en el borde. El autor de la cuantización es Soulfate24, que aplica su suite Paretrix, un esquema de cuantización híbrida consciente de activaciones que planifica cada nivel mediante mediciones por clase de tensor y una mochila exacta, en lugar de aplicar un único bitwidth uniforme a toda la red.

El modelo base tiene 1.728.801.600 parámetros y una arquitectura híbrida de Liquid AI (etiquetada como liquid/lfm3 en el repositorio), con pipeline any-to-any y soporte para 18 idiomas, incluido el castellano. El repositorio incluye además un draft Lite DSpark para decodificación especulativa, entrenado sobre las propias respuestas del modelo a prompts de texto, que acelera la inferencia en llama.cpp.

La relevancia práctica está en el empaquetado: ofrece niveles desde Q8_0 (1761 MiB) hasta Femto-21pc (738 MiB), con métricas de perplejidad, KLD y RMS Δp frente a los logits BF16, lo que permite elegir un punto de la frontera de Pareto según la VRAM disponible. El nivel destacado Mini-30pc (1021 MiB) alcanza 246,1 t/s con KV q8_0 y 239,9 t/s con KV q5_1 en una RTX 4060 de 8 GB, con aceleraciones de ×1,69 y ×1,98 respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida de Liquid AI (familia LFM3, etiqueta liquid/lfm3), pipeline any-to-any |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la información proporcionada (el draft se evalúa con prefijo de 16.000 tokens y `-c 16384`) |
| Tipos de cuantizacion | Q8_0, Fidelity-48pc, Precision-42pc, Q6_K-imx, Quality-36pc, Q5_K_M-imx, Compact-33pc, Mini-30pc, IQ4_XS-imx, Nano-27pc, Pico-24pc, IQ3_M-imx, Femto-21pc |
| Idiomas soportados | en, ar, da, de, el, fi, fr, he, it, ja, ko, nl, pl, pt, es, sv, tr, zh |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base LFM3-Audio-2B pertenece a la familia LFM3 de Liquid AI, con arquitectura híbrida y capacidades any-to-any (audio y texto). El repositorio es una cuantización, no un reentrenamiento: el autor aplica Paretrix, una suite de cuantización empírica consciente de activaciones para modelos GGUF, modelos de decisión y módulos de decodificación especulativa.

El procedimiento de Paretrix parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure); para cada clase de tensor se mueve esa clase sola a cada tipo de cuantización y se mide contra los logits BF16. Con esas celdas, una mochila exacta planifica cada nivel, y un duelo en el régimen de veredicto (contexto 4096×8) decide si el plan sustituye al campeón. El resultado son niveles que dominan estrictamente a las cuantizaciones estándar en su punto de peso: por ejemplo, Mini-30pc (1021 MiB, PPL 11.3771, KLD 0.0187) domina a IQ4_XS-imx (957 MiB, PPL 11.6529, KLD 0.0361).

El repositorio incluye además un draft Lite DSpark (`draft-lite32K/dspark-lite32K-Paretrix-Balanced.gguf`), entrenado mediante `16_dspark-generator.py` a partir del draft Lite de LFM3-1.7B, sobre las respuestas del propio modelo a prompts de texto y con una readout sobre los 32.768 tokens que más escribe (`d2t`). Este draft habilita decodificación especulativa en llama.cpp con `--spec-type draft-dspark --spec-draft-n-max 5`.

## Capacidades

- Generación de texto y conversación multi-turno en 18 idiomas, incluido el castellano.
- Procesamiento any-to-any: entrada y salida de audio y texto, orientado a conversación por voz.
- Despliegue en el borde: el pipeline y el etiquetado edge apuntan a dispositivos con recursos limitados.
- Inferencia con decodificación especulativa mediante el draft Lite DSpark incluido en el repositorio.
- Compatibilidad con llama.cpp y con la librería transformers (custom_code).
- Cuantización híbrida por clase de tensor con métricas de fidelidad publicadas (PPL, KLD, RMS Δp, top-p).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de voz en dispositivos empotrados: el nivel Mini-30pc (1021 MiB) o Nano-27pc (927 MiB) cabe en GPUs de consumo y permite conversación por audio con latencia baja, medido a 246,1 t/s en una RTX 4060 de 8 GB.
- Atención al cliente multilingüe: los 18 idiomas soportados, incluidos castellano, portugués, francés y alemán, permiten desplegar un único modelo para varios mercados europeos sin modelos separados por idioma.
- Transcripción y respuesta hablada en tiempo real: con el draft DSpark y `--spec-draft-n-max 5`, la aceleración de ×1,69 a ×1,98 reduce el coste por turno en aplicaciones de voz interactiva.
- Despliegue en portátiles y estaciones de trabajo sin GPU dedicada de gama alta: los niveles Femto-21pc (738 MiB) y Pico-24pc (833 MiB) permiten ejecución en CPU o en GPUs integradas con llama.cpp.
- Evaluación de cuantizaciones en pipelines de investigación: las métricas publicadas (PPL, KLD, RMS Δp, top-p) por nivel permiten seleccionar el punto de la frontera de Pareto adecuado para un presupuesto de VRAM concreto.
- Integración en aplicaciones de accesibilidad: conversión de voz a voz y de voz a texto en un solo modelo any-to-any, con licencia lfm1.0 que debe revisarse antes de uso comercial.

## Benchmarks y rendimiento

Métricas de cuantización publicadas por el autor (PPL frente a BF16, KLD, RMS Δp y top-p):

| Modelo | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 1761 | 11.1795 | +0.0080 | 0.0009 | 0.77% | 98.1% |
| Fidelity-48pc | 1594 | 11.2026 | +0.0310 | 0.0014 | 0.94% | 97.7% |
| Precision-42pc | 1397 | 11.2078 | +0.0362 | 0.0027 | 1.30% | 96.9% |
| Q6_K-imx (stock) | 1362 | 11.2022 | +0.0306 | 0.0031 | 1.39% | 96.7% |
| Quality-36pc | 1210 | 11.2291 | +0.0576 | 0.0061 | 1.98% | 95.9% |
| Q5_K_M-imx (stock) | 1200 | 11.2530 | +0.0815 | 0.0072 | 2.14% | 95.3% |
| Compact-33pc | 1115 | 11.2956 | +0.1240 | 0.0114 | 2.70% | 93.9% |
| Mini-30pc | 1021 | 11.3771 | +0.2055 | 0.0187 | 3.52% | 92.5% |
| IQ4_XS-imx (stock) | 957 | 11.6529 | +0.4813 | 0.0361 | 4.85% | 90.0% |
| Nano-27pc | 927 | 11.5574 | +0.3858 | 0.0324 | 4.73% | 90.1% |
| Pico-24pc | 833 | 11.6893 | +0.5177 | 0.0584 | 6.18% | 86.9% |
| IQ3_M-imx (stock) | 829 | 11.7742 | +0.6026 | 0.0832 | 7.40% | 85.1% |
| Femto-21pc | 738 | 12.2673 | +1.0958 | 0.1082 | 8.66% | 83.4% |

Rendimiento de decodificación especulativa con el draft Lite DSpark, medido contra Mini-30pc en una RTX 4060 de 8 GB, build 13024, prefijo de 16.000 tokens (`-c 16384`), plantilla de chat en cada prueba y `--spec-draft-n-max 5`:

| Objetivo | Draft | Módulo | KV q8_0 | KV q5_1 |
|---|---|---:|---:|---:|
| LFM3-Audio-2B Mini-30pc | draft-lite32K | 142 MiB | 246,1 t/s (×1,69) | 239,9 t/s (×1,98) |

No se han publicado resultados de benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 738 MiB (Femto-21pc) y 1761 MiB (Q8_0) solo para los pesos; el draft añade 142 MiB.
- Cabe en GPUs de consumo: los niveles Mini-30pc (1021 MiB), Nano-27pc (927 MiB), Pico-24pc (833 MiB) y Femto-21pc (738 MiB) dejan margen amplio en tarjetas de 6-8 GB, como la RTX 4060 usada en las mediciones.
- GPU recomendadas: RTX 4060 8 GB para los niveles pequeños con decodificación especulativa; A100 o H100 no son necesarias para estos tamaños, aunque permitirían mayor paralelismo y contextos más largos.
- Despliegue: llama.cpp (`llama-server`) con soporte de draft DSpark; también transformers con custom_code para el modelo base.
- Throughput medido: 246,1 t/s con KV q8_0 y 239,9 t/s con KV q5_1 en Mini-30pc con draft, sobre RTX 4060 8 GB, build 13024 y prefijo de 16.000 tokens.
- Latencia: no disponible de forma desagregada en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM3-Audio-2B-Paretrix-GGUF | 1,73 B | no disponible | lfm1.0 | GGUF en HF | Cuantización híbrida con draft DSpark |
| LiquidAI/LFM3-Audio-2B | 1,73 B | no disponible | lfm1.0 | safetensors en HF | Modelo base original |
| Q8_0 stock del mismo modelo | 1,73 B | no disponible | lfm1.0 | GGUF | 1761 MiB, PPL 11.1795 |
| IQ4_XS-imx stock del mismo modelo | 1,73 B | no disponible | lfm1.0 | GGUF | 957 MiB, PPL 11.6529, dominado por Mini-30pc |

No se dispone de datos de benchmarks de tarea para comparar con modelos de otros autores de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es una cuantización del modelo base; hereda los sesgos y limitaciones del LFM3-Audio-2B original, no documentados en la información disponible.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones específicas de fidelidad en esta cuantización.
- Los niveles agresivos degradan la fidelidad de forma medible: Femto-21pc presenta ΔPPL +1.0958, KLD 0.1082 y RMS Δp 8.66%, frente a Q8_0 con ΔPPL +0.0080 y KLD 0.0009. Para producción sensible a calidad, conviene usar Mini-30pc o superior.
- Las métricas de PPL y KLD se midieron en el régimen de veredicto (contexto 4096×8); el comportamiento con contextos mucho más largos no está documentado.
- La licencia lfm1.0 es "other" y debe revisarse antes de uso comercial; no se detallan aquí sus restricciones.
- El draft DSpark se entrenó sobre respuestas a prompts de texto; su rendimiento en audio no está medido en la información disponible.
- El rendimiento de 246,1 t/s se midió en una RTX 4060 8 GB con build 13024 y `-c 16384`; otros hardware y builds pueden diferir.
- El modelo base requiere `custom_code` en transformers, lo que puede complicar la integración en algunos pipelines.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/LFM3-Audio-2B-Paretrix-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Suite de cuantización Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Script del draft DSpark: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite (archivo `16_dspark-generator.py`)
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia: https://huggingface.co/Soulfate24/LFM3-Audio-2B-Paretrix-GGUF/blob/main/LICENSE
