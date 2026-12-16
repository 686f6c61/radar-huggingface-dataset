# Xylolabs/Phi-4-reasoning-GGUF

## Resumen

Phi-4-reasoning-GGUF es una colección de cuantizaciones en formato GGUF del modelo microsoft/Phi-4-reasoning, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un modelo de razonamiento de Microsoft de unos 14,7 mil millones de parámetros, y esta versión cuantizada permite ejecutarlo en hardware de consumo con un rango de cuantizaciones que va desde Q2_K (5,92 GB) hasta Q8_0 (15,58 GB), todas calibradas con imatrix.

La relevancia de esta ficha radica en la calidad del proceso de cuantización: Xylolabs publica métricas de divergencia KL media y de acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en un conjunto de texto reservado, lo que permite elegir la cuantización con datos objetivos en lugar de estimaciones. Además, ofrece cuantizaciones IQ (IQ1_S a IQ4_NL) por debajo de 4,5 bits por peso para escenarios con memoria muy limitada. La licencia del modelo base es MIT, lo que habilita su uso comercial sin restricciones relevantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (modelo base Phi-4-reasoning; detalles no disponibles) |
| Parametros totales | 14.659.507.200 (~14,7B) |
| Parametros activos | no disponible (no hay indicios de MoE) |
| Longitud de contexto | 32K (según tabla de hardware del repositorio) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ4_NL, IQ3_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

El modelo base, microsoft/Phi-4-reasoning, es un modelo de lenguaje densamente denso de la familia Phi de Microsoft, orientado a tareas de razonamiento. Los detalles concretos de su arquitectura interna (número de capas, cabezas de atención, dimensiones) no están disponibles en la información proporcionada. La ficha del repositorio cuantizado tampoco detalla el proceso de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO), por lo que no se pueden aportar esos datos.

Lo que sí documenta el repositorio es el proceso de cuantización: todas las cuantizaciones están calibradas con imatrix (matriz de importancia) calculada sobre WikiText-2 y texto en prosa reservado, y se han evaluado frente a una referencia BF16 midiendo la divergencia KL media y el acuerdo top-1 de tokens. Las cuantizaciones por debajo de 4,5 bits por peso (IQ1_S a IQ3_XXS e IQ2_M/IQ2_S) están marcadas como "pending" en el repositorio, con tipos de tensor ajustados al tamaño de cuantizaciones IQ públicas equivalentes.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento paso a paso: el modelo base Phi-4-reasoning está diseñado para tareas de razonamiento complejo (la model card del repositorio no detalla el uso de etiquetas think, pero el modelo base es de la familia reasoning de Microsoft).
- Compatibilidad completa con llama.cpp mediante el comando `llama-cli -hf Xylolabs/Phi-4-reasoning-GGUF:Q4_K_M`.
- Rango de cuantizaciones desde 1,95 bits por peso (IQ1_S) hasta 8 bits (Q8_0), con métricas de fidelidad publicadas para cada escalón.
- Capacidades de tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- Soporte multilingüe: no disponible.

## Casos de uso

- Razonamiento local en GPU de consumo: con una RTX 4090 o 3090 de 24 GB se puede ejecutar la cuantización Q8_0 (15,58 GB) con contexto de 32K, obteniendo el 99,12% de acuerdo top-1 frente a la referencia BF16, ideal para uso personal sin depender de la nube.
- Despliegue en portátiles o mini PCs con memoria limitada: las cuantizaciones IQ1_S (3,58 GB) o IQ2_XXS (4,27 GB) permiten ejecutar el modelo en equipos con 8 GB de RAM/VRAM, aceptando una pérdida de fidelidad documentada (alrededor del 84% de acuerdo top-1 en Q2_K).
- Servidores de inferencia de bajo coste: la cuantización Q4_K_M (9,06 GB) ofrece un equilibrio entre tamaño y fidelidad (95,03% top-1), adecuada para servir múltiples instancias en una sola GPU de 24 GB.
- Experimentación con cuantización: las métricas KL y top-1 publicadas por escalón son útiles para investigadores que estudian el impacto de la cuantización agresiva en modelos de razonamiento.
- Integración en pipelines offline: al ser GGUF compatible con llama.cpp, se puede desplegar en entornos sin acceso a internet o con requisitos de privacidad estrictos (datos que no pueden salir del perímetro).
- Evaluación en hardware Apple Silicon: la tabla de hardware incluye Mac Studio M5 Max de 128 GB ejecutando Q8_0 con contexto de 32K, útil para flujos de trabajo en macOS con memoria unificada.
- Prototipado rápido de agentes de razonamiento: el formato GGUF y la compatibilidad con llama.cpp facilitan la integración en herramientas locales de orquestación sin necesidad de vLLM o infraestructura de servidor pesada.

