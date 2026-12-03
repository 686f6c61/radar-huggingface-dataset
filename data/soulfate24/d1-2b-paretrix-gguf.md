# Soulfate24/d1-2B-Paretrix-GGUF

## Resumen

d1-2B-Paretrix-GGUF es una colección de cuantizaciones GGUF del modelo LiquidAI/d1-2B, publicada por el usuario Soulfate24 bajo el paraguas de su suite de cuantización empírica Paretrix. El modelo base es un transformer híbrido de 1.728.801.600 parámetros (1,73 mil millones) desarrollado por Liquid AI, orientado a tareas de decisión tipada, clasificación, extracción de información y calibración en el borde (edge), con capacidades multimodales de imagen-texto. Esta versión no entrena ni modifica el modelo: redistribuye pesos cuantizados en formato GGUF para su uso con llama.cpp.

La relevancia de esta ficha reside en el enfoque de cuantización: en lugar de aplicar una familia de bitwidth uniforme a toda la red, Paretrix mueve cada clase de tensor de forma aislada contra los logits BF16 de referencia, mide el impacto y planifica cada escalón mediante una mochila exacta (knapsack) que maximiza la fidelidad bajo un presupuesto de tamaño. El resultado son 14 escalones con nombres propios (Fidelity-48pc, Precision-42pc, Compact-33pc, etc.) que cubren desde 1594 MiB hasta 738 MiB, con métricas de retención de respuestas, KL de opciones y latencia medidas sobre un conjunto de evaluación propio (JevBench, JevOCRBench).

El contexto declarado es de 128.000 tokens, el modelo soporta 16 idiomas (incluido el español) y su licencia es lfm1.0 (licencia propia de Liquid AI, marcada como "other"). El repo ocupa 18,8 GB e incluye el proyector de visión cuantizado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (liquid, familia LFM3); multimodal imagen-texto |
| Parametros totales | 1.728.801.600 (1,73 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx (stock) y escalones Paretrix propietarios: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc; proyector de visión cuantizado como Paretrix-Balanced (361 → 234 MiB) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | lfm1.0 (marcada como "other" en Hugging Face) |
| Formato de pesos | GGUF (repo también etiquetado transformers con custom_code) |

## Arquitectura y entrenamiento

El modelo base LiquidAI/d1-2B pertenece a la familia LFM3 de Liquid AI, descrita en las etiquetas como "liquid" y "hybrid". Se trata de un modelo multimodal de imagen-texto con pipeline image-text-to-text, pensado para decisiones tipadas ("typed-decisions") y calibración, con un modo de operación que el autor denomina "system-one" (respuesta rápida, sin cadena de pensamiento explícita). No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica de esta publicación no está en el modelo base sino en el método de cuantización. Paretrix parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure), mueve cada clase de tensor individualmente a cada tipo disponible y mide la divergencia frente a los logits BF16; con esas celdas resuelve una mochila exacta para planificar cada escalón y decide mediante un duelo en el régimen de veredicto (contexto 4096×8) si el plan sustituye al campeón. El autor afirma 25 dominaciones estrictas de Pareto y que lo medido en un modelo de la familia se hereda en el siguiente. La cuantización se generó con llama.cpp (build 12420) y gguf-py, e incluye una variante con matriz de importancia (imatrix).

## Capacidades

- Generación de texto y razonamiento de decisión: el modelo está diseñado para emitir decisiones tipadas (clasificación, extracción, veredictos) con distribuciones de opciones calibradas.
- Clasificación y extracción de información: tareas de etiquetado y extracción estructurada evaluadas en JevBench (231 decisiones tipadas).
- Visión imagen-texto: responde preguntas sí/no sobre imágenes (JevOCRBench, 300 filas), con proyector de visión cuantizado incluido.
- Calibración de probabilidades: el autor reporta métricas de Brier, AUROC y KL entre distribuciones de opciones, lo que indica que el modelo produce puntuaciones utilizables como probabilidades.
- Multilingüe: 16 idiomas declarados, entre ellos español, inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, vietnamita, tailandés, indonesio, hindi, ruso y polaco.
- Contexto largo: ventana de 128.000 tokens, con lectura del prompt completo en un solo lote si se configuran `-b` y `-ub` al menos a ese tamaño.
- Integración con llama.cpp: pesos GGUF listos para llama.cpp y ecosistema compatible (Ollama, etc.), con etiqueta endpoints_compatible.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni razonamiento multi-paso con agentes; las etiquetas mencionan "agent workflows" solo como parte del conjunto de evaluación (las primeras 1.000 preguntas de cuatro flujos de agente).

## Casos de uso

