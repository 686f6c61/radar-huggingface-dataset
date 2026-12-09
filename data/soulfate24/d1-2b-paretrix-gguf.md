# Soulfate24/d1-2B-Paretrix-GGUF

## Resumen

d1-2B-Paretrix-GGUF es una colección de cuantizaciones GGUF del modelo LiquidAI/d1-2B, un modelo de decisión multimodal (image-text-to-text) orientado a edge computing desarrollado por Liquid AI. El autor de esta ficha de cuantización es Soulfate24, que aplica su suite propia Paretrix, un método empírico de cuantización consciente de las activaciones que planifica cada nivel mediante celdas de medición por clase de tensor y una mochila exacta (knapsack), en lugar de aplicar una familia de bitwidth uniforme a toda la red.

El modelo base d1-2B pertenece a la familia LFM3 de Liquid AI y está diseñado específicamente para "decisiones tipadas" (typed decisions): clasificación, extracción, calibración y tareas de sistema 1, más que para generación abierta de texto. Cuenta con 1.728.801.600 parámetros reales según safetensors, una ventana de contexto declarada de 128.000 tokens y soporte de visión mediante un proyector multimodal.

La relevancia de esta publicación radica en el enfoque de cuantización: el autor publica una tabla comparativa frente a cuantizaciones estándar de llama.cpp (Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx) midiendo fidelidad de respuestas, calibración (KL, Brier, AUROC) y latencia en una RTX 4060 de 8 GB, con niveles que van desde 1594 MiB (Fidelity-48pc) hasta 738 MiB (Femto-21pc), es decir, entre 2,1 y 4,5 veces más pequeños que el BF16 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/d1-2B, familia LFM3; multimodal image-text-to-text con proyector de visión) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible |
| Longitud de contexto | 128.000 tokens (según model card del cuantizador) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx (stock) y niveles Paretrix propios: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | GGUF (repo de 18,8 GB con múltiples ficheros); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base LiquidAI/d1-2B en la información proporcionada. La model card del cuantizador lo etiqueta como modelo de decisión multimodal con visión, perteneciente a la familia LFM3 de Liquid AI, y el pipeline declarado es image-text-to-text. El repositorio incluye código personalizado (custom_code) y está pensado para ejecutarse con llama.cpp.

El trabajo técnico descrito en la model card se centra en la cuantización, no en el entrenamiento del modelo base. Paretrix parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure), mueve cada clase de tensor de forma aislada a cada tipo disponible y mide el resultado contra los logits del BF16. Con esas celdas, una mochila exacta planifica cada nivel y un duelo en el régimen de veredicto (contexto 4096, configuración ×2) decide si el plan sustituye al campeón. El proyector de visión se cuantiza como Paretrix-Balanced, pasando de 361 a 234 MiB. El autor indica 27 dominaciones estrictas de Pareto en su suite.

## Capacidades

- Decisiones tipadas (typed decisions): clasificación, extracción y calibración de respuestas estructuradas, que es el eje declarado del modelo.
- Comprensión de imagen y texto (image-text-to-text) mediante proyector de visión cuantizado.
- Respuestas de tipo sí/no con calibración medible (AUROC, Brier, KL sobre distribuciones de opciones).
- Procesamiento de prompts largos en un solo lote, con contexto declarado de 128.000 tokens y lectura completa del prompt en un batch.
- Multilingüe en 16 idiomas: inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita, tailandés, indonesio, hindi, ruso y polaco.
- Ejecución en edge mediante llama.cpp, con latencias medianas de 43-50 ms por petición en una RTX 4060 de 8 GB.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad explícita; la model card menciona "four agent workflows" solo como conjunto de evaluación.

## Casos de uso

- Clasificación y enrutamiento de tickets en atención al cliente: el modelo está entrenado para decisiones tipadas, de modo que puede asignar categorías y prioridades a mensajes con una distribución de opciones calibrada, lo que permite fijar umbrales de confianza antes de escalar a un humano.
- Extracción de campos estructurados de documentos: con visión integrada y contexto largo, puede leer una imagen de factura o formulario y devolver los campos extraídos como decisión tipada, sin generación libre.
- Verificación visual sí/no en pipelines de control de calidad: el benchmark JevOCRBench del autor mide exactamente este escenario (300 filas, pregunta visual de sí/no), con AUROC en torno a 0,79 en BF16 y en los niveles altos.
- Moderación y filtrado de contenido en el borde: los niveles Compact-33pc (1116 MiB) o Mini-30pc (1022 MiB) caben en GPUs de consumo y permiten clasificar contenido localmente con latencia inferior a 50 ms.
- Automatización de flujos de agentes con decisiones intermedias: la model card evalúa las primeras 1000 preguntas de cuatro flujos de agente, lo que sugiere su uso como componente de decisión dentro de un pipeline mayor, no como generador principal.
- Despliegue en dispositivos con VRAM limitada: el nivel Femto-21pc (738 MiB) permite ejecutar el modelo en equipos con 8 GB o menos, manteniendo el 91,8% de respuestas idénticas al BF16 en JevBench.
- Calibración de scores para sistemas de scoring: las métricas de Brier, AUROC y KL publicadas permiten integrar el modelo en sistemas donde la probabilidad de la decisión importa tanto como la etiqueta.

