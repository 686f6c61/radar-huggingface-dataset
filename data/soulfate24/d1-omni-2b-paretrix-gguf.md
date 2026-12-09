# Soulfate24/d1-Omni-2B-Paretrix-GGUF

## Resumen

d1-Omni-2B-Paretrix-GGUF es una familia de cuantizaciones GGUF del modelo LiquidAI/d1-Omni-2B, publicada por el usuario independiente Soulfate24 bajo el marco metodológico Paretrix Quantization Suite. El modelo base es un transformer híbrido de tipo "liquid" (familia LFM3) orientado a edge computing, con capacidades multimodales de audio y visión, y un tamaño real de 1.728.801.600 parámetros (aproximadamente 1,73 mil millones). Su propósito declarado no es la generación abierta de texto, sino la toma de decisiones tipadas, clasificación, extracción y calibración en flujos de agentes, lo que el autor denomina "decision model" y "system-one".

La relevancia de esta publicación reside en la metodología de cuantización: en lugar de aplicar un único ancho de bits uniforme a toda la red, Paretrix mide la respuesta de cada clase de tensor a cada tipo de cuantización contra los logits BF16 de referencia, planifica cada nivel mediante una mochila exacta (knapsack) y decide con un duelo en régimen de veredicto. El resultado son 13 niveles de cuantización que van desde 738 MiB (Femto-21pc) hasta 1.761 MiB (Q8_0 estándar), con ventanas de contexto declaradas de hasta 128.000 tokens y un proyector omni (visión y audio) cuantizado de forma independiente.

El modelo está pensado para despliegue en llama.cpp y entornos de borde, con licencia LFM1.0 (marcada como "other" en Hugging Face), soporte declarado de 16 idiomas y compatibilidad con endpoints. La model card reporta métricas de fidelidad frente al BF16 (JevBench, typed-decisions, JevOCRBench) y latencias medidas en una RTX 4060 de 8 GB, lo que lo sitúa como una opción práctica para inferencia local de modelos de decisión multimodales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido "liquid" (familia LFM3), multimodal audio + visión; etiquetas del autor: liquid, lfm3, hybrid, system-one |
| Parametros totales | 1.728.801.600 (1,73 mil millones, dato real de safetensors) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 128.000 tokens (según model card del autor de la cuantización) |
| Tipos de cuantizacion | 13 niveles Paretrix: Q8_0 stock, Fidelity-48pc, Precision-42pc, Q6_K-imx stock, Quality-36pc, Q5_K_M-imx stock, Compact-33pc, Mini-30pc, IQ4_XS-imx stock, Nano-27pc, Pico-24pc, IQ3_M-imx stock, Femto-21pc; además BF16 de referencia |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (llama.cpp / gguf-py); repo de 18,9 GB; modelo base en transformers |

## Arquitectura y entrenamiento

El modelo base LiquidAI/d1-Omni-2B pertenece a la familia LFM3 de Liquid AI, descrita en las etiquetas como arquitectura "liquid" híbrida y orientada a edge. Incorpora un proyector omni que cubre visión y audio (el autor indica que el proyector se cuantiza junto con el codificador visual y que ocupa 582 MiB en BF16, reducidos a 351 MiB en Paretrix-Balanced). El pipeline declarado es audio-text-to-text, con soporte multimodal de entrada de audio y visión. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; estos datos no están disponibles en la información proporcionada.

La innovación técnica destacable no está en el modelo base sino en el proceso de cuantización Paretrix. Cada nivel se planifica en cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure): se mueve cada clase de tensor de forma aislada a cada tipo de cuantización y se mide contra los logits BF16, una mochila exacta planifica el nivel a partir de esas celdas y un duelo en régimen de veredicto (contexto 4096, build 12420 de llama.cpp) decide si el plan sustituye al campeón. El autor reporta 27 dominaciones estrictas de Pareto entre los niveles medidos. La suite se apoya en llama.cpp y gguf-py, e incluye cuantización con imatrix para los niveles estándar (Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx).

## Capacidades

- Toma de decisiones tipadas ("typed decisions"): el modelo está evaluado específicamente en decisiones con opciones discretas y calibración de probabilidades (JevBench, 231 decisiones tipadas).
- Clasificación y extracción de información, con énfasis en calibración (Brier score, AUROC, KL entre distribuciones de opciones).
- Procesamiento multimodal de audio y texto (pipeline audio-text-to-text), con codificador de audio incluido en el proyector omni.
- Procesamiento de visión: el autor reporta JevOCRBench (preguntas sí/no sobre imágenes, 300 filas), aunque el BF16 rinde a nivel de azar en esa prueba (53,0 % para 50 %, AUROC 0,762).
- Razonamiento de un solo paso ("system-one"): orientado a respuestas rápidas y decisivas, no a cadenas de razonamiento largas.
- Soporte multilingüe declarado en 16 idiomas (en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl).
- Compatibilidad con endpoints y con llama.cpp; etiquetas de tool calling y agentes no aparecen de forma explícita en la información disponible.
- Capacidad de generar respuestas "decisivas" (decisive) con una tasa reportada del 97,4 % al 100 % según el nivel de cuantización.

