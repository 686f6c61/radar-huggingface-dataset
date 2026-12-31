# Pearcenator/DeepSeek-V4.1-Flash-1214-IQ3R-4R-3.19bpw-Radiance

## Resumen

DeepSeek-V4.1-Flash-1214-IQ3R-4R-3.19bpw-Radiance es una cuantización mixta de 3 y 4 bits del modelo base DeepSeek-V4.1-Flash-1214, publicada por el usuario Pearcenator dentro del ecosistema de cuantización Radiance. El contenedor combina pesos MoE cuantizados con GPTQ (formato IQR-V4 trellis) a una tasa medida de 3,19 bits por peso y un tamaño total en disco de 439,34 GB, manteniendo sin tocar la tabla Engram n-gram en FP8 nativo (202,8 GB) y el drafter especulativo DSpark en MXFP4 nativo (7,22 GB).

El modelo resuelve el problema de desplegar un Mixture-of-Experts de gran tamaño en hardware con VRAM limitada: los pesos activos no pertenecientes a Engram ocupan 236,5 GB y caben íntegramente en VRAM y RAM en configuraciones TP4 (128 GB de VRAM y 192-256 GB de RAM) o TP2 (64 GB de VRAM y 256 GB de RAM) sin desbordamiento de expertos. La tabla Engram se transmite desde NVMe mediante `ngram-placement: disk`, con 0 VRAM y 0 RAM requeridas.

