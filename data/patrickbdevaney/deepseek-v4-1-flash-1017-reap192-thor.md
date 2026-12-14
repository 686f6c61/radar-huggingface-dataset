# patrickbdevaney/DeepSeek-V4.1-Flash-1017-REAP192-Thor

## Resumen

DeepSeek-V4.1-Flash-1017-REAP192-Thor es una compilación podada y recuantizada del modelo multimodal DeepSeek-V4.1-Flash-1017, publicada por el desarrollador independiente patrickbdevaney. El modelo original, de arquitectura Mixture of Experts (MoE) con 40 capas de decodificador, se reduce de 384 expertos enrutados por capa a solo 192, aplicando la técnica REAP (expert pruning) y recuantizando los expertos restantes a K-quant de 2,83 bits por peso. El objetivo es hacer viable el despliegue de un modelo de gran tamaño en un único dispositivo NVIDIA Jetson AGX Thor con 128 GB de memoria unificada.

La compilación se almacena en un formato propietario denominado `thor-v1`, que mantiene las capas densas (atención, compresor, indexador, experto compartido) en FP8 E4M3, el router y los embeddings en BF16, y los expertos enrutados en bloques K-quant. Incluye además una superposición opcional NVFP4 para las capas densas. El modelo conserva la torre de visión ViT de 32 capas y las tres capas de decodificación especulativa DSpark/MTP del modelo base, lo que permite generar entre 25,1 y 40,2 tokens por segundo en el hardware objetivo.

La relevancia de esta ficha radica en que documenta un caso de estudio sobre poda de expertos en modelos MoE de gran escala y su empaquetado para hardware edge. No obstante, el propio autor reconoce que esta compilación no supera su puerta de calidad preinscrita en dos cláusulas (concordancia top-1 de 0,7756 frente a un mínimo de 0,78, y no supera a un conjunto aleatorio en la métrica kl32), y que dichas cláusulas fueron eximidas a posteriori. Existe además una compilación posterior (U312-Thor) que el autor recomienda por encima de esta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (DeepSeek-V4.1-Flash): 40 capas de decodificador, hidden 5120, Engram en capas 1 y 14, hyper-conexiones de 4 flujos, ViT de 32 capas |
| Parametros totales | No disponible (no se indica el recuento total; el repo ocupa 118,4 GB) |
| Parametros activos | 192 de 384 expertos enrutados por capa, 6 activos, más 1 experto compartido |
| Longitud de contexto | 1.048.576 tokens en la configuración base; el servidor limita por defecto a 32.768 (`SEQMAX`); calidad no evaluada más allá de 8K |
| Tipos de cuantizacion | Expertos enrutados: K-quant (Q3_K y Q2_K) a 2,828 bpw con redondeo GPTQ; capas densas: FP8 E4M3 con escalas E8M0; router, embeddings y cabeza: BF16; normas y hyper-conexiones: F32; superposición opcional NVFP4 para densas; capas MTP en MXFP4 |
| Idiomas soportados | Inglés (según la model card y los tags del repositorio) |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | `thor-v1` (safetensors por capa: `globals.safetensors`, `layer-00..39.safetensors`, `mtp-0/1/2.safetensors`, `vision.safetensors`, `overlay_nvfp4/L00..L39.safetensors`), más manifiesto `thor.json` y `reap_keepset.json` |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1017 es un transformer MoE con 40 capas de decodificador, dimensión oculta de 5120 y una arquitectura de hyper-conexiones de 4 flujos. Incorpora módulos Engram en las capas 1 y 14, que en esta compilación permanecen en NVMe y se leen por token, lo que permite que los 106,9 GiB de la compilación quepan en la memoria unificada del Jetson AGX Thor. La torre de visión es un ViT de 32 capas con alineador, mantenido en BF16 sin cambios respecto al modelo base. Las tres capas de decodificación especulativa DSpark/MTP (128 expertos MXFP4 cada una) también se conservan intactas del modelo base.

