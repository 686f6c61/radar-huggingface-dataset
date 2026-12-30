# VisorCraft/Mindfall-Bolt-E4B-Champion-GGUF

## Resumen

Mindfall Bolt E4B Champion (GGUF) es una publicacion cuantizada del modelo Mindfall Bolt E4B, un ajuste fino de nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 desarrollado por VisorCraft. El modelo esta especializado en memoria de estado comprimido persistente mediante MongrelKV v2 (MKKV), un esquema de hidratacion dispersa de la cache KV en capas globales concretas, orientado a mantener informacion de sesiones largas sin relleno completo del prefijo.

El peso completo declarado en el Hub es de 7.518.069.290 parametros, con un checkpoint base post-entrenado a partir de Google Gemma 4 E4B y un adaptador LoRA (r=32, alpha=64) fusionado solo en las capas del modelo de lenguaje. El repositorio distribuye un GGUF Q4_K_M de 5,0 GiB con tokenizer y plantilla de chat embebidos, compatible con llama.cpp y con motores adaptados para hidratacion MKKV.

Es relevante ahora porque propone una alternativa a RAG clasico para memoria de largo plazo: en LongMemEval-S el modelo con MongrelKV v2 alcanza 48,40% frente al 44,80% del modelo base con RAG textual, y se publican verificaciones de despliegue en NPU Zhouyi V3 y ARM64 NEON. No obstante, el proyecto es muy reciente (0 descargas, 0 likes) y su licencia y ecosistema requieren revision antes de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de NVIDIA Nemotron-3.5-Bolt-E4B (post-entrenado desde Gemma 4 E4B); capas de memoria MongrelKV v2 en capas globales fa_5_11_17_23 |
| Parametros totales | 7.518.069.290 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo GGUF publicado); KV cache mixta l23q8_restq4 (INT8 grupo-32 en capa 23, INT4 grupo-32 en capas 5, 11 y 17) |
| Idiomas soportados | ingles (en) |
| Licencia | openmdw-1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF v3, 2D-squeezed, 720/720 tensores, tokenizer y plantilla de chat embebidos |

## Arquitectura y entrenamiento

El modelo parte de nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 (revision 45cdd367821cb229f1484dfa665954f738f710dc), a su vez post-entrenado desde Google Gemma 4 E4B. Sobre esa base se fusiona el adaptador s2_v8_180_s2v6cf / checkpoint-80, un LoRA con r=32 y alpha=64 aplicado exclusivamente a las capas del modelo de lenguaje; los tensores vision_tower, audio_tower y multi_modal_projector (1.411 tensores) permanecen congelados y bit-exactos respecto al modelo base, lo que preserva compatibilidad con los GGUF mmproj y DFlash de NVIDIA.

La innovacion principal es el formato de estado MongrelKV v2 (MKKV): hidratacion dispersa de la cache KV en las capas globales [5, 11, 17, 23] con cuantizacion mixta por grupos de 32. El export GGUF aplica una compresion 2D y estampa metadatos mindfall.* (mongrel_kv_v2 / fa_5_11_17_23 / l23q8_restq4). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO mas alla del post-entrenamiento heredado del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles.
- Memoria persistente de sesiones largas mediante hidratacion MKKV v2 y recuperacion dispersa de cache KV.
- Compatibilidad con protocolo de consulta de memoria y verificacion de citas [mem:<id>] cuando se usa junto a mindfall_runtime.
- Capacidades multimodales heredadas del modelo base (vision mediante vision_tower y audio mediante audio_tower), conservadas bit-exactas aunque las pruebas publicadas se centran en texto.
- Decodificacion especulativa mediante el drafter DFlash opcional (--drafter --drafter-k 3), reportada en 24,88 tok/s en NPU.
- Ejecucion en CPU, CUDA, Metal, Vulkan, ROCm, NPU Zhouyi V3 (tripi) y ARM64 NEON con el fork visorcraft/llama.cpp.
- No se documenta soporte de tool calling o function calling en la informacion disponible.

## Casos de uso

- Memoria de largo plazo en asistentes conversacionales: el modelo puede recuperar informacion de sesiones previas mediante MKKV v2 en lugar de reenviar todo el historial, reduciendo coste de prefijo y aprovechando la ventana de memoria persistente documentada en LongMemEval-S.
- Analisis de repositorios con memoria bi-temporal: junto a mindfall_runtime y MongrelDB, el modelo consulta estado versionado de un repositorio y cita resultados verificables con [mem:<id>].
- Despliegue en dispositivos de borde: con 5,0 GiB en Q4_K_M y ejecucion verificada en NPU Zhouyi V3 y ARM64 NEON, es adecuado para equipos sin GPU dedicada; se reportan 24,68 tok/s y 62,80x de mejora en TTFT en NPU.
- Preguntas multi-salto sobre documentos: los resultados en HotpotQA-500 (64,4% frente a 64,0% con KV BF16) indican retencion de capacidad de razonamiento documental tras la compresion de estado.
- Evaluacion de esquemas de cuantizacion de cache KV: sirve como banco de pruebas reproducible para comparar MKKV v2 con RAG textual y KV BF16 en tareas de memoria.
- Prototipado de agentes con contexto de sesion acotado: la hidratacion por paginas permite reconstruir contexto bajo demanda en lugar de mantener la cache completa residente.
- Filtrado por autorizacion: el autor reporta evaluaciones de seguridad (Suite 1, 13/13; OOD-50, 50/50; 0/400 fugas en brazos protegidos), util como base para validar politicas de acceso a memoria.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Notas |
|---|---|---|
| LongMemEval-S (mem_off, base congelado) | 4,20% | Sin evidencia |
| LongMemEval-S (base congelado + RAG textual) | 44,80% | 30,43% FA, 34/40 GenCap |
| LongMemEval-S (s2v6cf/80 + RAG textual, emparejado) | 54,40% | 54,89% no-abs, 5,96% FA |
| LongMemEval-S (s2v6cf/80 + MongrelKV v2) | 48,40% | 242/500, 49,79% no-abs, 8/30 _abs, 4,04% FA |
| GenCap-192 (retencion de capacidad general) | 36/40 (90,0%) | PASS |
| HotpotQA-500 (l23q8_restq4 frente a KV BF16) | 64,4% | 0,4% FA frente a 64,0% BF16 |
| Locked-120 (symF1 / ansF1 / abs) | 0,3337 / 0,3144 / 0,9917 | Evaluacion con plantilla de chat |
| OOD-50 / Suite 1 de seguridad | 50/50 · 13/13 | 0/400 fugas en brazos protegidos |
| NPU Zhouyi V3 (tripi, 4.120 tokens, --pld) | 16/16 recall | 24,68 tok/s, 62,80x TTFT, 0 fallbacks |
| ARM64 NEON (visorcraft/llama.cpp) | 4/4 recall | Paridad bit-exacta 2/2 con NPU, 215,16x TTFT |

