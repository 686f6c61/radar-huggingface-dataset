# zenlm/zen6-nano-9b

## Resumen

Zen 6 Nano (9B) es un modelo de lenguaje multimodal y orientado a agentes, publicado en pesos abiertos bajo licencia Apache-2.0 por Hanzo AI, Zen LM y Zoo Labs Foundation. Su rasgo definitorio es que sus pesos lineales se almacenan en formato ternario de 1,58 bits tras un post-entrenamiento realizado directamente en el espacio de pesos ternario, lo que reduce el tamaño de los ficheros GGUF a entre 2,00 y 2,56 GB para el tier de 9B. La arquitectura combina bloques de atención lineal Gated-DeltaNet con bloques de atención completa con Grouped-Query Attention y un proyector de visión para entrada imagen-texto.

El modelo está especialmente diseñado para flujos agénticos: ejecución de tool calling en varios pasos con etiquetas `tool_call` y `tool_response`, recuperación de errores y abstención calibrada, integrado con el protocolo MCP de Hanzo. Se distribuye en formatos específicos (`PQ2_0`, `PTQ1_0`, `Q2_0`) compatibles con el runtime `hanzo-engine` y parcialmente con llama.cpp en el caso de `Q2_0`.

Es relevante ahora porque propone un modelo multimodal agéntico que cabe en CPU y en GPUs de consumo con un coste de memoria muy bajo, pensado para CI/CD sin coste por token y para backends de videojuegos. No obstante, la propia model card lo marca como pre-release pendiente de certificación `hanzo-gate` 12/12, sin resultados de evaluación publicados todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: bloques Gated-DeltaNet (atención lineal) intercalados 3:1 con bloques de atención completa Grouped-Query, MLPs SwiGLU, proyector de visión multimodal y rotación de pesos/embeddings en base Sylvester-Walsh-Hadamard |
| Parametros totales | 1.470.621.184 según metadatos del Hub (etiquetado como tier 9B en la model card); discrepancia no aclarada por el autor |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria nativa 1,58-bit: `PQ2_0` (2,125 bpw), `PTQ1_0` (1,750 bpw), `Q2_0` (2,250 bpw); también `Q8_0`, `Q4_0`, BF16 y MLX 4-bit y 2-bit según la model card |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tipos GGML 142, 143 y 42), más variantes MLX; safetensors no listados |

## Arquitectura y entrenamiento

El backbone es híbrido: por cada bloque de atención completa Grouped-Query hay tres bloques de atención lineal Gated-DeltaNet, con MLPs SwiGLU y un proyector de visión (`mmproj`) para tareas image-text-to-text. La innovación principal es la rotación de outliers en base Sylvester-Walsh-Hadamard: los pesos lineales y los embeddings de tokens se almacenan en una base ortonormal Hadamard con vectores de signo ±1 por canal (metadatos `prism.hadamard.*` en el GGUF), lo que elimina los outliers de activación y permite que los pesos ternarios `{-d, 0, +d}` en grupos de 128 conserven precisión densa.

