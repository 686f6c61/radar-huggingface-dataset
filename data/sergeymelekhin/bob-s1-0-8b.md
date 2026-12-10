# SergeyMelekhin/bob-s1-0.8b

## Resumen

`bob-s1-0.8b` es un modelo ligero de decisión multimodal y generación de embeddings de estado, desarrollado por SergeyMelekhin sobre `Qwen/Qwen3.5-0.8B-Base` y el adaptador `jaredpalmer/kev-0.8b`. Forma parte del agente autónomo de programación e investigación Bob y está diseñado para resolver dos tareas concretas dentro de un bucle agéntico: producir embeddings multimodales de estado (texto e imagen+texto) con dimensiones Matryoshka y clasificar estados mediante una cabeza de punteros de cardinalidad variable.

El modelo no es un generador de texto generalista, sino un componente de infraestructura para control de agentes. En una única pasada causal sobre un prefijo compartido (hasta 4096 tokens de calibración, escalable elásticamente hasta 262144) calcula simultáneamente embeddings L2-normalizados de 128, 256 y 384 dimensiones y múltiples decisiones aisladas mediante clonación de caché DeltaNet/KV. Esto permite tareas como decidir si compactar el contexto, predecir el desenlace de una trayectoria o detectar bucles repetitivos.

Con 752.393.024 parámetros totales (según safetensors) y un checkpoint de solo 45 MiB de deltas LoRA más la superposición `W_emb` y `PointerHead`, el modelo está pensado para desplegarse en local con requisitos de hardware modestos. Su licencia MIT y su compatibilidad con un sidecar HTTP compatible con OpenAI facilitan su integración en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (base Qwen3.5-0.8B) con deltas LoRA, `W_emb` FP32 y `PointerHead`; atención híbrida con DeltaNet/KV cache |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (calibración); escalable elásticamente hasta 262144 |
| Tipos de cuantizacion | GGUF Q4_K_M; checkpoint FP32 para `W_emb` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, `model.pt` (checkpoint PyTorch), GGUF |
| Dimensiones de embedding | 128, 256, 384 (Matryoshka, L2-normalizadas de forma independiente) |
| Tamaño del repo | 2.3 GB |
| Modelo base | Qwen/Qwen3.5-0.8B-Base |
| Librería | bob-s1 |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo se construye sobre `Qwen/Qwen3.5-0.8B-Base`, un transformer causal de aproximadamente 0.8B parámetros, y añade un adaptador LoRA entrenado junto con `jaredpalmer/kev-0.8b`. La superposición incluye una matriz `W_emb` en FP32 para generar embeddings multimodales y una `PointerHead` que puntúa conjuntos arbitrarios de candidatos `(option_id, description)`. La innovación principal es la clonación aislada de la caché DeltaNet/KV por cada decisión, lo que permite evaluar múltiples opciones de clasificación desde un mismo prefijo codificado sin recalcular la pasada completa.

El entrenamiento se orienta a tareas de control de agentes: compactación de contexto, predicción de desenlace de trayectoria y detección de bucles. Se emplean perfiles de calibración afín (`cal_v3_jev114_4k`) ajustados sobre un conjunto `train_calibration` con contexto de 4096 tokens. No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El checkpoint distribuido contiene únicamente los deltas LoRA, `W_emb` y la superposición `PointerHead`, lo que explica su reducido tamaño de 45 MiB frente a los 2.3 GB del repositorio completo.

## Capacidades

- Generación de embeddings de texto con dimensiones seleccionables de 128, 256 o 384, normalizados L2 de forma independiente (Matryoshka).
- Generación de embeddings multimodales que combinan texto e imagen (PIL.Image, ruta de archivo o URI `data:image/...`).
- Clasificación de cardinalidad variable mediante `PointerHead`: puntúa cualquier conjunto de opciones `(option_id, description)` con calibración afín opcional.
- Tareas de clasificación integradas y calibradas: `compaction` (decidir si compactar contexto), `outcome_prefix` (predecir desenlace de trayectoria) y `loop_guard` (detectar bucles repetitivos).
- Clasificación zero-shot personalizada con pregunta y opciones arbitrarias, en modalidad texto o multimodal.
- Inferencia conjunta en una sola pasada: embeddings y múltiples decisiones aisladas desde un prefijo compartido.
- Servidor HTTP compatible con OpenAI (`/v1/embeddings`, `/v1/chat/completions`, `/healthz`) mediante `bob-s1-sidecar`.
- Soporte de tool calling y agentes: el modelo está diseñado como componente de control dentro del bucle del agente Bob, no como generador de texto conversacional general.
- Capacidades multilingües: no disponibles.

## Casos de uso

