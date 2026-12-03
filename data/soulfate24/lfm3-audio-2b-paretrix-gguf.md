# Soulfate24/LFM3-Audio-2B-Paretrix-GGUF

## Resumen

LFM3-Audio-2B-Paretrix-GGUF es una colección de cuantizaciones GGUF del modelo LiquidAI/LFM3-Audio-2B, publicada por el usuario Soulfate24 bajo el paraguas de su suite Paretrix. El modelo base, desarrollado por Liquid AI, es un modelo any-to-any orientado a audio y conversación en el edge, con aproximadamente 1.730 millones de parámetros (1.728.801.600 según safetensors) y soporte declarado para 18 idiomas, incluido el castellano.

La relevancia de esta publicación no reside en un modelo nuevo, sino en la metodología de cuantización: Paretrix es una suite empírica y activation-aware que, en lugar de aplicar una familia de bitwidth uniforme, mueve cada clase de tensor de forma aislada, mide su efecto frente a los logits en BF16 y resuelve un problema de mochila exacto para planificar cada escalón de cuantización. El resultado son variantes con nombres propios (Fidelity-48pc, Precision-42pc, Quality-36pc, Mini-30pc, etc.) que buscan dominar en la frontera de Pareto a las cuantizaciones estándar de llama.cpp (Q8_0, Q6_K, Q5_K_M, IQ4_XS, IQ3_M).

El repo ocupa 9,6 GB e incluye múltiples niveles de compresión, desde 1.594 MiB hasta 738 MiB, con métricas de perplejidad, KLD, RMS Δp y top-p reportadas por el autor. Es, por tanto, un artefacto práctico para desplegar un modelo de audio conversacional en hardware limitado, siempre que se acepten las condiciones de la licencia LFM 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base LiquidAI/LFM3-Audio-2B; la model card de la cuantización no detalla la arquitectura interna) |
| Parametros totales | 1.728.801.600 (~1,73 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la suite Paretrix menciona un "verdict regime" de 4096×8, pero no se explicita como contexto del modelo) |
| Tipos de cuantizacion | GGUF con escalones propietarios Paretrix: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc; además de referencia stock Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx |
| Idiomas soportados | en, ar, da, de, el, fi, fr, he, it, ja, ko, nl, pl, pt, es, sv, tr, zh (18 idiomas) |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | GGUF (librería declarada: transformers; tags: gguf, llama.cpp) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base LiquidAI/LFM3-Audio-2B: no se especifica si es un transformer denso, un híbrido SSM/attention ni la composición de su entrenamiento. Los tags del repo indican las categorías "liquid", "lfm3", "audio", "speech", "edge", "conversational", "multilingual" y "any-to-any", lo que sitúa el modelo en la familia Liquid Foundation Models orientada a entrada y salida multimodal de audio y texto, optimizada para despliegue en el edge.

Lo que sí está documentado es el proceso de cuantización. Paretrix parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure), mueve cada clase de tensor de forma aislada a cada tipo y mide el resultado contra los logits en BF16. Con esas celdas de medida, un algoritmo de mochila exacto planifica cada escalón, y un duelo en el régimen de veredicto (contexto 4096×8, build 12420 de llama.cpp) decide si el plan sustituye al campeón previo. El autor reporta 25 dominaciones estrictas en la frontera de Pareto y una herencia de medidas entre modelos de la misma familia. No se documentan datos de entrenamiento, número de tokens ni fases de RLHF/DPO.

## Capacidades

- Procesamiento any-to-any: el pipeline declarado es any-to-any, con foco en audio y habla además de texto.
- Conversación multimodal: los tags "conversational" y "speech" apuntan a diálogo con entrada y salida de voz.
- Multilingüismo: 18 idiomas declarados, incluidos castellano, inglés, alemán, francés, italiano, portugués, árabe, chino, japonés y coreano, entre otros.
- Orientación a edge: el modelo base está pensado para despliegue en dispositivos con recursos limitados, y las cuantizaciones reducen el peso hasta 738 MiB.
- Compatibilidad con llama.cpp: los pesos GGUF son ejecutables en el ecosistema llama.cpp, lo que habilita integración en herramientas derivadas.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere uso en infraestructura de inferencia tipo endpoint.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, modo thinking ni visión.

## Casos de uso

