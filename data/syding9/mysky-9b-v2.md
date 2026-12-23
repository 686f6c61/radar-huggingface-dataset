# syding9/MySky-9B-v2

## Resumen

MySky-9B-v2 es un modelo vision-language de 9B parámetros orientado a control de escritorio (computer-use / GUI agent) en modo full-duplex, es decir, capaz de mantener conversación y ejecutar acciones sobre la interfaz de forma simultánea. Lo publica el usuario syding9 dentro del proyecto MySky y se construye como un fine-tuning LoRA (r=32, más `embed_tokens` y `lm_head`) sobre el modelo abierto de Ant Group `inclusionAI/UI-Venus-2-9B`, de arquitectura `Qwen3_5ForConditionalGeneration`. El repositorio distribuye los pesos ya fusionados (4 shards safetensors, ~18,8 GB), listos para servir sin merge adicional.

La propuesta diferencial frente a su versión v1 es la optimización de rendimiento: elimina por completo el razonamiento explícito (etiquetas think al 0,00%), reduce la salida a 11,7 tokens por paso de media (P95 = 21) y mejora la fiabilidad en trayectorias largas, pasando del 7,55% al 93,94% en ventanas de 7+ turnos con K=6. Emite acciones atómicas de una línea en coordenadas normalizadas [0, 1000] con compuertas nativas de silencio/respuesta, lo que lo hace adecuado para agentes de escritorio con interrupción de voz y flujos multi-paso.

Es relevante ahora porque los agentes de escritorio locales exigen latencias de centenas de milisegundos y protocolos estables; este checkpoint reporta p50 de 204,2 ms en offline y ~230-356 ms en macOS real con Apple Silicon, además de 96,90% en una suite bilingüe y de seguridad de 129 casos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language `Qwen3_5ForConditionalGeneration` (base `inclusionAI/UI-Venus-2-9B`) |
| Parametros totales | 9B (según nombre del modelo; no se detalla desglose) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Chino e inglés (evaluado en suite bilingüe EN/ZH; no se listan idiomas oficiales) |
| Licencia | no disponible |
| Formato de pesos | safetensors (4 shards, ~18,8 GB, pesos ya fusionados) |

## Arquitectura y entrenamiento

MySky-9B-v2 parte de `inclusionAI/UI-Venus-2-9B`, un modelo vision-language de la familia Qwen3.5 (`Qwen3_5ForConditionalGeneration`), y aplica un post-entrenamiento LoRA de rango 32 junto con ajuste de `embed_tokens` y `lm_head` orientado a full-duplex computer-use agent (CUA). Los pesos resultantes se han fusionado en el repositorio, por lo que no requiere descargar el modelo base ni ejecutar merge manual.

El entrenamiento se centra en el protocolo `skydive_17`: acciones atómicas de una línea (`move`, `click`, `text`, `scroll`, `hotkey`, `stop`) en coordenadas normalizadas [0, 1000], acompañadas de compuertas `<|silent|>` y `<|respond|>` para gestionar interrupciones en tiempo real. La optimización de v2 respecto a v1 se orienta a suprimir el chain-of-thought (etiquetas think al 0,00%) y mantener la latencia baja (11,7 tokens/paso, P95 = 21), además de reforzar el cumplimiento de protocolo (100,0%) y la precisión en atajos de macOS (`cmd`, 92,5%). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento visual sobre capturas de pantalla (pipeline `image-text-to-text`).
- Control de escritorio y agentes GUI: emite acciones atómicas (`move`, `click`, `text`, `scroll`, `hotkey`, `stop`) en coordenadas normalizadas [0, 1000].
- Modo full-duplex con compuertas nativas `<|silent|>` / `<|respond|>`: 100,0% de acierto en gating según el autor.
- Interrupción (barge-in) y conversación simultánea con ejecución de acciones, pensado para agentes con voz en tiempo real.
- Razonamiento multi-paso de horizonte largo: 93,94% en ventana deslizante de 7+ turnos (K=6) y 84,15% de coincidencia de acción en trayectorias multi-paso.
- Capacidades bilingües chino/inglés con 96,90% en suite de 129 casos (0 fugas de inglés o pinyin, 0/5 envíos accidentales con Enter).
- Grounding visual de objetivos pequeños: 83,99% en pure-vision small-target grounding.
- Cumplimiento de protocolo `skydive_17` al 100,0%.
- Precisión en atajos de teclado de macOS (`cmd`): 92,5%.
- Soporte de tool calling / function calling: no disponible explícitamente en la información; el protocolo propio de acciones actúa como interfaz estructurada.

## Casos de uso

- Automatización de escritorio local en macOS con Apple Silicon: el modelo puede ejecutar flujos completos (abrir apps, navegar menús, rellenar formularios) con latencia p50 de ~230-356 ms, adecuado para asistentes que responden en tiempo real sin depender de la nube.
- Agentes GUI con interrupción de voz: gracias a las compuertas `<|silent|>` / `<|respond|>` al 100% y al modo full-duplex, permite que el usuario interrumpa una tarea en curso y redirija la acción sin romper el flujo.
- Soporte remoto asistido: el modelo puede observar la pantalla del usuario y proponer o ejecutar acciones de forma controlada, con 92,5% de precisión en atajos `cmd` y 100% de cumplimiento del protocolo `skydive_17`.
- Automatización de tareas repetitivas de oficina: rellenar formularios, renombrar archivos o ejecutar secuencias de hotkeys, con 84,15% de coincidencia de acción en trayectorias multi-paso.
- Benchmarking y evaluación de agentes CUA: sirve como referencia local con métricas reproducibles (OSWorld-G 78,04%, long-horizon 93,94%) para comparar pipelines de agentes de escritorio.
- Integración en gateways de agentes: el repositorio documenta un gateway MySky sobre un servidor vLLM-Omni Realtime WebSocket con variables `VLLM_AURA_MAX_VIDEO_ROUNDS=6`, `VLLM_AURA_VIDEO_ROUNDS_TO_REMOVE=1` y `VLLM_AURA_STRIP_HISTORICAL_AX_TREE=1`, lo que permite desplegarlo como backend de un cliente de escritorio.
- Sandbox de pruebas seguras: el cliente de escritorio admite `MYSKY_VIRTUAL=1` para validar flujos antes de ejecutar acciones reales sobre el sistema.
- Asistencia bilingüe chino/inglés en entornos de escritorio: la suite de 129 casos con 96,90% de acierto y 0 fugas de idioma respalda su uso en equipos con usuarios mixtos.

