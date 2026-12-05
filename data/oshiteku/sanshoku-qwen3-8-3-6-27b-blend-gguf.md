# oshiteku/Sanshoku-Qwen3.8-3.6-27B-blend-GGUF

## Resumen

Sanshoku-Qwen3.8-3.6-27B-blend-GGUF es un modelo ternario experimental publicado por el usuario independiente oshiteku en Hugging Face. Se obtiene destilando un merge de Qwen3.6-27B y Qwen3.8-27B (el merge original es de JetBrains) hacia pesos cuantizados de forma nativa en tres niveles {−1, 0, +1}, con entrenamiento QAT (quantization-aware training) contra el modelo fusionado. El resultado es un modelo de 27.320.697.856 parametros totales que ocupa apenas entre 6,3 y 8 GB en formato GGUF, lo que permite ejecutarlo en GPU de consumo.

La propuesta central es comprimir un modelo de clase 27B a un tamano de 2 bits ternarios manteniendo capacidades de agente, codigo y vision, a costa de una perdida notable de rendimiento en razonamiento abstracto y matematicas. El autor lo presenta como una alternativa mas rapida que Ternary-Bonsai-2-27B en tareas de agente de codigo (mismo score aproximado en un 60% del tiempo), aunque reconoce que queda por detras en varios benchmarks. Es relevante ahora porque explora el limite practico de la cuantizacion ternaria con QAT sobre modelos Qwen recientes y porque incluye soporte multimodal via un encoder de vision aparte.

El modelo esta pensado para despliegue local con llama.cpp, con tres empaquetados distintos (Q2_0, PQ2_0 y PTQ1_0) y un proyector multimodal FP16. La licencia es Apache-2.0 y los idiomas declarados son ingles y japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.6/Qwen3.8, con atencion lineal y bloque MTP; pesos ternarios {−1, 0, +1} en embedding, output head, MTP y capas lineales |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de llama-server de la model card) |
| Tipos de cuantizacion | Ternaria 2-bit nativa (Q2_0, PQ2_0, PTQ1_0); capas k/v de atencion y proyecciones alpha/beta de atencion lineal en F16 (191M parametros, ~0,7%) |
| Idiomas soportados | en, ja |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q2_0 8,03 GB; PQ2_0 7,61 GB; PTQ1_0 6,34 GB; mmproj-F16 0,93 GB) |

## Arquitectura y entrenamiento

El modelo parte de un merge de Qwen3.6-27B y Qwen3.8-27B y aplica cuantizacion ternaria con QAT. Cada peso se inicializa al nivel ternario mas cercano al intervalo entre sus valores en Qwen3.6 y Qwen3.8, agrupando los pesos en bloques de 128. El entrenamiento usa un estimador straight-through contra la distribucion top-32 de tokens del modelo fusionado, con aproximadamente 1.000 millones de tokens de datos de entrenamiento. La mayor parte de los pesos (embedding, output head, bloque MTP y capas lineales) queda en {−1, 0, +1}; solo las proyecciones k/v de atencion y las proyecciones alpha/beta de atencion lineal se mantienen en F16 (191M parametros, alrededor del 0,7% del total).

La arquitectura conserva rasgos de la familia Qwen: atencion con componentes lineales y un bloque MTP (multi-token prediction) que se usa para decodificacion especulativa. El modelo incluye un encoder de vision separado (mmproj-F16, 0,93 GB) que es un merge de los encoders de ambos modelos base en FP16, lo que habilita el pipeline image-text-to-text. No se documenta en la informacion disponible si hubo RLHF o DPO adicionales sobre el modelo ternario.

## Capacidades

- Generacion de texto conversacional en ingles y japones.
- Razonamiento con modo thinking activable (la model card menciona "thinking on" en la evaluacion).
- Codigo y tareas de agente de software, evaluado con mini-SWE-agent.
- Tool calling y function calling, evaluado con BFCL v3.
- Capacidades de agente multi-paso en entornos de codigo.
- Entrada de imagen via encoder de vision (pipeline image-text-to-text).
- Decodificacion especulativa mediante MTP (draft-mtp con 2 tokens de borrador).
- Traduccion en ambos sentidos en-ja / ja-en.

## Casos de uso

