# superbolt-labs/Qwen4-35B-A3B-GGUF

## Resumen

`superbolt-labs/Qwen4-35B-A3B-GGUF` es un repositorio de cuantizaciones GGUF no uniformes publicado por superbolt-labs. La información disponible presenta una discrepancia relevante: el identificador del repositorio apunta a un supuesto Qwen4-35B-A3B, pero la model card, la etiqueta `base_model` y la relación `quantized` lo vinculan de forma explícita a `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`, un modelo denso de 42 capas. Esta ficha describe el artefacto tal como lo declara su autor, señalando esa inconsistencia.

El valor técnico del repositorio está en su método de cuantización: perfilado de sensibilidad Model X-Ray sobre 643 tensores de peso (32 valores atípicos identificados), promoción de bloques sensibles (`[0, 1, 8, 9, 22, 23]`) un nivel de precisión, anclaje de `token_embd` en BF16 y calibración on-policy con una matriz de importancia de 120 fragmentos en GPU. Se ofrecen diez variantes, desde `SB-Q8_0` (8,04 GiB) hasta `SB-IQ1_M` (4,19 GiB), verificadas con divergencia KL en cinco dominios.

Es relevante para desarrolladores que necesitan ejecutar el modelo base en hardware de consumo (16-32 GB de VRAM) con pérdida de calidad medida y documentada, en lugar de cuantizaciones uniformes sin verificación. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es de 1,3 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso, 42 capas (según model card del artefacto) |
| Parámetros totales | no disponible (el recuento no está verificado y no debe inferirse del identificador del repo) |
| Parámetros activos | no aplica (modelo denso según la model card; el identificador "A3B" no está confirmado) |
| Longitud de contexto | no disponible de forma explícita; la matriz de hardware menciona escenarios de 32K y 128K agentes |
| Tipos de cuantización | GGUF: Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, IQ4_XS, Q3_K_XL, IQ3_XXS, Q2_K_XL, IQ2_XXS, IQ1_M |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, ik_llama.cpp, Ollama, LM Studio, vLLM, SGLang) |

## Arquitectura y entrenamiento

El modelo base declarado es `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`, descrito en la model card como denso y de 42 capas. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card menciona bloques MTP (multi-token prediction) especulativos, aunque indica que no se han bloqueado a precisión mínima en esta build ("None").

La innovación destacable está en el proceso de cuantización, no en el entrenamiento. Model X-Ray escanea 643 tensores 2D, marca 32 tensores atípicos de alta curtosis y eleva un nivel de precisión los bloques `[0, 1, 8, 9, 22, 23]`; mantiene `token_embd` en BF16. La calibración on-policy combina rollouts auténticos del modelo con un corpus multidominio disjunto verificado por SHA-256 para construir una matriz de importancia de 120 fragmentos en GPU. La verificación mide divergencia KL forward y acuerdo Top-1 frente a logits de referencia BF16 en ocho fragmentos por dominio (`coding`, `chat`, `long_context`, `math`, `tool_use`).

## Capacidades