## Benchmarks y rendimiento

| Metrica | MySky-9B-v1 | MySky-9B-v2 |
|---|---|---|
| Coincidencia de accion en trayectorias multi-paso | 53,27% | 84,15% |
| Horizonte largo 7+ turnos (ventana K=6) | 7,55% | 93,94% |
| Compuerta full-duplex (silent / respond) | no disponible | 100,0% / 100,0% |
| Cumplimiento del protocolo Skydive-17 | no disponible | 100,0% |
| Precision de atajos `cmd` en macOS | no disponible | 92,5% |
| Suite bilingue, redireccion y seguridad (129 casos) | no disponible | 96,90% (0 fugas EN/pinyin, 0/5 envios accidentales) |
| Grounding visual de objetivos pequenos | no disponible | 83,99% |
| OSWorld-G | no disponible | 78,04% |
| Salida y latencia System-1 | baja latencia | 0,00% etiquetas think, 11,7 tok/paso (P95 21), p50 offline 204,2 ms, p50 real macOS ~230-356 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia de tamaño, los pesos safetensors ocupan ~18,8 GB (aproximadamente bf16/fp16 para 9B), por lo que se requiere al menos ~20 GB de VRAM en precisión completa; con cuantización a 8 bits o 4 bits el modelo podría caber en GPUs de 12-16 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: no disponible. Por tamaño, encaja en A100 40/80 GB, H100, L40S y GPUs de consumo de 24 GB (RTX 3090/4090) en precisión completa; en Apple Silicon (macOS) el autor reporta ejecuciones reales con p50 de ~230-356 ms.
- Cabe en GPU de consumo: probable en RTX 3090/4090 (24 GB) con pesos completos; en GPUs de 12-16 GB solo con cuantización no documentada.
- Opciones de despliegue: el autor recomienda `vllm serve` (pesos ya fusionados) y un servidor vLLM-Omni Realtime WebSocket con variables `VLLM_AURA_MAX_VIDEO_ROUNDS=6`, `VLLM_AURA_VIDEO_ROUNDS_TO_REMOVE=1`, `VLLM_AURA_STRIP_HISTORICAL_AX_TREE=1` y `VLLM_AURA_SENTENCE_TTS=0`. No se documentan opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: p50 offline de 204,2 ms y p50 real en macOS de ~230-356 ms; 11,7 tokens por paso (P95 = 21).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MySky-9B-v2 | 9B | no disponible | 84,15% multi-paso; 93,94% long-horizon; 78,04% OSWorld-G | no disponible | Hugging Face (syding9/MySky-9B-v2) |
| MySky-9B-v1 | 9B | no disponible | 53,27% multi-paso; 7,55% long-horizon | no disponible | Hugging Face (syding9/MySky-9B-v1) |
| inclusionAI/UI-Venus-2-9B | 9B | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

No se dispone de datos de benchmarks de `UI-Venus-2-9B` ni de otros agentes GUI comparables en la información proporcionada, por lo que la comparativa se limita a la familia MySky y al modelo base.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si permite uso comercial; conviene verificar la licencia del modelo base `inclusionAI/UI-Venus-2-9B` antes de desplegar en producción.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no se documenta, pero al ser un agente que ejecuta acciones sobre el escritorio, los errores de grounding (83,99% en objetivos pequeños) pueden traducirse en clics o entradas incorrectas.
- Limitaciones de contexto o idioma: la longitud de contexto no se especifica; el soporte bilingüe se limita a chino e inglés según la evaluación, sin lista oficial de idiomas.
- Restricciones de uso: el protocolo `skydive_17` es propietario del proyecto MySky y requiere un gateway compatible; el cliente de escritorio debe usar `MYSKY_VIRTUAL=1` para pruebas seguras antes de operar sobre el sistema real.
- Caveats de producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el informe técnico está marcado como "Coming Soon", por lo que las métricas provienen únicamente de la model card del autor y no han sido verificadas de forma independiente.
- El tamaño del repo figura como 0.0 GB en los metadatos de Hugging Face, aunque la model card indica 4 shards de ~18,8 GB; puede tratarse de un repositorio recién creado con metadatos sin actualizar.

## Enlaces

- Hugging Face: https://huggingface.co/syding9/MySky-9B-v2
- Modelo base: https://huggingface.co/inclusionAI/UI-Venus-2-9B
- Versión v1: https://huggingface.co/syding9/MySky-9B-v1
- Colección MySky: https://huggingface.co/collections/syding9/mysky-6b2a9ead38ca2fa26bff670f
- Repositorio GitHub: https://github.com/EricKing22/MySky
- Página del proyecto: https://ericking22.github.io/MySky/
- Informe técnico: no disponible (marcado como "Coming Soon")