- Agente de codigo local: el modelo puede ejecutar tareas de resolucion de issues con mini-SWE-agent en una GPU de 20 GB, gracias a su huella de 7,6 GB y a la decodificacion especulativa MTP que eleva el throughput a unos 55-57 tok/s.
- Asistente de programacion en estaciones de trabajo sin GPU de datacenter: con Q2_0 o PQ2_0 cabe en una RTX 4000 Ada de 20 GB y deja margen para el contexto, lo que permite integrarlo en editores o CLI locales.
- Atencion al cliente en japones e ingles: el modelo mantiene un MT-Bench ja de 5,90 y BLEU de traduccion cercano al modelo BF16 (22,5 / 21,9 frente a 22,8 / 23,4), suficiente para respuestas conversacionales en produccion de bajo coste.
- Procesamiento de documentos con imagenes: al soportar image-text-to-text, puede extraer y resumir informacion de capturas, formularios o diagramas en un pipeline local.
- Tool calling en automatizaciones: con BFCL v3 de 75,0 puede integrarse como planificador de llamadas a APIs en flujos de agentes, aunque con menor fiabilidad que el modelo completo.
- Despliegue en entornos con memoria muy limitada: la variante PTQ1_0 de 6,34 GB permite ejecutar un modelo de 27B en GPUs de 8 GB, a costa de renunciar al MTP (decode + MTP cae a 39,5 tok/s).
- Traduccion tecnica en-ja / ja-en: util para documentacion y soporte interno donde no se requiere calidad de traduccion profesional.

## Benchmarks y rendimiento

Resultados medidos por el autor con swallow-evaluation-instruct (lighteval) y EvalScope, servidos con vLLM, reasoning effort low, T 0.6 / top-p 0.95 / top-k 20, thinking on.

| Benchmark | Sanshoku-Qwen3.8-3.6-27B-blend | Ternary-Bonsai-2-27B | Qwen3.8-27B BF16 |
|---|---:|---:|---:|
| Tamano | 7,6 GB | 7,2 GB | 54 GB |
| SWE-bench Verified (500) | 58,0 | 60,8 | 80,6 |
| SWE-bench Verified Mini (50) | 58 | 60 | no disponible |
| BFCL v3 | 75,0 | 73,9 | 76,0 |
| MATH-500 | 89,0 | 98,6 | 99,0 |
| AIME 2024+2025 (pass@1) | 35,0 | 87,5 | 82,9 |
| GPQA Diamond | 54,0 | 80,8 | 84,8 |
| MMLU-Pro (1.001) | 71,0 | 80,4 | 82,6 |
| LiveCodeBench v6 | 38,3 | 47,6 | 55,3 |
| HumanEval+ | 86,7 | 92,7 | 93,4 |
| IFEval (prompt strict) | 80,0 | 90,8 | 87,4 |
| IFBench | 36,7 | 63,0 | 50,3 |
| JMMLU (1.060) | 80,7 | 86,3 | 89,7 |
| MMLU-ProX ja (1.001) | 63,6 | 75,5 | 79,6 |
| JEMHopQA | 53,0 | 49,7 | 67,5 |
| JGPQA Diamond | 52,0 | 77,8 | 83,8 |
| MATH-100 ja | 81,8 | 96,0 | 96,0 |
| JHumanEval | 85,2 | 92,9 | 92,9 |
| M-IFEval ja | 53,5 | 62,8 | 65,7 |
| WMT20 en-ja / ja-en (BLEU) | 22,5 / 21,9 | 23,1 / 22,5 | 22,8 / 23,4 |
| MT-Bench ja | 5,90 | 6,19 | 7,07 |

Rendimiento medido en una RTX 4000 Ada (20 GB), con llama-bench pp512 y tg128:

