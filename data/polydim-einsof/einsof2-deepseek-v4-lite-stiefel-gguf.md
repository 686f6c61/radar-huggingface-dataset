# Polydim-Einsof/einsof2-deepseek-v4-lite-stiefel-gguf

## Resumen

EINSOF-II DeepSeek-Coder-V2-Lite Stiefel (GGUF) es una cuantización en formato GGUF de un modelo derivado de `deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct`, un transformer MoE de 16B parámetros totales y 2,4B activos. Lo publica el usuario Polydim-Einsof (iniciativa independiente POLYDIM-EinsofOS Research Initiative, Ariel García Traba) y está pensado para su uso con Ollama y otros runners GGUF.

A pesar del slug heredado del repositorio (`deepseek-v4-lite`), la propia model card aclara que el modelo subyacente es DeepSeek-Coder-V2-Lite-Instruct, no DeepSeek-V4. Sobre esa base se aplica un adaptador LoRA (`Polydim-Einsof/einsof2-deepseek-v4-stiefel-adapter`, r=16, alpha=32) asociado a una metodología denominada "stiefel-manifold", cuyo proceso de fusión y verificación no está documentado públicamente en el repositorio.

Su relevancia es limitada y experimental: se trata de una variante de investigación con 298 descargas y sin métricas publicadas, orientada a quienes quieran probar el adaptador Stiefel sobre una base de código MoE en hardware de consumo (fue entrenado en Kaggle Dual T4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), derivada de DeepSeek-Coder-V2-Lite |
| Parametros totales | 15.706.484.224 (~16B) |
| Parametros activos | ~2,4B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (9,66 GiB), Q8_0 (15,56 GiB) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (con archivo Modelfile para Ollama) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-Coder-V2-Lite-Instruct, un transformer con arquitectura de mezcla de expertos (MoE) de 16B parámetros totales y 2,4B activos, especializado en código y con capacidad conversacional (instruct). Sobre esta base se aplica un adaptador LoRA de rango 16 y alpha 32, referenciado como `Polydim-Einsof/einsof2-deepseek-v4-stiefel-adapter`, entrenado según la nomenclatura del autor bajo un enfoque "stiefel-manifold" (geometría de variedad de Stiefel).

No se publican en el repositorio detalles sobre el dataset de entrenamiento del adaptador, el número de tokens, ni si hubo RLHF/DPO en el modelo base. Tampoco se publica el harness de evaluación ni el checksum de la fusión adaptador-GGUF, por lo que el autor recomienda verificar los pesos antes de comparar contra la base. El entrenamiento del adaptador se realizó en Kaggle Dual T4 GPU.

## Capacidades

- Generación de texto y código (herencia de DeepSeek-Coder-V2-Lite-Instruct).
- Razonamiento y matemáticas básicas propias de un modelo instruct de 16B MoE.
- Conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling: no disponible (no documentado en la model card).
- Capacidades de agente y multi-step reasoning: no disponible (no documentado).
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Asistente de código local en estación de trabajo: con la cuantización Q4_K_M (9,66 GiB) puede ejecutarse en una GPU de consumo con 12-16 GB de VRAM y servir como autocompletado o chat de código en IDE sin depender de la nube.
- Evaluación experimental del adaptador Stiefel: investigadores que quieran reproducir o auditar el efecto del LoRA r=16/alpha=32 sobre DeepSeek-Coder-V2-Lite-Instruct pueden cargar el GGUF en Ollama y comparar respuestas frente a la base.
- Despliegue con Ollama: el repositorio incluye un `Modelfile`, lo que permite `ollama run` directo tras descargar el GGUF, útil para prototipado rápido en local.
- Generación de scripts y utilidades de código en pipelines internos: al ser un modelo de código instruct, encaja en tareas de generación de funciones, tests o documentación técnica en entornos con requisitos de privacidad (ejecución local).
- Chat técnico multi-turno: el pipeline `text-generation` y el tag `conversational` permiten usarlo como chatbot de soporte técnico en local, siempre que se valide su calidad frente a la base.
- Banco de pruebas de cuantización: comparar Q4_K_M y Q8_0 en la misma máquina para medir el impacto de la cuantización en tareas de código (requiere harness propio, no publicado).
- Integración en endpoints compatibles: el tag `endpoints_compatible` sugiere compatibilidad con APIs tipo OpenAI, útil para sustituir un endpoint en pruebas de integración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el harness de evaluación y el checksum de la fusión no están publicados, y recomienda verificar los pesos antes de comparar contra el modelo base.