## Benchmarks y rendimiento

Resultados publicados por el autor de la cuantización (JevBench: 231 decisiones tipadas; typed-decisions; JevOCRBench: 300 filas, pregunta visual sí/no; latencia p50 en RTX 4060 8 GB):

| Modelo | MiB | JevBench acc · mismo | typed acc · mismo | JevOCRBench acc · AUROC · mismo | decisive | opt KL | p50 ms |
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

Criterios de los niveles destacados según el autor: Fidelity-48pc conserva el 98,5% de las respuestas del BF16 y el 99,5% de las decisivas en cada pasada, con KL medio de opciones ≤ 0,003 (p95 ≤ 0,015), KLD de dev ≤ 0,015 y Brier y AUROC dentro de 0,005. Compact-33pc mantiene el 97% de las respuestas y el 99% de las decisivas, con precisión dentro de 1,5 puntos y Brier dentro de 0,015.

## Requisitos de hardware

- VRAM estimada para inferencia: desde 738 MiB (Femto-21pc) hasta 1761 MiB (Q8_0), pasando por 1594 MiB (Fidelity-48pc), 1116 MiB (Compact-33pc) y 1022 MiB (Mini-30pc). El BF16 de referencia ocupa 3306 MiB.
- GPU recomendadas: no hay recomendaciones explícitas del autor más allá de la RTX 4060 8 GB usada para medir latencias; por tamaño, cualquier GPU con al menos 4 GB de VRAM libre puede ejecutar los niveles pequeños.
- Cabe en GPU de consumo: sí, todos los niveles publicados caben en GPUs de consumo; los niveles de 738-1116 MiB dejan margen amplio incluso en iGPUs con memoria compartida.
- Opciones de despliegue: llama.cpp (motor declarado, build 12420) y gguf-py; el repo incluye endpoints_compatible. vLLM, Ollama y TGI no se mencionan en la información disponible.
- Latencia y throughput: latencia p50 de 43-50 ms por petición de JevBench (una pregunta, dos slots) en RTX 4060 8 GB, según el nivel. El throughput no está publicado.

## Comparativa con modelos similares

La información proporcionada no incluye comparaciones con otros modelos de la misma categoría, solo con cuantizaciones del mismo modelo base. Como referencia interna, la comparativa relevante es frente a las cuantizaciones estándar de llama.cpp:

| Nivel | Tipo | MiB | Respuestas idénticas al BF16 (JevBench) | Licencia |
|---|---|---:|---:|---|
| Fidelity-48pc | Paretrix | 1594 | 99,6% | lfm1.0 |
| Q6_K-imx | stock | 1362 | 99,1% | lfm1.0 |
| Compact-33pc | Paretrix | 1116 | 97,4% | lfm1.0 |
| IQ4_XS-imx | stock | 957 | 93,5% | lfm1.0 |
| Femto-21pc | Paretrix | 738 | 91,8% | lfm1.0 |

No se dispone de datos de modelos alternativos comparables (mismo tamaño o misma tarea de decisión multimodal) en la información proporcionada.

## Limitaciones y advertencias

- El modelo base está diseñado para decisiones tipadas y clasificación, no para generación abierta de texto; usarlo como chatbot general probablemente dé resultados pobres.
- El autor advierte que las métricas de fidelidad se leen con un error estándar: sobre 1000 preguntas, el 98,5% se lee como 98,1%, el nivel de un Q8_0.
- Los benchmarks publicados (JevBench, typed-decisions, JevOCRBench) son propios del autor de la cuantización, no de Liquid AI, y no están validados de forma independiente.
- Las latencias se midieron en una única GPU (RTX 4060 8 GB) y en un régimen de contexto 4096 ×2; no son extrapolables a otros contextos ni a contextos largos de 128.000 tokens.
- Licencia lfm1.0: es necesario revisar los términos del fichero LICENSE antes de uso comercial; la model card la declara como "other".
- Riesgo de alucinación y sesgos: no hay información específica publicada en la model card sobre sesgos conocidos ni tasas de alucinación del modelo base.
- El nivel Femto-21pc baja al 84,7% de respuestas idénticas en JevOCRBench y al 86,4% en typed-decisions; para producción sensible conviene usar niveles de 33pc o superiores.
- El repo ocupa 18,8 GB por contener todos los niveles; descargar solo el fichero GGUF del nivel deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/d1-2B-Paretrix-GGUF
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Suite de cuantización Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- llama.cpp: https://github.com/ggml-org/llama.cpp
