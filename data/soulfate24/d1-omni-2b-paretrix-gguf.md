# Soulfate24/d1-Omni-2B-Paretrix-GGUF

## Resumen

d1-Omni-2B-Paretrix-GGUF es una colección de cuantizaciones GGUF del modelo multimodal LiquidAI/d1-Omni-2B, publicada por el usuario Soulfate24 bajo el paraguas de su suite de cuantización empírica Paretrix. El modelo base es un transformer híbrido (etiquetas "liquid" y "lfm3") de 1.728.801.600 parámetros orientado a la toma de decisiones tipadas, clasificación, extracción y calibración, con entradas de visión y audio. Esta publicación no entrena un modelo nuevo: redistribuye el original en múltiples niveles de compresión con el objetivo de preservar fidelidad respecto al BF16 de referencia.

La relevancia de esta ficha está en el enfoque de cuantización. En lugar de aplicar una familia de bitwidth uniforme a toda la red, Paretrix mide la respuesta de cada clase de tensor a cada tipo de cuantización y planifica cada nivel mediante una mochila exacta, de modo que el presupuesto de bits se gasta donde mayor retorno ofrece. El resultado son 13 variantes que van desde 1761 MiB (Q8_0) hasta 738 MiB (Femto-21pc), todas evaluadas contra el BF16 en un conjunto de pruebas propio (JevBench, typed-decisions, JevOCRBench) con métricas de acuerdo de respuestas, KL de opciones, Brier y AUROC.

El modelo está pensado para despliegue en el borde (edge): el autor reporta latencias p50 de entre 44 y 51 ms en una RTX 4060 de 8 GB para una petición de JevBench con una pregunta y dos slots. La ventana de contexto declarada es de 128.000 tokens y el proyector omni (visión y audio) se cuantiza junto con el resto del modelo. La licencia es lfm1.0 ("other"), lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (etiquetas "liquid" y "lfm3"), multimodal con proyector omni de visión y audio |
| Parametros totales | 1.728.801.600 (1,73 B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K-imx, IQ4_XS-imx, IQ3_M-imx (stock) y Paretrix: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc; BF16 de referencia (3306 MiB) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | GGUF (llama.cpp, gguf-py); repo también etiquetado con transformers y custom_code |

## Arquitectura y entrenamiento

El modelo base LiquidAI/d1-Omni-2B emplea una arquitectura transformer híbrida identificada en las etiquetas como "liquid" y "lfm3", con un proyector omni que procesa entradas de visión y audio y las proyecta al espacio del modelo de lenguaje. La tarea declarada es la de "decision model": clasificación, extracción, calibración y decisiones tipadas ("typed decisions", "system-one"), más que generación libre de texto. El contexto declarado es de 128.000 tokens y el autor indica que el prompt completo se lee en un solo batch, con `-b` y `-ub` al menos del tamaño de sus tokens.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La innovación técnica documentada en esta publicación no está en el entrenamiento, sino en la cuantización: Paretrix parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx, Q4_K-pure), mueve cada clase de tensor de forma aislada a cada tipo y mide el resultado contra los logits del BF16; a partir de esas celdas una mochila exacta planifica cada nivel y un duelo en el régimen de veredicto (contexto 4096, ocho veces) decide si el plan sustituye al campeón. El proyector omni (visión y audio) se cuantiza como Paretrix-Balanced, pasando de 582 a 351 MiB.

## Capacidades

- Decisiones tipadas ("typed decisions") y clasificación con calibración de opciones, evaluadas en JevBench con 231 decisiones tipadas.
- Extracción de información estructurada a partir de texto, con métricas de acuerdo y KL de distribuciones de opciones.
- Procesamiento multimodal de visión: JevOCRBench evalúa 300 filas con preguntas sí/no sobre imagen.
- Procesamiento de audio: el proyector omni incluye codificador de audio, aunque el autor advierte que el codificador de audio se cuantiza junto con el de visión y no está medido por la suite.
- Capacidades conversacionales multi-turno (etiqueta "conversational") con ventana de contexto de 128.000 tokens.
- Soporte multilingüe en 16 idiomas: inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita, tailandés, indonesio, hindi, ruso y polaco.
- Compatibilidad con llama.cpp y con el ecosistema GGUF; el repo se marca como "endpoints_compatible".
- No se documenta soporte explícito de tool calling ni de razonamiento multi-paso en la información disponible.

## Casos de uso

