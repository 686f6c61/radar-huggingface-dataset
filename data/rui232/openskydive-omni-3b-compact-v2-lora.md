# rui232/openskydive-omni-3b-compact-v2-lora

## Resumen

OpenSkydive Omni-3B Compact L2 LoRA v2 es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen2.5-Omni-3B, desarrollado por el usuario rui232 en el contexto del proyecto OpenSkydive. Está entrenado específicamente para el nivel L2 de una arquitectura de agentes de tres capas (L1 streaming gate, L2 acción local con objetivo de latencia inferior a 500 ms, L3 modelo externo grande), orientado a tareas de computer use y automatización de interfaz gráfica (GUI agent).

El adaptador modifica únicamente las proyecciones de atención y MLP del thinker LM (29,93 millones de parámetros entrenables, un 0,631 % de los 4,74 mil millones del thinker), manteniendo congelados los towers de audio y visión. Su salida es un DSL compacto de comandos (por ejemplo, `click 76 124 Notes app icon`), con aproximadamente tres veces menos tokens que el formato JSON verbose, lo que permite servir el modelo fusionado en fp16 con vLLM y alcanzar latencias medias de 206-243 ms por llamada en una RTX 5060 Ti de 16 GB.

Es relevante ahora porque demuestra que un modelo omni de 3B puede actuar como política de acciones GUI de baja latencia en hardware consumer, con un formato de salida compacto y un pipeline de evaluación end-to-end reproducible, aunque con limitaciones claras de precisión en generalización a aplicaciones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen2.5-Omni-3B) con adaptador LoRA sobre el thinker LM; towers de audio y visión congelados |
| Parametros totales | 4,74B en el thinker del modelo base; adaptador LoRA de 29,93M parámetros entrenables (0,631 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor sirve en fp16 fusionado; el repo contiene el adaptador en safetensors) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Qwen Research License (uso no comercial, solo investigación y evaluación; uso comercial requiere licencia separada de Alibaba Cloud) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el checkpoint fusionado exportado es fp16 de 8,8 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el thinker LM de Qwen2.5-Omni-3B con LoRA de rango 16, alpha 32 y dropout 0,05 en las proyecciones de atención y MLP. Los towers de visión y audio permanecen congelados, de modo que el entrenamiento solo ajusta la política de generación de acciones a partir de las representaciones multimodales del modelo base. La salida se codifica en un DSL compacto de comandos (una orden por línea, con línea `think:` opcional) implementado en `openskydive/compact.py`, que reduce el número de tokens objetivo de 35,4 a 11,7 en virtual_v2 y de 26,7 a 8,3 en VideoCUA respecto al JSON verbose.

El entrenamiento utilizó 472 registros del conjunto `mixed_omni_vla` (227 del split virtual-desktop v2 más 245 del sample de demostración VideoCUA de ServiceNow, MIT, CUA-Suite arXiv:2603.24440), con 194 chunks de dos acciones y 311 registros temporales con `prev_image`. Hiperparámetros: 1 época, acumulación de gradiente 8, learning rate 1e-4 con decaimiento coseno, 59 pasos de optimizador, bf16, enmascaramiento de pérdida solo en la respuesta, `--image-max-pixels 262144` y `--compact --include-chunks`. La pérdida pasó de 1,4905 a 0,4657 (media 1,0111) en 882,9 segundos sobre una RTX 5060 Ti de 16 GB, con un pico de VRAM de 12,96 GB. No se menciona RLHF ni DPO.

## Capacidades

- Generación de comandos de acción GUI en formato DSL compacto: `click x y descripción`, `type texto`, `key combinación`, `done mensaje`.
- Razonamiento de siguiente acción a partir de capturas de pantalla e historial temporal (`prev_image`).
- Soporte de chunks de dos acciones consecutivas.
- Procesamiento multimodal heredado del modelo base (visión y audio en los towers congelados), aunque el adaptador solo entrena el thinker.
- Capacidad conversacional y de generación de texto según el pipeline `text-generation`.
- Multilingüe limitado a inglés y chino.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.
- No se documenta modo thinking extendido más allá de la línea `think:` opcional del DSL.

