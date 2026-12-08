# Soulfate24/LFM3-Audio-2B-DSpark-Paretrix-GGUF

## Resumen

LFM3-Audio-2B-DSpark-Paretrix-GGUF es una distribución de cuantizaciones GGUF del modelo multimodal LiquidAI/LFM3-Audio-2B, publicada por el usuario Soulfate24 bajo el paraguas de su suite Paretrix. No se trata de un modelo nuevo, sino de una reempaquetadura optimizada del modelo base de Liquid AI, orientada a inferencia en hardware de gama media y a despliegue con llama.cpp. El modelo base es un any-to-any (texto y audio) de aproximadamente 1.730 millones de parámetros, perteneciente a la familia LFM3 de Liquid AI, diseñada para entornos edge y conversacionales multilingües.

La aportación principal de esta ficha es la metodología de cuantización Paretrix: en lugar de aplicar un único ancho de bits a toda la red, mide la respuesta de cada clase de tensor a cada tipo de cuantización y planifica cada nivel mediante un problema de mochila exacto, seleccionando solo los planes que dominan estrictamente a los campeones previos. El repositorio incluye además un draft de decodificación especulativa DSpark (Lite, 32K) entrenado a partir del draft de LFM3-1.7B, lo que permite acelerar la generación en llama.cpp.

El resultado es un conjunto de niveles de cuantización que van desde 1.594 MiB (Fidelity-48pc) hasta 738 MiB (Femto-21pc), con métricas de perplejidad, divergencia KL y RMS Δp publicadas para cada uno. Es relevante ahora porque demuestra que es posible reducir el peso de un modelo de audio de 2B hasta un 58% del tamaño original manteniendo una divergencia KL de 0,0014, lo que facilita su despliegue en GPUs de consumo y dispositivos con memoria limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-Audio-2B; familia LFM3 de Liquid AI) |
| Parámetros totales | 1.728.801.600 (dato real de safetensors) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el draft DSpark opera sobre 32.768 tokens) |
| Tipos de cuantización | GGUF: Q8_0, Fidelity-48pc, Precision-42pc, Q6_K-imx, Quality-36pc, Q5_K_M-imx, Compact-33pc, Mini-30pc, IQ4_XS-imx, Nano-27pc, Pico-24pc, IQ3_M-imx, Femto-21pc |
| Idiomas soportados | en, ar, da, de, el, fi, fr, he, it, ja, ko, nl, pl, pt, es, sv, tr, zh (18 idiomas) |
| Licencia | lfm1.0 (other) |
| Formato de pesos | GGUF (con soporte de llama.cpp); el modelo base en safetensors |
| Pipeline | any-to-any (texto y audio) |
| Tamaño del repositorio | 10,2 GB |
| Draft especulativo | DSpark Lite 32K, 142 MiB |

## Arquitectura y entrenamiento

La arquitectura del modelo base no se detalla en la información disponible; se sabe que pertenece a la familia LFM3 de Liquid AI, orientada a modelos conversacionales y edge, y que el pipeline es any-to-any, lo que implica entrada y salida tanto de texto como de audio. El dato de parámetros totales (1.728.801.600) procede de los safetensors del modelo base, no de la model card de esta distribución.

El trabajo de esta ficha se centra en la cuantización. La suite Paretrix parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure) y, para cada clase de tensor, la mueve de forma aislada a cada tipo de cuantización, midiendo el efecto contra los logits en BF16. Con esas celdas, un algoritmo de mochila exacto planifica cada nivel, y un duelo en el régimen de veredicto (contexto 4096×8) decide si el plan sustituye al campeón. Además, el repositorio incluye un draft DSpark Lite de 32K entrenado por el script `16_dspark-generator.py` a partir del draft Lite de LFM3-1.7B, sobre las propias respuestas del modelo a prompts de texto, con una lectura sobre los 32.768 tokens que más escribe (`d2t`). El draft se midió en prompts de texto.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredadas del modelo base LFM3-Audio-2B.
- Procesamiento de audio (entrada y salida) al ser un modelo any-to-any, según el pipeline declarado.
- Capacidades multilingües en 18 idiomas: inglés, árabe, danés, alemán, griego, finés, francés, hebreo, italiano, japonés, coreano, neerlandés, polaco, portugués, español, sueco, turco y chino.
- Decodificación especulativa mediante el draft DSpark Lite, que acelera la generación en llama.cpp.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio adicional: no disponible en la información proporcionada (solo se confirma audio por el pipeline any-to-any).