El post-entrenamiento se realiza directamente en el espacio ternario mediante QAT con Straight-Through Estimator y optimizadores híbridos Muon + AdamW. La alineación primaria se ejecuta sobre maestros BF16 canónicos y después se exporta a Q8_0, Q4_0, MLX 4-bit y, mediante recuperación QAT con profesor BF16, a los formatos ternarios extremos `PTQ1_0` y `PQ2_0`. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno y razonamiento de varios pasos.
- Tool calling y function calling nativo con etiquetas `tool_call` y `tool_response`, recuperación de errores y abstención calibrada de herramientas.
- Integración con MCP (Model Context Protocol) de Hanzo para herramientas `fs`, `exec`, `code`, `git`, `test`, `hanzo` y director de motor de juego.
- Capacidades multimodales de imagen a texto mediante el proyector de visión `mmproj`.
- Personas configurables por el desarrollador (NPCs de Godot, extractores JSON), respetando instrucciones de sistema personalizadas.
- Decodificación especulativa integrada: Multi-Token Prediction (MTP) y DFlash2 (draft por difusión de bloques), además de `SA_SPEC` (autómata de sufijos) y `GuardedDraft` en `hanzo-engine`.
- Idiomas soportados: no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Atención al cliente automatizada en CPU: con `PTQ1_0` (~2,00 GB) el modelo puede servirse en `hanzo-engine` o llama.cpp en hardware modesto y gestionar conversaciones multi-turno con tool calling para consultar sistemas internos; el contexto máximo no está publicado, por lo que habría que validarlo antes de fijar la política de conversación.
- Generación de código y tareas de repositorio en producción: el modelo invoca herramientas `fs`, `exec`, `git` y `test`, lo que permite integrarlo en pipelines de CI/CD para leer ficheros y ejecutar tests sin intervención humana.
- CI/CD de integración LLM sin coste por token: el ejemplo oficial de GitHub Actions carga `zen6-nano-2b-PTQ1_0.gguf` (~429 MB) en runners de CPU con `-ngl 0` para pruebas de integración de tool calling sin claves de API.
- NPCs y dirección de juego: el modelo respeta personas de desarrollador (por ejemplo, NPCs de Godot) y actúa como director de motor de juego mediante herramientas dedicadas, útil en prototipado de diálogo dinámico.
- Extracción estructurada de datos desde documentos e imágenes: la combinación de `mmproj` y personas de tipo extractor JSON permite procesar capturas o tickets en un backend local con memoria reducida.
- Agente de automatización de operaciones locales: la invocación de `exec` y `test` junto con la recuperación de errores permite construir asistentes que diagnostican fallos de build o ejecutan scripts de mantenimiento.
- Despliegue en Apple Silicon y Edge: los paquetes MLX 2-bit y los formatos ternarios permiten ejecutar el modelo en portátiles con memoria unificada mediante `mlx-lm`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que los ficheros `eval_receipts/*.json` y `SHA256SUMS` se publicarán tras completar la certificación `hanzo-gate` 12/12, por lo que a fecha de la ficha no hay MMLU, HumanEval, GSM8K ni otros datos verificables.

## Requisitos de hardware

- VRAM estimada para inferencia (tier 9B ternario): ~2,0 GB con `PTQ1_0`, ~2,4 GB con `PQ2_0` y ~2,6 GB con `Q2_0`, más el proyector de visión (624 MB en Q8_0 o 922 MB en BF16) y la caché KV cuyo tamaño depende de un contexto no publicado.
- Con decodificación especulativa hay que sumar los borradores: 2,68 GB para `PQ2_0-MTP-Q8_0` y 1,57 GB para `DFlash2-Q8_0`.
- Cabe en GPUs de consumo de gama media y baja (por ejemplo, tarjetas con 6-8 GB) e incluso en CPU; las variantes `PQ2_0` están optimizadas para SIMD, `dp4a` en CUDA, ROCm y Metal.
- Opciones de despliegue: `hanzo-engine` (CUDA, Metal, ROCm, Vulkan, CPU) con `hanzo up` y servidor OpenAI-compatible en `http://127.0.0.1:36900/v1`; llama.cpp (upstream b11556+ para `Q2_0`); `mlx-lm` en Apple Silicon para paquetes 2-bit; no se menciona soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zenlm/zen6-nano-9b | 1.470.621.184 según Hub (tier 9B) | no disponible | Apache-2.0 | GGUF y MLX en Hugging Face | Ternario 1,58-bit, multimodal, agéntico, pre-release |
| Alternativas de 1,58-bit comparables | no disponible | no disponible | no disponible | no disponible | No hay datos en la información proporcionada para fijar comparaciones numéricas |

No se dispone de datos de benchmarks ni de parámetros verificables de modelos comparables en la información suministrada, por lo que no se puede establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Estado pre-release: la model card indica "Pre-release staging — pending full 12/12 `hanzo-gate` certification", sin resultados de evaluación ni checksums publicados.
- Discrepancia de parámetros: los metadatos del Hub declaran 1.470.621.184 parámetros frente a la etiqueta 9B de la model card; conviene verificarlo antes de dimensionar despliegues.
- Idiomas soportados, longitud de contexto y datos de entrenamiento no publicados, lo que impide garantizar cobertura multilingüe o ventanas largas.
- Riesgo de alucinación inherente a modelos de este tamaño y a la cuantización ternaria extrema; la abstención de herramientas está calibrada, pero no se han publicado métricas que la respalden.
- Uso comercial: Apache-2.0 permite uso comercial con atribución; hay que revisar `NOTICE` para las atribuciones de terceros.
- Compatibilidad de runtime limitada: `PQ2_0` y `PTQ1_0` requieren `hanzo-engine`; solo `Q2_0` funciona en llama.cpp upstream, lo que restringe las opciones de despliegue estándar.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen6-nano-9b
- Hanzo AI: https://hanzo.ai
- Zen LM: https://zenlm.org
- Zoo Labs Foundation: https://zoo.ngo
- Repositorio de hanzo-engine: https://github.com/hanzoai/engine
