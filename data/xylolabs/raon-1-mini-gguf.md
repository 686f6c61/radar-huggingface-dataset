# Xylolabs/Raon-1-mini-GGUF

## Resumen

Raon-1-mini-GGUF es la distribución en formato GGUF del modelo Raon-1-mini desarrollado por KRAFTON, publicada por Xylolabs. Se trata de una familia de cuantizaciones de un modelo de arquitectura Mixture of Experts (MoE) orientado a generación de texto conversacional, con soporte para coreano e inglés. Xylolabs se encarga únicamente de la conversión a GGUF y de la cuantización; los pesos originales son de KRAFTON.

El modelo base está pensado para ejecutarse con llama.cpp, y concretamente requiere el fork de KRAFTON (rama `raon-1-mini`, commit `e1647091f3f53c63c184c536d7b33b5958e60225` o posterior), lo que indica que incorpora operaciones o kernels no presentes en el llama.cpp upstream. La distribución incluye ocho niveles de cuantización (desde Q2_K hasta Q8_0), una importance matrix propia y un drafter DFlash2 para decodificación especulativa.

La relevancia de esta ficha radica en que permite desplegar un modelo MoE de gran tamaño en hardware de consumo mediante cuantización agresiva, con métricas de degradación publicadas (KL divergence y top-1 agreement) que permiten elegir el nivel de cuantización con criterio técnico en lugar de por intuición.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; detalles internos no disponibles |
| Parámetros totales | no disponible (el recuento del hub está sin verificar) |
| Parámetros activos | no disponible |
| Longitud de contexto | hasta 256K tokens según configuración de hardware (64K en GPU de 24 GB con KV en f16) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), más fichero `.imatrix` y drafter DFlash2 en GGUF |
| Modelo base | KRAFTON/Raon-1-mini |
| Tamaño del repositorio | 162,7 GB |

## Arquitectura y entrenamiento

La model card confirma que el modelo es de tipo MoE, pero no detalla el número de expertos, la dimensión oculta, el número de capas ni el total de parámetros activos por token. Tampoco se especifican los datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO). Lo que sí se documenta es el proceso de cuantización: Xylolabs partió de los pesos MXFP8 publicados por KRAFTON, los dequantizó a BF16 y generó los ficheros GGUF con una importance matrix (`Raon-1-mini.imatrix`, 164,21 MB) calculada específicamente para estos niveles.

Una innovación destacable es la inclusión de un drafter DFlash2 (`Raon-1-mini-dflash2-Q8_0.gguf`, 0,73 GB) para decodificación especulativa, que se usa junto al modelo objetivo Q8_0 con `--spec-type draft-dflash`, `--spec-draft-n-max 7` y muestreo probabilístico. El modelo requiere el fork de llama.cpp de KRAFTON, lo que sugiere modificaciones en la implementación de atención o en la gestión de expertos respecto al upstream.

## Capacidades

