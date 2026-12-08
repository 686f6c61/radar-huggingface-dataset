# SirWildPino/gemma-4-26B-A4B-it-IQ2_K-GPTQ-GGUF

## Resumen

Esta ficha describe una cuantización GGUF del modelo google/gemma-4-26B-A4B-it, un transformer de tipo mixture-of-experts (MoE) desarrollado por Google. El modelo original cuenta con 25.233.142.046 parámetros totales y una arquitectura MoE con 26B de parámetros totales y 4B activos por token (de ahí el sufijo A4B), orientado a generación de texto conversacional. La versión aquí descrita no es un modelo nuevo, sino un derivado cuantizado publicado por el usuario SirWildPino.

El trabajo de cuantización parte de la versión UD-Q2_K_XL de unsloth y re-cuantiza los tensores expert gate/up de 29 de las 30 capas con tipo IQ2_K (2,375 bits por peso) aplicando GPTQ con compensación de error (block LDLQ) sobre un conjunto de calibración de 460k tokens. El resultado es un archivo GGUF de 10,66 GB (más un draft head MTP de 236 MB en Q4_0) que reduce la divergencia KL frente a Q8_0 un 14% respecto al UD-Q2_K_XL original, manteniendo un tamaño prácticamente idéntico.

La relevancia de esta ficha es doble: por un lado documenta el modelo base Gemma 4 26B-A4B-it de Google; por otro, ilustra una técnica de cuantización avanzada (GPTQ sobre tensores MoE en formato GGUF) pensada para ejecutar un modelo de 26B en hardware de consumo, concretamente un portátil Surface Pro 11 con Snapdragon X Plus y 16 GB de RAM. El archivo requiere ik_llama.cpp o el motor PureSurfaceLLM, ya que llama.cpp estándar no soporta el tipo IQ2_K.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) |
| Parámetros totales | 25.233.142.046 (26B) |
| Parámetros activos | 4B (según nomenclatura A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ2_K (2,375 bpw) en expert gate/up de 29 capas; IQ3_XXS en 1 capa; resto de tensores heredados de UD-Q2_K_XL; draft head MTP en Q4_0 |
| Idiomas soportados | no disponible (la calibración usó italiano e inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (10,66 GB el modelo principal; 236 MB el draft head) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE de 26B parámetros totales y 4B activos, según la nomenclatura A4B. La información disponible no detalla el número de capas totales del modelo original ni la composición exacta del dataset de entrenamiento de Google; la model card del derivado menciona 30 capas en el contexto de la cuantización (29 capas re-cuantizadas más una capa IQ3_XXS conservada) y 128 expertos por capa. No se dispone de datos sobre el número de tokens de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO.

La innovación técnica relevante está en el proceso de cuantización, no en el entrenamiento. Se parte de los pesos Q8_0 y se re-cuantizan los tensores expert gate/up con GPTQ (block LDLQ): el error de redondeo de cada bloque de 256 columnas se compensa en las columnas aún no cuantizadas, ponderado por la covarianza de las entradas del experto. Se calcula una factorización de Cholesky por capa para los 128 expertos, escalando la correlación de entradas por la magnitud de entrada de cada experto. La calibración usa 460k tokens: 242k de chat (respuestas propias del modelo con razonamiento, sobre 138 prompts en italiano e inglés) y 217k de código y documentación (C, C++, Python y Markdown). El archivo incluye además un draft head MTP (multi-token prediction) de Google cuantizado a Q4_0, pensado para decodificación especulativa en motores que lo soporten.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline text-generation, tag conversational).
- Razonamiento con modo thinking: la model card menciona evaluaciones con thinking activado y presupuestos cercanos a 32k tokens.
- Razonamiento matemático: evaluado en MATH-500 y AIME 25.
- Generación de código: evaluado en HumanEval.
- Seguimiento de instrucciones: evaluado en IFEval.
- Conocimiento general y profesional: evaluado en MMLU-Pro.
- Decodificación especulativa mediante draft head MTP incluido en el repositorio (requiere motor compatible, como PureSurfaceLLM).
- Soporte de tool calling, function calling, agentes y capacidades multimodales: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la calibración usó italiano e inglés, pero no se documenta la cobertura idiomática del modelo base.

## Casos de uso

- Inferencia local en portátiles de gama alta: el archivo de 10,66 GB cabe en 16 GB de RAM y se ejecuta en CPU a 31-36 tokens/s en un Surface Pro 11 con Snapdragon X Plus, lo que permite asistentes conversacionales sin GPU dedicada.
- Evaluación de técnicas de cuantización: sirve como referencia reproducible para estudiar el impacto de GPTQ sobre tensores MoE en formato GGUF, con métricas de KLD y evaluaciones de tarea documentadas.
- Razonamiento matemático asistido: con el modo thinking y presupuestos de hasta 32k tokens, el modelo obtiene 0,980 en MATH-500 y 0,800 en AIME 25, adecuado para tutoría o verificación de cálculos paso a paso.
- Generación y revisión de código: HumanEval de 1,000 en las evaluaciones reportadas, útil para autocompletado y revisión en entornos con recursos limitados.
- Seguimiento de instrucciones en asistentes: IFEval de 0,947, apropiado para tareas de formato estricto y respuestas estructuradas en producción de baja concurrencia.
- Investigación en decodificación especulativa: el draft head MTP incluido permite experimentar con aceleración de decoding (hasta 42 tokens/s desde arranque en frío en el hardware de referencia).
- Despliegue en entornos sin GPU: al ejecutarse en ik_llama.cpp o PureSurfaceLLM, encaja en escenarios de edge computing o estaciones de trabajo sin acelerador.

## Benchmarks y rendimiento

Evaluaciones de tarea con thinking activado y presupuestos cercanos a 32k tokens, sobre 502 ítems de MMLU-Pro, MATH-500, AIME 25, IFEval y HumanEval. Se ejecutaron sobre la reescritura Q6_K equivalente en llama.cpp estándar.

| Modelo | MMLU-Pro | MATH-500 | AIME 25 | IFEval | HumanEval | Global |
|---|---:|---:|---:|---:|---:|---:|
| UD-Q3_K_XL (12,9 GB) | 0,857 | 0,980 | 0,833 | 0,960 | 1,000 | 0,934 |
| UD-Q2_K_XL | 0,829 | 0,970 | 0,833 | 0,947 | 1,000 | 0,920 |
| Este archivo (IQ2_K GPTQ) | 0,857 | 0,980 | 0,800 | 0,947 | 1,000 | 0,928 |

Divergencia KL frente a Q8_0 (chunks de 512 tokens, corpus de chat de 21 chunks y corpus de texto crudo de 20, disjuntos de la calibración):

| Expert gate/up | KLD chat | Mismo token top | KLD texto crudo |
|---|---:|---:|---:|
| IQ2_XS (UD-Q2_K_XL) | 0,467 | 86,3% | 1,727 |
| IQ2_K sin GPTQ | 0,457 | 85,9% | 1,788 |
| IQ2_K con GPTQ (este archivo) | 0,403 | 87,0% | 1,537 |
| UD-Q3_K_XL (12,9 GB, referencia) | 0,283 | 89,7% | no disponible |

Según la model card, las diferencias en las evaluaciones de tarea no son significativas en un test de signos pareado (p = 0,52 frente a UD-Q2_K_XL; p = 0,65 frente a UD-Q3_K_XL).

## Requisitos de hardware

- VRAM/RAM estimada: 10,66 GB para el modelo principal; 236 MB adicionales para el draft head MTP si se usa decodificación especulativa.
- Cabe en hardware de consumo: validado en un Surface Pro 11 (Snapdragon X Plus, 16 GB de RAM, solo CPU).
- GPU recomendadas: no disponible en la información proporcionada; el autor solo documenta ejecución en CPU.
- Motores de despliegue: ik_llama.cpp y PureSurfaceLLM (motor C del autor). llama.cpp estándar no puede cargar IQ2_K; requiere reescritura previa con `tools/iq2_to_q6k.py`, que produce un archivo de 18,4 GB con los mismos valores dequantizados en Q6_K.
- Rendimiento medido (Surface Pro 11, CPU, motor `psl`): decode de 31-36 tokens/s (un 3% más rápido que UD-Q2_K_XL); con decodificación especulativa MTP, un 8% más rápido que UD-Q2_K_XL con MTP, unos 42 tokens/s desde arranque en frío; prefill de unos 245 tokens/s en 512 tokens; un prompt de 31,5k tokens se procesa en 261 s.
- Otros motores: el autor advierte que los rendimientos diferirán.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este archivo (Gemma 4 26B-A4B-it IQ2_K GPTQ) | 26B totales / 4B activos | GGUF IQ2_K | 10,66 GB | Apache 2.0 | Hugging Face |
| unsloth/gemma-4-26B-A4B-it-GGUF UD-Q2_K_XL | 26B totales / 4B activos | GGUF IQ2_XS | ~10,56 GB | Apache 2.0 | Hugging Face |
| unsloth UD-Q3_K_XL | 26B totales / 4B activos | GGUF | 12,9 GB | Apache 2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it (base) | 26B totales / 4B activos | safetensors | no disponible | Apache 2.0 | Hugging Face |

Frente a UD-Q2_K_XL, este archivo ofrece mejor KLD (0,403 frente a 0,467 en chat) con un tamaño casi idéntico. Frente a UD-Q3_K_XL, ocupa 2,2 GB menos a costa de peor KLD (0,403 frente a 0,283) y resultados de tarea equivalentes dentro del ruido estadístico.

## Limitaciones y advertencias

- El archivo no carga en llama.cpp estándar: IQ2_K es un tipo propio de ik_llama.cpp. La reescritura a Q6_K ocupa 18,4 GB, lo que puede exceder la RAM de equipos de 16 GB.
- Cuantización de 2 bits: la divergencia KL frente a Q8_0 es de 0,403 en chat y 1,537 en texto crudo, valores no despreciables; el modelo puede degradar en tareas sensibles a la precisión.
- Los benchmarks se ejecutaron sobre la reescritura Q6_K, no sobre el archivo IQ2_K original, según indica la model card.
- Riesgo de alucinación: no cuantificado en la información disponible, pero inherente a modelos de lenguaje de este tamaño.
- Sesgos conocidos: no documentados en la información proporcionada.
- Cobertura idiomática: no disponible; la calibración se limitó a italiano e inglés.
- Longitud de contexto: no disponible en la información proporcionada, aunque se mencionan prompts de 31,5k tokens en las pruebas de velocidad.
- Licencia Apache 2.0 permite uso comercial, pero los pesos fueron modificados (29 tensores expert gate/up re-cuantizados); conviene conservar la atribución a Google y a unsloth.
- El draft head MTP solo es útil en motores con decodificación especulativa compatible con Gemma 4 MTP.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/SirWildPino/gemma-4-26B-A4B-it-IQ2_K-GPTQ-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Cuantización de origen (unsloth): https://huggingface.co/unsloth/gemma-4-26B-A4B-it-GGUF
- Draft head MTP: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Repositorio PureSurfaceLLM: https://github.com/WildPino/PureSurfaceLLM
- Guía del modelo: https://github.com/WildPino/PureSurfaceLLM/blob/main/docs/07-model.md
- Resultados de benchmarks: https://github.com/WildPino/PureSurfaceLLM/blob/main/bench/RESULTS.md
- Motor ik_llama.cpp: https://github.com/ikawrakow/ik_llama.cpp
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