## Casos de uso

- Clasificación y enrutamiento de tickets en atención al cliente: el modelo puede recibir el texto (o audio transcrito) de una consulta y emitir una decisión tipada entre categorías predefinidas, con probabilidades calibradas que permiten umbrales de confianza; su ventana de 128.000 tokens permite incluir historial de conversación extenso en el mismo prompt.
- Extracción estructurada de datos de documentos y formularios: dado un texto o una imagen, el modelo responde a preguntas de tipo sí/no o de opción múltiple (como en JevOCRBench), adecuado para pipelines de validación documental donde se necesita una salida discreta y calibrada.
- Moderación y verificación de contenido en el borde: con niveles de 738 a 1.021 MiB (Femto-21pc, Pico-24pc, Nano-27pc), puede desplegarse en dispositivos con poca memoria para decidir si un contenido requiere revisión humana, manteniendo más del 97 % de respuestas decisivas según el autor.
- Asistentes de voz locales: al ser un modelo audio-text-to-text con codificador de audio cuantizado, puede integrarse en asistentes embebidos que reciben audio directamente y emiten decisiones o respuestas cortas sin depender de la nube.
- Evaluación de agentes y flujos multi-paso: el autor evalúa el modelo en las primeras 1.000 preguntas de cuatro flujos de agentes, por lo que sirve como componente de decisión (qué herramienta invocar, si continuar o detener) dentro de un orquestador mayor.
- Investigación en cuantización y calibración: la familia Paretrix incluye 13 niveles con métricas de fidelidad frente al BF16 (KL, Brier, AUROC, porcentaje de respuestas idénticas), lo que la convierte en un banco de pruebas para estudiar el impacto de la cuantización en modelos de decisión pequeños.
- Despliegue en GPUs de consumo: el autor mide latencias p50 de 44 a 66 ms por petición de JevBench en una RTX 4060 de 8 GB, lo que habilita prototipos y demos locales de clasificación multimodal en tiempo casi real.

## Benchmarks y rendimiento

Datos reportados por el autor de la cuantización en la model card (JevBench con 231 decisiones tipadas, typed-decisions, JevOCRBench con 300 filas y latencia p50 en RTX 4060 de 8 GB):

| Modelo | MiB | JevBench acc | typed acc | JevOCRBench acc · AUROC | decisive | opt KL | p50 ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 3306 | 74,9 | 61,1 | 53,0 · 0,762 | — | — | 66 |
| Q8_0 (stock) | 1761 | 74,9 | 61,0 | 52,7 · 0,760 | 100,0 | 0,0003 | 45 |
| Fidelity-48pc | 1591 | 75,3 | 60,8 | 53,3 · 0,758 | 100,0 | 0,0004 | 47 |
| Precision-42pc | 1396 | 75,8 | 60,7 | 52,3 · 0,760 | 100,0 | 0,0005 | 51 |
| Q6_K-imx (stock) | 1362 | 75,3 | 60,6 | 53,0 · 0,759 | 100,0 | 0,0007 | 48 |
| Quality-36pc | 1209 | 74,5 | 60,3 | 52,3 · 0,764 | 100,0 | 0,0026 | 48 |
| Q5_K_M-imx (stock) | 1200 | 76,2 | 61,2 | 53,7 · 0,769 | 100,0 | 0,0023 | 48 |
| Compact-33pc | 1114 | 76,2 | 61,0 | 53,3 · 0,769 | 100,0 | 0,0033 | 47 |
| Mini-30pc | 1021 | 76,6 | 60,8 | 53,7 · 0,759 | 99,9 | 0,0073 | 45 |
| IQ4_XS-imx (stock) | 957 | 74,5 | 61,9 | 52,0 · 0,769 | 97,9 | 0,0130 | 44 |
| Nano-27pc | 927 | 75,8 | 61,6 | 56,7 · 0,758 | 99,6 | 0,0112 | 44 |
| Pico-24pc | 833 | 76,6 | 61,1 | 51,0 · 0,757 | 98,7 | 0,0184 | 47 |
| IQ3_M-imx (stock) | 829 | 75,8 | 59,6 | 52,7 · 0,717 | 97,7 | 0,0318 | 48 |
| Femto-21pc | 738 | 75,8 | 60,0 | 55,0 · 0,764 | 97,4 | 0,0305 | 46 |