- **Compactación de contexto en agentes autónomos**: el modelo clasifica el estado de la trayectoria con la tarea `compaction` para decidir cuándo resumir o truncar el historial. Es adecuado porque la decisión se calibra sobre contexto de 4096 tokens y se ejecuta en una sola pasada sobre el prefijo compartido.
- **Detección de bucles en pipelines de agentes**: con la tarea `loop_guard`, identifica comandos o acciones repetidas con salida idéntica (por ejemplo, `grep` ejecutado cuatro veces con el mismo resultado), permitiendo abortar o redirigir la ejecución.
- **Predicción de desenlace de trayectoria**: la tarea `outcome_prefix` estima si una secuencia de iteraciones terminará en éxito o fallo, lo que permite priorizar o descartar ramas de razonamiento antes de completarlas.
- **Enrutamiento zero-shot de acciones**: dado un log de build con un `SyntaxError`, el modelo puntúa opciones como `fix_syntax` frente a `run_full_suite` y elige la más probable, integrándose en un planificador de agente.
- **Búsqueda semántica de estados de agente**: los embeddings de 128/256/384 dimensiones permiten indexar y recuperar trayectorias similares (por ejemplo, "iteraciones con tests en rojo por imports no resueltos") en una base vectorial, con coste de almacenamiento reducido gracias a Matryoshka.
- **Análisis multimodal de capturas de terminal**: el modelo acepta una imagen de la salida de terminal junto con texto descriptivo y genera un embedding de 256 dimensiones, útil para clasificar errores de build a partir de capturas.
- **Servicio local compatible con OpenAI**: el sidecar `bob-s1-sidecar` expone `/v1/embeddings` y `/v1/chat/completions` en `127.0.0.1:8090`, lo que permite sustituir llamadas a APIs externas en herramientas que ya hablan el protocolo OpenAI.
- **Clasificación de estados en CI/CD**: integrado como paso previo a la ejecución de tests, el modelo puede etiquetar el estado de un pipeline (éxito, fallo localizado, fallo de importación) y disparar acciones correctivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el checkpoint entrenado (`model.pt`) ocupa 47.072.335 bytes (~45 MiB) y contiene solo deltas LoRA, `W_emb` FP32 y `PointerHead`; el GGUF Q4_K_M ocupa 529.297.184 bytes (~505 MiB). La carga completa requiere además el modelo base Qwen3.5-0.8B, por lo que la VRAM total depende del peso base y del contexto utilizado; no se dispone de cifra oficial.
- **GPU recomendadas**: no disponible en la información proporcionada. Por el tamaño del modelo base (0.8B), es plausible su ejecución en GPUs consumer, pero no se confirma en la documentación.
- **Compatibilidad con GPU consumer**: no confirmada oficialmente; el formato GGUF Q4_K_M sugiere viabilidad en hardware modesto, pero sin datos de VRAM verificados.
- **Opciones de despliegue**: paquete Python `bob-s1` (`BobS1.from_pretrained`), sidecar HTTP compatible con OpenAI (`bob-s1-sidecar`), y artefacto GGUF Q4_K_M. No se mencionan vLLM, TGI, llama.cpp ni Ollama de forma explícita.
- **Latencia y throughput**: no disponibles. El modelo está optimizado para una sola pasada causal (`batch=1`) con clonación de caché DeltaNet/KV para decisiones múltiples, pero no se publican métricas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bob-s1-0.8b | 752.393.024 | 4096 (hasta 262144) | Embeddings Matryoshka + clasificación de estados de agente | MIT | Hugging Face |
| Qwen3.5-0.8B-Base | ~0.8B | no disponible | Generación de texto general | no disponible | Hugging Face |
| kev-0.8b (jaredpalmer) | ~0.8B | no disponible | Adaptador base para Bob | no disponible | Hugging Face |

No se dispone de información sobre benchmarks comparativos ni de otros modelos especializados en control de agentes con características equivalentes (embeddings Matryoshka multimodales más clasificación de cardinalidad variable en una sola pasada). La comparativa se limita a los modelos citados en la documentación del propio autor.

## Limitaciones y advertencias

- **No es un generador de texto general**: el modelo está especializado en embeddings y clasificación de estados; no debe emplearse como chatbot o modelo conversacional pese a exponer `/v1/chat/completions` en el sidecar.
- **Riesgo de alucinación en clasificación**: la `PointerHead` puntúa opciones candidatas, pero no se han publicado métricas de precisión ni de calibración fuera del conjunto `train_calibration`, por lo que el comportamiento en dominios distintos es incierto.
- **Contexto de calibración limitado**: los perfiles afines se ajustan a 4096 tokens; la extensión elástica hasta 262144 no está validada con datos publicados.
- **Idiomas no especificados**: no se documenta qué idiomas soporta, lo que impide garantizar un rendimiento adecuado en castellano u otros idiomas distintos del inglés.
- **Sesgos**: no se documentan sesgos conocidos ni evaluación de sesgo; al derivar de Qwen3.5-0.8B-Base, puede heredar los sesgos del modelo base.
- **Dependencia del ecosistema Bob**: la integración principal es mediante el paquete `bob-s1` y el monorepo `C-Pro/bob`; el soporte fuera de ese ecosistema se limita al sidecar compatible con OpenAI y al GGUF.
- **Licencia MIT**: permite uso comercial, pero el modelo base Qwen3.5-0.8B-Base puede tener sus propias condiciones que deben verificarse por separado.
- **Madurez**: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el paquete aún no está publicado en PyPI (pendiente del tag `bob-s1-v*`), lo que indica un estado temprano de adopción.

## Enlaces

- Hugging Face: https://huggingface.co/SergeyMelekhin/bob-s1-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Adaptador base: https://huggingface.co/jaredpalmer/kev-0.8b
- Repositorio Bob: https://github.com/C-Pro/bob
- Paquete bob-s1: https://github.com/C-Pro/bob/tree/main/services/bob_s1
- README del paquete: https://github.com/C-Pro/bob/tree/main/services/bob_s1#readme