| Formato | Runtime | Prefill (tok/s) | Decode (tok/s) | Decode + MTP (tok/s) |
|---|---|---:|---:|---:|
| Q2_0 | llama.cpp upstream | 1117 | 35,4 | 56,8 |
| PQ2_0 | fork PrismML | 1027 | 37,8 | 54,9 |
| PTQ1_0 | fork PrismML | 1002 | 40,4 | 39,5 |
| Qwen3.8-27B UD-Q4_K_M (16,5 GB) | llama.cpp upstream | 985 | 19,3 | 34,8 |

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 6,3 GB (PTQ1_0) a 8,0 GB (Q2_0) para los pesos, mas 0,93 GB del encoder de vision si se usa multimodal y el espacio para KV cache segun contexto.
- GPU recomendadas: RTX 4000 Ada (20 GB) es la plataforma de referencia del autor; cabe tambien en RTX 4090, RTX 3090, L4 y A100/H100 con holgura.
- GPU de consumo: si, en tarjetas de 8 GB o mas con la variante PTQ1_0; Q2_0 y PQ2_0 requieren alrededor de 8-10 GB para contexto corto.
- Despliegue: llama.cpp (upstream, commit f2cc728 probado) para Q2_0; fork de PrismML (commit bdc23b5) para PQ2_0 y PTQ1_0; llama-server con flags `-ngl 99 -c 32768 -fa on --jinja --spec-type draft-mtp --spec-draft-n-max 2`.
- Throughput estimado: prefill en torno a 1.000-1.100 tok/s en RTX 4000 Ada; decode de 35-40 tok/s sin MTP y 40-57 tok/s con MTP segun formato.
- No se documenta compatibilidad con vLLM, TGI u Ollama en la informacion disponible; la model card solo cubre llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Sanshoku-Qwen3.8-3.6-27B-blend | 27,3B (ternario) | 32.768 | 58,0 | 71,0 | Apache-2.0 | GGUF en HF |
| Ternary-Bonsai-2-27B | no disponible | no disponible | 60,8 | 80,4 | no disponible | GGUF en HF |
| Qwen3.8-27B BF16 | 27B | no disponible | 80,6 | 82,6 | no disponible | pesos completos y GGUF UD-Q4_K_M |
| Qwen3.8-27B UD-Q4_K_M | 27B (4-bit) | no disponible | no disponible | no disponible | no disponible | GGUF en HF (unsloth) |

La comparativa directa muestra que Sanshoku pierde entre 9 y 10 puntos en SWE-bench Verified frente a Ternary-Bonsai-2 y mas de 20 frente al BF16, pero gana ligeramente en BFCL v3 (75,0 frente a 73,9) y en velocidad de decodificacion con MTP frente al GGUF Q4_K_M (56,8 frente a 34,8 tok/s).

## Limitaciones y advertencias

- Rendimiento muy degradado en razonamiento abstracto y matematicas: AIME 2024+2025 cae a 35,0 frente a 87,5 de Ternary-Bonsai-2 y 82,9 del BF16; GPQA Diamond baja a 54,0.
- El propio autor lo califica de experimental y reconoce que queda por detras de Ternary-Bonsai-2-27B en varios benchmarks.
- Riesgo de alucinacion elevado en tareas de conocimiento y matematicas por la agresividad de la cuantizacion ternaria.
- Cobertura idiomatica limitada a ingles y japones; no se declara soporte de castellano.
- El contexto documentado es de 32.768 tokens en la configuracion de ejemplo; no se especifica si soporta ventanas mayores.
- Dos de los tres empaquetados (PQ2_0 y PTQ1_0) requieren un fork de llama.cpp (PrismML), lo que complica el mantenimiento en produccion.
- La variante PTQ1_0 pierde el beneficio del MTP (39,5 tok/s con MTP frente a 40,4 sin el), por lo que la decodificacion especulativa no aporta en ese formato.
- Licencia Apache-2.0, pero derivada de Qwen3.6-27B y Qwen3.8-27B; conviene verificar las condiciones de los modelos base para uso comercial. Es un modelo de comunidad, no una publicacion oficial de Qwen.
- No hay datos publicados sobre sesgos especificos del modelo ternario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oshiteku/Sanshoku-Qwen3.8-3.6-27B-blend-GGUF
- Write-up en ingles: https://posts.oshiteku.app/en/sanshoku-blend/
- Write-up en japones: https://posts.oshiteku.app/sanshoku-blend/
- Modelo base Qwen3.6-27B: https://huggingface.co/Qwen/Qwen3.6-27B
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Merge original de JetBrains: https://huggingface.co/JetBrains/Qwen3.8-3.6-27B-blend
- Ternary-Bonsai-2-27B: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- GGUF de Qwen3.8-27B (unsloth): https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Fork de llama.cpp de PrismML: https://github.com/PrismML-Eng/llama.cpp
- llama.cpp upstream (commit probado): https://github.com/ggml-org/llama.cpp/tree/f2cc7282ce0042641df55e0e563b75e824e2b647
- mini-SWE-agent: https://github.com/SWE-agent/mini-swe-agent
- Dataset SWE-bench Verified Mini: https://huggingface.co/datasets/MariusHobbhahn/swe-bench-verified-mini
- Harness de evaluacion swallow-evaluation-instruct: https://github.com/swallow-llm/swallow-evaluation-instruct
