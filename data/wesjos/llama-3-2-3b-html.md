# wesjos/Llama-3.2-3B-HTML

## Resumen

Llama-3.2-3B-HTML es un ajuste fino supervisado (SFT) de parámetros completos sobre meta-llama/Llama-3.2-3B-Instruct, desarrollado por el usuario wesjos. El modelo está especializado en una tarea muy concreta: emitir de forma incondicional una tarjeta HTML autocontenida (comenzando por `<div class="ai-view">`) en lugar de prosa en Markdown. No es un modelo de propósito general, sino una herramienta de generación de interfaces web a partir de instrucciones en lenguaje natural.

La relevancia de este modelo radica en su enfoque de "no chain-of-thought": se eliminaron todas las trazas de razonamiento del conjunto de entrenamiento y la plantilla de chat no incluye etiquetas think, de modo que el modelo va directamente a la generación de HTML. Con 3.212.749.824 parámetros y un contexto de 8.192 tokens, el modelo se entrenó en solo 37 minutos sobre una única RTX 4090 de 24 GB, lo que lo convierte en un ejemplo de ajuste fino eficiente y reproducible.

El modelo está pensado para integrarse en pipelines de generación de UI, herramientas de prototipado rápido y sistemas que necesiten renderizar respuestas como componentes HTML en lugar de texto plano. Su licencia es la Llama 3.2 Community License, con soporte declarado para inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (max_len de entrenamiento); 16.384 en llama.cpp con `-c 16384` |
| Tipos de cuantizacion | f16, Q8_0 (medido: 3,42 GB / 8,50 BPW); otras cuantizaciones GGUF no documentadas |
| Idiomas soportados | en, zh |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (transformers), GGUF (convertible) |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only con 3.212.749.824 parámetros. El ajuste fino fue de parámetros completos: 2,82B de 3,21B parámetros (87,7%) dentro de las capas del decoder, dejando congelados los embeddings, el lm_head atado y la normalización final. Se entrenó con el dataset mario-html v3, compuesto por 2.611 muestras (830 de LIMA, 1.130 de GSM8K y 651 tarjetas de código de Magicoder), de las cuales 2.559 se usaron para entrenamiento y 50 se reservaron como holdout estratificado nunca visto en entrenamiento.

Los hiperparámetros fueron: learning rate 2e-5, 2 épocas, 554 pasos, max_len 8.192, precisión bf16, optimizador PagedAdamW8bit y checkpointing de gradientes completo. Se procesaron 4,18M tokens (3,87M supervisados, 92,6%). El entrenamiento se completó en 37 minutos en una sola RTX 4090 de 24 GB con un pico de VRAM de 13,2 GB. La innovación principal es la eliminación total de trazas de razonamiento (no-CoT) y la especialización forzada en un formato de salida HTML estructurado.

## Capacidades

- Generación de tarjetas HTML autocontenidas que comienzan con `<div class="ai-view">`, con etiquetas balanceadas y cerradas.
- Generación de UI a partir de instrucciones en lenguaje natural (ui-generation).
- Generación de código HTML y tarjetas de código (entrenado con datos de Magicoder).
- Razonamiento matemático básico (entrenado con datos de GSM8K).
- Conversación multi-turno (hereda la capacidad conversacional del modelo base Instruct).
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo está diseñado explícitamente sin chain-of-thought.
- Capacidades multilingües limitadas a inglés y chino.
- Capacidad especial: emisión incondicional de HTML, sin etiquetas think en la plantilla de chat.

## Casos de uso

- Prototipado rápido de interfaces: el modelo genera una tarjeta HTML completa a partir de una descripción textual, lo que permite crear maquetas de UI en segundos sin escribir HTML manualmente. Es adecuado porque su entrenamiento está específicamente orientado a este formato.
- Generación de componentes web en pipelines de CI/CD: se puede integrar en un servicio que reciba una especificación de componente y devuelva el HTML renderizable, usando vLLM o llama.cpp como backend OpenAI-compatible.
- Herramientas de documentación técnica: el modelo puede transformar explicaciones (por ejemplo, "explica la explosión del gradiente en tres puntos") en tarjetas HTML visuales para documentación o wikis internas.
- Asistentes conversacionales con salida visual: en lugar de responder en Markdown, el modelo devuelve una tarjeta HTML que el frontend puede renderizar directamente, mejorando la presentación en chats de soporte.
- Generación de tarjetas de código: a partir de una petición de snippet, el modelo produce una tarjeta HTML con el código formateado, útil en plataformas educativas o de revisión de código.
- Respuestas matemáticas visuales: con los datos de GSM8K, puede generar tarjetas que presenten pasos de resolución de problemas matemáticos de forma estructurada.
- Integración en WebUI propia: el repositorio incluye un backend FastAPI y un frontend estático que renderiza la tarjeta HTML emitida, lo que facilita el despliegue de una demo o herramienta interna.

