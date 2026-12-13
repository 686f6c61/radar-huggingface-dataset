# Xylolabs/Phi-4-reasoning-GGUF

## Resumen

Phi-4-reasoning-GGUF es una colección de cuantizaciones en formato GGUF del modelo microsoft/Phi-4-reasoning, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer denso de 14.659.507.200 parámetros (aproximadamente 14,7 mil millones) desarrollado por Microsoft, especializado en tareas de razonamiento. Esta versión GGUF resuelve el problema de despliegue en hardware con recursos limitados, ofreciendo desde cuantizaciones de 1,95 bits por peso hasta 8 bits, con calibración mediante imatrix.

La relevancia de esta ficha radica en que permite ejecutar un modelo de razonamiento de casi 15 mil millones de parámetros en GPU de consumo como la RTX 4090 (24 GB) o incluso en equipos con 8 GB de VRAM usando cuantizaciones agresivas. El repositorio incluye una escalera completa de cuantizaciones con métricas de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que facilita la elección del equilibrio entre calidad y memoria.

La licencia MIT del modelo base se mantiene en estas cuantizaciones, lo que habilita su uso comercial sin restricciones adicionales. El contexto soportado es de 32K tokens según la tabla de hardware del autor, aunque no se especifican los idiomas soportados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base: microsoft/Phi-4-reasoning) |
| Parametros totales | 14.659.507.200 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (según tabla de hardware del autor) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ4_NL, IQ3_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base microsoft/Phi-4-reasoning es un transformer denso de aproximadamente 14,7 mil millones de parámetros. La información proporcionada no detalla la composición exacta del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifican innovaciones arquitectónicas concretas del modelo base más allá de su naturaleza de razonamiento.

Las cuantizaciones de Xylolabs emplean calibración mediante imatrix, un método que ajusta los tipos de tensor según la importancia de las activaciones para preservar la calidad en bits bajos. El autor reporta una reevaluación completa el 2026-12-09 con referencias KL en BF16 sobre GPU completa y una reconstrucción de Q4_K_S para lograr una escalera estrictamente monotónica. Las cuantizaciones IQ (importancia) por debajo de 4,5 bits por peso están marcadas como "pending" y orientadas a entornos con memoria limitada.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredadas del modelo base Phi-4-reasoning.
- Razonamiento matemático y resolución de problemas, capacidad principal del modelo base.
- Generación de código, aunque no se detalla el rendimiento específico en esta información.
- Conversación multi-turno (tag `conversational` en el repositorio).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles en la información proporcionada.
- Modo de razonamiento con etiquetas think: no confirmado en la información disponible.

## Casos de uso

- Razonamiento matemático asistido: el modelo base está especializado en problemas de matemáticas; con la cuantización Q4_K_M (9,06 GB) se puede desplegar en una RTX 4090 para resolver ejercicios paso a paso con 32K de contexto.
- Generación de código en local: la cuantización Q5_K_M (10,50 GB) cabe en GPU de 24 GB y permite autocompletado y generación de funciones en un IDE sin depender de la nube.
- Análisis de documentos largos: con 32K tokens de contexto y Q8_0 (15,58 GB), se pueden procesar informes extensos en una RTX 4090 manteniendo una calidad top-1 del 99,12% respecto a BF16.
- Despliegue en estaciones de trabajo Apple Silicon: el autor valida Q8_0 en Mac Studio M5 Max con 128 GB, útil para investigación y prototipado sin GPU dedicada.
- Evaluación de modelos de razonamiento: investigadores pueden comparar la degradación de calidad entre cuantizaciones usando las métricas KL y top-1 publicadas, sin necesidad de recalibrar.
- Servicio de inferencia en servidores con H100: Q8_0 en H100 (80 GB) permite atender peticiones concurrentes con contexto completo de 32K y máxima fidelidad.
- Entornos con VRAM muy limitada: las cuantizaciones IQ1_S (3,58 GB) e IQ2_XXS (4,27 GB) permiten ejecutar el modelo en GPU de 8 GB, a costa de una calidad reducida no cuantificada en la tabla de precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad de cuantización frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 5,92 GB | 0,127348 | 84,08% | 0,116694 | 84,89% |
| Q3_K_M | 7,37 GB | 0,033685 | 91,42% | 0,029780 | 91,83% |
| IQ4_XS | 8,19 GB | 0,013552 | 94,40% | 0,011275 | 94,85% |
| Q4_K_S | 8,79 GB | 0,011046 | 95,16% | 0,009437 | 95,42% |
| Q4_K_M | 9,06 GB | 0,011019 | 95,03% | 0,009420 | 95,58% |
| Q5_K_M | 10,50 GB | 0,003511 | 97,16% | 0,002673 | 97,53% |
| Q6_K | 12,03 GB | 0,001400 | 98,18% | 0,001043 | 98,42% |
| Q8_0 | 15,58 GB | 0,000349 | 99,12% | 0,000234 | 99,16% |

## Requisitos de hardware

- VRAM estimada: desde 3,58 GB (IQ1_S) hasta 15,58 GB (Q8_0) solo para los pesos; hay que añadir memoria para el contexto KV, que con 32K tokens requiere varios GB adicionales según la implementación.
- GPU recomendadas: RTX 4090/3090 (24 GB) para Q8_0 con 32K de contexto, RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB) y RTX PRO 6000 (96 GB).
- Cabe en GPU de consumo: sí, desde una RTX 3060 de 12 GB con Q4_K_M hasta una RTX 4090 con Q8_0. Las cuantizaciones IQ1/IQ2 permiten incluso GPUs de 8 GB.
- Apple Silicon: validado en Mac Studio M5 Max con 128 GB para Q8_0 a 32K de contexto.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por extensión Ollama y otros frontends compatibles con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con servidores de endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Phi-4-reasoning-GGUF (Xylolabs) | 14,66 B | 32K | MIT | GGUF | Cuantizaciones con imatrix y métricas KL publicadas |
| microsoft/Phi-4-reasoning (BF16) | 14,66 B | no disponible | MIT | safetensors | Modelo base de referencia, requiere ~29 GB en BF16 |
| Modelos comparables de ~14B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de alternativas en la información proporcionada |

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4,5 bits por peso (IQ1, IQ2, IQ3) están marcadas como "pending" por el autor y no tienen métricas de calidad publicadas; su uso en producción conlleva riesgo de degradación no cuantificada.
- La divergencia KL aumenta de forma notable en Q2_K (0,127) y Q3_K_M (0,034), lo que puede afectar a tareas de razonamiento sensibles a la precisión.
- No se especifican los idiomas soportados; no se puede garantizar un rendimiento adecuado en castellano sin evaluación previa.
- Riesgo de alucinación inherente a los modelos de lenguaje, no mitigado por la cuantización.
- Sesgos conocidos del modelo base: no documentados en la información proporcionada.
- La licencia MIT permite uso comercial, pero se recomienda verificar los términos del modelo base microsoft/Phi-4-reasoning.
- El contexto de 32K requiere memoria KV adicional significativa; en GPUs de 24 GB con Q8_0 el margen es ajustado.
- El repositorio ocupa 131,7 GB en total; descargar solo el archivo de cuantización necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggerganov/llama.cpp
