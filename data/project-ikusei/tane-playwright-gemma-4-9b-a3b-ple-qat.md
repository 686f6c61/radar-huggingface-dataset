# Project-Ikusei/Tane-Playwright-Gemma-4-9B-A3B-PLE-QAT

## Resumen

Tane-Playwright-Gemma-4-9B-A3B-PLE-QAT es un modelo de lenguaje multimodal (texto, imagen y audio) desarrollado por Project-Ikusei, un proyecto independiente centrado en la "cultivación" de modelos derivados de Gemma 4 de Google. El modelo parte de google/gemma-4-E2B-it y se transforma mediante un pipeline de tres etapas: abliteración de la dirección de rechazo (denominada Heretic), upcycling a una arquitectura Mixture-of-Experts de grano fino con cabezas de predicción multi-token (MTP), y un entrenamiento final de cuantización consciente (QAT) a 4 bits.

El resultado es un modelo de 9,07 mil millones de parámetros totales con 2,67 mil millones activos por token, especializado en escritura creativa de formato largo, rol interpretativo (roleplay) con consistencia de personaje y narrativa interactiva sin censura. La arquitectura MoE dispersa permite un coste de inferencia cercano al de un modelo de ~3B manteniendo la capacidad representacional de un backbone mayor.

Es relevante para desarrolladores que necesitan un modelo de ficción interactiva sin rechazos moralizantes, con capacidades multimodales y pesos preparados para cuantización 4-bit (Q4_K_M, AWQ, EXL2), lo que facilita su despliegue en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con upcycling a MoE de grano fino (1 experto compartido de ancho completo + 32 expertos enrutados de 1/8 de ancho FFN) y cabezas MTP |
| Parametros totales | 9,07B |
| Parametros activos | 2,67B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QAT 4-bit: Q4_K_M, AWQ, EXL2 (pesos también en precisión completa) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); cuantizaciones derivadas no especificadas en detalle |
| Pipeline | image-text-to-text |
| Modalidades | Texto, imagen, audio |
| Modelo base | google/gemma-4-E2B-it, Project-Ikusei/Tane-Heretic-Gemma-4-E2B |
| Dataset de entrenamiento | Project-Ikusei/Project-Ikusei-Playwright-Mix (v1.0) |
| Tokens de entrenamiento | 60M (router/experto/MTP) + 15M (QAT) + 10M (verificación) |

## Arquitectura y entrenamiento

El modelo parte del backbone denso de Gemma 4 E2B, que se conserva íntegro como un único experto compartido de ancho completo. Sobre él se añaden 32 expertos enrutados de grano fino, cada uno con 1/8 del ancho de la FFN original, dando lugar a una arquitectura MoE dispersa con 9,07B parámetros totales y 2,67B activos por token. Adicionalmente se incorporan cabezas de Multi-Token Prediction (MTP), que permiten predecir varios tokens futuros en paralelo y se emplean habitualmente para decodificación especulativa y aceleración de inferencia.

El pipeline de entrenamiento consta de tres fases. Primero, una abliteración ortogonalizada de la dirección de rechazo (Heretic) aplicada sobre google/gemma-4-E2B-it para eliminar respuestas de negativa sin degradar la inteligencia base, generando el rootstock Tane-Heretic-Gemma-4-E2B. Segundo, un entrenamiento de router, expertos y cabezas MTP sobre 60 millones de tokens de datos intercalados multiorigen del dataset Project-Ikusei-Playwright-Mix v1.0. Tercero, una fase de QAT de 15 millones de tokens para formatos 4-bit, seguida de una pasada de verificación de 10 millones de tokens. No se detalla la composición exacta del dataset ni si hubo RLHF o DPO adicionales.

## Capacidades