- Generación de texto conversacional (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Razonamiento y matemáticas: la verificación KL incluye dominios `math` y `long_context`, lo que indica cobertura esperada en esas tareas.
- Generación de código: dominio `coding` evaluado en la verificación.
- Uso de herramientas: dominio `tool_use` evaluado en la verificación; no se detalla el mecanismo de function calling.
- Contexto largo: la matriz de hardware contempla ventanas de 32K y despliegues de agentes con 128K.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Despliegue local en GPU de consumo: con `SB-Q5_K_XL` (6,21 GiB, tier Platinum, KLD medio 0,01896 y Top-1 del 96,00 %) cabe en tarjetas de 16 GB como la RTX 4080 o 5080, dejando espacio para KV cache en BF16 de hasta 39K tokens según la tabla del autor.
- Chat interactivo de 32K tokens en 24 GB: `SB-Q8_0` (8,04 GiB) permite 86K tokens de KV en BF16 o 162K en Q8_0 en una RTX 3090 o 4090, adecuado para asistentes conversacionales con historial extenso.
- Agentes multi-paso con contexto de 128K: en 32 GB (RTX 5090 o Mac de 32 GB), `SB-Q8_0` con KV en Q4_0 admite hasta tres agentes simultáneos según la tabla de ajuste de hardware.
- Servicio de inferencia en servidor con vLLM o SGLang: las builds GGUF son compatibles con ambos motores, lo que permite servir el modelo en un pipeline de producción con cuantización Q8_0 para máxima fidelidad (KLD medio 0,00459).
- Evaluación de código en CI/CD: la variante `SB-Q4_K_XL` (5,86 GiB, tier Gold, KLD en coding de 0,0302) ofrece un equilibrio entre tamaño y calidad para tareas de generación de código en máquinas con 16 GB.
- Prototipado en equipos con poca VRAM: `SB-IQ4_XS` (5,62 GiB, KLD medio 0,06606) o `SB-Q3_K_XL` (5,40 GiB) permiten ejecutar el modelo en entornos restringidos, aceptando mayor degradación (Top-1 del 79,34 % en Q3_K_XL).
- Integración en Ollama o LM Studio: el formato GGUF y la compatibilidad declarada con llama.cpp permiten distribuir el modelo a usuarios finales sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K). Sí publica métricas de fidelidad de cuantización (divergencia KL y acuerdo Top-1 frente a BF16):

| Variante | Tamaño | KLD coding | KLD chat | KLD long ctx | KLD math | KLD tool | KLD medio | Top-1 | Tier |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `SB-Q8_0` | 8,04 GiB | 0,0021 | 0,0072 | 0,0086 | 0,0031 | 0,0020 | 0,00459 | 98,34 % | Platinum |
| `SB-Q6_K_XL` | 6,75 GiB | 0,0039 | 0,0108 | 0,0154 | 0,0044 | 0,0046 | 0,00782 | 97,53 % | Platinum |
| `SB-Q5_K_XL` | 6,21 GiB | 0,0135 | 0,0292 | 0,0315 | 0,0099 | 0,0107 | 0,01896 | 96,00 % | Platinum |
| `SB-Q4_K_XL` | 5,86 GiB | 0,0302 | 0,0613 | 0,0707 | 0,0285 | 0,0356 | 0,04525 | 93,76 % | Gold |
| `SB-IQ4_XS` | 5,62 GiB | 0,0456 | 0,0804 | 0,1120 | 0,0409 | 0,0515 | 0,06606 | 92,25 % | Silver |
| `SB-Q3_K_XL` | 5,40 GiB | 0,3459 | 0,6103 | 0,7776 | 0,3141 | 0,3353 | 0,47662 | 79,34 % | Extreme |
| `SB-IQ3_XXS` | 4,80 GiB | 0,2193 | 0,3293 | 0,4049 | 0,1579 | 0,2064 | 0,26355 | 84,38 % | Extreme |
| `SB-Q2_K_XL` | 4,97 GiB | 0,3589 | 0,6500 | 0,7692 | 0,3025 | 0,4566 | 0,50745 | 78,42 % | Extreme |
| `SB-IQ2_XXS` | 4,30 GiB | 1,0104 | 1,7011 | 2,3488 | 0,8373 | 1,1403 | 1,40759 | 64,11 % | Extreme |
| `SB-IQ1_M` | 4,19 GiB | 1,5206 | 2,4456 | 3,2888 | 1,2439 | 1,5698 | 2,01376 | 55,36 % | Extreme |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada: de 4,19 GiB (`SB-IQ1_M`) a 8,04 GiB (`SB-Q8_0`) solo para pesos; hay que sumar la KV cache según contexto y precisión de la misma.
- GPU de 16 GB (RTX 4080, RTX 5080 o Mac de 16 GB): `SB-Q8_0` con KV en BF16 permite hasta 39K tokens; en Q8_0, 74K; en Q4_0, 140K.
- GPU de 24 GB (RTX 3090, RTX 4090): `SB-Q8_0` con KV en BF16 permite 86K tokens; en Q8_0, 162K; en Q4_0, 306K.
- GPU de 32 GB (RTX 5090 o Mac de 32 GB): `SB-Q8_0` con KV en BF16 permite 133K tokens; en Q8_0, 251K; en Q4_0, 475K.
- Cabe en GPU de consumo: sí, desde tarjetas de 16 GB con `SB-Q8_0`; las variantes IQ4_XS y Q4_K_XL reducen el requisito a unos 6 GiB de pesos.
- Opciones de despliegue: llama.cpp, ik_llama.cpp, Ollama, LM Studio, vLLM y SGLang (según la model card).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `superbolt-labs/Qwen4-35B-A3B-GGUF` | no disponible (base declarada: Nemotron-3.5-Bolt-E4B, denso, 42 capas) | no disponible (escenarios de 32K y 128K en la tabla de hardware) | apache-2.0 | GGUF, 10 variantes | Cuantización no uniforme con verificación KLD en 5 dominios |
| `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16` | no disponible | no disponible | no disponible | BF16 en Hugging Face | Modelo base de referencia; sin cuantizar |
| Cuantizaciones GGUF uniformes del mismo base | no disponible | no disponible | apache-2.0 | GGUF | Sin perfilado de sensibilidad ni verificación KLD publicada en la información disponible |