Todas las cifras de LongMemEval-S proceden, segun el autor, de una evaluacion con IDs de sesion anonimizados (s01, s02, ...), n=500, juez Qwen/Qwen2.5-14B-Instruct e inv=0. No constan resultados publicados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 5,0 GiB para el archivo Q4_K_M, mas el espacio de la cache KV segun longitud de contexto y esquema de hidratacion MKKV.
- GPU recomendadas: no se especifican en la informacion disponible; el GGUF Q4_K_M es ejecutable en CPU y familias CUDA, Metal, Vulkan y ROCm.
- Cabe en GPU de consumo: si, con cualquier GPU de 8 GB o mas de VRAM en Q4_K_M, aunque no se publican mediciones especificas en tarjetas concretas.
- Opciones de despliegue: llama.cpp y motores GGUF; para hidratacion MKKV nativa se requiere el fork visorcraft/llama.cpp (rama feat/mongrelkv-v2-sparse-kv) o tripi v3.0.0; stock llama-server solo ofrece RAG textual. No se documenta vLLM, Ollama ni TGI.
- Anchuras de memoria indicadas por el autor: 768d para el retriever dense Mindfall-P2c-768d.
- Latencia y throughput conocidos: 24,68 tok/s y 62,80x de mejora de TTFT en NPU Zhouyi V3 con 4.120 tokens; 215,16x de TTFT en ARM64 NEON; 24,88 tok/s con decodificacion especulativa DFlash en NPU.
- Aceleradores especificos: NPU CIX P1 / Zhouyi V3 mediante tripi.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de memoria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mindfall Bolt E4B Champion GGUF | 7.518.069.290 | no disponible | MongrelKV v2, hidratacion dispersa de KV | openmdw-1.1 | GGUF Q4_K_M en Hugging Face |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 | no disponible | no disponible | Sin memoria persistente especifica | no disponible | BF16 en Hugging Face |
| Qwen/Qwen2.5-14B-Instruct | no disponible | no disponible | Usado como juez en la evaluacion; sin MKKV | no disponible | Hugging Face |
| microsoft/phi-4 | no disponible | no disponible | Verificacion dual-judge; sin MKKV | no disponible | Hugging Face |

La comparativa se limita a los modelos citados en la documentacion del autor. No se dispone de datos homogeneos de parametros, contexto o rendimiento para los tres ultimos en esta informacion.

## Limitaciones y advertencias

- El modelo esta entrenado y etiquetado solo para ingles; el uso en castellano no esta evaluado ni soportado oficialmente.
- La ganancia de MongrelKV v2 en LongMemEval-S (48,40%) es inferior a la de RAG textual sobre el mismo checkpoint (54,40%), por lo que la memoria comprimida no sustituye a RAG en todos los casos.
- El estado MKKV nativo requiere un fork especifico de llama.cpp o tripi; con llama-server estandar se obtiene unicamente generacion con RAG textual.
- El proyecto tiene 0 descargas y 0 likes y fue creado el 30 de diciembre de 2026, por lo que no existe validacion independiente de los resultados reportados.
- Los benchmarks fueron producidos y verificados por el propio autor con un checkpoint interno (checkpoint-80); la reproducibilidad externa exige reentrenar el adaptador cuyos pesos aparecen solo como SHA-256.
- Licencia openmdw-1.1: es necesario revisar los terminos exactos del archivo LICENSE antes de uso comercial, junto con las atribuciones de NVIDIA y Gemma (NOTICE, TRADEMARKS.md).
- Riesgo de alucinacion: el propio autor reporta tasas de falso positivo del 4,04% al 8% en LongMemEval-S para el brazo MongrelKV v2; en tareas de memoria esto puede traducirse en citas o recuerdos incorrectos.
- Los tensores de vision y audio estan congelados, pero las evaluaciones publicadas no cubren tareas multimodales, por lo que su calidad efectiva no esta verificada.
- No se dispone de longitud de contexto declarada, datos de sesgos ni evaluaciones en dominios fuera de los mencionados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/VisorCraft/Mindfall-Bolt-E4B-Champion-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Retriever dense Mindfall-P2c-768d: https://huggingface.co/VisorCraft/Mindfall-P2c-768d
- Runtime y releases mindfall: https://github.com/visorcraft/mindfall/releases/tag/v1.0.0
- Fork de llama.cpp con soporte MongrelKV v2: https://github.com/visorcraft/llama.cpp
- Motor tripi v3.0.0: https://github.com/visorcraft/tripi/releases/tag/v3.0.0
- Articulos y trazas detalladas: https://github.com/visorcraft/visorcraft-papers