- Asistentes de voz en dispositivo: con variantes como Mini-30pc (1.021 MiB) o Nano-27pc (927 MiB), el modelo puede ejecutarse en hardware de gama baja para diálogo hablado sin depender de la nube, aprovechando su orientación edge.
- Transcripción y respuesta conversacional multilingüe: al cubrir 18 idiomas, sirve para atención al usuario en centros de contacto que operan en varios mercados, con una sola instancia cuantizada.
- Interfaces de voz para aplicaciones móviles: la variante Femto-21pc (738 MiB) permite empaquetar el modelo en apps con presupuesto de memoria muy ajustado, a costa de un aumento de perplejidad de +1,0958 respecto a BF16.
- Prototipado rápido de pipelines de audio: la disponibilidad de ocho escalones de compresión permite al desarrollador elegir el punto de la frontera de Pareto que mejor equilibra calidad y latencia para su caso concreto.
- Evaluación comparativa de cuantizaciones: investigadores pueden usar las métricas publicadas (PPL, KLD, RMS Δp, top-p) para estudiar el impacto de la cuantización selectiva por clase de tensor frente a esquemas uniformes.
- Despliegue en entornos con GPU de consumo: las variantes de 1,0-1,6 GiB caben en GPUs con 4-8 GB de VRAM, habilitando inferencia local de un modelo conversacional de audio.
- Integración en herramientas llama.cpp: al ser GGUF, puede cargarse en frontends compatibles para pruebas de concepto de asistentes de voz sin infraestructura dedicada.

## Benchmarks y rendimiento

Los datos publicados por el autor son métricas de cuantización (perplejidad y divergencias frente a BF16), no benchmarks de tareas. Se reproducen a continuación:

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

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, WER de ASR, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~0,8 GB y ~1,8 GB solo para los pesos, según la variante elegida (Femto-21pc 738 MiB hasta Q8_0 1761 MiB). Hay que sumar el espacio para el contexto y el estado de audio, no cuantificado.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cualquier GPU con 4 GB o más de VRAM puede alojar las variantes pequeñas; las variantes de mayor fidelidad requieren al menos 3-4 GB libres.
- GPU de consumo: sí cabe en GPUs de consumo. Las variantes de 738-1.115 MiB son aptas para tarjetas con 4 GB; las de 1,4-1,8 GiB requieren 6-8 GB para operar con holgura junto al contexto.
- Opciones de despliegue: llama.cpp (build 12420 usado en la evaluación del autor), y por extensión frontends compatibles con GGUF. El repo declara también la librería transformers y el tag "endpoints_compatible", aunque la ejecución nativa es vía llama.cpp.
- Latencia y throughput: no disponibles. El autor no publica medidas de velocidad, solo calidad de cuantización.

## Comparativa con modelos similares

La información disponible solo permite comparar contra las cuantizaciones stock de llama.cpp del mismo modelo base, que es precisamente lo que hace la tabla de benchmarks. No se proporcionan datos de otros modelos de audio comparables (por ejemplo, modelos de la misma categoría any-to-any o speech-to-speech) que permitan una comparativa entre familias.

| Alternativa | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LiquidAI/LFM3-Audio-2B (BF16 original) | ~1,73 B | No disponible | lfm1.0 | Hugging Face |
| Q8_0 stock (misma familia) | ~1,73 B | No disponible | lfm1.0 | GGUF |
| IQ4_XS-imx stock (misma familia) | ~1,73 B | No disponible | lfm1.0 | GGUF |
| Modelos de audio de otros fabricantes | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; al ser un modelo multilingüe de audio, es esperable un rendimiento desigual entre los 18 idiomas declarados, sin datos que lo cuantifiquen.
- Riesgo de alucinación: no evaluado en la información disponible; las métricas publicadas son de perplejidad y divergencia de logits, no de fidelidad factual.
- Las variantes más agresivas pierden calidad de forma medible: Femto-21pc acumula ΔPPL de +1,0958 y KLD de 0,1082, frente a +0,0080 y 0,0009 de Q8_0. Para producción sensible a calidad, conviene quedarse en Precision-42pc o superior.
- La licencia lfm1.0 es "other" y no se detallan en la información disponible las restricciones concretas para uso comercial; debe consultarse el archivo LICENSE del repo antes de desplegar.
- No se especifica la longitud de contexto del modelo base, lo que impide planificar despliegues con conversaciones largas sin verificación adicional.
- El repo es una cuantización de terceros (Soulfate24), no una publicación oficial de Liquid AI; la reproducibilidad de las métricas depende del build 12420 de llama.cpp y del régimen de veredicto declarado (contexto 4096×8).
- El modelo tiene 0 likes y unas 1.601 descargas en el momento de la ficha, lo que indica adopción limitada y poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/LFM3-Audio-2B-Paretrix-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Suite de cuantización Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentación de benchmarks de Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#-benchmarks
- Resumen de dominaciones Pareto: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#summary--strict-pareto-dominations