- Clasificación y enrutamiento de tickets en atención al cliente: el modelo emite decisiones tipadas calibradas (con distribución de opciones y KL controlado), lo que permite umbralizar la confianza y derivar a un humano cuando la certeza es baja; los niveles Pico-24pc o Femto-21pc caben en GPUs de consumo para este flujo.
- Extracción de campos en documentos con OCR: JevOCRBench mide preguntas sí/no sobre imagen con 300 filas, y el nivel Nano-27pc obtiene 56,7 % de acierto y AUROC 0,758 con solo 927 MiB, adecuado para pipelines de digitalización en el borde.
- Moderación y triaje de contenido con audio: el proyector omni acepta audio y el modelo puede clasificar segmentos; conviene validar el codificador de audio por separado, ya que la suite no lo mide.
- Asistentes de voz en dispositivos con poca VRAM: con 738-1021 MiB (Femto-21pc a Mini-30pc) y latencias p50 de 45-46 ms en RTX 4060 8 GB, es viable en portátiles y mini-PC con GPU integrada de gama media.
- Calibración de decisiones en sistemas de scoring: las métricas Brier y AUROC reportadas por nivel permiten elegir el punto de la curva fidelidad/tamaño que mantenga la calibración exigida por el dominio (por ejemplo, Brier dentro de 0,005 para el nivel "authentic").
- Despliegue en producción con llama.cpp: los ficheros GGUF se cargan directamente en llama.cpp (build 12420 citado por el autor) y en servidores compatibles con la API de OpenAI, lo que facilita integrarlos en servicios existentes.
- Evaluación comparativa de cuantizaciones: el conjunto de 13 niveles con métricas de fidelidad sirve como banco de pruebas para decidir el compromiso tamaño/calidad antes de fijar un nivel en producción.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (JevBench: 231 decisiones tipadas; typed-decisions: primeras 1.000 preguntas de cuatro flujos de agente; JevOCRBench: 300 filas, pregunta sí/no sobre visión). "same" = porcentaje de respuestas idénticas al BF16.

| Modelo | MiB | JevBench acc · same | typed acc · same | JevOCRBench acc · AUROC · same | decisive | opt KL | p50 ms |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| BF16 (referencia) | 3306 | 74,9 · ref | 61,1 · ref | 53,0 · 0,762 · ref | — | — | 66 |
| Q8_0 (stock) | 1761 | 74,9 · 99,6 | 61,0 · 99,3 | 52,7 · 0,760 · 99,7 | 100,0 | 0,0003 | 45 |
| Fidelity-48pc | 1591 | 75,3 · 98,7 | 60,8 · 98,2 | 53,3 · 0,758 · 99,7 | 100,0 | 0,0004 | 47 |
| Precision-42pc | 1396 | 75,8 · 98,3 | 60,7 · 98,0 | 52,3 · 0,760 · 99,3 | 100,0 | 0,0005 | 51 |
| Q6_K-imx (stock) | 1362 | 75,3 · 99,6 | 60,6 · 98,3 | 53,0 · 0,759 · 99,3 | 100,0 | 0,0007 | 48 |
| Quality-36pc | 1209 | 74,5 · 97,4 | 60,3 · 96,2 | 52,3 · 0,764 · 98,7 | 100,0 | 0,0026 | 48 |
| Q5_K_M-imx (stock) | 1200 | 76,2 · 96,1 | 61,2 · 96,5 | 53,7 · 0,769 · 98,7 | 100,0 | 0,0023 | 48 |
| Compact-33pc | 1114 | 76,2 · 96,5 | 61,0 · 95,6 | 53,3 · 0,769 · 97,7 | 100,0 | 0,0033 | 47 |
| Mini-30pc | 1021 | 76,6 · 97,0 | 60,8 · 94,1 | 53,7 · 0,759 · 98,0 | 99,9 | 0,0073 | 45 |
| IQ4_XS-imx (stock) | 957 | 74,5 · 92,6 | 61,9 · 92,2 | 52,0 · 0,769 · 95,7 | 97,9 | 0,0130 | 44 |
| Nano-27pc | 927 | 75,8 · 95,7 | 61,6 · 93,5 | 56,7 · 0,758 · 94,3 | 99,6 | 0,0112 | 44 |
| Pico-24pc | 833 | 76,6 · 93,9 | 61,1 · 90,4 | 51,0 · 0,757 · 96,7 | 98,7 | 0,0184 | 47 |
| IQ3_M-imx (stock) | 829 | 75,8 · 93,5 | 59,6 · 87,3 | 52,7 · 0,717 · 95,0 | 97,7 | 0,0318 | 48 |
| Femto-21pc | 738 | 75,8 · 93,1 | 60,0 · 89,0 | 55,0 · 0,764 · 94,7 | 97,4 | 0,0305 | 46 |