Esta compilación no entrena el modelo: aplica poda de expertos REAP (192 de 384 expertos enrutados por capa, usando el keep-set de la variante REAP192-MXFP4) y recuantiza los expertos restantes a K-quant con redondeo de error GPTQ. Las capas protegidas (0, 1, 2, 8, 14, 20, 37, 38, 39) usan Q3_K en ambos grupos de proyección, y las capas 28, 29 y 36 usan Q3_K para `w2`; el resto emplea Q2_K. El autor indica que el "heal" (ajuste posterior a la poda) fue rechazado, con ganancia 1,0 en todas las capas. No se documentan en la información disponible los datos de entrenamiento originales, el número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multimodal: pipeline `image-text-to-text`, con torre ViT de 32 capas y alineador conservados del modelo base.
- Razonamiento multi-paso y agentes: la arquitectura MoE con 6 expertos activos y las capas DSpark/MTP permiten decodificación especulativa (K=3) para acelerar la generación.
- Tool calling / function calling: la model card menciona una evaluación específica de "tool-call decision-token kl32" sobre 2.122 llamadas retenidas, lo que indica soporte de decisión de llamadas a herramientas.
- Generación de código: se evalúa con KernelBench L1 y se reporta truncación en generación larga de código.
- Capacidades multilingües: limitadas al inglés según la model card y los tags; el autor excluyó el multilingüe del test de superación aleatoria.
- Contexto largo: hasta 1.048.576 tokens en la configuración base, aunque el servidor limita a 32.768 por defecto y la calidad solo se evaluó hasta 8K.
- Decodificación especulativa DSpark/MTP integrada, con 25,1–40,2 tok/s medidos en Jetson AGX Thor.

## Casos de uso

- Despliegue en edge con Jetson AGX Thor: el formato `thor-v1` y los 106,9 GiB permiten ejecutar un modelo MoE multimodal de gran tamaño en un único dispositivo de 128 GB de memoria unificada, leyendo las tablas Engram desde NVMe por token.
- Asistente multimodal con imagen y texto: el pipeline `image-text-to-text` y el ViT de 32 capas permiten tareas de descripción de imágenes, VQA o extracción de información de documentos en entornos con recursos limitados.
- Agente con tool calling en producción: la evaluación de tokens de decisión de llamadas a herramientas (kl32 0,1469 sobre 2.122 llamadas) permite integrar el modelo en flujos de agente que deciden cuándo invocar funciones externas.
- Generación de código asistida: útil para autocompletado y generación de kernels (KernelBench L1 0,32 en la compilación REAP192 según la comparativa del autor), aunque con truncación del 0,116 en generación larga.
- Investigación sobre poda de expertos: sirve como artefacto reproducible para estudiar el impacto de REAP en la fidelidad respecto al modelo sin podar, con métricas kl32 y tasas de paso por dominio.
- Prototipado de decodificación especulativa: las capas DSpark/MTP permiten medir el rendimiento de la especulación K=3 en hardware edge (25,1–40,2 tok/s frente a 25,3 tok/s en decodificación plana).
- Evaluación de cuantización K-quant en MoE: el manifiesto `thor.json` documenta por tensor el dtype, tipo de cuantización y forma, lo que facilita estudios de precisión y errores de redondeo.

## Benchmarks y rendimiento