- Clasificación de documentos en producción: el modelo emite decisiones tipadas con distribuciones calibradas, lo que permite umbralizar por confianza; el escalón Compact-33pc (1116 MiB) retiene el 97,2% de respuestas idénticas al BF16 en decisiones tipadas, adecuado para pipelines de etiquetado a gran escala en CPU o GPU modesta.
- Extracción de campos estructurados: con 128.000 tokens de contexto puede procesar contratos o informes completos y extraer entidades; el escalón Fidelity-48pc (1594 MiB) conserva el 98,2% de respuestas idénticas al BF16, lo que lo hace apto para extracción donde la fidelidad es crítica.
- Verificación visual sí/no en el borde: el proyector de visión cuantizado (234 MiB) y el escalón Mini-30pc (1022 MiB) permiten desplegar inspección de imágenes (por ejemplo, control de calidad o detección de presencia de objetos) en dispositivos con poca VRAM, con AUROC de 0,805 en JevOCRBench.
- Enrutamiento y triaje de tickets: al ser un modelo de decisión "system-one" de 1,73 B, puede clasificar consultas entrantes por categoría y urgencia con latencias de 43-50 ms p50 en una RTX 4060 de 8 GB, integrándose en un servicio de atención al cliente como primera capa.
- Moderación de contenido y veredictos binarios: las métricas de calibración (Brier, AUROC, KL de opciones) permiten usar las probabilidades del modelo como señal de confianza en sistemas de moderación que requieran umbrales auditables.
- Procesamiento multilingüe en el borde: con 16 idiomas y escalones desde 738 MiB (Femto-21pc), puede desplegarse en entornos con recursos limitados para clasificación y extracción en español, inglés, francés, alemán, etc., sin depender de la nube.
- Evaluación de cuantizaciones en investigación: los 14 escalones con métricas de retención, KL y latencia publicadas sirven como banco de pruebas reproducible para estudiar el compromiso tamaño-fidelidad en modelos pequeños multimodales.

## Benchmarks y rendimiento

Los datos publicados por el autor miden fidelidad frente al BF16 de referencia, no rendimiento absoluto en benchmarks estándar (MMLU, HumanEval, GSM8K no aparecen). Se reproducen a continuación las columnas disponibles.

| Modelo | MiB | JevBench acc · same | typed acc · same | JevOCRBench acc · AUROC · same | decisive | opt KL | p50 ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 3306 | 76,6 · ref | 60,1 · ref | 72,3 · 0,788 · ref | — | — | 66 |
| Q8_0 (stock) | 1761 | 76,6 · 99,6 | 60,0 · 98,9 | 73,0 · 0,790 · 99,3 | 100,0 | 0,0002 | 44 |
| Fidelity-48pc | 1594 | 76,6 · 99,6 | 60,9 · 98,2 | 73,0 · 0,790 · 98,7 | 100,0 | 0,0003 | 48 |
| Precision-42pc | 1395 | 76,2 · 99,1 | 61,1 · 97,7 | 72,3 · 0,792 · 96,7 | 100,0 | 0,0006 | 47 |
| Q6_K-imx (stock) | 1362 | 76,6 · 99,1 | 61,2 · 97,0 | 73,3 · 0,793 · 98,3 | 100,0 | 0,0009 | 49 |
| Quality-36pc | 1209 | 77,1 · 99,6 | 60,3 · 96,7 | 72,3 · 0,796 · 96,7 | 100,0 | 0,0017 | 50 |
| Q5_K_M-imx (stock) | 1200 | 77,5 · 97,8 | 60,4 · 96,1 | 72,7 · 0,798 · 97,7 | 99,5 | 0,0022 | 48 |
| Compact-33pc | 1116 | 77,5 · 97,4 | 60,1 · 97,2 | 73,3 · 0,793 · 98,3 | 99,8 | 0,0019 | 46 |
| Mini-30pc | 1022 | 77,9 · 95,7 | 59,5 · 94,0 | 72,3 · 0,805 · 93,3 | 100,0 | 0,0046 | 46 |
| IQ4_XS-imx (stock) | 957 | 77,1 · 93,5 | 61,3 · 90,1 | 71,0 · 0,780 · 92,0 | 98,5 | 0,0099 | 43 |
| Nano-27pc | 927 | 77,9 · 94,4 | 60,3 · 91,2 | 71,0 · 0,785 · 93,3 | 98,0 | 0,0080 | 46 |
| Pico-24pc | 833 | 77,9 · 93,5 | 61,3 · 91,1 | 69,0 · 0,766 · 92,0 | 97,5 | 0,0120 | 46 |
| IQ3_M-imx (stock) | 829 | 77,1 · 93,9 | 60,3 · 85,1 | 67,3 · 0,742 · 85,0 | 96,9 | 0,0265 | 47 |
| Femto-21pc | 738 | 76,6 · 91,8 | 62,5 · 86,4 | 69,0 · 0,760 · 84,7 | 96,0 | 0,0252 | 48 |