## Casos de uso

- Automatización de escritorio en tiempo real: el modelo actúa como política L2 que, tras la captura de pantalla de VirtualRuntime y el filtro L1, genera una acción en menos de 305 ms por paso, lo que permite bucles cerrados de 3 pasos en menos de 1 segundo (0,79-0,97 s medidos en tareas de escritura de notas).
- Agentes GUI de bajo presupuesto de latencia: con un objetivo de 500 ms end-to-end, el adaptador sirve para entornos donde un modelo grande en la nube (L3) sería demasiado lento, delegando solo las decisiones ambiguas a la capa externa.
- Asistentes de escritura de notas y mensajería: las tareas "Write a note" y "Take a note" se completaron con éxito en 3 pasos y latencias de 221-304 ms, lo que lo hace adecuado para flujos de productividad simples.
- Investigación en computer use con hardware consumer: el pipeline completo (entrenamiento en 882,9 s y pico de 12,96 GB en una RTX 5060 Ti) permite reproducir experimentos de políticas GUI sin clústeres.
- Evaluación comparativa de formatos de salida: el DSL compacto reduce tokens objetivo unas 3 veces frente a JSON, útil para estudiar el compromiso entre precisión (75 % exacto en virtual_v2) y latencia.
- Integración en arquitecturas de tres capas: el adaptador está pensado para conectarse a un servidor vLLM compatible con OpenAI en `:8000` y a un orquestador que aplica guardrails de seguridad externos antes de ejecutar la acción.
- Prototipado de agentes multi-paso con memoria visual: los 311 registros con `prev_image` permiten modelar dependencias temporales entre capturas consecutivas.

## Benchmarks y rendimiento

Evaluación con vLLM en RTX 5060 Ti de 16 GB, formato compact v2, mediante el `OpenAICompatProvider` de OpenSkydive (construcción de prompt, data URLs de imagen, respuesta en streaming y parseo compacto):

| Bench | Exact / parsed | Latencia | TTFT |
|---|---|---|---|
| virtual_v2 next-action (24 rec) | 18/24 (75,0 %), parsed 24/24 | media 242,8 ms · p50 220,6 ms · p95 339,3 ms | media 133,0 / p50 120,2 / p95 180,8 ms |
| VideoCUA next-action (32 rec) | 2/32 (6,2 %), parsed 32/32 | media 206,8 ms · p50 221,6 ms · p95 237,1 ms | media 168,2 / p50 173,3 ms |

Bucle completo de AgentEngine (captura de VirtualRuntime, gate L1, L2 vLLM, parseo compacto, seguridad y ejecución), script `training/eval_engine_l2.py`:

| Tarea | Éxito | Pasos | Latencia por llamada | Tiempo total |
|---|---|---|---|---|
| Write a note (EN) | Sí | 3 | 268,5 / 304,1 / 263,8 ms | 0,97 s |
| Take a note (EN) | Sí | 3 | 221,6 / 233,3 / 242,6 ms | 0,79 s |
| Chinese note | Sí | 3 | 218,1 / 233,4 / 239,9 ms | 0,79 s |
| Send a message (EN) | No (error de precisión: clic o acción incorrecta) | 3 | 221,5 / 201,5 / 240,5 ms | 0,78 s |