- Generación de texto conversacional multi-turno en coreano e inglés.
- Razonamiento y generación de texto general (pipeline `text-generation`, tag `conversational`).
- Ejecución local mediante llama.cpp con soporte de plantilla Jinja (`--jinja`).
- Decodificación especulativa con drafter DFlash2 para acelerar la inferencia.
- Compatibilidad declarada con endpoints (`endpoints_compatible` en los tags del hub).
- Capacidades de tool calling, function calling, agentes, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional en coreano e inglés: el modelo está entrenado para ambos idiomas y su naturaleza conversacional permite gestionar diálogos multi-turno; el contexto configurable de hasta 256K tokens facilita conversaciones con historial extenso.
- Despliegue en estación de trabajo con GPU de 24 GB: usando `Q4_K_S` (18,7 GB) cabe en una RTX 4090 o RTX 3090 con 64K de contexto en KV f16, lo que permite prototipar y validar el modelo sin infraestructura de centro de datos.
- Servicio de inferencia en una sola H100: con `Q8_0` (30,7 GB) y 256K de contexto se puede montar un endpoint de generación de texto con la máxima fidelidad de cuantización disponible en esta distribución.
- Aceleración de latencia en producción: combinando Q8_0 con el drafter DFlash2 se reduce el coste por token generado en cargas interactivas, útil para aplicaciones de chat en tiempo real.
- Evaluación comparativa de cuantizaciones: las tablas de KL y top-1 publicadas permiten a un equipo de MLOps elegir el nivel de cuantización en función de su presupuesto de memoria y su tolerancia a la degradación, sin necesidad de rebenchmarkear.
- Investigación sobre modelos MoE cuantizados: la disponibilidad de la importance matrix y de ocho niveles de cuantización facilita estudios sobre el impacto de la cuantización en modelos de mezcla de expertos.
- Procesamiento por lotes en Mac Studio con memoria unificada: con 128 GB o más se puede ejecutar Q8_0 con contexto largo para tareas de generación offline.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Lo que sí publica son métricas de fidelidad de cuantización: KL divergence respecto a los pesos MXFP8 dequantizados a BF16 y top-1 agreement, medidas sobre WikiText-2 (primeros 40 chunks de 512 tokens), Chat (primeros 20 chunks) y Held-out (primeros 20 chunks).

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 30,69 GB | 0,005885 | 96,87% | 0,002753 | 97,90% | 0,002143 | 97,63% |
| Q6_K | 25,84 GB | 0,011122 | 95,37% | 0,004970 | 96,51% | 0,004166 | 96,25% |
| Q5_K_M | 22,18 GB | 0,020981 | 93,98% | 0,007163 | 95,96% | 0,006581 | 95,77% |
| Q4_K_M | 19,69 GB | 0,041563 | 91,79% | 0,013269 | 94,67% | 0,013405 | 93,86% |
| Q4_K_S | 18,68 GB | 0,042889 | 91,99% | 0,013977 | 94,77% | 0,013805 | 94,16% |
| IQ4_XS | 16,21 GB | 0,068845 | 89,61% | 0,022003 | 93,08% | 0,023784 | 92,20% |
| Q3_K_M | 15,34 GB | 0,119215 | 86,88% | 0,033337 | 92,12% | 0,041540 | 89,77% |
| Q2_K | 13,14 GB | 0,279278 | 79,29% | 0,087519 | 86,59% | 0,122242 | 82,98% |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 13,14 GB (Q2_K) y 30,69 GB (Q8_0) para los pesos; el contexto consume memoria adicional según el tamaño de la KV cache.
- GPU de consumo: RTX 4090 o RTX 3090 (24 GB) con `Q4_K_S` y 64K de contexto; RTX 5090 (32 GB) con `Q6_K` y 64K de contexto.
- GPU profesional: RTX 6000 Ada o 2×24 GB (48 GB) con `Q8_0` y 256K de contexto; RTX PRO 6000 Blackwell (96 GB) con `Q8_0` y 256K.
- Centro de datos: H100 (80 GB), B200 (192 GB) y B300 HBM3e (288 GB) con `Q8_0` y 256K de contexto.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB), Mac Studio M5 Ultra (256 GB y 512 GB) con `Q8_0` y 256K de contexto.
- Despliegue: exclusivamente mediante el fork de llama.cpp de KRAFTON (rama `raon-1-mini`); se compila `llama-server` con `-DGGML_CUDA=ON` para NVIDIA. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles; el único dato de rendimiento es la disponibilidad de decodificación especulativa con DFlash2.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (MoE cuantizado, coreano/inglés) ni datos de rendimiento en tareas que permitan una comparación rigurosa. La model card remite a `BENCHMARKS.md` para comparaciones con "rivales", pero ese contenido no está incluido en la información disponible.

## Limitaciones y advertencias

- Requiere un fork específico de llama.cpp (KRAFTON, rama `raon-1-mini`); no funciona con llama.cpp upstream ni, presumiblemente, con otras herramientas estándar como Ollama o vLLM.
- Idiomas limitados a coreano e inglés; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- No se publican datos de entrenamiento, número de parámetros ni benchmarks de tareas, lo que dificulta evaluar su calidad frente a alternativas.
- La cuantización Q2_K degrada notablemente la fidelidad (top-1 del 79,29% en WikiText-2, KL de 0,279278); no es recomendable para producción.
- Riesgo de alucinación inherente a los modelos generativos; no hay documentación sobre mitigaciones.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar el fichero `LICENSE` del repositorio y las condiciones del modelo base de KRAFTON.
- El recuento de parámetros del hub está sin verificar; no debe usarse para inferir tamaño de pesos ni VRAM.
- El tamaño del repositorio (162,7 GB) incluye todas las cuantizaciones; descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Fork de llama.cpp de KRAFTON: https://github.com/krafton-ai/llama.cpp (rama `raon-1-mini`)
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Comparativa completa de cuantizaciones: https://huggingface.co/Xylolabs/Raon-1-mini-GGUF/blob/main/BENCHMARKS.md
- Gráfico de KL media por tamaño: https://huggingface.co/Xylolabs/Raon-1-mini-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Gráfico de top-1 agreement: https://huggingface.co/Xylolabs/Raon-1-mini-GGUF/resolve/main/accuracy-top1-dark.png
