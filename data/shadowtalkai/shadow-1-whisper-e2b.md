# shadowtalkai/Shadow-1-Whisper-E2B

## Resumen

Shadow-1-Whisper-E2B es un checkpoint de asistente conversacional offline y on-device desarrollado por ShadowTalk AI (Karachi, Pakistan), creado por Zain Ahmed Fahad Patel con la cofundadora Sadaf Tayyaba. Se construye como un adaptador LoRA entrenado sobre `google/gemma-4-E4B-it` y publicado como el modelo Gemma 4 E4B fusionado en formato GGUF `Q4_K_M` de 5,3 GB. Aunque el repositorio se llama "E2B", el autor indica explicitamente que los pesos publicados corresponden a la arquitectura base E4B, ya que las formas de los pesos LoRA estan ligadas a la arquitectura del modelo base.

El modelo resuelve el problema de disponer de un asistente privado que funcione sin conexion en el navegador o en local, sin enviar prompts a servidores externos. Su arquitectura es Gemma 4 Dense Edge, con 42 capas, Per-Layer Embeddings (PLE) y un vocabulario de 262K tokens. Soporta ingles, urdu y roman urdu, y hereda el soporte multilingue de Gemma 4 (mas de 140 idiomas en la base). Se distribuye bajo licencia Apache 2.0 y esta orientado a despliegue con Ollama y llama.cpp.