## Requisitos de hardware

- VRAM/RAM estimada: el autor indica que requiere >=12-16 GB de RAM/VRAM. Q4_K_M pesa 9,66 GiB; Q8_0 pesa 15,56 GiB.
- GPU recomendadas: el adaptador se entrenó en Kaggle Dual T4 (2x16 GB). Para inferencia, una RTX 4090 (24 GB) ejecuta Q8_0 con holgura; una RTX 3090/4080 (16-24 GB) puede con Q8_0; GPUs de 12-16 GB (RTX 3060 12GB, RTX 4070) son suficientes para Q4_K_M.
- Cabe en GPU de consumo: sí, con Q4_K_M en 12 GB o más; Q8_0 requiere ~16 GB.
- Opciones de despliegue: Ollama (incluye Modelfile), llama.cpp y cualquier runner GGUF compatible. No se sirve gratis vía HF Serverless Inference según la propia model card.
- Latencia y throughput: no disponibles (no publicados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EINSOF-II DeepSeek-Coder-V2-Lite Stiefel (GGUF) | 16B total / 2,4B activos (MoE) | no disponible | no disponible | GGUF en HF, 298 descargas |
| deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct (base) | 16B total / 2,4B activos (MoE) | no disponible | no disponible en esta ficha (ver repo base) | Modelo oficial en HF |
| Qwen2.5-Coder-14B-Instruct | 14B denso | no disponible en esta ficha | no disponible en esta ficha | Modelo oficial en HF |
| Codestral-22B | 22B denso | no disponible en esta ficha | no disponible en esta ficha | Modelo oficial en HF |

Nota: los datos de contexto, licencia y disponibilidad de los modelos comparables no están en la información proporcionada; consúltese cada repositorio oficial. La comparativa se limita a tamaño y categoría (modelos de código instruct).

## Limitaciones y advertencias

- Nomenclatura engañosa: el slug del repositorio menciona `deepseek-v4-lite`, pero el modelo real es DeepSeek-Coder-V2-Lite-Instruct (16B/2,4B activos). No debe confundirse con DeepSeek-V4.
- Fusión no verificada: no hay checksum ni harness de evaluación publicados para la fusión adaptador-GGUF; el rendimiento real frente a la base es desconocido.
- Licencia no disponible en la ficha: antes de uso comercial debe consultarse la licencia del modelo base y del adaptador.
- Riesgo de alucinación: inherente a modelos instruct de 16B, agravado por la falta de benchmarks del adaptador.
- Idiomas no especificados: no se garantiza soporte multilingüe más allá de lo que ofrezca la base.
- Contexto no especificado: no se documenta la longitud de contexto efectiva tras la fusión.
- Repositorio de investigación independiente con 0 likes y 298 descargas: sin soporte, mantenimiento ni garantías de producción.
- No disponible en HF Serverless Inference: requiere despliegue propio con >=12-16 GB de RAM/VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Polydim-Einsof/einsof2-deepseek-v4-lite-stiefel-gguf
- Adaptador referenciado: https://huggingface.co/Polydim-Einsof/einsof2-deepseek-v4-stiefel-adapter
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct
- Paper DeepSeek-Coder-V2: no disponible en la información proporcionada.
- Blog o demo: no disponible en la información proporcionada.
