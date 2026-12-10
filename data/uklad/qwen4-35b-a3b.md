# uklad/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado por el usuario uklad en Hugging Face bajo licencia Apache 2.0. Segun la model card, forma parte de la serie abierta Qwen4 y emplea una arquitectura hibrida de atencion lineal y atencion dispersa (sparse attention) disenada para escenarios de secuencias largas, con una ventana de contexto nativa de 1.048.576 tokens. El modelo combina un transformer con mezcla de expertos (MoE) de 256 expertos, de los que se activan 8 enrutados mas 1 compartido, con un encoder de vision, lo que lo situa en la categoria image-text-to-text.

El dato de parametros es relevante: la model card declara 35B de parametros con 3B activos, mas 20B de embeddings n-gram y 2B del modulo MTP (Multi-Token Prediction). Sin embargo, el recuento real de safetensors en el repositorio asciende a 56.823.261.843 parametros (unos 56,8B), lo que incluye los embeddings n-gram y el modulo MTP. El repositorio ocupa 113,7 GB en formato safetensors y es compatible con Transformers, vLLM, SGLang y TokenSpeed.

La relevancia del modelo radica en su propuesta de eficiencia: atencion lineal Gated DeltaNet combinada con Qwen Sparse Attention, embeddings n-gram para mejorar calidad sin coste adicional de computo, y un modo de razonamiento con niveles de esfuerzo. Esta orientado a cargas de trabajo agenticas de largo horizonte, generacion de codigo y tareas de productividad con entregables visuales (frontend, modelado 3D, desarrollo de videojuegos). El modelo se publico el 10 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention + MoE, con encoder de vision y modulo MTP |
| Parametros totales | 35B declarados en model card (3B activos); 56.823.261.843 reales en safetensors (incluye 20B de embeddings n-gram y 2B de MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con encoder de vision y un layout hibrido de 40 capas organizado en 10 bloques de la forma 3 × (Gated DeltaNet → MoE) + 1 × (Qwen Sparse Attention → MoE). La dimension oculta es 2048, el embedding de tokens es de 248.320 (con padding) y el embedding n-gram es de 10.000.000 de bigramas y trigramas aplicados en la capa 2. Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV con dimension 256, RoPE de 64 dimensiones y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con presupuesto de 512 bloques o 2048 tokens. El MoE tiene 256 expertos (8 enrutados + 1 compartido) con dimension intermedia 512, y el bloque de residual con compuerta tiene 4 ramas con rango de cuello de botella 256. El modulo MTP consta de 1 capa entrenada con multiples pasos.

El entrenamiento consta de pre-entrenamiento y post-entrenamiento, aunque la model card no detalla el numero de tokens, la composicion del dataset ni si se aplico RLHF o DPO. La innovacion principal es la combinacion de atencion lineal y dispersa para reducir la huella de cache y acelerar la inferencia en secuencias largas, junto con los embeddings n-gram que mejoran la calidad sin coste adicional de computo ni memoria. La actualizacion del 7 de diciembre de 2026 modifico el modulo MTP para mejorar la velocidad de generacion sin alterar los pesos principales.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento y niveles de esfuerzo configurables.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante encoder de vision.
- Generacion de codigo, incluido codigo para entregables visuales y creativos: frontend, modelado 3D y desarrollo de videojuegos.
- Capacidades agenticas de largo horizonte: ejecucion de tareas sostenidas en multiples pasos e interacciones.
- Eficiencia de tokens mejorada: menos rondas de interaccion y razonamiento mas conciso por nivel de esfuerzo.
- Soporte de tool calling y function calling: la model card menciona herramientas integradas en el servicio oficial Qwen Cloud.
- Capacidades multilingues: no detalladas en la informacion proporcionada.
- Compatibilidad con motores de servicio de produccion: Transformers, vLLM, SGLang y TokenSpeed.

## Casos de uso

- Desarrollo de frontend asistido: el modelo puede generar y refinar componentes de interfaz a partir de descripciones e imagenes de referencia, aprovechando su encoder de vision y su capacidad de codigo para entregables visuales.
- Agentes de automatizacion de flujos de trabajo: con 1.048.576 tokens de contexto y capacidades agenticas de largo horizonte, puede mantener el estado de tareas prolongadas con multiples pasos e interacciones.
- Analisis de documentos extensos con imagenes: informes, contratos o expedientes que combinan texto e imagenes se procesan en una sola ventana de contexto sin fragmentacion.
- Asistencia a tareas de conocimiento profesional: la model card menciona el benchmark interno Work360, orientado a flujos industriales y profesionales, lo que sugiere uso en entornos de productividad.
- Modelado 3D y desarrollo de videojuegos: generacion de scripts y codigo para herramientas profesionales de creacion, segun las capacidades declaradas en la model card.
- Atencion al cliente multi-turno: el contexto nativo de un millon de tokens permite mantener historiales de conversacion muy largos y recuperar informacion de interacciones previas.
- Despliegue self-hosted en produccion: al ser compatible con vLLM, SGLang y TokenSpeed y tener licencia Apache 2.0, puede integrarse en infraestructura propia para cargas de alta concurrencia.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numericos no estan disponibles en el texto proporcionado. No se han publicado resultados numericos de benchmarks en la informacion disponible.

| Benchmark | Resultado | Fuente |
|---|---|---|
| Terminal Bench 4.1 | No disponible | Artificial Analysis |
| FrontierCode-AA 2.0 | No disponible | Artificial Analysis |
| AA-Briefcase v1.1 | No disponible | Artificial Analysis |
| AutomationBench-AA | No disponible | Artificial Analysis |
| APEX-Agents v1.1 | No disponible | Leaderboard de Mercor |
| Work360 | No disponible | Benchmark interno del autor |
| ChartoGraphy | No disponible | Benchmark interno del autor |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 56,8B parametros reales en safetensors, los pesos en precision original rondan los 113,7 GB, por lo que se necesita al menos esa cantidad de memoria para cargar el modelo completo en bf16/fp16.
- En cuantizacion de 8 bits, la estimacion orientativa seria de unos 57 GB; en 4 bits, unos 28-30 GB, aunque el autor no publica cifras oficiales.
- GPU recomendadas para precision completa: A100 80 GB en configuracion multi-GPU, H100 80 GB o H200. Una sola GPU de 80 GB no es suficiente para los pesos completos en bf16.
- Cabe en GPU de consumo (RTX 4090 de 24 GB, RTX 5090) solo con cuantizacion agresiva de 4 bits y posiblemente con offloading, dado el tamano real de los pesos.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, segun la model card. No se menciona soporte explicito de llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card indica que la eficiencia varia significativamente entre frameworks y recomienda usar las versiones mas recientes.

## Comparativa con modelos similares

No se dispone de datos de benchmarks numericos ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible. Como referencia cualitativa, la propia model card situa a Qwen4-35B-A3B por debajo de Qwen4-Max, el modelo insignia de la serie, y lo enmarca dentro de la arquitectura Qwen4 introducida con Qwen3.8-Flash-Next.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B declarados (56,8B reales), 3B activos | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen4-Max | No disponible | No disponible | No disponible | Blog oficial de Qwen |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El recuento real de parametros (56,8B) difiere del declarado en la model card (35B); conviene planificar el hardware segun el dato de safetensors.
- No se detallan los idiomas soportados, lo que impide garantizar calidad en castellano u otros idiomas distintos del ingles.
- No se especifican los datos de entrenamiento, el numero de tokens ni si se aplico RLHF o DPO, lo que limita la evaluacion de sesgos.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- El modelo se publico el 10 de diciembre de 2026 con 0 descargas y 0 likes; no hay evidencia de comunidad ni de validacion independiente.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El autor recomienda usar las versiones mas recientes de los frameworks de inferencia; versiones antiguas pueden degradar el rendimiento o la compatibilidad.
- La model card menciona un servicio oficial en Qwen Cloud con herramientas integradas; el uso de esas herramientas no esta cubierto por los pesos abiertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uklad/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud, modelo qwen4-35b-a3b: https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb (enlace truncado en la model card)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
