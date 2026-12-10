# prithivMLmods/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo multimodal de tipo Mixture-of-Experts (MoE) disperso publicado por el equipo Qwen de Alibaba el 4 de diciembre de 2026, como primer modelo de pesos abiertos de la serie Qwen4. Combina 35B de parámetros centrales con 3B activados por token (8 expertos enrutados y 1 compartido de un total de 256), una tabla de embeddings n-gram (bigramas/trigramas) de 20B descargable en la capa 2, una cabeza Multi-Token Prediction (MTP) de 2B y un codificador de visión.

El modelo esta disenado para flujos de trabajo agénticos de largo horizonte, generación de código frontend/3D/videojuegos y trabajo de conocimiento, con una ventana de contexto nativa de 1.048.576 tokens y soporte de caché KV en NVFP4. Incorpora cuatro niveles de razonamiento controlables (`xhigh`, `high` por defecto, `low` y `off`) y la opción `preserve_thinking`. La ficha que nos ocupa es una conversión GGUF con soporte MTP para decodificación especulativa integrada en los pesos, distribuida bajo licencia Apache 2.0.

Esta versión GGUF, mantenida por prithivMLmods, ofrece múltiples cuantizaciones (desde IQ3_XS de 26,7 GB hasta BF16 de 113 GB) y una variante NVFP4 optimizada para hardware NVIDIA Blackwell. Con más de 83.000 descargas, es una de las vías prácticas para ejecutar localmente un modelo de esta categoría sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con atencion hibrida (Gated DeltaNet lineal + Qwen Sparse Attention por bloques), 4 ramas Gated Residual, 40 capas, codificador de vision y cabeza MTP |
| Parametros totales | 56.376.752.001 (incluye 35B centrales, tabla n-gram de 20B y cabeza MTP de 2B) |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | BF16, NVFP4, MXFP4_MOE, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_L, IQ3_M, IQ3_XS |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con soporte MTP) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE dispersa de 40 capas que intercala atencion lineal Gated DeltaNet con Qwen Sparse Attention (QSA) a nivel de bloque, complementada por cuatro ramas de Gated Residual. Dispone de 256 expertos, de los que 8 se enrutan por token junto a uno compartido, resultando en 3B de parámetros activos sobre 35B centrales. Adicionalmente incorpora una tabla de embeddings n-gram de 20B en la capa 2 (descargable) y una cabeza Multi-Token Prediction de 2B.

La innovación técnica principal de esta conversión GGUF es la integración de decodificación especulativa directamente en los pesos mediante la cabeza MTP, lo que evita la necesidad de un modelo borrador separado. El modelo soporta caché KV nativo en NVFP4 con conciencia de cuantización. No se dispone en la información proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento con cuatro niveles de pensamiento controlables (`xhigh`, `high`, `low`, `off`) y opción `preserve_thinking`.
- Comprensión de imágenes mediante codificador de visión integrado (pipeline image-text-to-text).
- Procesamiento de vídeo de escala horaria como entrada nativa.
- Generación de código, con énfasis en frontend, 3D y desarrollo de videojuegos.
- Flujos agénticos de largo horizonte y razonamiento multi-paso.
- Decodificación especulativa integrada vía cabeza MTP (sin modelo borrador externo).
- Capacidades multilingües limitadas al inglés según la model card.
- Soporte day-one en Transformers, vLLM, SGLang, TokenSpeed, llama.cpp, Ollama, Unsloth, mlx-vlm y LiteRT-LM.

## Casos de uso

- Agentes autónomos de largo horizonte: la ventana de 1.048.576 tokens permite mantener el estado completo de una tarea compleja (código, logs, documentación) sin truncamiento, y el modo `preserve_thinking` conserva las trazas de razonamiento entre pasos.
- Generación de código frontend y 3D: el modelo está optimizado para este dominio y puede integrarse en pipelines de CI/CD mediante llama-server o vLLM para generar y revisar componentes de interfaz o escenas 3D.
- Análisis de vídeo de larga duración: la entrada de vídeo de escala horaria permite resumir reuniones, auditar grabaciones de vigilancia o extraer eventos de material audiovisual extenso.
- Trabajo de conocimiento sobre corpus masivos: con contexto de un millón de tokens, es viable procesar libros completos, expedientes o bases de código enteras en una sola pasada.
- Asistente multimodal local: combinado con el codificador de visión, sirve para responder preguntas sobre imágenes y documentos escaneados en despliegues on-premise.
- Inferencia local en estaciones Blackwell: la variante NVFP4 (46 GB) permite ejecutar el modelo en GPUs RTX Pro 6000 o B200/B300 con aceleración FP4 y decodificación especulativa MTP.
- Despliegue en hardware de consumo con cuantización agresiva: las variantes IQ3_XS (26,7 GB) e IQ3_M (27,7 GB) permiten ejecución en configuraciones con 32 GB de VRAM/RAM unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente afirma que el modelo supera a Qwen3.8-27B e Inkling 2 Mini, sin aportar cifras concretas.

## Requisitos de hardware

- VRAM estimada según cuantización: IQ3_XS ~27 GB, IQ3_M ~28 GB, Q3_K_L ~30 GB, Q4_K_M ~36 GB, Q5_K_M ~41 GB, Q6_K ~51 GB, Q8_0 ~60 GB, NVFP4 ~46 GB, MXFP4_MOE ~42,5 GB, BF16 ~113 GB.
- GPU recomendadas: NVIDIA B200/B300 y RTX Pro 6000 para NVFP4/MXFP4_MOE; A100/H100 para BF16 y cuantizaciones altas.
- GPU de consumo: las variantes IQ3 y Q4_K_M caben en GPUs con 32-48 GB (RTX 5090, RTX 4090 con offload parcial); las FP4 requieren arquitectura Blackwell (RTX 50-series o superior).
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, vLLM, SGLang, TokenSpeed, Transformers, Unsloth, mlx-vlm y LiteRT-LM.
- Latencia y throughput: no disponibles en la información proporcionada; la cabeza MTP está pensada para acelerar la inferencia local mediante decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (esta ficha) | 35B (+20B n-gram +2B MTP) | 3B | 1.048.576 | Apache 2.0 | Multimodal, MoE, MTP, QSA |
| Qwen3.8-27B | 27B | no disponible | no disponible | no disponible | Referenciado en la model card como superado por Qwen4 |
| Inkling 2 Mini | no disponible | no disponible | no disponible | no disponible | Referenciado en la model card como superado por Qwen4 |

No se dispone de datos de rendimiento comparativos verificables en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: la model card declara únicamente inglés; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad ni tasas de alucinación.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Contexto: aunque la ventana nativa es de 1.048.576 tokens, el rendimiento efectivo en contextos extremos no está verificado con benchmarks publicados.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base original (Qwen/Qwen4-35B-A3B).
- La tabla n-gram de 20B y la cabeza MTP incrementan el tamaño del repositorio (1.118,9 GB en total), lo que complica el almacenamiento y la distribución.
- Las variantes NVFP4 y MXFP4_MOE solo ofrecen ventajas reales en hardware Blackwell; en otras arquitecturas pueden degradar el rendimiento o no ser compatibles.
- El modelo está marcado como `qwen4exp`, lo que sugiere carácter experimental; no se garantiza estabilidad de API ni de formato.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Actualización MTP (2026-12-07): https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-GGUF/tree/main/Qwen4-35B-A3B-GGUF-MTP-Update-2026-12-07