Criterios de fidelidad declarados por el autor: el nivel "authentic" (dos estrellas) conserva el 98,5 % de las respuestas del BF16 y el 99,5 % de las decisivas, con KL medio de opciones ≤ 0,003 (p95 ≤ 0,015), KLD de dev ≤ 0,015 y Brier y AUROC dentro de 0,005. El nivel "robust" (una estrella) conserva el 97 % de las respuestas y el 99 % de las decisivas, con precisión dentro de 1,5 puntos y Brier dentro de 0,015, AUROC dentro de 0,015, KL de opciones p95 ≤ 0,045 y KLD de dev ≤ 0,05. El autor advierte que en JevOCRBench el BF16 responde al nivel del azar (53,0 % frente a 50 %, AUROC 0,762), por lo que ese conjunto no otorga estrellas.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks estándar de razonamiento en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 738 MiB (Femto-21pc) y 1761 MiB (Q8_0) solo para pesos; el BF16 de referencia ocupa 3306 MiB. Hay que sumar el espacio para la caché KV, que con 128.000 tokens de contexto puede ser considerable y no está cuantificado en la información disponible.
- GPU recomendadas: RTX 4060 8 GB es la referencia medida por el autor (p50 de 44-51 ms por petición de JevBench con una pregunta y dos slots). Cualquier GPU con al menos 4-8 GB de VRAM puede alojar los niveles pequeños; para el contexto completo de 128.000 tokens se recomienda una GPU de 24 GB o superior (RTX 4090, A100, H100), aunque no se aportan medidas a esa longitud.
- Cabe en GPU de consumo: sí, todos los niveles desde Femto-21pc hasta Q8_0 caben en GPUs de 8 GB, y los niveles de 738-1114 MiB caben incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp (build 12420 citado), gguf-py, servidores compatibles con la API de OpenAI (el repo se marca "endpoints_compatible") y, por las etiquetas, transformers con custom_code para el modelo base.
- Latencia y throughput: p50 de 44-51 ms por petición en RTX 4060 8 GB según el nivel; no se publica throughput agregado ni latencia a contexto largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
| :--- | ---: | ---: | :--- | :--- | :--- |
| d1-Omni-2B-Paretrix-GGUF (esta ficha) | 1,73 B | 128.000 | Decisiones tipadas, visión y audio, 13 niveles GGUF | lfm1.0 | Hugging Face |
| LiquidAI/d1-Omni-2B (base) | 1,73 B | 128.000 | Modelo original en BF16 | lfm1.0 | Hugging Face |
| Cuantizaciones stock del mismo base (Q8_0, Q6_K-imx, IQ4_XS-imx, IQ3_M-imx) | 1,73 B | 128.000 | Cuantización uniforme estándar | lfm1.0 | Incluidas en el repo |

No se dispone de datos de benchmarks de modelos alternativos de otros autores en la información proporcionada, por lo que la comparación se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- El modelo base no es un modelo de propósito general: está orientado a decisiones tipadas, clasificación y extracción; no se documentan capacidades de generación libre extensa ni de razonamiento matemático.
- En JevOCRBench el BF16 responde al nivel del azar (53,0 % frente a 50 %), lo que indica que la tarea de visión sí/no no está resuelta; no debe usarse como validador visual fiable sin una evaluación propia.
- El codificador de audio se cuantiza junto con el de visión y no está medido por la suite de evaluación; su fidelidad tras la cuantización es desconocida.
- Las métricas de fidelidad son autoinformadas por el autor de la cuantización, sobre conjuntos de prueba propios (JevBench, typed-decisions, JevOCRBench) y no sobre benchmarks estándar de la comunidad.
- Riesgo de alucinación: no cuantificado en la información disponible; en tareas de extracción conviene validar el esquema de salida.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia lfm1.0 ("other"): es necesario revisar los términos del fichero LICENSE del repositorio antes de cualquier uso comercial; la licencia del modelo base condiciona también estas cuantizaciones.
- El contexto declarado de 128.000 tokens no está validado con medidas de latencia ni de calidad a esa longitud; el régimen de veredicto de la suite se midió a 4096 tokens.
- La calidad de los niveles más agresivos (Pico-24pc y Femto-21pc) cae en acuerdo con el BF16 hasta el 90-94 % en typed-decisions, lo que puede ser insuficiente en dominios con decisiones críticas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/d1-Omni-2B-Paretrix-GGUF
- Modelo base: https://huggingface.co/LiquidAI/d1-Omni-2B
- Suite de cuantización Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- llama.cpp: https://github.com/ggml-org/llama.cpp
