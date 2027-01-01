# WILL-GSL/ChenShen-7B

## Resumen

ChenShen-7B (陈深-7B) es un adaptador LoRA en formato PEFT entrenado sobre el modelo base `deepseek-ai/deepseek-llm-7b-chat`, publicado por el usuario WILL-GSL. El proyecto consiste en un experimento de ajuste fino orientado a dotar al modelo de una personalidad concreta («陈深»), memoria de personaje («老姚») y un pequeño conjunto de datos sintéticos y de dominio, con el objetivo de comparar el comportamiento de un ajuste LoRA sobre la variante base frente a la variante chat del mismo modelo DeepSeek LLM de 7.000 millones de parámetros.

El repositorio no contiene pesos completos del modelo, sino un adaptador estándar PEFT (`adapter_config.json` + `adapter_model.safetensors`) que debe cargarse sobre el checkpoint `deepseek-llm-7b-chat`, junto con una cuantización GGUF Q4_K_M de 4,22 GB generada tras fusionar el adaptador con el modelo base. El adaptador emplea rango r=32, alpha=64 y actualiza las proyecciones `q/k/v/o/gate/up/down` en las 30 capas del transformer.

Su relevancia es limitada pero ilustrativa: sirve como ejemplo reproducible de un flujo completo de LoRA sobre un LLM de 7B con tokenizador chino, conversión a GGUF para ejecución en CPU con llama.cpp y evaluación interna. No es un modelo de propósito general ni compite con checkpoints comerciales; sus métricas proceden de un conjunto de diagnóstico propio de 610 ítems y no de benchmarks públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (DeepSeek LLM 7B), ajuste mediante LoRA PEFT |
| Parametros totales | No disponible (el repositorio solo contiene el adaptador LoRA, no los pesos completos del modelo base; el recuento de parámetros del modelo base no está verificado en la información disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens en la configuración recomendada de llama-server (maxlen de entrenamiento: 1.024 tokens) |
| Tipos de cuantizacion | GGUF Q4_K_M (4,22 GB, 3,93 GiB, 4,88 BPW); adaptador PEFT en safetensors; el modelo base puede cuantizarse aparte |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | DeepSeek Model License (permite uso comercial con condiciones); los pesos derivados heredan la misma licencia |
| Formato de pesos | Safetensors (adaptador PEFT) y GGUF (Q4_K_M fusionado) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek LLM 7B, un transformer decoder-only de 30 capas con 32 cabezas KV (sin GQA, según la model card). Sobre él se aplica un adaptador LoRA con r=32, alpha=64 y `target_modules` que cubren `q`, `k`, `v`, `o`, `gate`, `up` y `down` en las 30 capas. El adaptador se ha entrenado con la plantilla conversacional `User: {pregunta}\n\nAssistant: {respuesta}` y una longitud máxima de 1.024 tokens.

El conjunto de entrenamiento de la versión v2 consta de 32.983 líneas, compuesto por corpus de creación personal y datos sintéticos. No se menciona en la información disponible el uso de RLHF, DPO ni otras técnicas de alineamiento adicionales. El flujo de publicación incluye la fusión del adaptador con `deepseek-llm-7b-chat`, conversión a GGUF en f16 y posterior cuantización a Q4_K_M con plantilla de chat embebida. El código de entrenamiento, los scripts de evaluación y la construcción de datos están en el repositorio de GitHub del autor.

## Capacidades

- Generación de texto conversacional en chino e inglés con una plantilla `User:` / `Assistant:`.
- Rol de personaje y memoria de personaje («陈深», «老姚») inducidos mediante LoRA.
- Razonamiento, conocimiento general y generación de código en tareas de diagnóstico interno (puntuaciones parciales en el conjunto 610-v1).
- Traducción chino-inglés en ambos sentidos, evaluada con COMET-22 sobre WMT23 (0,8093).
- Cumplimiento de instrucciones y formato dentro de la plantilla de chat usada en entrenamiento.
- Inferencia compatible con llama.cpp, llama-server (con página web de chat y API OpenAI-compatible en `/v1/chat/completions`) y Ollama mediante `Modelfile`.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Chat de personaje en local: uso de la GGUF Q4_K_M con llama-server en un equipo de 16 GB de RAM para conversaciones de rol en chino con una personalidad definida, sin GPU dedicada.
- Prototipado de experimentos LoRA: reutilizar el adaptador como plantilla de flujo de trabajo PEFT (carga con `PeftModel.from_pretrained`, subcarpeta `adapters/chat_v2`) para validar pipelines de ajuste fino sobre DeepSeek LLM 7B.
- Evaluación comparativa base frente a chat: reproducir la comparación del autor entre `deepseek-llm-7b-base` y `deepseek-llm-7b-chat` con el mismo conjunto de datos para entender el efecto del checkpoint base elegido.
- Traducción chino-inglés de pequeña escala en entornos sin GPU: usar la GGUF en CPU para párrafos cortos dentro del límite de 4.096 tokens de contexto, con resultados de referencia COMET-22 de 0,8093 en WMT23.
- Integración en herramientas compatibles con la API de OpenAI: exponer llama-server en `127.0.0.1:8080` y conectar clientes que envíen mensajes con roles `user` y `assistant`.
- Estudio de cuantización: analizar el impacto de Q4_K_M (4,88 BPW) frente al adaptador en bfloat16 sobre un modelo de 7B con tokenizador de 100.002 entradas, útil para estimar el coste de memoria en CPU.
- Demo educativa de PEFT: ilustrar cómo un adaptador de ~5 GB de repositorio puede modificar el comportamiento de un modelo base sin redistribuir los pesos completos.

## Benchmarks y rendimiento

Resultados del conjunto de diagnóstico interno del autor (610 ítems, mismo banco y criterio de puntuación; no es un benchmark de terceros):

| Brazo | Base | 610-v1 L0 | v1 strict | v1 LLM 0/1 | 610-v3en L0 |
|---|---|---:|---:|---:|---:|
| v1 | base-7B | 408 | 398 | 415 | 426 |
| base v2 | base-7B | 410 | 400 | 410 | — |
| chat v2 | chat-7B | 443 | 433 | 456 | 460 |

Desglose por dimensión (610-v1 L0, v1 → chat v2): reasoning 16→31, knowledge 66→70, code 15→19, fmt 8→11, translation 18→21, safety 46→49, domain 92→96, agent 85→81, creative 23→19.

Traducción: WMT23 zh↔en, 100 frases por dirección, COMET-22 de 0,8093 (en→zh 0,8323; zh→en 0,7862).

Advertencia sobre la comparación: v1 y base v2 usan formato plano mientras chat v2 usa la plantilla de chat; además difieren en rango LoRA, maxlen y volumen de datos. Las cifras son de un conjunto interno de 610 ítems, con estimaciones puntuales sobre muestra pequeña, y no deben compararse con benchmarks públicos.

## Requisitos de hardware

- VRAM estimada: la GGUF Q4_K_M ocupa 4,22 GB (3,93 GiB); con caché KV en q8_0 y 4.096 tokens de contexto se añaden aproximadamente 1-2 GB, lo que deja el consumo total en torno a 6 GB. No cabe en una GPU de 4 GB de VRAM.
- GPU recomendadas: no se especifican en la información disponible. Para inferencia completa en bfloat16 del modelo fusionado se necesitarían aproximadamente 14-16 GB de VRAM (estimación estándar para 7B; no indicada por el autor), lo que encaja en tarjetas tipo RTX 4080/4090, A100 40GB o H100.
- Cabe en GPU de consumo: la GGUF Q4_K_M cabe en GPUs de 8 GB o más si se deja margen para caché KV; con 4 GB no cabe el modelo completo.
- Opciones de despliegue: llama-server (llama.cpp) con `-t 8 -c 4096 --cache-type-k q8_0 --cache-type-v q8_0`, Ollama mediante `Modelfile` con `FROM ./chenshen-chat7b-v2-Q4_K_M.gguf`, y PEFT + transformers cargando el adaptador sobre `deepseek-ai/deepseek-llm-7b-chat`.
- Latencia y throughput: en CPU tipo i9-9880H, aproximadamente 3-4,5 tokens por segundo, dependiendo del ancho de banda de memoria y de la longitud del contexto. El autor recomienda ejecución en CPU en máquinas de 16 GB de RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChenShen-7B (chat v2) | Adaptador LoRA sobre DeepSeek LLM 7B | 4.096 tokens en inferencia; 1.024 en entrenamiento | 443 puntos en 610-v1 L0 (conjunto interno); COMET-22 WMT23 0,8093 | DeepSeek Model License | Hugging Face (solo adaptador) y GGUF en el repositorio |
| deepseek-ai/deepseek-llm-7b-chat | 7B | No disponible en la información proporcionada | Base de referencia del autor: 410 en 610-v1 L0 (ejecución base v2) | DeepSeek Model License | Hugging Face |
| deepseek-ai/deepseek-llm-7b-base | 7B | No disponible en la información proporcionada | 408 en 610-v1 L0, 398 strict, 415 LLM 0/1, 426 en 610-v3en L0 | DeepSeek Model License | Hugging Face |
| Otros modelos de 7B comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un LoRA experimental de rol y personalidad; la model card advierte explícitamente de que no garantiza precisión factual ni seguridad.
- No debe usarse en escenarios de medicina, derecho o finanzas sin supervisión humana y verificación independiente.
- Sesgos conocidos: no documentados por el autor; el entrenamiento con corpus personal y sintético puede introducir sesgos de dominio y de estilo.
- Riesgo de alucinación: relevante en un modelo de 7B ajustado sobre datos pequeños; la evaluación interna no cubre robustez factual frente a fuentes externas.
- Limitaciones de idioma: solo chino e inglés; la evaluación de traducción se limita a 100 frases por dirección en WMT23.
- El contexto efectivo recomendado es 4.096 tokens en inferencia, pero el adaptador se entrenó con maxlen 1.024, lo que puede degradar el comportamiento por encima de esa longitud.
- Restricciones de licencia: la licencia DeepSeek Model License permite uso comercial con condiciones; el autor advierte de que, antes de redistribuir los datos de entrenamiento, se deben revisar los límites de contenido de los mismos.
- El tokenizador de la versión de 2023 de DeepSeek puede fallar con `AutoTokenizer` en algunas versiones de transformers al codificar chino (puede devolver 0 tokens); se propone usar `tokenizers.Tokenizer.from_file` con BOS=100000 y EOS=100001.
- El repositorio no contiene los pesos completos del modelo base: sin `deepseek-ai/deepseek-llm-7b-chat` no se puede cargar el adaptador, y sin la GGUF no se puede inferir en CPU.
- Las métricas aportadas proceden de un conjunto interno de 610 ítems, con estimaciones puntuales sobre muestra pequeña; no son comparables con benchmarks públicos.
- El rendimiento en entornos con GPU o en modelos de cuantización distinta de Q4_K_M no está documentado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WILL-GSL/ChenShen-7B
- Repositorio de código, datos y evaluaciones: https://github.com/Apple-TWININGS/LORA-DEEPSEEK-LLM-7B
- Modelo base: https://huggingface.co/deepseek-ai/deepseek-llm-7b-chat
- Licencia de DeepSeek LLM: https://github.com/deepseek-ai/DeepSeek-LLM/blob/main/LICENSE-MODEL
