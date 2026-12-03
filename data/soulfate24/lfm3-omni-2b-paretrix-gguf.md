# Soulfate24/LFM3-Omni-2B-Paretrix-GGUF

## Resumen

LFM3-Omni-2B-Paretrix-GGUF es una colección de cuantizaciones GGUF del modelo multimodal LiquidAI/LFM3-Omni-2B, publicada por el usuario Soulfate24 bajo el paraguas de su suite de cuantización Paretrix. El modelo base, desarrollado por Liquid AI, es un modelo "any-to-any" de aproximadamente 1.728 millones de parámetros que procesa y genera texto, audio y visión, con capacidades de speech-to-speech y orientación a despliegue en el edge. Esta versión GGUF permite ejecutar el modelo con llama.cpp en hardware modesto mediante cuantizaciones híbridas planificadas tensor a tensor.

La relevancia de esta ficha reside en que el repositorio no es un modelo nuevo, sino un conjunto de 13 niveles de cuantización (desde Q8_0 de 1761 MiB hasta Femto-21pc de 738 MiB) construidos con una metodología empírica que mide el impacto de cada decisión de cuantización contra los logits en BF16. El resultado es una curva de compromiso tamaño-calidad documentada con métricas de perplejidad (PPL), divergencia KL (KLD) y RMS Δp, lo que permite elegir un nivel concreto según las restricciones de memoria del despliegue.

El modelo cubre 23 idiomas, incluyendo español, y su licencia es lfm1.0 (etiquetada como "other" en Hugging Face), lo que condiciona el uso comercial. Con 4450 descargas en el momento de la consulta, es un artefacto orientado a desarrolladores que necesitan inferencia multimodal local en GPU de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base LiquidAI/LFM3-Omni-2B; tags indican "liquid", "omni", "hybrid-quantization"; no se detalla la arquitectura interna) |
| Parámetros totales | 1.728.801.600 (dato real de safetensors) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el régimen de verificación de Paretrix usa contexto 4096×8, no la ventana del modelo) |
| Tipos de cuantización | 13 niveles GGUF: Q8_0 (stock), Fidelity-48pc, Precision-42pc, Q6_K-imx (stock), Quality-36pc, Q5_K_M-imx (stock), Compact-33pc, Mini-30pc, IQ4_XS-imx (stock), Nano-27pc, Pico-24pc, IQ3_M-imx (stock), Femto-21pc |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl, da, el, fi, he, nl, sv, tr (23 idiomas) |
| Licencia | lfm1.0 (license: other; license_name: lfm1.0) |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base LiquidAI/LFM3-Omni-2B. Los tags del repositorio indican "liquid", "omni", "audio", "vision", "speech-to-speech" y "any-to-any", lo que confirma que se trata de un modelo multimodal que acepta y produce múltiples modalidades. El pipeline declarado es "any-to-any". No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica documentada en este repositorio es la metodología de cuantización Paretrix, no el entrenamiento. Paretrix es una suite de cuantización empírica y "activation-aware" para modelos GGUF: parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure), mueve cada clase de tensor individualmente a cada tipo de cuantización y mide el resultado contra los logits en BF16. A partir de esas mediciones, un problema de mochila exacto (knapsack) planifica cada nivel, y un duelo en el régimen de verificación (contexto 4096×8, build 12420 de llama.cpp) decide si el plan sustituye al campeón. El repositorio declara 25 dominaciones estrictas de Pareto. La cuantización es híbrida: no aplica un único bitwidth a toda la red, sino que asigna presupuesto de bits según el coste medido de cada clase de tensor.

## Capacidades

- Generación y comprensión de texto en 23 idiomas, incluido el español.
- Procesamiento de audio: el tag "speech-to-speech" y la modalidad "omni" indican entrada y salida de voz.
- Procesamiento de visión: el tag "vision" confirma capacidades de imagen.
- Conversación multimodal ("conversational", "any-to-any"): el modelo puede recibir y producir combinaciones de texto, audio e imagen.
- Orientación a edge: el tag "edge" y el tamaño de 1.728 millones de parámetros apuntan a despliegue en dispositivos con recursos limitados.
- Compatibilidad con llama.cpp para inferencia GGUF.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo "thinking" explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de voz locales en el edge: el modelo procesa speech-to-speech con 1.728 millones de parámetros, por lo que puede ejecutarse en un dispositivo con GPU integrada usando los niveles Compact-33pc (1114 MiB) o Mini-30pc (1021 MiB), manteniendo la conversación por voz sin enviar audio a la nube.
- Transcripción y respuesta hablada en atención al cliente: con el nivel Quality-36pc (1210 MiB) y una KLD de 0.0073, se puede desplegar un agente que reciba audio del cliente y responda con voz, con una degradación de calidad medida y acotada frente al modelo en BF16.
- Descripción de imágenes en aplicaciones de accesibilidad: la modalidad de visión permite generar descripciones de texto a partir de imágenes; el nivel Fidelity-48pc (1594 MiB) conserva un RMS Δp del 1.02%, adecuado cuando la fidelidad perceptiva importa más que el tamaño.
- Procesamiento de documentos con audio y texto en pipelines de CI: la compatibilidad con llama.cpp permite integrar el modelo en flujos automatizados que transcriban reuniones y resuman su contenido, eligiendo el nivel de cuantización según la memoria disponible en el runner.
- Prototipado rápido de aplicaciones multimodales: el nivel Femto-21pc (738 MiB) permite cargar el modelo en GPUs de consumo con poca VRAM para validar la lógica de una aplicación antes de pasar a un nivel superior como Precision-42pc (1397 MiB).
- Traducción y conversación multilingüe en 23 idiomas: el modelo cubre español, inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, vietnamita, tailandés, indonesio, hindi, ruso, polaco, danés, griego, finés, hebreo, neerlandés, sueco y turco, lo que lo hace apto para interfaces de voz multilingües en un solo binario GGUF.
- Evaluación comparativa de cuantizaciones: los 13 niveles con métricas PPL, KLD y RMS Δp documentadas permiten a un equipo de MLOps medir el compromiso calidad-memoria de su propio caso de uso antes de fijar un nivel en producción.

