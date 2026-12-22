# spacecatjp/Nemotron-Labs-Cascade-3-30B-A3B-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por NVIDIA Labs, con 31.577.940.288 parámetros totales y aproximadamente 3B parámetros activos por token (según indica el sufijo A3B del nombre). La ficha corresponde a una cuantización GGUF publicada por el usuario spacecatjp, que ofrece múltiples variantes optimizadas para distintos presupuestos de VRAM, desde 16 GB hasta 32 GB.

El modelo resuelve el problema de desplegar un MoE de 30B en hardware de consumo mediante cuantizaciones selectivas: los tensores de expertos se cuantizan de forma agresiva (Q5_0, IQ4_NL, IQ3_XXS) mientras las capas comunes se mantienen en Q8_0. El repositorio incluye una evaluación detallada de perplejidad, divergencia KL y tasa de coincidencia frente a BF16, lo que permite elegir la variante según el compromiso calidad/memoria.

Es relevante ahora porque el ecosistema GGUF permite ejecutar modelos MoE de gran tamaño en GPUs de 16-32 GB (RTX 5090, RTX 4090, etc.) con llama.cpp, y esta publicación documenta con mediciones reales qué variante cabe en cada tarjeta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer; 128 expertos agrupados en 46 tensores Up/Down (23+23) |
| Parametros totales | 31.577.940.288 (~31,6B) |
| Parametros activos | ~3B (indicado por el sufijo A3B del nombre) |
| Longitud de contexto | no disponible (la evaluación menciona pruebas a 32K con KV Q8_0) |
| Tipos de cuantizacion | Q8_0, Q5_0, Q4_K_M, Q4_0, IQ4_NL, IQ3_XXS, IQ3_S, Q2_0, BF16; mezclas híbridas expertos/común |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiqueta "other" en el Hub) |
| Formato de pesos | GGUF (safetensors del modelo base en nvidia/Nemotron-Labs-Cascade-3-30B-A3B) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de NVIDIA Labs con 31,6B parámetros totales y alrededor de 3B activos por token. Los 128 expertos se agrupan en 46 tensores (23 Up y 23 Down), lo que permite cuantizarlos selectivamente sin degradar las capas comunes, que se mantienen en Q8_0 o F32 en todas las variantes publicadas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card de esta publicación se centra exclusivamente en la cuantización y evaluación de las variantes GGUF, no en el entrenamiento del modelo base. La evaluación de calidad se realizó con 512×4 tokens de gguf_reader.py no usados en la calibración, midiendo perplejidad (PPL), divergencia KL media y tasa de coincidencia de top-1 frente a BF16.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag "conversational").
- Razonamiento y generación de código: la model card menciona pruebas con OpenCode (4 tareas reales superadas con la variante G3).
- Soporte de contexto largo: se han realizado pruebas a 32K con KV en Q8_0.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento con etiquetas think: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Asistente de código en local con OpenCode: la variante G3 (14,62 GB) superó 4 tareas reales de OpenCode con un pico de 15.890 MiB a 32K de contexto y KV Q8_0, lo que la hace viable en GPUs de 16 GB para flujos de edición de código asistida.
- Despliegue en estación de trabajo con RTX 5090 (32 GB): la variante Q5_0 (22,57 GB) ofrece la distribución de salida más cercana a BF16 entre las mezclas de 3 bits, con 328 tok/s en prompts cortos según medición del autor.
- Servidor de inferencia con 24 GB de VRAM: la variante IQ4_NL (18,90 GB) reduce la KL media un 20,8% respecto a Q4_0 con el mismo tamaño, adecuada para atención al cliente multi-turno o generación de texto en producción con presupuesto de memoria ajustado.
- Evaluación comparativa de cuantizaciones: el repositorio incluye 15 variantes con PPL, KL y coincidencia top-1, útil para investigar el impacto de la cuantización selectiva en modelos MoE.
- Prototipado de agentes con contexto largo: las pruebas a 32K con KV Q8_0 permiten usar el modelo en tareas de resumen de documentos extensos o razonamiento multi-paso en local.
- Inferencia en hardware de consumo: la variante G4-kl_gain10 (14,97 GB, IQ3_XXS×33 + IQ3_S×13) mantiene un 90,1% de coincidencia top-1 con BF16, apta para demos y entornos de desarrollo sin GPU de datacenter.
- Fine-tuning o destilación como referencia: la variante BF16 (63,18 GB) sirve como base de precisión para generar datos sintéticos o validar otras cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de cuantización frente a BF16:

| Variante | Tamano (GB) | PPL ↓ | KL media ↓ | Coincidencia ↑ |
|---|---:|---:|---:|---:|
| Q8_0 | 33,59 | 4,3175 | 0,009839 | 97,059% |
| Q5_0 | 22,57 | 4,3870 | 0,014975 | 95,588% |
| Q4_0 | 18,90 | 4,3219 | 0,028250 | 95,490% |
| IQ4_NL | 18,90 | 4,3879 | 0,022362 | 94,902% |
| Q4_K_M | 24,52 | 4,5457 | 0,082272 | 89,804% |
| G3 | 14,62 | 4,5398 | 0,084114 | 90,294% |
| G4-kl_gain10 | 14,97 | 4,5559 | 0,073414 | 90,098% |
| G | 14,47 | 4,5835 | 0,089715 | 88,725% |
| E | 14,77 | 5,3812 | 0,288973 | 80,882% |
| Q3A | 14,77 | 7,8137 | 0,618605 | 72,255% |
| Q3B | 13,87 | 8,5526 | 0,701257 | 69,216% |
| Q3C | 13,33 | 8,8373 | 0,751278 | 67,451% |
| BF16 | 63,18 | 4,3438 | 0,000000 | 100,000% |

La estimación de error de PPL es de ±0,32 a ±0,34, por lo que el autor advierte que las diferencias pequeñas no son concluyentes para juzgar calidad de generación de código.

## Requisitos de hardware

- VRAM estimada: 32 GB para Q5_0 (22,57 GB de pesos); 24 GB para IQ4_NL (18,90 GB, pico de ~21 GiB en contexto largo); 16 GB para G3 (14,62 GB, pico de 15.890 MiB con 32K y KV Q8_0).
- GPU recomendadas: RTX 5090 32 GB (mediciones reales del autor); RTX 4090 24 GB (estimado para IQ4_NL); GPUs de 16 GB (estimado para G3, con margen mínimo de 494 MiB).
- Cabe en GPU de consumo: sí, en RTX 5090, RTX 4090 y tarjetas de 16 GB con las variantes indicadas. El autor advierte que en 16 GB el margen es muy ajustado y puede superarse con aplicaciones de escritorio activas.
- Opciones de despliegue: llama.cpp (formato GGUF), Ollama, y cualquier runtime compatible con GGUF; el repositorio incluye configuración de ejemplo para OpenCode.
- Latencia y throughput: 328 tok/s en prompts cortos con Q5_0 en RTX 5090 (medido por el autor). No hay más datos de latencia o throughput.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (MoE de ~30B con ~3B activos) con datos de rendimiento que permitan una comparativa rigurosa.

## Limitaciones y advertencias

- Las mediciones de VRAM y throughput son solo para RTX 5090 32 GB; los valores para 24 GB y 16 GB son estimaciones del autor.
- El margen de memoria en 16 GB es de 494 MiB como mínimo, por lo que puede superarse con el uso de escritorio u otras aplicaciones.
- Las variantes Q3A, Q3B, Q3C y E muestran degradación severa (PPL entre 5,4 y 8,8; coincidencia top-1 entre 67% y 81%) y no son recomendables para producción.
- La estimación de error de PPL (±0,32-0,34) impide usar diferencias pequeñas para juzgar calidad de código.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible.
- Licencia openmdw-1.1: revisar términos antes de uso comercial; la etiqueta del Hub es "other".
- El repositorio ocupa 311,8 GB en total; descargar solo el archivo necesario para el presupuesto de VRAM.
- El modelo base no incluye información de entrenamiento en esta ficha; consultar la model card de nvidia/Nemotron-Labs-Cascade-3-30B-A3B para detalles de arquitectura y datos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/spacecatjp/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- GitHub del autor (scripts de cuantización y evaluación): https://github.com/spacecatjp/nemotron-labs-cascade-3-30b-a3b-gguf
- Configuración de OpenCode: https://github.com/spacecatjp/nemotron-labs-cascade-3-30b-a3b-gguf/blob/main/benchmarks/oc-live/opencode-g3.example.json
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