## Benchmarks y rendimiento

El repositorio publica métricas de calidad de cuantización (no benchmarks de capacidades como MMLU o GSM8K). Divergencia KL media y acuerdo top-1 frente a la referencia BF16:

| Quant | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 5,92 GB | 0,127348 | 84,08% | 0,116694 | 84,89% |
| Q3_K_M | 7,37 GB | 0,033685 | 91,42% | 0,029780 | 91,83% |
| IQ4_XS | 8,19 GB | 0,013552 | 94,40% | 0,011275 | 94,85% |
| Q4_K_S | 8,79 GB | 0,011046 | 95,16% | 0,009437 | 95,42% |
| Q4_K_M | 9,06 GB | 0,011019 | 95,03% | 0,009420 | 95,58% |
| Q5_K_M | 10,50 GB | 0,003511 | 97,16% | 0,002673 | 97,53% |
| Q6_K | 12,03 GB | 0,001400 | 98,18% | 0,001043 | 98,42% |
| Q8_0 | 15,58 GB | 0,000349 | 99,12% | 0,000234 | 99,16% |

Benchmarks estándar del modelo base (MMLU, HumanEval, GSM8K, etc.): no se han publicado resultados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~3,6 GB (IQ1_S) hasta ~15,6 GB (Q8_0) solo de pesos, más la memoria de KV cache para el contexto de 32K.
- GPU recomendadas según el propio repositorio (ejecutando Q8_0 con contexto 32K):
  - RTX 4090 / 3090 (24 GB)
  - RTX 5090 (32 GB)
  - RTX 6000 Ada (48 GB)
  - H100 (80 GB)
  - RTX PRO 6000 (96 GB)
  - Mac Studio M5 Max (128 GB, memoria unificada)
- Cabe en GPU de consumo: sí. Con una RTX 4090/3090 de 24 GB se ejecuta la cuantización máxima (Q8_0). Con cuantizaciones Q4_K_M (~9 GB) cabe incluso en GPUs de 12 GB dejando margen para el KV cache.
- Opciones de despliegue: llama.cpp (nativo, comando `llama-cli -hf Xylolabs/Phi-4-reasoning-GGUF:Q4_K_M`); por el formato GGUF también es compatible con Ollama, LM Studio y otros runtimes basados en llama.cpp. vLLM y TGI no son compatibles directamente con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

Comparativa con otros repositorios de cuantizaciones GGUF de modelos de razonamiento de tamaño similar:

| Modelo | Parametros | Cuantizaciones | Métricas de fidelidad publicadas | Licencia |
|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-GGUF | ~14,7B | Q2_K a Q8_0 + IQ1_S a IQ4_NL | Sí (KL y top-1 vs BF16) | MIT |
| Otras cuantizaciones GGUF de Phi-4-reasoning (terceros) | ~14,7B | variable | variable | MIT (modelo base) |
| Cuantizaciones GGUF de Qwen3-14B / Qwen3 reasoning | ~14,8B | variable | variable | variable según repositorio |

Nota: la comparativa es limitada porque la información disponible no incluye datos de rendimiento de modelos alternativos. El diferenciador principal de este repositorio es la publicación sistemática de métricas KL/top-1 para cada escalón y la disponibilidad de cuantizaciones IQ extremas por debajo de 2,5 bits por peso.

## Limitaciones y advertencias

- Varias cuantizaciones IQ (IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, IQ3_M, IQ4_NL) están marcadas como "pending" en el repositorio; verificar su disponibilidad real antes de descargar.
- Las cuantizaciones por debajo de 4,5 bits por peso están pensadas para uso con memoria limitada y conllevan una pérdida de fidelidad notable (Q2_K: ~84% de acuerdo top-1, KL de 0,127), lo que puede degradar el razonamiento del modelo de forma significativa en tareas complejas.
- Sesgos conocidos: no disponible en la información proporcionada; hereda los del modelo base Phi-4-reasoning.
- Riesgo de alucinación: no disponible; al ser un modelo de razonamiento puede generar cadenas de razonamiento plausibles pero incorrectas, especialmente en cuantizaciones agresivas.
- Idiomas soportados: no disponible; no se garantiza rendimiento en castellano.
- Licencia MIT: sin restricciones para uso comercial, redistribución o modificación.
- Datos de benchmarks de capacidades del modelo base no incluidos en este repositorio; consultar la model card de microsoft/Phi-4-reasoning para evaluar su rendimiento en tareas concretas.
- La tabla de hardware asume contexto de 32K con Q8_0; contextos mayores requerirán más memoria para el KV cache.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/Xylolabs/Phi-4-reasoning-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