La versión v1 obtenía 17/24 exactos; v2 mejora a 18/24 con la misma latencia de 220-240 ms. El adaptador JSON v2 (`rui232/openskydive-omni-3b-lora-v2`) alcanza un 95,8 % exacto a mayor latencia. Los resultados completos están en `results/3b_compact_v2_vllm_eval.json`, `results/3b_compact_v2_vllm_videocua.json` y `results/3b_compact_v2_engine_e2e.json`.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint fusionado en fp16 ocupa 8,8 GB; el entrenamiento registró un pico de 12,96 GB en una RTX 5060 Ti de 16 GB.
- GPU recomendadas: RTX 5060 Ti de 16 GB (la usada en entrenamiento y evaluación); no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, en tarjetas con al menos 16 GB de VRAM para el checkpoint fp16 fusionado; no se documentan opciones cuantizadas.
- Opciones de despliegue: vLLM 0.35 con FlashAttention v2 y torch.compile (script `training/serve_l2_vllm.sh`, servidor compatible con OpenAI en `:8000`); `transformers.generate` funciona pero con latencias de 1,4-1,8 s, por encima del objetivo de 500 ms. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 206-243 ms de media por llamada con vLLM, TTFT de 133-168 ms de media, y pasos completos de 218-304 ms incluyendo captura, construcción de prompt, streaming HTTP, parseo, seguridad y ejecución. La ejecución de vLLM requiere WSL2 o Linux con passthrough de GPU, ya que no hay wheel nativo de vLLM para Windows.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSkydive Omni-3B Compact L2 LoRA v2 (este) | 4,74B thinker + 29,93M LoRA | No disponible | 18/24 (75 %) virtual_v2; 2/32 (6,2 %) VideoCUA; 206-243 ms | Qwen Research (no comercial) | Hugging Face, 0 descargas |
| OpenSkydive Omni-3B Compact L2 LoRA v1 (`rui232/openskydive-omni-3b-compact-lora`) | Mismo base y esquema | No disponible | 17/24 exactos, misma latencia | Qwen Research | Hugging Face |
| OpenSkydive Omni-3B JSON LoRA v2 (`rui232/openskydive-omni-3b-lora-v2`) | Mismo base y esquema | No disponible | 95,8 % exacto, mayor latencia | Qwen Research | Hugging Face |
| Qwen/Qwen2.5-Omni-3B (base) | 3B (thinker de 4,74B según el autor) | No disponible | No disponible como política GUI | Qwen Research | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables de computer use en la información proporcionada.

## Limitaciones y advertencias

- Precisión limitada: 18/24 (75 %) exactos en virtual_v2, 4/8 en rollout cerrado y solo 2/32 (6,2 %) en VideoCUA held-out; la generalización a aplicaciones reales requiere más datos y épocas (el autor señala VideoCUA 10K y GroundCUA como siguiente paso).
- Dependencia de despliegue: la latencia inferior a 500 ms solo se consigue con vLLM en WSL2 o Linux con passthrough de GPU; con `transformers.generate` la latencia sube a 1,4-1,8 s.
- Sin entrenamiento de seguridad: el modelo no incorpora guardrails; la seguridad se aplica externamente mediante clasificadores y monitores por capas de OpenSkydive. No se deben desplegar políticas crudas sin estas protecciones.
- Restricción de licencia: derivado de Qwen2.5-Omni-3B bajo Qwen Research License Agreement, solo para investigación y evaluación no comercial; el uso comercial exige una licencia separada de Alibaba Cloud.
- Idiomas: solo inglés y chino; no hay soporte documentado de castellano.
- Sesgos y alucinaciones: no se documentan análisis específicos de sesgo ni tasas de alucinación; al ser una política de acciones GUI, los errores se manifiestan como clics o comandos incorrectos (como en la tarea "Send a message").
- Proyecto independiente: OpenSkydive no está afiliado ni respaldado por OpenAI ni por Alibaba Cloud.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopción externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rui232/openskydive-omni-3b-compact-v2-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Omni-3B
- Adaptador v1: `rui232/openskydive-omni-3b-compact-lora` (en Hugging Face)
- Adaptador JSON v2: `rui232/openskydive-omni-3b-lora-v2` (en Hugging Face)
- Paper CUA-Suite (VideoCUA): arXiv:2603.24440
- Resultados de entrenamiento: `results/3b_compact_v2_train_summary.json`
- Resultados de evaluación: `results/3b_compact_v2_vllm_eval.json`, `results/3b_compact_v2_vllm_videocua.json`, `results/3b_compact_v2_engine_e2e.json`
- Scripts de servicio y evaluación: `training/serve_l2_vllm.sh`, `training/export_merged_l2.py`, `training/eval_engine_l2.py`
- Códec del DSL compacto: `openskydive/compact.py`