## Casos de uso

- Asistentes de voz en dispositivos edge: el nivel Mini-30pc (1.021 MiB) permite ejecutar un modelo de audio conversacional en GPUs de consumo de 8 GB, como la RTX 4060 empleada en las mediciones, manteniendo una divergencia KL de 0,0187.
- Transcripción y respuesta hablada en atención al cliente: al ser any-to-any, puede recibir audio y devolver texto o audio, integrándose en flujos de soporte multilingüe en los 18 idiomas declarados.
- Despliegue en servidores con llama.cpp: el formato GGUF y la compatibilidad con llama-server permiten servir el modelo sin necesidad de infraestructura de transformers, reduciendo la huella de memoria.
- Aceleración de inferencia en producción: el draft DSpark Lite alcanza 246,1 t/s con KV q8_0 (×1,69) y 239,9 t/s con KV q5_1 (×1,98) frente al modelo solo, medido en una RTX 4060 de 8 GB con `--spec-draft-n-max 5`.
- Investigación en cuantización: los niveles publicados con PPL, KLD y RMS Δp permiten comparar metodologías de cuantización sobre un mismo modelo de audio y reproducir los experimentos con la suite Paretrix.
- Prototipado en entornos con memoria muy limitada: el nivel Femto-21pc (738 MiB) permite cargar el modelo en dispositivos con menos de 1 GB de VRAM, a costa de una divergencia KL de 0,1082.
- Aplicaciones de accesibilidad: conversión de voz a texto y de texto a voz en tiempo real en hardware modesto, aprovechando el pipeline any-to-any y el bajo peso de los niveles compactos.

## Benchmarks y rendimiento

La model card publica métricas de cuantización (perplejidad, divergencia KL, RMS Δp y top-p) para cada nivel, medidas frente al modelo en BF16. No se publican resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Modelo | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 1761 | 11,1795 | +0,0080 | 0,0009 | 0,77% | 98,1% |
| Fidelity-48pc | 1594 | 11,2026 | +0,0310 | 0,0014 | 0,94% | 97,7% |
| Precision-42pc | 1397 | 11,2078 | +0,0362 | 0,0027 | 1,30% | 96,9% |
| Q6_K-imx (stock) | 1362 | 11,2022 | +0,0306 | 0,0031 | 1,39% | 96,7% |
| Quality-36pc | 1210 | 11,2291 | +0,0576 | 0,0061 | 1,98% | 95,9% |
| Q5_K_M-imx (stock) | 1200 | 11,2530 | +0,0815 | 0,0072 | 2,14% | 95,3% |
| Compact-33pc | 1115 | 11,2956 | +0,1240 | 0,0114 | 2,70% | 93,9% |
| Mini-30pc | 1021 | 11,3771 | +0,2055 | 0,0187 | 3,52% | 92,5% |
| IQ4_XS-imx (stock) | 957 | 11,6529 | +0,4813 | 0,0361 | 4,85% | 90,0% |
| Nano-27pc | 927 | 11,5574 | +0,3858 | 0,0324 | 4,73% | 90,1% |
| Pico-24pc | 833 | 11,6893 | +0,5177 | 0,0584 | 6,18% | 86,9% |
| IQ3_M-imx (stock) | 829 | 11,7742 | +0,6026 | 0,0832 | 7,40% | 85,1% |
| Femto-21pc | 738 | 12,2673 | +1,0958 | 0,1082 | 8,66% | 83,4% |

Rendimiento del draft DSpark Lite (medido contra Mini-30pc, draft Paretrix-Balanced, build 13024, prefijo de 16.000 tokens, `--spec-draft-n-max 5`, RTX 4060 8 GB):