| Metrica | REAP192-Thor (esta compilacion) | U312-Thor (recomendada por el autor) |
|---|---|---|
| L1 kl32 (69 filas retenidas) | 0,764 | 0,490 |
| Tool-call decision-token kl32 (2.122 llamadas) | 0,1469 | 0,0649 |
| Tasa de paso agrupada por dominio (1.922 items) | 0,407 | 0,460 |
| Guard (McNemar p 8,4e-08) | 0,744 | 0,816 |
| Truncacion en generacion larga de codigo | 0,116 | 0,163 |
| KernelBench L1 | 0,32 | 0,18 |
| Concordancia top-1 | 0,7756 (minimo exigido 0,78) | No disponible |
| Decodificacion en Jetson AGX Thor (2026-10-30) | 25,3 tok/s plana; 25,1–40,2 con DSpark K=3 | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 106,9 GiB para la compilación principal más 3,42 GiB de la superposición NVFP4 opcional; requiere un dispositivo con al menos 128 GB de memoria unificada.
- GPU recomendada: NVIDIA Jetson AGX Thor (sm_110a) exclusivamente; el layout `thor-v1` no lo lee ningún otro runtime.
- GPU de consumo: no cabe en GPU de consumo convencionales (RTX 4090 con 24 GB, etc.); el modelo está diseñado para el Jetson AGX Thor.
- Despliegue: servidor CUDA propietario `deepseek-v4.1-flash-cuda-server`; no hay soporte para vLLM, llama.cpp, Ollama ni TGI en este formato.
- Almacenamiento: las tablas Engram residen en NVMe y se leen por token, por lo que se requiere almacenamiento NVMe con latencia adecuada.
- Latencia y throughput: 25,3 tok/s en decodificación plana y 25,1–40,2 tok/s con especulación DSpark K=3, medidos el 2026-10-30.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Runtime | Licencia | Notas |
|---|---|---|---|---|---|---|
| REAP192-Thor (esta compilacion) | 192/384 expertos por capa, 6 activos | 1.048.576 (servidor 32.768) | `thor-v1` | CUDA server, Jetson AGX Thor | MIT | Falla la puerta de calidad preinscrita; 25,3 tok/s plana |
| REAP192-GGUF | Misma poda REAP192 | No disponible | GGUF | llama.cpp (presumiblemente) | MIT | No disponible en detalle |
| U312-Thor | Poda distinta (U312) | No disponible | `thor-v1` | CUDA server, Jetson AGX Thor | MIT | Recomendada por el autor; mejor kl32 y tasa de paso, peor en código |
| DeepSeek-V4.1-Flash-1017 (base) | 384 expertos por capa | 1.048.576 | Original | No disponible | MIT | Modelo sin podar; referencia de fidelidad |

## Limitaciones y advertencias

- Falla la puerta de calidad preinscrita: concordancia top-1 de 0,7756 frente al mínimo de 0,78, y no supera a un conjunto aleatorio en kl32; ambas cláusulas fueron eximidas por el propietario después del resultado.
- La puerta de corrección capa por capa de CUDA también falló según el registro (89,1% de desacuerdos fueron casi-empates frente a la regla del 90%), y el propietario la eximió.
- Riesgo de alucinación y degradación por la poda agresiva (192 de 384 expertos) y la cuantización a 2,828 bpw; la fidelidad respecto al modelo sin podar es limitada.
- Idiomas: solo inglés según la model card; el multilingüe se excluyó del test de superación aleatoria.
- Contexto: aunque la configuración base admite 1.048.576 tokens, el servidor limita a 32.768 por defecto y la calidad no se evaluó más allá de 8K tokens.
- Licencia MIT heredada del modelo base; verificar las condiciones del modelo original DeepSeek-V4.1-Flash-1017 para uso comercial.
- Formato propietario `thor-v1`: solo lo lee el servidor CUDA del autor; no hay portabilidad a otros runtimes.
- El autor recomienda una compilación posterior (U312-Thor) que supera a esta en kl32 y tasa de paso, aunque empeora en generación larga de código.

## Enlaces

- Hugging Face: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-REAP192-Thor
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Variante REAP192-MXFP4: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-REAP192-MXFP4
- Compilación recomendada U312-Thor: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-U312-Thor
- Servidor CUDA: https://github.com/patrickbdevaney/deepseek-v4.1-flash-cuda-server
- Repositorio del proyecto: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor
- Propuesta de formato: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor/blob/main/cuda/FORMAT_PROPOSAL.md
- Write-up S10: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor/blob/main/docs/S10_WRITEUP.md
- Puntuaciones de evaluación U312: https://huggingface.co/datasets/patrickbdevaney/DeepSeek-V4.1-Flash-1017-U312-eval-scores
