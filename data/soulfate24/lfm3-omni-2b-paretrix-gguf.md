# Soulfate24/LFM3-Omni-2B-Paretrix-GGUF

## Resumen

LFM3-Omni-2B-Paretrix-GGUF es una redistribución cuantizada del modelo LiquidAI/LFM3-Omni-2B, publicado por el usuario Soulfate24 bajo el paraguas de su suite de cuantización Paretrix. El modelo base es un modelo "any-to-any" de Liquid AI con capacidades de audio, visión y texto, orientado a despliegue en el borde (edge) y conversación habla-a-habla, con un total de 1.728.801.600 parámetros según los safetensors del repositorio base.

La contribución de este repositorio no es el modelo en sí, sino el conjunto de cuantizaciones GGUF planificadas mediante un método empírico y consciente de las activaciones. Paretrix combina análisis tipo Pareto con una matriz de mediciones por clase de tensor: cada rung (escalón de cuantización) se planifica para que no exista un mejor compromiso disponible entre las opciones medidas. El repositorio incluye, además, un draft de decodificación especulativa (DSpark Lite) entrenado sobre las propias respuestas del modelo, lo que permite acelerar la inferencia en llama.cpp.

El resultado es un paquete de 20,1 GB con múltiples variantes que van desde 1.594 MiB (Fidelity-48pc) hasta 738 MiB (Femto-21pc), todas con métricas de perplejidad, divergencia KL y top-p reportadas frente a las cuantizaciones estándar de llama.cpp. Es relevante para quienes necesitan ejecutar un modelo omni multimodal en hardware de consumo, con control fino del compromiso calidad/tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-Omni-2B; tags indican "liquid", "hybrid", "omni") |
| Parámetros totales | 1.728.801.600 (según safetensors del repo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (el draft DSpark opera sobre 32.768 tokens) |
| Tipos de cuantización | Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx (stock) y rungs Paretrix: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl, da, el, fi, he, nl, sv, tr (23 idiomas) |
| Licencia | lfm1.0 (other) |
| Formato de pesos | GGUF (con custom_code para transformers) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base LFM3-Omni-2B más allá de las etiquetas del repositorio, que indican "liquid", "hybrid" y "omni". El pipeline es "any-to-any", lo que implica entrada y salida multimodal (texto, audio, visión). El tamaño de 1.728.801.600 parámetros corresponde al modelo base en safetensors; el repositorio redistribuye únicamente pesos GGUF cuantizados.

El trabajo técnico destacable de este repositorio es el proceso de cuantización Paretrix. Según la model card, alrededor de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure) cada clase de tensor se mueve individualmente a cada tipo de cuantización y se mide contra los logits BF16; después, un problema de mochila exacto (knapsack) planifica cada rung a partir de esas celdas, y un duelo en el régimen de veredicto (contexto 4096×8) decide si el plan reemplaza al campeón. Además, se incluye un draft de decodificación especulativa "DSpark Lite" entrenado a partir del draft Lite de LFM3-1.7B, sobre las respuestas del propio modelo a prompts de texto, con un readout sobre los 32.768 tokens que más escribe.

## Capacidades

- Generación de texto y conversación multi-turno.
- Procesamiento de audio: el tag "speech-to-speech" y "audio" indican entrada y salida de voz.
- Procesamiento de visión: el tag "vision" y el pipeline "any-to-any" lo confirman.
- Capacidades omni: combinación de texto, audio e imagen en el mismo modelo.
- Decodificación especulativa mediante draft DSpark Lite (aceleración medida de ×1,65 a ×1,81 sobre Compact-33pc).
- Soporte multilingüe en 23 idiomas, incluido español.
- Orientado a despliegue en el borde (edge) por su tamaño compacto.
- Compatible con llama.cpp y con la librería transformers (custom_code).
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de voz en el borde: el modelo puede gestionar conversaciones habla-a-habla en dispositivos con recursos limitados gracias a sus variantes de 738-1.114 MiB, adecuadas para hardware de consumo.
- Transcripción y respuesta oral en atención al cliente: con soporte de audio de entrada y salida, puede integrarse en centralitas para respuestas habladas multilingües en los 23 idiomas soportados.
- Descripción de imágenes en aplicaciones de accesibilidad: la capacidad de visión permite generar descripciones textuales de imágenes capturadas por la cámara del dispositivo.
- Asistente multimodal en robótica de bajo consumo: el tamaño compacto y las cuantizaciones pequeñas permiten ejecutarlo en placas con GPU integrada o NPU, procesando comandos de voz y visión en tiempo real.
- Traducción multimodal: combinando audio y texto, puede traducir conversaciones habladas entre los idiomas soportados, con la ventaja de un único modelo para todas las direcciones.
- Prototipado rápido de aplicaciones any-to-any: con llama.cpp y el draft DSpark, un desarrollador puede montar un servidor local con throughput de 218-239 t/s (según la medición reportada) para validar ideas sin infraestructura cloud.
- Evaluación de cuantizaciones en investigación: el repositorio sirve como caso de estudio de cuantización consciente de activaciones, con métricas de PPL, KLD y top-p por rung que permiten comparar metodologías.

## Benchmarks y rendimiento

La model card reporta métricas de cuantización (perplejidad, divergencia KL, RMS Δp y top-p) medidas contra los logits BF16 del modelo base, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). Se presentan a continuación:

| Modelo | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 1761 | 12,8832 | +0,0242 | 0,0011 | 0,85% | 98,2% |
| Fidelity-48pc | 1594 | 12,8958 | +0,0368 | 0,0016 | 1,02% | 98,0% |
| Precision-42pc | 1397 | 12,8698 | +0,0108 | 0,0030 | 1,45% | 97,1% |
| Q6_K-imx (stock) | 1362 | 12,8545 | −0,0045 | 0,0035 | 1,55% | 96,9% |
| Quality-36pc | 1210 | 12,8885 | +0,0295 | 0,0073 | 2,23% | 95,7% |
| Q5_K_M-imx (stock) | 1200 | 12,8725 | +0,0135 | 0,0086 | 2,40% | 95,1% |
| Compact-33pc | 1114 | 12,9163 | +0,0573 | 0,0136 | 3,09% | 93,8% |
| Mini-30pc | 1021 | 13,1005 | +0,2416 | 0,0222 | 3,99% | 92,0% |
| IQ4_XS-imx (stock) | 957 | 13,1991 | +0,3402 | 0,0413 | 5,46% | 90,1% |
| Nano-27pc | 927 | 13,2491 | +0,3902 | 0,0390 | 5,33% | 89,4% |
| Pico-24pc | 833 | 13,3307 | +0,4717 | 0,0704 | 7,10% | 86,7% |
| IQ3_M-imx (stock) | 829 | 13,2256 | +0,3667 | 0,1004 | 8,40% | 84,5% |
| Femto-21pc | 738 | 13,5855 | +0,7265 | 0,1442 | 10,03% | 81,3% |

Aceleración con draft DSpark Lite sobre Compact-33pc (RTX 4060 8 GB, contexto 16.000 tokens, `--spec-draft-n-max 5`):

| Draft | Módulo | KV q8_0 | KV q5_1 |
|---|---:|---:|---:|
| dspark-lite32K-Paretrix-Balanced | 142 MiB | 239,1 t/s · ×1,65 | 218,1 t/s · ×1,81 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 738 MiB (Femto-21pc) y 1.594 MiB (Fidelity-48pc) solo de pesos; añadir KV cache según contexto (el draft DSpark reporta KV q8_0 y q5_1, lo que sugiere cuantización de la caché).
- GPU recomendadas: RTX 4060 8 GB es la referencia medida en la model card; cualquier GPU con 4-8 GB de VRAM es suficiente para las variantes pequeñas.
- Cabe en GPU de consumo: sí, todas las variantes caben en GPUs de 8 GB o menos; las variantes Compact-33pc y menores caben en 4 GB.
- Opciones de despliegue: llama.cpp (llama-server), con soporte de decodificación especulativa mediante `--spec-type draft-dspark`; también transformers con custom_code.
- Latencia y throughput: 239,1 t/s con KV q8_0 y 218,1 t/s con KV q5_1 sobre Compact-33pc en RTX 4060 8 GB (build b13024, contexto 16.384, media de dos barridos).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-Omni-2B-Paretrix-GGUF (este) | 1,73 B | no disponible | lfm1.0 | GGUF | Cuantizaciones Paretrix + draft DSpark |
| LiquidAI/LFM3-Omni-2B (base) | 1,73 B | no disponible | lfm1.0 | safetensors | Modelo original, sin cuantizar |
| Qwen2.5-Omni-3B | ~3 B | no disponible | Apache 2.0 (según versión) | safetensors, GGUF | Omni multimodal, mayor tamaño |
| MiniCPM-o 2.6 | ~8 B | no disponible | no disponible | safetensors, GGUF | Omni multimodal, mucho mayor |

La comparación con alternativas omni de otros fabricantes es aproximada: no se dispone de datos de benchmarks de tareas para este modelo que permitan una comparación de rendimiento rigurosa. La ventaja principal de este repositorio es su tamaño reducido y la disponibilidad de cuantizaciones con métricas de fidelidad explícitas.

## Limitaciones y advertencias

- Licencia lfm1.0: es una licencia "other" que puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE del modelo base antes de desplegar en producción.
- Alucinación: no se han publicado evaluaciones de tasa de alucinación en la información disponible.
- Sesgos: no se han documentado sesgos conocidos en la información proporcionada.
- Contexto: la longitud de contexto del modelo base no se especifica; el draft DSpark está entrenado sobre 32.768 tokens, lo que sugiere un contexto efectivo de al menos esa magnitud, pero no se confirma.
- Las métricas de PPL y KLD se midieron en un régimen de veredicto concreto (contexto 4096×8) y pueden no extrapolarse a otros contextos o tareas.
- El draft DSpark Lite se midió solo en prompts de texto; su comportamiento en audio o visión no está documentado.
- Las cuantizaciones agresivas (Femto-21pc, Pico-24pc) muestran degradación notable (ΔPPL +0,47 a +0,73, KLD 0,07-0,14) y no son recomendables para tareas sensibles a la fidelidad.
- El repositorio tiene 0 likes y fue creado en noviembre de 2026; es un artefacto de un autor individual, no del fabricante original, por lo que la reproducibilidad y el soporte no están garantizados por Liquid AI.
- El tag "custom_code" implica que la carga en transformers requiere código personalizado; la compatibilidad con versiones futuras de la librería no está asegurada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/LFM3-Omni-2B-Paretrix-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Suite de cuantización Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Script generador del draft DSpark: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite (referenciado como `16_dspark-generator.py`)
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Benchmarks de la suite Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#-benchmarks
- Resumen de dominaciones Pareto: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#summary--strict-pareto-dominations