Conjuntos: JevBench (231 decisiones tipadas), typed-decisions, primeras 1.000 preguntas de cuatro flujos de agente, y JevOCRBench (300 filas, pregunta visual sí/no). "same" = porcentaje de respuestas idénticas al BF16; "decisive" = porcentaje mínimo de respuestas decisivas conservadas; "opt KL" = máxima KL media entre distribuciones de opciones; "p50" = latencia mediana en RTX 4060 8 GB. El autor define dos niveles de garantía: ⭐⭐ authentic (98,5% de respuestas idénticas, KL medio ≤ 0,003) y ⭐ robust (97% de respuestas, precisión dentro de 1,5 puntos, AUROC dentro de 0,015).

## Requisitos de hardware

- VRAM estimada: entre 738 MiB (Femto-21pc) y 3306 MiB (BF16) solo para pesos; añadir el proyector de visión (234 MiB cuantizado) y el espacio de caché KV para el contexto configurado.
- GPU recomendadas: cualquier GPU consumer con 4-8 GB de VRAM es suficiente para los escalones pequeños; el autor mide latencias en una RTX 4060 de 8 GB. Para contexto completo de 128.000 tokens se requiere más memoria para la caché KV y, previsiblemente, GPU de datacenter (A100, H100) o configuraciones con offload.
- Cabe en GPU consumer: sí, todos los escalones caben en GPUs de 4 GB o más; los escalones de 738-1022 MiB caben incluso en GPUs integradas o en CPU.
- Opciones de despliegue: llama.cpp (build 12420 citado), gguf-py, y por compatibilidad de formato, Ollama y otros frontends GGUF. El repo está etiquetado como endpoints_compatible.
- Latencia y throughput: p50 de 43-50 ms por petición de JevBench (una pregunta, dos slots) en RTX 4060 8 GB para todos los escalones; el BF16 tarda 66 ms. No se publica throughput en tokens por segundo.
- Para aprovechar el contexto completo hay que configurar `-b` y `-ub` al menos al número de tokens del prompt, según indica el autor.

## Comparativa con modelos similares

La información proporcionada no incluye modelos comparables de terceros. La comparación más directa disponible es interna, entre el modelo base y sus propias cuantizaciones.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LiquidAI/d1-2B (BF16) | 1,73 B | 128.000 | lfm1.0 | safetensors | Referencia de calidad; 3306 MiB |
| d1-2B-Paretrix Fidelity-48pc | 1,73 B | 128.000 | lfm1.0 | GGUF | 1594 MiB, 99,6% respuestas idénticas |
| d1-2B-Paretrix Compact-33pc | 1,73 B | 128.000 | lfm1.0 | GGUF | 1116 MiB, 97,4% respuestas idénticas |
| d1-2B-Paretrix Femto-21pc | 1,73 B | 128.000 | lfm1.0 | GGUF | 738 MiB, 91,8% respuestas idénticas |

Comparativa con otros modelos pequeños multimodales (Qwen2-VL-2B, SmolVLM, etc.): no disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia lfm1.0: es una licencia propia de Liquid AI marcada como "other"; antes de uso comercial hay que revisar el archivo LICENSE del repo y los términos de Liquid AI, que pueden imponer restricciones adicionales.
- El modelo está especializado en decisiones tipadas y clasificación; no es un modelo generativo de propósito general y su rendimiento en tareas abiertas de texto puede ser limitado.
- Riesgo de alucinación: no se documenta ninguna evaluación de veracidad en generación libre; las métricas publicadas miden calibración y fidelidad frente al BF16, no corrección factual.
- Las métricas de benchmarks son del autor del repo de cuantización (Soulfate24), no de Liquid AI, y se basan en conjuntos propios (JevBench, JevOCRBench) sin validación externa conocida.
- Los escalones por debajo de Compact-33pc pierden fidelidad de forma apreciable: Femto-21pc retiene solo el 91,8% de respuestas idénticas en JevBench y el 84,7% en JevOCRBench, con KL de opciones de 0,0252; no son adecuados para producción sensible a la calibración.
- El contexto de 128.000 tokens requiere configurar correctamente `-b` y `-ub` en llama.cpp; con valores por defecto el prompt no se lee en un solo lote y el comportamiento puede degradarse.
- No se documenta soporte de tool calling ni de agentes multi-paso; las etiquetas de "agent workflows" se refieren al conjunto de evaluación, no a una capacidad del modelo.
- El repo ocupa 18,8 GB porque incluye los 14 escalones; descargar el repo completo no es necesario si solo se usa una variante.
- No hay información sobre sesgos demográficos o culturales del modelo base ni sobre su comportamiento en los 16 idiomas declarados más allá del inglés.

## Enlaces

- Repo Hugging Face: https://huggingface.co/Soulfate24/d1-2B-Paretrix-GGUF
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Suite de cuantización Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Benchmarks de la suite (ancla citada en la model card): https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#-benchmarks
- Resumen de dominaciones Pareto (ancla citada): https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#summary--strict-pareto-dominations
