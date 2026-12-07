# skhmn/EKA-1-W4A16-Marlin-24GB

## Resumen

EKA-1-W4A16-Marlin-24GB es una cuantización mixta de precisión W4A16 con kernel Marlin del modelo base soketlabs/EKA-1, publicado por el usuario skhmn. El modelo original, desarrollado por Soket AI Labs en el marco del proyecto EKA y la IndiaAI Mission, es un transformer híbrido con arquitectura RASLNet que combina 23 capas Mamba-2, 6 capas MLA (Multi-head Latent Attention) y un Latent MoE con 23 grupos de 128 expertos enrutados. Cuenta con 26.300 millones de parámetros totales y 3.600 millones activos por token.

El problema que resuelve esta versión es el elevado requisito de hardware del modelo original: el checkpoint BF16 completo ocupa unos 49 GiB en disco y requiere una GPU de 80 GB para inferencia a contexto completo. Mediante la cuantización selectiva únicamente de los expertos enrutados del MoE a INT4 simétrico (group_size=64), manteniendo el backbone sensible en BF16/FP32, el autor consigue ejecutar el modelo con la ventana de contexto completa de 65.536 tokens en una única GPU de 24 GB (RTX 3090, RTX 4090, L4, A10/A10G).

La relevancia actual radica en que demuestra que es posible servir un modelo MoE híbrido de 26B con contexto largo en hardware de consumo y gama profesional de entrada, sin una degradación estadísticamente significativa en benchmarks oficiales. El repositorio incluye parches para vLLM, tests unitarios y los JSON crudos de los benchmarks, lo que facilita la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RASLNet híbrida: Mamba-2 + Latent MoE + MLA (Multi-head Latent Attention) |
| Parametros totales | 27.117.118.656 (26,3B según model card) |
| Parametros activos | 3,6B por token |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | W4A16 INT4 simétrico (group_size=64) solo en expertos enrutados; backbone en BF16/FP32; kernel Marlin |
| Idiomas soportados | Inglés y 10 lenguas índicas (canarés, tamil, hindi, panyabí, bengalí, malabar, guyaratí, maratí, odia, telugu) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors; requiere custom_code y parche vLLM |

## Arquitectura y entrenamiento

El modelo base EKA-1 emplea una arquitectura híbrida denominada RASLNet que intercala 23 capas Mamba-2 (modelo de espacio de estados) con 6 capas de atención latente (MLA), más un Latent MoE con 23 grupos de 128 expertos enrutados y 23 expertos compartidos. Los expertos operan en un espacio latente con `moe_latent_size=1344` y `moe_intermediate_size=1856`. El modelo incluye routers en FP32 y una capa de embeddings y `lm_head` de 256K entradas orientada a lenguas índicas. La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La innovación principal de esta ficha es la estrategia de cuantización: se cuantizan exclusivamente los 23 × 128 expertos enrutados del MoE (87,18 % de los parámetros del tronco, 28,8 % del cómputo activo excluyendo embeddings) a INT4 simétrico con clipping óptimo por grupo basado en MSE sin datos de calibración, evitando sesgo hacia el inglés. El resto del backbone (6,05 GiB en BF16/FP32, 71,2 % del cómputo activo) permanece sin cuantizar. Además, se aplica zero-padding de los pesos de los expertos a dimensiones (1408, 1920) alineadas a 128 para superar la comprobación `min_thread_k=128` del kernel Marlin de vLLM, con padding de activaciones después de `fc1_latent_norm` y recorte antes de `fc2_latent_norm`. Esto desbloquea el kernel fusionado `MarlinExperts` y reporta una aceleración de 3,38× en batch con warmup sobre la misma GPU.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de 65.536 tokens.
- Razonamiento matemático: 88,48 % en GSM8K con protocolo estricto.
- Generación de código: 89,48 % pass@1 en HumanEval con grader aislado.
- Comprensión multilingüe en inglés y 10 lenguas índicas, con embeddings de 256K entradas.
- Modo de razonamiento extendido con etiquetas think (el benchmark puntúa como fallo las salidas con la etiqueta sin cerrar).
- Capacidad de ejecución en vLLM con kernel Marlin para los expertos cuantizados.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistencia conversacional multilingüe en lenguas índicas: el modelo cubre inglés y 10 lenguas índicas con embeddings de 256K entradas, adecuado para atención al cliente en India con contexto largo de hasta 65.536 tokens.
- Generación de código en producción: con 89,48 % pass@1 en HumanEval y soporte en vLLM, puede integrarse en pipelines de CI/CD para autocompletado y revisión de parches en una sola GPU de 24 GB.
- Razonamiento matemático en entornos con recursos limitados: 88,48 % en GSM8K permite desplegar resolución de problemas aritméticos y de varios pasos en estaciones de trabajo con RTX 4090.
- Procesamiento de documentos largos: la ventana de 65.536 tokens a contexto completo en 24 GB habilita análisis de contratos, informes o expedientes extensos sin truncamiento.
- Despliegue en el borde o en servidores de gama media: cabe en L4, A10 y A10G, lo que permite servir el modelo en instancias cloud de bajo coste o en hardware on-premise.
- Investigación en cuantización y eficiencia: el repositorio incluye cuantizador, tests unitarios y JSON de benchmarks, útil para estudiar el impacto de la cuantización selectiva en modelos MoE híbridos.
- Sistemas de traducción y generación aumentada en lenguas índicas: la preservación del backbone en BF16 y los embeddings sin cuantizar mantienen la calidad multilingüe para tareas de recuperación y generación.
- Evaluación comparativa de kernels: sirve como referencia para validar el kernel Marlin frente a TritonWNA16Experts en despliegues vLLM.

