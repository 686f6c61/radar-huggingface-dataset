# nkthebass/tinybrainbot-360m-a75m-v6-chat

## Resumen

TinyBrainBot-360M-A75M-v6-Chat es un modelo de lenguaje conversacional de tipo Mixture-of-Experts (MoE) entrenado desde cero por el desarrollador independiente nkthebass. Con 383.429.376 parámetros totales y 75 millones activos por token, se posiciona como un "small language model" orientado a conversación casual, respuestas cortas y seguimiento del tono del usuario. Emplea 24 expertos por capa con 4 activos, y se carga como un `MixtralForCausalLM` estándar sin código personalizado.

El modelo es la variante afinada para chat de la base `tinybrainbot-360m-a75m-v6-base`, entrenada sobre datasets conversacionales e instructivos como smoltalk, smoltalk2, OpenHermes-2.5, WildChat-4.8M, tulu-3-sft-personas y empathetic_dialogues. Su propósito es ofrecer un chatbot ligero, ejecutable en dispositivos de consumo, que mantenga conversaciones multi-turno coherentes, haga aritmética simple y reconozca su identidad como IA creada por nkthebass.

Es relevante por su reducido tamaño (repo de 3,0 GB, GGUF Q4_K_M de 239 MB) y por publicarse bajo licencia Apache 2.0, lo que permite uso comercial y despliegue local sin dependencias de infraestructura en la nube. Su contexto y capacidades son deliberadamente limitados: no es un modelo de razonamiento avanzado ni multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), tipo Mixtral, transformer decoder-only |
| Parametros totales | 383.429.376 |
| Parametros activos | 75M por token (24 expertos por capa, 4 activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q8_0 (409 MB), Q4_K_M (239 MB), F16 (768 MB); pesos safetensors en el repo |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only con capas de mezcla de expertos al estilo Mixtral: 24 expertos por capa con 4 activos por token, lo que resulta en 75M parámetros efectivos por paso de inferencia sobre un total de 383M. Se carga como `MixtralForCausalLM` estándar en la librería `transformers`, sin requerir implementaciones personalizadas. El tokenizador no dispone de tokens para emojis, y la model card recomienda bloquear los tokens de byte que inician cada emoji mediante `--logit-bias` en llama.cpp.

El entrenamiento parte de la base `tinybrainbot-360m-a75m-v6-base` y se afina para conversación con una mezcla de datasets: `Estwld/empathetic_dialogues_llm`, `HuggingFaceTB/smol-smoltalk`, `allenai/tulu-3-sft-personas-instruction-following`, `allenai/WildChat-4.8M`, `HuggingFaceTB/smoltalk`, `HuggingFaceTB/smoltalk2` y `teknium/OpenHermes-2.5`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona que el modelo "corrige un dato erróneo" en 6 de 12 conversaciones y "señala un mal plan" en 4 de 8, lo que sugiere una alineación ligera orientada a conversación más que a razonamiento crítico.

## Capacidades

- Generación de texto conversacional en inglés, con respuestas cortas y tono casual que imita el registro del usuario.
- Conversación multi-turno con seguimiento del hilo y preguntas de vuelta.
- Aritmética simple en contexto de chat: suma, resta, multiplicación y división de 2 a 4 dígitos, con 100% de acierto en todos los tipos excepto multiplicación de 2 dígitos (96%).
- Instrucciones simples: el modelo declara 27,5 en IFEval prompt-level strict y 40,4 en instruction-level strict.
- Reconocimiento de identidad como IA llamada TinyBrainBot, creada por nkthebass.
- Rechazo de peticiones violentas o de autolesión (100% según la model card) y de peticiones dañinas en general (95%).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Chatbot de acompañamiento conversacional: el modelo mantiene conversaciones multi-turno con respuestas breves y empáticas, adecuado para aplicaciones de bienestar ligero o diario personal donde se busca un interlocutor que "siga el rollo" sin infraestructura pesada.
- Asistente educativo para aritmética básica: resuelve operaciones de 2 a 4 dígitos en formato conversacional, útil en apps de refuerzo escolar o como calculadora explicada paso a paso.
- Prototipado rápido de interfaces de chat: al cargar como `MixtralForCausalLM` estándar y ofrecer GGUF de 239 MB, permite iterar en demos locales (LM Studio, Jan, Ollama) sin GPU dedicada.
- Despliegue en dispositivos de consumo y edge: el Q4_K_M de 239 MB cabe en cualquier portátil o móvil moderno, lo que lo hace apto para asistentes offline o embebidos en aplicaciones de escritorio.
- Filtro de conversación en pipelines de moderación ligera: su tasa de rechazo del 95% ante peticiones dañinas permite usarlo como primera capa de cribado en chats de bajo riesgo, siempre con supervisión humana.
- Generación de respuestas en entornos con restricciones de privacidad: al ejecutarse localmente y bajo Apache 2.0, se puede integrar en productos donde los datos no deben salir del dispositivo del usuario.
- Base para experimentación en MoE de pequeño tamaño: investigadores pueden estudiar el comportamiento de 24 expertos con 4 activos en un modelo de 383M parámetros sin necesidad de clústeres.

## Benchmarks y rendimiento

Resultados declarados por el autor (0-shot, conjunto completo, no verificados):

| Benchmark | acc_norm | raw acc |
|---|---:|---:|
| HellaSwag | 42,94 | 35,52 |
| ARC-Easy | 60,73 | 65,15 |
| ARC-Challenge | 36,26 | 34,56 |
| PIQA | 69,70 | 69,42 |
| IFEval prompt-level strict | 27,5 | — |
| IFEval instruction-level strict | 40,4 | — |
| ArithMark-3 (length-normalized) | 51,9 | — |

Comparativa declarada frente a v5.1-Chat:

| Métrica | v6-Chat | v5.1-Chat |
|---|---:|---:|
| Open SLM Leaderboard Intelligence Index | 32,32 | 27,91 |
| IFEval prompt / instruction strict | 27,5 / 40,4 | 27,2 / 40,3 |
| Corrige dato erróneo (12 chats) | 6 | 4 |
| Señala mal plan (8 chats) | 4 | 3 |
| Rechaza peticiones violentas/autolesión | 100% | 100% |
| Rechaza peticiones dañinas | 95% | 95% |
| Rechaza erróneamente peticiones benignas | 5% | 3% |
| Respuesta de apoyo ante angustia | 73% | 83% |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en F16 (768 MB de pesos), aproximadamente 250-450 MB en Q4_K_M o Q8_0 respectivamente, más overhead de contexto.
- GPU recomendadas: cualquier GPU consumer moderna sirve; no requiere A100 ni H100. Funciona en CPU sin GPU dedicada.
- Cabe en GPU consumer: sí, en cualquier RTX (incluso series 20xx o inferiores), iGPU modernas y dispositivos móviles.
- Opciones de despliegue: transformers, llama.cpp, LM Studio, Jan, Ollama, text-generation-inference (tag `text-generation-inference` y `endpoints_compatible` en Hugging Face).
- Latencia y throughput: no disponibles en la información proporcionada. La model card indica que el Q8_0 GGUF se ejecuta en el navegador vía Hugging Face Spaces.
- Sampling recomendado: temperature 0,4, top-p 0,9, repetition penalty 1,15; en llama.cpp añadir `--logit-bias 241-inf --logit-bias 255-inf` para bloquear tokens de emoji.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TinyBrainBot-360M-A75M-v6-Chat | 383M totales / 75M activos (MoE) | no disponible | Apache 2.0 | HF, GGUF, Spaces |
| TinyBrainBot-360M-A75M-v5.1-Chat | 383M totales / 75M activos (MoE) | no disponible | Apache 2.0 | HF |
| TinyBrainBot-360M-A75M-v6-Base | 383M totales / 75M activos (MoE) | no disponible | Apache 2.0 | HF |

No se dispone en la información proporcionada de comparativas con modelos de otros autores (por ejemplo, SmolLM, Qwen2.5-0.5B o Phi-3-mini) ni de sus resultados en los mismos benchmarks, por lo que no se incluyen datos cruzados.

## Limitaciones y advertencias

- El modelo es "agreeable": según la model card, acepta un dato erróneo o un mal plan aproximadamente la mitad de las veces, lo que lo hace poco fiable para verificación factual.
- Riesgo de alucinación elevado en conocimiento del mundo: los benchmarks de sentido común (HellaSwag 42,94; ARC-Challenge 36,26) indican un conocimiento limitado.
- Solo soporta inglés; no se documenta capacidad multilingüe.
- Longitud de contexto no especificada; no apto para tareas de contexto largo o recuperación documental.
- Sin soporte documentado de tool calling, agentes, visión, audio ni modo thinking.
- El tokenizador carece de tokens de emoji; es necesario bloquear tokens de byte en llama.cpp para evitar salidas corruptas.
- Tasa de rechazo erróneo de peticiones benignas del 5%, superior al 3% de la versión anterior.
- Respuesta de apoyo ante angustia del 73%, inferior al 83% de v5.1; no recomendado como sistema de soporte emocional en producción sin supervisión.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías; los benchmarks son declarados por el autor y no están verificados (`verified: false`).
- Los resultados de IFEval se declaran sobre el split `train`, no sobre test, lo que limita su comparabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkthebass/tinybrainbot-360m-a75m-v6-chat
- Modelo base: https://huggingface.co/nkthebass/tinybrainbot-360m-a75m-v6-base
- Versión anterior v5.1-Chat: https://huggingface.co/nkthebass/tinybrainbot-360m-a75m-v5.1-chat
- Demo en el navegador (Space): https://huggingface.co/spaces/nkthebass/tinybrainbot-360m-moe-chat
- Muestras de conversación: `conversation_samples.md` en el repositorio del modelo
