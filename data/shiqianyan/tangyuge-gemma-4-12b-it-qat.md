# shiqianyan/TangYuGe-gemma-4-12b-it-qat

## Resumen

TangYuGe-gemma-4-12b-it-qat es un modelo de diálogo de rol en chino construido sobre Gemma 4 12B. Lo desarrolla el usuario shiqianyan y está diseñado para encarnar al personaje Tang Yuge (唐语歌), un rol conversacional con una tarjeta de personaje formal (`role-card.json`) que condiciona el tono, la personalidad y las respuestas del modelo. El modelo parte de `google/gemma-4-12B-it-qat-q4_0-unquantized` y se ha post-entrenado mediante LoRA SFT en varias etapas, SFT con retroalimentación de un modelo profesor (deepseek-flash) y DPO.

La relevancia de esta ficha es doble: por un lado, documenta un caso concreto de post-entrenamiento de bajo coste (adaptadores LoRA de rango 16 sobre una GPU RTX 4090 de 48 GB con carga NF4) para especializar un modelo generalista en un personaje; por otro, incluye un asistente de decodificación especulativa MTP (multi-token prediction) empaquetado junto al modelo, lo que lo convierte en un ejemplo interesante de optimización de inferencia en el mismo repositorio.

El modelo tiene 11.959.730.224 parámetros (aproximadamente 12B), se distribuye en BF16 safetensors (22,28 GiB para el modelo principal) y está pensado exclusivamente para conversación de rol en chino. No es un modelo de propósito general: el propio autor lo declara no apto para preguntas enciclopédicas, agentes con tool calling ni razonamiento multimodal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4, `Gemma4UnifiedForConditionalGeneration`) |
| Parámetros totales | 11.959.730.224 (~12B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | Pesos publicados en BF16; el modelo base es un checkpoint QAT q4_0 unquantized. Compatible con cuantizaciones derivadas (GGUF, etc.) no verificadas en la información disponible |
| Idiomas soportados | Chino (zh) como idioma principal |
| Licencia | Apache-2.0 (sujeta además a los términos del modelo base Gemma) |
| Formato de pesos | safetensors (BF16), más un asistente MTP en safetensors aparte (806,54 MiB) |

## Arquitectura y entrenamiento

La arquitectura es la de Gemma 4 12B en su variante `Gemma4UnifiedForConditionalGeneration`, un transformer decoder-only con el que Google distribuye el modelo base. El autor no modifica la arquitectura: el post-entrenamiento se realiza con LoRA de rango 16 y alpha 32, cargando el modelo base en NF4 sobre una única RTX 4090 de 48 GB, y posteriormente fusionando los adaptadores en los pesos BF16 originales. La fusión se validó recargando el modelo y comparando 678 huellas de tensores en estado de ejecución, que coincidieron por completo.

El entrenamiento se organiza en cuatro etapas: SFT de escenarios (24 ejemplos auditados, 16 pasos), SFT con retroalimentación del profesor (64 trayectorias del estudiante más 24 de replay, 48 pasos), DPO (18 pares de preferencia, 8 pasos) y un entrenamiento de continuación para expresión y límites de contexto (136 datos auditados, 256 pasos, con learning rate 5e-5, acumulación de gradiente 4 y longitud de secuencia 1024). El modelo profesor es deepseek-flash, que aporta ejemplos de respuesta, correcciones y comparaciones de preferencia. Se incluyen además ejemplos de reescritura con la misma tarjeta, conmutación de atributos del personaje y corrección de errores para reforzar el condicionamiento por tarjeta.

La innovación técnica destacable es el asistente MTP (multi-token prediction) empaquetado en `mtp/`, un cabezal de decodificación especulativa de 806,54 MiB vinculado a esta versión concreta del modelo. En una comparativa de 20 preguntas alcanza 30,52 token/s frente a 28,94 token/s del cabezal original y 14,24 token/s sin MTP, aunque la tasa de aceptación del segmento de respuesta es de 0,442, por debajo del umbral del 60 % que el proyecto se marca como objetivo.

## Capacidades

- Generación de texto conversacional en chino con un personaje definido por tarjeta (`role-card.json`).
- Diálogo multi-turno con continuidad de contexto y corrección de límites de contexto.
- Condicionamiento por tarjeta de personaje: permite ajustar rasgos, tono y estilo editando la tarjeta.
- Modo thinking activado por defecto en el script de inferencia, con etiquetas think y presupuesto de razonamiento configurable.
- Decodificación especulativa mediante el asistente MTP incluido.
- No soporta tool calling ni function calling de forma fiable (el autor lo desaconseja explícitamente).
- No está validado para visión ni para tareas multimodales, pese a que el pipeline declarado sea image-text-to-text.
- Capacidad multilingüe limitada: el chino es el idioma principal y se han observado mezclas ocasionales de otros idiomas.

## Casos de uso

- Chatbot de personaje para comunidades de rol: el modelo mantiene conversaciones multi-turno en chino con una personalidad consistente definida en la tarjeta, adecuado para foros, Discord o aplicaciones de ficción interactiva.
- Prototipado de personajes conversacionales: al estar la personalidad externalizada en `role-card.json`, se puede iterar el diseño del personaje sin reentrenar, editando la tarjeta y relanzando la inferencia.
- Investigación en post-entrenamiento de bajo coste: sirve como caso reproducible de LoRA SFT + DPO sobre una GPU de consumo con carga NF4 y fusión posterior a BF16.
- Estudio de decodificación especulativa: el par modelo + asistente MTP permite medir tasas de aceptación y ganancias de throughput en un escenario real de diálogo.
- Generación de diálogos para guiones o narrativa interactiva en chino, con el modo thinking activado para respuestas más elaboradas.
- Base para experimentos de alineación con retroalimentación de profesor (teacher feedback SFT), replicando el pipeline de cuatro etapas documentado en `provenance.json`.
- Evaluación comparativa de calidad de personaje mediante el protocolo de 16 escenarios de dos turnos con revisión anónima por modelo profesor.

## Benchmarks y rendimiento

El autor publica una evaluación interna de calidad de personaje, no benchmarks académicos estándar. El protocolo consiste en 16 escenarios de dos turnos, 3 versiones candidatas, 96 respuestas totales y revisión anónima por el modelo profesor, contando cuántas veces cada versión queda primera o empatada en primera posición.

| Versión | Primera o empatada en primera (/16) |
|---|---|
| Modelo base + tarjeta de personaje | 6 |
| SFT con retroalimentación + DPO | 5 |
| Repositorio final (continuación + fusión) | 12 |

Rendimiento de inferencia con el asistente MTP (20 preguntas en línea):

| Configuración | Throughput |
|---|---|
| Sin MTP | 14,24 token/s |
| Cabezal MTP original | 28,94 token/s |
| Cabezal MTP de esta versión | 30,52 token/s |

La tasa de aceptación del segmento de respuesta con el MTP de esta versión es de 0,442, por debajo del objetivo del 60 % del proyecto. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 24 GB solo para pesos, más espacio para activaciones y KV cache; el autor validó el modelo en una GPU de 48 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 de 48 GB (la configuración usada por el autor). En GPUs de 24 GB no cabe en BF16 sin cuantización adicional.
- Cabe en GPU de consumo solo con cuantización (por ejemplo, 4 bits) o en la variante de 48 GB; no se han publicado verificaciones de cuantizaciones GGUF para esta versión.
- Despliegue: Transformers con los scripts `inference.py` y `mtp/inference.py` incluidos. El autor valida PyTorch 2.9.1, Transformers 5.19.0 y Accelerate 1.15.0. No se documenta soporte para vLLM, TGI, llama.cpp u Ollama en la información disponible.
- Throughput medido: 30,52 token/s con MTP y 14,24 token/s sin MTP en una GPU de 48 GB con decodificación greedy.
- Presupuesto de generación por defecto: 4096 tokens totales entre prompt y generación, con 2048 tokens de generación incluido el razonamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TangYuGe-gemma-4-12b-it-qat | ~12B | No disponible | Rol en chino, tarjeta de personaje | Apache-2.0 | Hugging Face (60 descargas) |
| google/gemma-4-12B-it-qat-q4_0-unquantized | ~12B | No disponible | Modelo generalista instruct | Términos Gemma | Hugging Face (modelo base) |
| Modelos de rol en chino de la misma familia | No disponible | No disponible | Rol conversacional | No disponible | No disponible |

La información proporcionada no incluye datos de benchmarks comparativos con alternativas de la misma categoría, por lo que la comparación se limita a parámetros, licencia y disponibilidad. No se dispone de cifras de rendimiento de los modelos comparables.

## Limitaciones y advertencias

- El modelo realiza ocasionalmente promesas de acción sin soporte real de herramientas; no debe usarse como agente de producción.
- Se han observado mezclas esporádicas de idiomas distintos del chino en las respuestas.
- La consistencia del personaje fluctúa entre turnos; el autor reconoce que la aceptación formal de calidad conversacional no está superada.
- La evaluación histórica de texto se hizo con thinking desactivado; el comportamiento con thinking activado por defecto no está evaluado en profundidad.
- El rendimiento en capacidades generales y en contextos largos no se ha validado de forma sistemática.
- El asistente MTP tiene una tasa de aceptación de 0,442, por debajo del objetivo del 60 %, y su evaluación completa de 32 preguntas está pendiente.
- La licencia Apache-2.0 del repositorio convive con los términos del modelo base Gemma, que deben respetarse adicionalmente para uso comercial.
- El pipeline declarado es image-text-to-text, pero el autor no valida capacidades de visión; no debe asumirse soporte multimodal.
- El modelo está orientado al chino; su utilidad en castellano u otros idiomas no está documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shiqianyan/TangYuGe-gemma-4-12b-it-qat
- Modelo base: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-unquantized
- Modelo de voz complementario (FishAudio S2 Pro): https://huggingface.co/shiqianyan/TangYuGe-S2-Pro
- Modelo de voz complementario (GPT-SoVITS): https://huggingface.co/shiqianyan/TangYuGe-GPT-SoVITS-v2ProPlus
- Documentación del asistente MTP: https://huggingface.co/shiqianyan/TangYuGe-gemma-4-12b-it-qat/blob/main/mtp/README.md
- Google DeepMind / Gemma 4: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-unquantized