El autor certifica dos niveles con estrellas: Fidelity-48pc (⭐⭐, 98,5 % de respuestas idénticas al BF16 y 99,5 % de las decisivas, KL medio ≤ 0,003) y Precision-42pc (⭐, 97 % de respuestas idénticas y 99 % de las decisivas, precisión dentro de 1,5 puntos y Brier dentro de 0,015). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 738 MiB (Femto-21pc) y 1.761 MiB (Q8_0) para los pesos cuantizados; el BF16 de referencia ocupa 3.306 MiB.
- GPU recomendadas: RTX 4060 de 8 GB (medida por el autor, con latencias p50 de 44-66 ms), así como cualquier GPU consumer con 4 GB o más de VRAM para los niveles más pequeños; para BF16 se recomienda al menos 6 GB.
- Cabe en GPU consumer: sí, en todas las tarjetas con 4 GB o más de VRAM para los niveles de 738-1.209 MiB; los niveles de 1.396-1.761 MiB requieren 6 GB o más.
- Opciones de despliegue: llama.cpp (build 12420 citado por el autor), gguf-py, y por extensión cualquier runtime compatible con GGUF; la model card no menciona vLLM, Ollama ni TGI de forma explícita, aunque Ollama consume GGUF de llama.cpp.
- Latencia y throughput: p50 de 44-66 ms por petición de JevBench (una pregunta, dos slots) en RTX 4060 de 8 GB; el throughput no se reporta.
- Nota de contexto: el autor indica que el prompt completo se lee en un solo lote, con `-b` y `-ub` al menos del tamaño de sus tokens, para aprovechar la ventana de 128.000 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d1-Omni-2B-Paretrix-GGUF | 1,73 mil millones | 128.000 | Decisiones tipadas multimodales (audio + visión) en GGUF | lfm1.0 | Hugging Face, 3.590 descargas |
| LiquidAI/d1-Omni-2B (base) | 1,73 mil millones | no disponible en esta ficha | Modelo base multimodal audio-text-to-text | lfm1.0 | Hugging Face (modelo original) |
| Q8_0 / Q6_K / IQ4_XS estándar del mismo modelo | 1,73 mil millones | 128.000 | Cuantización uniforme de llama.cpp | lfm1.0 | Incluidos como referencia en el mismo repo |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría (por ejemplo, otros modelos de decisión pequeños multimodales) en la información proporcionada.

## Limitaciones y advertencias

- El modelo base está orientado a decisiones y clasificación, no a generación abierta de texto; su uso como chatbot general no está respaldado por las métricas reportadas.
- En JevOCRBench el BF16 responde a nivel de azar (53,0 % para 50 %), por lo que la capacidad de visión para preguntas sí/no sobre imágenes no está demostrada y no debe asumirse fiable.
- El codificador de audio se cuantiza junto con el visual, pero el autor indica explícitamente que no está medido por la suite de evaluación; su fidelidad tras la cuantización es desconocida.
- Riesgo de alucinación: no se reportan métricas de veracidad factual; en tareas de extracción conviene validar las salidas contra el documento fuente.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Limitaciones de idioma: aunque se declaran 16 idiomas, las evaluaciones reportadas (JevBench, typed-decisions, JevOCRBench) no detallan su composición lingüística, por lo que el rendimiento por idioma es desconocido.
- Licencia LFM1.0 (etiquetada como "other"): es necesario revisar el archivo LICENSE del repositorio antes de un uso comercial; las condiciones concretas no se detallan en la información proporcionada.
- Las métricas de fidelidad (porcentaje de respuestas idénticas, KL, Brier) proceden del propio autor de la cuantización y no de una evaluación independiente; conviene tratarlas como indicativas.
- El repositorio tiene 18,9 GB y solo 1 like, con autoría independiente (Soulfate24), no oficial de Liquid AI; la mantenibilidad a largo plazo no está garantizada.
- La ventana de 128.000 tokens requiere configurar `-b` y `-ub` en llama.cpp al menos al tamaño del prompt, lo que incrementa el consumo de memoria durante la prefill.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/d1-Omni-2B-Paretrix-GGUF
- Modelo base: https://huggingface.co/LiquidAI/d1-Omni-2B
- Paretrix Quantization Suite: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Benchmarks de la suite: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#-benchmarks
- Resumen de dominaciones de Pareto: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#summary--strict-pareto-dominations
- llama.cpp (repositorio): https://github.com/ggml-org/llama.cpp
- Licencia LFM1.0: archivo LICENSE en el repositorio de Hugging Face
