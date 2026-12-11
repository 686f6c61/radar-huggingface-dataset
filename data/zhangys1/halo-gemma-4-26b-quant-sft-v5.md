# zhangys1/halo-gemma-4-26b-quant-sft-v5

## Resumen

Halo Gemma 4 26B quant SFT v5 es un ajuste fino supervisado (SFT) del modelo multimodal google/gemma-4-26B-A4B-it, publicado por el usuario zhangys1. El checkpoint está especializado en una tarea muy concreta: generar programas Python autocontenidos para calibración de modelos SVI (stochastic volatility inspired) y valoración de opciones americanas con dividendos discretos en efectivo. Se trata de un merged checkpoint (el adaptador LoRA ya está fusionado en los pesos BF16), no de un directorio de adaptador.

El modelo parte de una arquitectura Gemma 4 de tipo Mixture of Experts con 25.805.936.206 parámetros totales y una designación A4B (aproximadamente 4 mil millones de parámetros activos por token, según la nomenclatura del modelo base). El ajuste se realizó con LoRA de rango 64 sobre las proyecciones q/k/v/o, con 3.891 filas de entrenamiento y 348 pasos de optimizador en una única GPU H200.

Su relevancia es acotada y muy específica: se enmarca en la White Circle Halo Competition, donde el modelo pasa de una tasa de acierto del 12,5% del modelo base a un 85,8% medio en el conjunto de evaluación congelado de 200 casos. Es, por tanto, un artefacto de competición orientado a una tarea de verificación numérica, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (Gemma 4, variante A4B) |
| Parametros totales | 25.805.936.206 |
| Parametros activos | Aproximadamente 4B (designación A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con la licencia upstream de Gemma 4) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 4 del checkpoint google/gemma-4-26B-A4B-it, un transformer de tipo Mixture of Experts con unos 25,8 mil millones de parámetros totales y una activación aproximada de 4 mil millones por token. El ajuste fino se aplicó con LoRA de rango 64, alpha 128 y dropout 0,05 sobre las proyecciones q/k/v/o, con una tasa de aprendizaje de 1e-4 durante tres épocas sobre 3.891 filas (348 pasos de optimizador) en una única GPU H200. El adaptador resultante se fusionó en los pesos BF16 para producir un checkpoint autónomo.

Los datos de entrenamiento combinan las 2.394 filas del SFT v3 (mantenidas byte a byte) con 1.497 filas nuevas que superaron el verificador numérico endurecido: 1.114 generadas por DeepSeek V4.1 Flash a través de la API Batch de Mistral y 383 muestreadas del propio v3 sobre prompts más recientes de la Tarea B. El entrenamiento es de tipo completion-only, es decir, la pérdida se calcula solo sobre la respuesta generada. El adaptador tiene SHA-256 ab4b867b6ec00682d32e511e321b5be5e88925aef961a20df5f55bf9ca91af4a, y los hashes de los shards fusionados figuran en el artifact-manifest.json de la release.

## Capacidades

- Generación de programas Python autocontenidos para calibración de modelos SVI (stochastic volatility inspired).
- Valoración de opciones americanas con dividendos discretos en efectivo.
- Generación de código numérico verificado, orientado a pasar un verificador numérico endurecido.
- Capacidades multimodales heredadas del modelo base (pipeline image-text-to-text), aunque no se documenta su uso en esta especialización.
- Generación de texto conversacional (pipeline text-generation).
- Soporte de tool calling y de agentes: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking mode): no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Calibración de superficies de volatilidad: el modelo genera scripts Python que ajustan parámetros SVI a datos de mercado; es adecuado porque fue entrenado específicamente sobre pares pregunta-respuesta verificados numéricamente para esta tarea.
- Valoración de opciones americanas con dividendos discretos: produce código que implementa árboles o métodos numéricos para pricing con flujos de dividendos; encaja por su especialización en la Tarea B del benchmark.
- Generación de código financiero en pipelines de investigación: puede integrarse en flujos que ejecutan el programa generado dentro de un sandbox endurecido (Landlock) y validan el resultado con un verificador independiente.
- Prototipado rápido de métodos numéricos: útil para obtener un primer programa autocontenido que luego se revisa y se adapta manualmente, dado su alto porcentaje de acierto en el benchmark específico.
- Evaluación comparativa de recetas de SFT: sirve como referencia de checkpoint para estudiar el efecto del ajuste LoRA sobre un modelo MoE de 26B en tareas de código numérico.
- Docencia e investigación en finanzas cuantitativas: permite generar ejemplos de implementaciones de SVI y pricing americano para su estudio, siempre con verificación posterior.