| Objetivo | Draft | Módulo | KV q8_0 | KV q5_1 |
|---|---|---:|---:|---:|
| LFM3-Audio-2B Mini-30pc | draft-lite32K | 142 MiB | 246,1 t/s · ×1,69 | 239,9 t/s · ×1,98 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 738 MiB (Femto-21pc) y 1.594 MiB (Fidelity-48pc) solo para los pesos; hay que sumar la caché KV y el overhead de llama.cpp.
- GPU recomendadas: RTX 4060 8 GB es suficiente para los niveles Mini-30pc y superiores, según las mediciones del autor; GPUs de gama alta (A100, H100) no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, desde GPUs con 2-3 GB de VRAM para los niveles más pequeños hasta 8 GB para los niveles de mayor fidelidad.
- Opciones de despliegue: llama.cpp (llama-server) es el motor principal; el formato GGUF también es compatible con otros frontends basados en llama.cpp. vLLM, TGI y Ollama no se mencionan en la información disponible.
- Latencia y throughput: con el draft DSpark Lite y KV q8_0 se alcanzan 246,1 t/s (×1,69 frente al modelo solo) en una RTX 4060 8 GB; con KV q5_1, 239,9 t/s (×1,98). El throughput sin draft no se publica.
- Comando de despliegue documentado: `llama-server -m model-Paretrix-Mini-30pc.gguf -md draft-lite32K/dspark-lite32K-Paretrix-Balanced.gguf --spec-type draft-dspark --spec-draft-n-max 5`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas para comparar con otros modelos de la misma categoría. La comparación más directa es con las cuantizaciones estándar del mismo modelo base, incluidas en la propia tabla de la model card:

| Nivel | Tipo | MiB | KLD | RMS Δp | Relación con el stock |
|---|---|---:|---:|---:|---|
| Fidelity-48pc | Paretrix | 1594 | 0,0014 | 0,94% | Mejor KLD que Q8_0 con 167 MiB menos |
| Precision-42pc | Paretrix | 1397 | 0,0027 | 1,30% | Mejor KLD que Q6_K-imx con 35 MiB más |
| Quality-36pc | Paretrix | 1210 | 0,0061 | 1,98% | Mejor KLD que Q5_K_M-imx con 10 MiB más |
| Mini-30pc | Paretrix | 1021 | 0,0187 | 3,52% | Mejor KLD que IQ4_XS-imx con 64 MiB más |
| Nano-27pc | Paretrix | 927 | 0,0324 | 4,73% | Mejor KLD que IQ4_XS-imx con 30 MiB menos |
| Pico-24pc | Paretrix | 833 | 0,0584 | 6,18% | Mejor KLD que IQ3_M-imx con 4 MiB más |

Comparativa con otros modelos de audio de 2B (Qwen2-Audio, Whisper, etc.): no disponible en la información proporcionada.

## Limitaciones y advertencias

- La licencia lfm1.0 (other) impone restricciones que deben revisarse antes de uso comercial; no se detallan en la información disponible.
- Los niveles de cuantización agresivos (Femto-21pc, Pico-24pc) presentan una divergencia KL elevada (0,1082 y 0,0584) y una caída de top-p hasta el 83,4% y 86,9%, lo que puede degradar la calidad en tareas sensibles.
- El draft DSpark Lite se entrenó y midió únicamente sobre prompts de texto; su rendimiento en audio no está documentado.
- Las mediciones de velocidad se realizaron en una sola GPU (RTX 4060 8 GB) y con un build específico de llama.cpp (13024, con PR #31372); los resultados pueden variar en otro hardware o versión.
- No se publican evaluaciones de sesgos, alucinación ni robustez del modelo base en esta ficha.
- El modelo base es un any-to-any de audio, pero las capacidades de tool calling, agentes y razonamiento multi-paso no están documentadas.
- El repositorio tiene 0 likes y 1.936 descargas, lo que indica una validación comunitaria limitada.
- La fecha de creación (2026-11-29) y actualización (2026-12-08) son posteriores a la fecha actual de referencia; conviene verificar la vigencia de los datos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/LFM3-Audio-2B-DSpark-Paretrix-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Suite de cuantización Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Script del generador DSpark: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite (referencia a `16_dspark-generator.py`)
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia LFM1.0: https://huggingface.co/Soulfate24/LFM3-Audio-2B-DSpark-Paretrix-GGUF/blob/main/LICENSE