Es relevante porque combina un modelo de ~4,5B parametros efectivos (8B totales con PLE) con capacidades de generacion de graficos estructurados (JSON para ECharts y Mermaid), RAG local con citas inline y ejecucion completamente offline, en un tamano que cabe en equipos de consumo con 6 GB o mas de RAM/VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 Dense Edge (42 capas, Per-Layer Embeddings, vocabulario 262K) |
| Parametros totales | 8B totales con PLE (4,5B efectivos, segun model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K base (por defecto `num_ctx: 8192` en Ollama) |
| Tipos de cuantizacion | GGUF `Q4_K_M` (5,3 GB) |
| Idiomas soportados | Ingles (`en`), urdu y roman urdu (`ur`); 140+ idiomas de la base Gemma 4 |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (text-only) |

## Arquitectura y entrenamiento

El modelo se basa en `google/gemma-4-E4B-it`, una arquitectura Gemma 4 Dense Edge de 42 capas con Per-Layer Embeddings (PLE), que da 8B parametros totales con 4,5B efectivos. Sobre esta base se entreno un adaptador LoRA que posteriormente se fusiono con el modelo base para publicar los pesos finales en GGUF `Q4_K_M` de 5,3 GB. El autor indica que `training_metadata.json` registra el modelo base exacto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el proceso de ajuste. La model card reporta una eval loss final de 0,1046 y un resultado de 43,8% en una evaluacion interna de 16 prompts (ShadowTalk Internal Eval Suite), no verificada.

## Capacidades

- Generacion de texto conversacional con soporte de razonamiento y analisis.
- Generacion de visualizaciones estructuradas (`shadowvisual`): emite bloques JSON puros para ECharts (line, bar, area, pie, donut, radar, scatter, sankey), diagramas Mermaid (flowchart, sequence, mindmap, er, gantt) e infografias Bento.
- RAG local con citas inline: responde estrictamente a partir de pasajes `[RETRIEVED DOCUMENT CONTEXT ...]` con citas `[S1]`, `[S2]` y se niega a fabricar hechos ausentes.
- Aritmetica y SQL: precision determinista en matematicas multi-paso (descuentos, impuestos, probabilidades) y consultas SQL analiticas (agregaciones, filtros, ordenacion).
- Salida bilingue en ingles, urdu y roman urdu, respetando restricciones de salida.
- Generacion, refactorizacion y depuracion de codigo dentro del entorno Agentic `/ide` de ShadowTalk.
- Explicaciones calibradas sobre privacidad: distingue ejecucion local WebGPU/IndexedDB (AES-256-GCM) de Shared Free Tier y enrutamiento cloud BYOK sin proxy.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision y audio: no disponible (el formato es text-only).

## Casos de uso

- Espacio de trabajo de IA privado offline: el modelo permite hacer preguntas, redactar y resumir sin enviar prompts a servidores externos, combinado con el modo privado AES-256-GCM y el Stealth Kill Switch de ShadowTalk AI. Es adecuado por su ejecucion completamente local en GGUF.
- RAG local sobre documentos con citas inline: el usuario carga PDFs, notas o contratos en el pipeline RAG client-side de IndexedDB y recibe respuestas fundamentadas exclusivamente en los fragmentos recuperados con citas `[S1]`/`[S2]`, lo que reduce alucinaciones en entornos documentales.
- Generacion instantanea de graficos, diagramas e infografias: a partir de un prompt de chat, el modelo emite payloads JSON `shadowvisual` para ECharts y Mermaid, util para dashboards y documentacion tecnica sin procesamiento adicional.
- Asistencia ligera de codigo y SQL: acompanante local para informes SQL, helpers de Python/TypeScript y revisiones rapidas en portatiles y estaciones con 6 GB o mas de RAM/VRAM, gracias a su tamano reducido y a la cuantizacion Q4_K_M.
- Flujos bilingues ingles-urdu: redaccion, traduccion y resumen en ingles, urdu y roman urdu, adecuado para equipos o usuarios que operan en esos idiomas.
- Analisis de casos limite en codigo: dentro del `/ide` agentico de ShadowTalk, el modelo puede detectar y depurar casos limite en fragmentos de codigo, aprovechando su soporte de generacion y refactorizacion.
- Atencion al cliente o asistencia conversacional local: con 128K de contexto base (8192 por defecto en Ollama), puede gestionar conversaciones multi-turno con historial extenso en despliegues on-device.

## Benchmarks y rendimiento

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| ShadowTalk 16-Prompt Evaluation | ShadowTalk Internal Eval Suite | Overall Rubric Score (%) | 43,8 | No |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato reportado es el anterior, declarado por el autor y no verificado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,3 GB para el GGUF `Q4_K_M` (el repo ocupa 5,3 GB); con overhead de contexto y runtime se recomienda al menos 6 GB de RAM/VRAM, segun la model card.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, el modelo es apto para GPU de consumo con 6-8 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM (el autor menciona 6 GB+ de RAM/VRAM).
- Opciones de despliegue: Ollama (`ollama run hf.co/shadowtalkai/Shadow-1-Whisper-E2B:Q4_K_M`), llama.cpp; tambien se menciona ejecucion WebGPU en navegador.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Shadow-1-Whisper-E2B | 8B totales / 4,5B efectivos | 128K base (8192 por defecto en Ollama) | Apache 2.0 | GGUF en Hugging Face, Ollama |
| google/gemma-4-E4B-it (modelo base) | 8B totales / 4,5B efectivos | 128K | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables en la informacion proporcionada. El unico punto de comparacion directo es el modelo base `google/gemma-4-E4B-it`, del que Shadow-1-Whisper-E2B hereda arquitectura y tamano, anadiendo el ajuste LoRA y la cuantizacion GGUF.

## Limitaciones y advertencias

- El nombre del repositorio ("E2B") no coincide con el tamano real: el autor aclara que los pesos publicados son el modelo Gemma 4 E4B fusionado (8B totales / 4,5B efectivos), no un modelo de 2B.
- El unico resultado de evaluacion publicado (43,8% en una suite interna de 16 prompts) no esta verificado y no permite comparacion con benchmarks estandar.
- No se dispone de informacion sobre datos de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO), lo que limita la evaluacion de sesgos y robustez.
- Riesgo de alucinacion: aunque el modelo esta calibrado para RAG con citas y se niega a fabricar hechos ausentes en ese modo, fuera de contextos RAG el riesgo de alucinacion no esta cuantificado.
- Limitaciones de idioma: el soporte declarado se centra en ingles, urdu y roman urdu; el resto de los 140+ idiomas de la base Gemma 4 no esta verificado tras el ajuste LoRA.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Gemma 4 y del adaptador.
- Formato text-only: no soporta vision ni audio.
- El contexto por defecto en Ollama es de 8192 tokens, muy inferior a los 128K base; para aprovechar el contexto completo hay que configurar `num_ctx` explicitamente.
- No hay informacion sobre soporte de tool calling ni modo thinking, lo que limita su uso en pipelines agenticos complejos fuera del entorno ShadowTalk.

## Enlaces

- Hugging Face: https://huggingface.co/shadowtalkai/Shadow-1-Whisper-E2B
- ShadowTalk AI: https://shadowtalk-ai.com
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