## Benchmarks y rendimiento

Tasas de acierto sobre 200 casos congelados por semilla, con los ajustes de generación fijados por la competición (batch 32, máximo 1536 tokens, temperatura 0,6, top-p 0,95):

| Modelo | Semillas 42/43/44 | Media |
|---|---|---|
| Gemma 4 26B-A4B-it base | 25 / 25 / 25 | 12,5% |
| SFT v3 checkpoint-216 | 143 / 143 / 144 | 71,7% |
| SFT v5 checkpoint-348 | 170 / 174 / 171 | 85,8% |

En un conjunto de desarrollo congelado de 200 casos (60 de Tarea A, 140 de Tarea B) creado para esta ejecución: v3 obtuvo 135/153/149 y v5 obtuvo 165/173/164; solo la Tarea A pasó de una media de 55,0 a 57,3 sobre 60.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 52 GB solo para pesos, más el overhead de activaciones y caché KV; se recomienda al menos 80 GB para comodidad.
- GPU recomendadas: H200 (usada en el entrenamiento), H100 de 80 GB, A100 de 80 GB. Para cuantizaciones de 8 bits o 4 bits podrían considerarse GPUs con 48 GB o 24 GB, aunque no se documentan cuantizaciones publicadas.
- ¿Cabe en GPU de consumo? En BF16 no cabe en una RTX 4090 de 24 GB. Sería necesario cuantizar, opción no documentada por el autor.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI no están documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en el benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo Gemma 4 26B quant SFT v5 | 25,8B (MoE, ~4B activos) | no disponible | 85,8% medio | apache-2.0 | Hugging Face |
| Halo Gemma 4 26B quant SFT v3 | 25,8B (MoE, ~4B activos) | no disponible | 71,7% medio | apache-2.0 | Hugging Face |
| Gemma 4 26B-A4B-it base | 25,8B (MoE, ~4B activos) | no disponible | 12,5% medio | apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables en la misma tarea en la información proporcionada.

## Limitaciones y advertencias

- El modelo se entrenó una sola vez; no hay repetición semilla a semilla del entrenamiento, por lo que la dispersión entre ejecuciones de la receta no está medida. Las tres semillas de evaluación solo acotan el ruido de decodificación.
- Las 1.497 filas nuevas provienen de dos fuentes mezcladas antes del entrenamiento, por lo que no se ha medido cuánto de la mejora se debe a las filas del profesor y cuánto a las autogeneradas.
- El conjunto held-out de 200 casos ya se había usado para reportar los números de v3; v5 se ejecutó sobre él solo tras la decisión con el conjunto de desarrollo, por lo que ese conjunto ya no está intacto para esta línea de modelos.
- El comportamiento fuera de distribución (OOD) no está medido para v5; las cifras OOD publicadas con v3 pertenecen a v3 y no se trasladan.
- Los resultados están limitados a este benchmark concreto y no garantizan un rendimiento equivalente en otras tareas financieras o de código.
- El modelo está pensado para generar programas que se ejecutan en un sandbox endurecido (Landlock); no deben ejecutarse en un proceso sin restricciones.
- No debe usarse para valoración en producción sin comprobaciones independientes.
- La licencia apache-2.0 debe acompañarse de la licencia upstream de Gemma 4 y sus avisos en cualquier redistribución.
- Riesgo de alucinación en código numérico: aunque el benchmark mide corrección, un 14,2% de fallos medios implica que una parte relevante de las generaciones no supera el verificador.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhangys1/halo-gemma-4-26b-quant-sft-v5
- Modelo predecesor (v3): https://huggingface.co/zhangys1/halo-gemma-4-26b-quant-sft-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/zhangys1/halo-quant-sft-v5-data
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio de entrenamiento Halo: https://github.com/whitecircle/halo
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