## Benchmarks y rendimiento

Evaluación con vLLM en modo greedy, `max_tokens=6000`, sobre 50 muestras holdout nunca vistas y 14 muestras OOD (chit-chat / preguntas de identidad):

| Modelo | Holdout card rate | Tags cerradas | Límite de longitud alcanzado | Estrictamente válido | OOD card rate | OOD estrictamente válido |
|---|---|---|---|---|---|---|
| Llama-3.2-3B-HTML | 100% | 92% | 4% | 92% | 92,9% | 78,6% |
| Base Instruct | 0% | — | 4% | 0% | 0% | 0% |

- Etiquetas think: 0 / 64.
- "Estrictamente válido" = comienza con `<div class="ai-view"`, etiquetas balanceadas y cerradas, no alcanzó el límite de longitud y cero etiquetas think.
- El modelo base nunca produce una tarjeta (holdout p50 de 281 tokens en Markdown, OOD p50 de 24 tokens de chit-chat), lo que confirma que el formato de tarjeta es lo que enseñó esta ronda de SFT.
- Rendimiento medido localmente: Q8_0 a ~204 tok/s en una RTX 4090.

## Requisitos de hardware

- VRAM estimada para inferencia: ~6,4 GB en bf16/f16 (tamaño del repo); ~3,42 GB en Q8_0.
- GPU recomendadas: RTX 4090 (24 GB) para bf16 y Q8_0; A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 4090 y probablemente en GPUs con 8 GB o más en cuantización Q8_0; el entrenamiento cupo en 24 GB con pico de 13,2 GB.
- Opciones de despliegue: transformers, vLLM (`vllm serve wesjos/Llama-3.2-3B-HTML --max-model-len 8192`), llama.cpp (conversión a GGUF y `llama-server`), TGI (tag `text-generation-inference`).
- Latencia y throughput: ~204 tok/s en Q8_0 sobre RTX 4090; no se han publicado más datos de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-HTML | 3,21B | 8.192 | Generación de tarjetas HTML (no-CoT) | Llama 3.2 Community | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128K (según model card de Meta) | Propósito general, conversacional | Llama 3.2 Community | Hugging Face |
| Modelos de generación de UI comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables de la misma categoría (generación de UI HTML) en la información proporcionada.

## Limitaciones y advertencias

- Algunas muestras degeneran en repetición hasta alcanzar el límite de longitud (holdout 2/50, OOD 2/14), típicamente en tarjetas de código y prompts abiertos como "cuéntame un chiste".
- La calidad del contenido es la de un modelo de 3B sin chain-of-thought: el formato es estable, pero la prosa puede ser tosca o inexacta.
- Un saludo simple como "hello" puede recaer en chit-chat bajo decodificación greedy; en modo sampling produce una tarjeta.
- El campo `Today Date` del bloque de sistema de la plantilla se rellena con la fecha actual, lo que provoca una ligera deriva del prompt entre días.
- No se debe usar decodificación greedy (`temperature=0`): el autor recomienda sampling con `temperature=0.6`, `top_p=0.9` y `repetition_penalty=1.05`.
- El modelo está entrenado solo en inglés y chino; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a un modelo de 3B; no se han publicado evaluaciones de sesgo.
- Restricciones de licencia: Llama 3.2 Community License, sujeta a `LICENSE.txt` y `USE_POLICY.md`; revisar condiciones para uso comercial.
- El WebUI incluido rechaza `POST /api/model/load` para no competir por VRAM con un backend externo.

## Enlaces

- Hugging Face: https://huggingface.co/wesjos/Llama-3.2-3B-HTML
- Dataset de entrenamiento: https://huggingface.co/datasets/wesjos/mario-html-sft
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: `LICENSE.txt` y `USE_POLICY.md` en el repositorio del modelo
- Repositorio del WebUI: carpeta `webui/` incluida en el repositorio del modelo