- Generación de texto creativo de formato largo: ficción narrativa, diálogo, guiones y descripciones de escenarios.
- Roleplay con consistencia de personaje, gestión de lorebooks y estado de persona a lo largo de contextos extensos.
- Narrativa interactiva sin rechazos moralizantes ni clichés repetitivos (abliteración de la dirección de rechazo).
- Procesamiento multimodal: entrada de imagen y audio además de texto (pipeline image-text-to-text).
- Predicción multi-token (MTP) para aceleración de decodificación.
- Pesos preparados para cuantización 4-bit con QAT, orientados a despliegue eficiente.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento agéntico multi-paso.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Motores de rol interpretativo: el modelo mantiene voces de personaje diferenciadas y estado de persona en conversaciones multi-turno, adecuado para plataformas de chat con personajes persistentes.
- Escritura creativa asistida: generación de borradores de ficción, diálogos y descripciones de worldbuilding para autores y guionistas.
- Ficción interactiva y videojuegos narrativos: generación dinámica de tramas y respuestas de NPC sin filtros moralizantes que rompan la inmersión.
- Coautoría de guiones y narrativa serializada: elaboración de capítulos y arcos argumentales con continuidad de estilo.
- Creación de contenido para comunidades de rol: respuestas adaptadas a escenarios de juego de mesa o foros de interpretación.
- Prototipado de experiencias multimodales: al aceptar imagen y audio, puede integrarse en demos que combinen descripción visual con narración.
- Despliegue en hardware de consumo: gracias a los pesos QAT 4-bit (Q4_K_M, AWQ, EXL2), puede ejecutarse en GPUs de gama alta para consumidores en escenarios de inferencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos completos (9,07B parámetros) en FP16 se requieren aproximadamente 18 GB; en cuantización 4-bit (Q4_K_M/AWQ/EXL2) alrededor de 5-6 GB, aunque el dato exacto no está publicado.
- GPU recomendadas: A100 o H100 para inferencia en precisión completa con lotes grandes; RTX 4090 (24 GB) para FP16; GPUs de 8-12 GB podrían alojar las versiones 4-bit.
- Cabe en GPU de consumo: previsiblemente sí en RTX 4090 para FP16 y en GPUs de 8 GB o más para las variantes 4-bit, aunque no se confirma en la model card.
- Opciones de despliegue: transformers (librería declarada); las cuantizaciones Q4_K_M, AWQ y EXL2 sugieren compatibilidad con llama.cpp, vLLM y ExLlamaV2, si bien no se documenta explícitamente.
- Latencia y throughput: no disponibles. Las cabezas MTP están diseñadas para acelerar la decodificación, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tane-Playwright-Gemma-4-9B-A3B-PLE-QAT | 9,07B totales / 2,67B activos | no disponible | apache-2.0 | MoE upcycled, MTP, QAT 4-bit, abliterado |
| google/gemma-4-E2B-it | no disponible | no disponible | Gemma (no especificada) | Base densa de la que deriva; sin abliterar |
| Project-Ikusei/Tane-Heretic-Gemma-4-E2B | no disponible | no disponible | apache-2.0 | Rootstock abliterado previo al upcycling MoE |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La abliteración de la dirección de rechazo elimina las negativas del modelo, lo que implica ausencia de salvaguardas frente a contenido sensible o dañino; no es adecuado para aplicaciones que requieran moderación automática.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones de factualidad.
- Soporte únicamente en inglés según la model card.
- Longitud de contexto no especificada, lo que dificulta planificar su uso en escenarios de contexto largo.
- El entrenamiento se limita a 60M tokens de dominio más las fases QAT; el conocimiento general puede degradarse respecto al modelo base.
- Aunque la licencia es apache-2.0, al derivar de Gemma 4 conviene verificar las condiciones de la licencia original de Google antes de un uso comercial.
- Modelo con 0 descargas y 0 likes en el momento de la ficha; sin validación comunitaria ni benchmarks publicados.
- No se documenta soporte de tool calling ni de razonamiento agéntico, por lo que no es recomendable para pipelines de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Project-Ikusei/Tane-Playwright-Gemma-4-9B-A3B-PLE-QAT
- Hub del proyecto: https://huggingface.co/Project-Ikusei
- Dataset Playwright Mix: https://huggingface.co/datasets/Project-Ikusei/Project-Ikusei-Playwright-Mix
- Rootstock Heretic: https://huggingface.co/Project-Ikusei/Tane-Heretic-Gemma-4-E2B
- Modelo base upstream: https://huggingface.co/google/gemma-4-E2B-it