## Benchmarks y rendimiento

La model card proporciona métricas de cuantización medidas contra los logits en BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se reproducen a continuación los datos disponibles:

| Modelo | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p | Pareto |
|---|---:|---:|---:|---:|---:|---:|:---|
| Q8_0 (stock) | 1761 | 12.8832 | +0.0242 | 0.0011 | 0.85% | 98.2% | ★ |
| Fidelity-48pc | 1594 | 12.8958 | +0.0368 | 0.0016 | 1.02% | 98.0% | ★ |
| Precision-42pc | 1397 | 12.8698 | +0.0108 | 0.0030 | 1.45% | 97.1% | ★ |
| Q6_K-imx (stock) | 1362 | 12.8545† | −0.0045 | 0.0035 | 1.55% | 96.9% | ★ |
| Quality-36pc | 1210 | 12.8885 | +0.0295 | 0.0073 | 2.23% | 95.7% | ★ |
| Q5_K_M-imx (stock) | 1200 | 12.8725 | +0.0135 | 0.0086 | 2.40% | 95.1% | ★ |
| Compact-33pc | 1114 | 12.9163 | +0.0573 | 0.0136 | 3.09% | 93.8% | ★ |
| Mini-30pc | 1021 | 13.1005 | +0.2416 | 0.0222 | 3.99% | 92.0% | ★ |
| IQ4_XS-imx (stock) | 957 | 13.1991 | +0.3402 | 0.0413 | 5.46% | 90.1% | < Nano-27pc |
| Nano-27pc | 927 | 13.2491 | +0.3902 | 0.0390 | 5.33% | 89.4% | ★ |
| Pico-24pc | 833 | 13.3307 | +0.4717 | 0.0704 | 7.10% | 86.7% | ★ |
| IQ3_M-imx (stock) | 829 | 13.2256 | +0.3667 | 0.1004 | 8.40% | 84.5% | ★ |
| Femto-21pc | 738 | 13.5855 | +0.7265 | 0.1442 | 10.03% | 81.3% | ★ |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 738 MiB (Femto-21pc) y 1761 MiB (Q8_0) solo para los pesos; hay que añadir la memoria del contexto, del tokenizador y de los buffers de audio/visión, no cuantificados en estas cifras.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre puede cargar los niveles más pequeños; una RTX 3060 de 12 GB o superior permite usar Q8_0 con contexto amplio y margen para las modalidades de audio y visión.
- Cabe en GPU de consumo: sí, todos los niveles caben en GPUs de consumo modernas; Femto-21pc (738 MiB) y Pico-24pc (833 MiB) caben incluso en iGPU y en placas con memoria unificada.
- Opciones de despliegue: llama.cpp (build 12420 es el usado para la verificación), y por extensión los frontends que lo integran (Ollama, llama-cpp-python, servidores compatibles con la API de llama.cpp). El repositorio declara "endpoints_compatible".
- Latencia y throughput estimados: no disponibles en la información proporcionada. La verificación se realizó con contexto 4096×8, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Formato |
|---|---:|---|---|---|---|
| LFM3-Omni-2B-Paretrix-GGUF (este) | 1.728 M | No disponible | Texto, audio, visión (any-to-any) | lfm1.0 | GGUF (13 niveles) |
| LiquidAI/LFM3-Omni-2B (base) | 1.728 M | No disponible | Texto, audio, visión (any-to-any) | lfm1.0 | safetensors |
| Alternativas de ~2B multimodales | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos de benchmarks de tareas ni de especificaciones de modelos alternativos comparables, por lo que la comparativa se limita al modelo base y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al ser un modelo entrenado por Liquid AI y redistribuido como cuantización, hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinación: no cuantificado en la información disponible; los niveles de cuantización agresiva (Femto-21pc con KLD 0.1442 y RMS Δp 10.03%) degradan la distribución de salida de forma medible y pueden aumentar la divergencia respecto al modelo en BF16.
- Limitaciones de contexto: la longitud de contexto del modelo no se especifica; el régimen de verificación de Paretrix (4096×8) no debe confundirse con la ventana máxima del modelo.
- Restricciones de licencia: la licencia es lfm1.0, etiquetada como "other"; no se detallan en la información proporcionada los términos exactos para uso comercial, por lo que es obligatorio revisar el archivo LICENSE del repositorio antes de desplegar en producción.
- Caveat de producción: las métricas de calidad publicadas (PPL, KLD, RMS Δp) se midieron contra los logits en BF16 con un build concreto de llama.cpp (12420) y un régimen de contexto fijo; el rendimiento real puede variar con otras versiones de llama.cpp, otros contextos y con las modalidades de audio y visión, que no se evalúan en la tabla.
- El repositorio tiene 0 likes y está publicado por un usuario individual (Soulfate24), no por Liquid AI; la procedencia de las cuantizaciones debe verificarse antes de confiar en ellas para producción.
- El tamaño del repo es de 19.5 GB porque contiene los 13 niveles; descargar el repositorio completo no es necesario si solo se usa un nivel.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/LFM3-Omni-2B-Paretrix-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Suite de cuantización Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Sección de benchmarks de Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#-benchmarks
- Resumen de dominaciones estrictas de Pareto: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#summary--strict-pareto-dominations