No se dispone de datos suficientes para comparar con Qwen4-35B-A3B u otros modelos de la misma categoría; el identificador del repositorio no coincide con el modelo base declarado.

## Limitaciones y advertencias

- Discrepancia de identidad: el nombre del repositorio (`Qwen4-35B-A3B-GGUF`) no coincide con el modelo base declarado (`nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`, denso). No debe asumirse que el artefacto corresponde a un Qwen4 MoE de 35B con 3B activos.
- El recuento de parámetros no está verificado; no deben inferirse tamaño de pesos ni requisitos de VRAM a partir del identificador.
- Las variantes de tier Extreme muestran degradación severa: `SB-IQ1_M` alcanza un KLD medio de 2,01376 y un Top-1 del 55,36 %; `SB-IQ2_XXS`, 1,40759 y 64,11 %. No son adecuadas para producción sin validación específica.
- `SB-Q3_K_XL` presenta un KLD medio de 0,47662 y Top-1 del 79,34 %, peor que `SB-IQ3_XXS` (0,26355 y 84,38 %) pese a ser más grande; la elección por tamaño no garantiza mejor calidad.
- El dominio `long_context` es el más degradado en todas las variantes (por ejemplo, 0,0707 en Q4_K_XL frente a 0,0302 en coding).
- Riesgo de alucinación y sesgos: no disponible; no hay evaluación de seguridad ni de sesgos en la información proporcionada.
- Idiomas soportados: no disponible.
- Licencia apache-2.0 declarada para el artefacto; deben verificarse las condiciones del modelo base antes de uso comercial.
- Repositorio sin tracción (0 descargas, 0 likes) y creado en diciembre de 2026; no hay evidencia de mantenimiento continuado.
- La model card está truncada en la sección de ajuste de hardware, por lo que faltan filas de la matriz de despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Hilo de Reddit sobre Qwen4-35B-A3B (benchmarks y evaluaciones): http://go/v1/AR4YoxX0NG5-ayI3LAF0odH4kIccAxOf67oG9grtgx7IiAoP4qgc4LrEU3g8dXEXIYvg1MtY8ZlIvHpdjkldHtRQiysxzvtsIiVV-jX26PKNTcw4zt1sFlaloSPCWyqGTORUz1E9iieh3D5eIkz6FMXZ0Onj_1kcXIuLwdmUUIwbqQqEZttERyn8_IixNWoqh8aPzzygOjU3hHQxMvtwF6LtJv821s3zChDJCLNosMKe2EH3M4p7081ERKKiuZWVzNKEKcwRMnGN7gHv21WoymXMPgo