## Benchmarks y rendimiento

Resultados reportados por el autor comparando BF16 oficial en A100-80GB frente a la versión Marlin W4A16 en NVIDIA A10. Las salidas truncadas o con etiqueta think sin cerrar se puntúan como fallo.

| Benchmark | Protocolo | BF16 oficial (A100-80GB) | Marlin W4A16 24 GB (A10) | Delta (IC 95 %) | p |
|---|---|---|---|---|---|
| GSM8K | 1.319 preguntas, max_tokens=8192, temp=0.7 | 88,93 % (1.173/1.319, 5,0 % trunc) | 88,48 % (1.167/1.319, 6,0 % trunc) | -0,45 pp [-2,16, +1,25] | McNemar 0,664 |
| HumanEval pass@1 | 164 × 4 = 656 muestras, grader CPU aislado | 89,33 % (586/656, 7,6 % trunc) | 89,48 % (587/656, 6,25 % trunc) | +0,15 pp [-1,95, +2,25] | sign-test 0,541 |
| MILU (10 índicas + inglés) | 500/lang = 5.500 preguntas | 49,18 % (2.705/5.500) | 48,89 % (2.689/5.500) | -0,29 pp [-0,96, +0,38] | McNemar 0,423 |

Desglose por lengua en MILU (500 preguntas por lengua): inglés 53,40 % (-0,40 pp), canarés 53,00 % (+0,40 pp), tamil 49,40 % (-1,60 pp), hindi 50,60 % (-0,20 pp), panyabí 51,00 % (+0,40 pp), bengalí 50,60 % (+0,60 pp), malabar 49,20 % (-0,20 pp), guyaratí 46,80 % (+0,40 pp), maratí 45,40 % (-0,60 pp), odia 43,40 % (-2,20 pp) y telugu 45,00 % (+0,20 pp). El autor advierte que la potencia estadística por lengua es de aproximadamente ±2,4 pp.

El autor reconoce deriva de cuantización no lossless: 562 de 5.500 predicciones MILU (10,22 %) cambian entre BF16 y Marlin, con |Δlogp| medio de 0,466 nats y KL media de 0,055 nats. En ítems correctos en BF16, la NLL a 4 vías empeora de 0,237 a 0,290.

## Requisitos de hardware

- VRAM estimada: 17,85 GiB en disco; 19,16 GiB tras carga y 21,68 GiB de pico sobre 22,49 GiB disponibles en NVIDIA A10, con contexto completo de 65.536 tokens.
- GPU recomendadas: RTX 3090, RTX 4090, L4, A10 y A10G (24 GB). El modelo original BF16 requiere A100-80GB (48,99 GiB incluyendo MTP de 1 capa; 47,07 GiB sin `mtp.*`; 70,79 GiB de reserva NVML a 8K con util 0,90).
- Cabe en GPU de consumo: sí, en RTX 3090 y RTX 4090 de 24 GB.
- Opciones de despliegue: vLLM con el parche `vllm_patch/eka_v1.py` incluido en el repositorio; requiere `compressed-tensors` y `custom_code`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor reporta una aceleración de 3,38× en batch con warmup sobre la misma GPU al desbloquear el kernel `MarlinExperts` frente a la ruta `TritonWNA16Experts`. No se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware mínimo | Notas |
|---|---|---|---|---|---|
| EKA-1-W4A16-Marlin-24GB (esta ficha) | 26,3B totales / 3,6B activos | 65.536 | Apache-2.0 | 1× GPU 24 GB | Cuantización selectiva INT4 de expertos; backbone BF16 |
| soketlabs/EKA-1 (BF16 original) | 26,3B totales / 3,6B activos | 65.536 | Apache-2.0 | 1× A100-80GB | Checkpoint de referencia sin cuantizar |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- La cuantización no es lossless: se observa deriva medible con 10,22 % de predicciones MILU alteradas y empeoramiento de NLL en ítems previamente correctos.
- El rendimiento en odia cae 2,20 pp (p no ajustada 0,027) y en tamil 1,60 pp; la potencia por lengua es limitada (±2,4 pp a n=500).
- El modelo base no detalla composición del dataset ni fases de alineación, por lo que no puede evaluarse el sesgo de entrenamiento.
- Riesgo de alucinación inherente a modelos generativos; no se han publicado evaluaciones específicas de factualidad.
- Requiere el parche vLLM incluido y `custom_code`; sin él, el modelo cae en la ruta TritonWNA16Experts con menor rendimiento.
- El padding de pesos a (1408, 1920) es exacto en aritmética real pero la acumulación numérica del kernel difiere ligeramente.
- Las salidas truncadas o con etiqueta think sin cerrar se penalizan como fallo en los benchmarks; en producción conviene monitorizar `finish_reason`.
- Licencia Apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base soketlabs/EKA-1 y las condiciones de la IndiaAI Mission.
- No se dispone de información sobre soporte de tool calling, agentes, visión o audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skhmn/EKA-1-W4A16-Marlin-24GB
- Modelo base: https://huggingface.co/soketlabs/EKA-1
- Repositorio con código, cuantizador, tests y JSON de benchmarks: https://github.com/sukhman31/eka1-24gb
- PR del parche vLLM: https://huggingface.co/soketlabs/EKA-1/discussions/3