Es relevante ahora por su enfoque específico de calibración: GPTQ desde cero con 15.680 Hessianos RADGRAM2 por experto sobre un corpus de 3,53 millones de tokens, orientado a razonamiento general, ingeniería de software y flujos agénticos, no a roleplay ni ficción creativa. La ficha del autor reporta una fidelidad del 98,75 % (KLD medio de 0,01259) frente al checkpoint nativo sin cuantizar en turnos de asistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts) con atención MLA, memoria Engram n-gram y drafter especulativo DSpark; modelo base DeepSeek-V4.1-Flash-1214 |
| Parametros totales | No disponible (el contenedor Radiance no declara el recuento de parámetros; se reporta tamaño en disco de 439,34 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible de forma explícita; el autor menciona evaluación en long-context de 32K-64K |
| Tipos de cuantizacion | Mixta IQ3R-4R (IQR-V4 trellis) con GPTQ; `u4`/`u3` en expertos enrutados, `i8a8h` en trunk denso y LM head, `q8_0` en embeddings, F32 en routers, norms y mHC; FP8 nativo en Engram; MXFP4 nativo en drafter DSpark |
| Idiomas soportados | No disponibles (el corpus de calibración incluye tareas multilingües, pero no se listan idiomas) |
| Licencia | other |
| Formato de pesos | Contenedor Radiance (`.rad`); repositorio de 439,3 GB con librería `radiance` |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base DeepSeek-V4.1-Flash-1214, un Mixture-of-Experts con atención MLA (Multi-head Latent Attention) y un mecanismo de memoria Engram n-gram que opera como tabla de memoria de 202,8 GB en FP8 nativo. El sistema de inferencia incluye un drafter especulativo DSpark de 3 capas y 5 tokens en MXFP4 nativo, destinado a decodificación especulativa con máxima tasa de aceptación. Se preservan en precisión completa F32 los routers MoE, las layer norms y los pesos de hiperconexión (mHC).

La cuantización no parte del checkpoint nativo de forma convencional: se cuantiza con GPTQ desde cero sobre 15.680 Hessianos RADGRAM2 por experto recogidos en las 40 capas del modelo, empleando un corpus de calibración de 3,53 millones de tokens compuesto por un 45 % de conocimiento generalista (médico, legal, financiero, científico, multilingüe y analítico), un 43 % de ingeniería (código de sistemas, SQL/ETL, trazado de contexto largo de 32K-64K, SVG/WebGL y operaciones) y un 12 % de flujos agénticos (tool calling en DSML/JSON y matemáticas con cadena de pensamiento). La evaluación de fidelidad se realizó en 4× AMD Radeon AI PRO R9700 (128 GB de VRAM, gfx1201) con un límite estricto de 210 W y las herramientas RadianceTP4-Lab v2.13.0 sobre ROCm 10.1.

## Capacidades

- Generación de texto y razonamiento general, con foco en dominios analíticos (médico, legal, financiero, científico).
- Matemáticas y razonamiento con cadena de pensamiento, calibrrado sobre el dominio Math & Chain-of-Thought.
- Generación de código políglota y sistemas, incluyendo SQL y ETL, calibrado sobre el dominio Polyglot Code & Systems.
- Trazado en contexto largo (32K-64K), validado con fidelidad del 99,48 % en Top-1 en esa franja.
- Generación de artefactos SVG, WebGL y tareas de operaciones.
- Tool calling y function calling en formatos DSML y JSON, orientado a flujos agénticos multi-paso.
- Capacidades multilingües incluidas en el corpus de calibración, sin lista oficial de idiomas.
- Decodificación especulativa mediante el drafter DSpark nativo MXFP4, integrado en el contenedor.
- Memoria Engram n-gram accesible por streaming desde disco.
- No orientado a roleplay ni ficción creativa (excluidos intencionalmente del corpus de calibración).

## Casos de uso

- Razonamiento y análisis documental en dominios regulados: el modelo se calibró con un 45 % de datos médicos, legales, financieros y científicos, lo que permite usarlo en extracción y resumen de contratos o informes con menor deriva respecto al checkpoint nativo.
- Asistentes de ingeniería de software: el 43 % del corpus de calibración es código de sistemas y SQL/ETL, de modo que el modelo es adecuado para generación y revisión de código y consultas de bases de datos dentro de pipelines de desarrollo.
- Trazado de incidentes y análisis en contexto largo: su fidelidad medida en la franja de 32K-64K es del 99,48 % en Top-1, lo que lo hace apto para depurar logs extensos y código de varias decenas de miles de tokens.
- Agentes con tool calling estructurado: el 12 % del corpus corresponde a tool calling en DSML y JSON, orientado a cadenas de razonamiento con invocación de herramientas en entorno de producción.
- Generación de visualizaciones y artefactos web: el dominio SVG/WebGL está incluido explícitamente en la calibración, útil para pipelines que producen gráficos o escenas web.
- Despliegue en servidores con VRAM limitada: al requerir 236,5 GB de pesos activos y transmitir la tabla Engram desde NVMe, permite servir el modelo en configuraciones TP2 (64 GB de VRAM) o TP4 (128 GB de VRAM) sin desbordamiento de expertos.
- Operaciones sobre hardware AMD: el contenedor se construyó y verificó en 4× Radeon AI PRO R9700 con ROCm, por lo que encaja en entornos ROCm sin depender exclusivamente de CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. En su lugar, la model card proporciona métricas de fidelidad de la cuantización frente al checkpoint nativo sin cuantizar:

| Métrica | Posiciones | Valor | Fidelidad | Top-1 |
|---|---:|---:|---:|---:|
| Todos los turnos de asistente | 59.866 | KLD medio 0,01259 | 98,75 % | 96,94 % |
| Evaluación no-prompt combinada | 110.147 | KLD medio 0,01954 | 98,06 % | 95,89 % |
| Perplejidad | — | 3,2657 (frente a 3,2564 nativo) | 1,0029× | — |
| Math & Chain-of-Thought | — | KLD 0,00322 | — | 97,44 % |
| Long-Context 32K-64K | — | KLD 0,00391 | — | 99,48 % |
| Polyglot Code & Systems | — | KLD 0,00529 | — | 98,74 % |
| SVG, WebGL & Operations | — | KLD 0,00789 | — | 97,46 % |
| Agent Tools, DSML & JSON | — | KLD 0,01004 | — | 97,05 % |
| FineWeb/DCLM | — | KLD 0,02506 | — | — |
| WikiText-2 | — | KLD 0,03731 | — | — |

El proyecto impone un techo máximo de KLD medio de 0,035 en todos los modelos de producción, que el autor reporta cumplido en todos los dominios evaluados.

## Requisitos de hardware

- VRAM estimada: 236,5 GB de pesos activos no Engram; la tabla Engram de 202,8 GB se sirve por streaming desde NVMe con 0 VRAM y 0 RAM.
- Configuración de referencia: TP4 sobre 4× AMD Radeon AI PRO R9700 (128 GB de VRAM) con 192-256 GB de RAM, a 210 W por GPU.
- Configuración mínima reportada: TP2 con 64 GB de VRAM y 256 GB de RAM, sin desbordamiento de expertos.
- GPU recomendadas: Radeon AI PRO R9700 (gfx1201); el autor no reporta compatibilidad verificada con GPUs NVIDIA (A100, H100, RTX 4090).
- No cabe en GPU de consumo individual dado el tamaño de los pesos activos.
- Almacenamiento: 439,34 GB en disco (409,17 GiB), con requisito de NVMe para el streaming de Engram.
- Despliegue: contenedor Radiance (`.rad`) mediante RadianceTP4-Lab v2.13.0 sobre ROCm 10.1 y Clang 24, con `tp-wire: exact`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos alternativos de la misma categoría en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-IQ3R-4R-3.19bpw-Radiance | No disponible | No disponible (evaluado en 32K-64K) | other | Hugging Face (0 descargas, 0 likes) |
| DeepSeek-V4.1-Flash-1214 (base sin cuantizar) | No disponible | No disponible | No disponible | Hugging Face, como modelo base referenciado |
| Otras cuantizaciones de DeepSeek-V4.1 | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia "other": no se detallan los términos exactos en la información disponible; hay que consultar el archivo de licencia antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la captura; modelo recién publicado, sin validación externa.
- La cuantización es agresiva (3,19 bpw) y la fidelidad reportada es auto-evaluada por el autor frente al checkpoint nativo; no hay mediciones independientes de benchmarks estándar.
- La tabla Engram de 202,8 GB se sirve desde NVMe; en almacenamiento no NVMe o con latencia alta el rendimiento puede degradarse notablemente.
- El despliegue documentado es solo sobre ROCm y hardware AMD Radeon R9700; no hay guía de despliegue para CUDA.
- El modelo no está calibrado para roleplay ni ficción creativa, y su uso en esos dominios puede presentar mayor deriva.
- Riesgo de alucinación: no se han publicado evaluaciones de casos reales ni tasas de alucinación; el KLD medio de 0,01954 en evaluación no-prompt sugiere deriva cuantitativa pequeña pero no evalúa robustez factual.
- Vocabulario de 129.280 tokens y tasas de fidelidad por dominio; el dominio WikiText-2 muestra un KLD de 0,03731, por encima del techo de 0,035 declarado para modelos de producción.
- No se listan sesgos conocidos, idiomas soportados ni limitaciones específicas de contexto más allá de la evaluación en 32K-64K.
- El proyecto sigue instrucciones de calibración estrictas y el autor exige 0 % de cuantización u1/u2; cualquier re-cuantización modificada debería revalidarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pearcenator/DeepSeek-V4.1-Flash-1214-IQ3R-4R-3.19bpw-Radiance
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Herramienta de despliegue RadianceTP4-Lab: https://github.com/Pearcenator/RadianceTP4-Lab
