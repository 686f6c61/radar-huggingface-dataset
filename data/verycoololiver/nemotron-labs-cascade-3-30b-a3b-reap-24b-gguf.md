# verycoololiver/Nemotron-Labs-Cascade-3-30B-A3B-REAP-24B-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-REAP-24B-GGUF es una cuantización GGUF del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B (30B parámetros totales, 3,6B activos por token, 128 expertos enrutados) publicada por el usuario verycoololiver. El autor aplica una poda selectiva mediante REAP (*Router-weighted Expert Activation Pruning*) que reduce los expertos enrutados de 128 a 96 (un 25% menos), bajando el total de parámetros a 24,23B, y posteriormente cuantiza con `IQ4_NL` calibrado con imatrix (163 de 163 tensores sin fallbacks).

El problema que resuelve es práctico: el modelo original en GGUF no cabe en tarjetas de 16 GB porque las dimensiones del modelo (`hidden_size=2688`, `moe_intermediate_size=1856`) no son múltiplos de `QK_K=256`, obligando a `llama.cpp` a hacer fallbacks a `Q5_0`/`Q8_0` en los tensores MoE. El resultado pesa 12,89 GiB (frente a 17,02 GiB del `Q4_0` sin podar), lo que permite inferencia 100% en GPU dentro de 16 GB de VRAM con contexto de hasta 128K en `f16`, y en GPUs de 12 GB con solo 5 tensores MoE descargados.

Es relevante por combinar poda MoE, cuantización imatrix de bloque 32 y una arquitectura híbrida Mamba-2/GQA con caché KV reducida (solo 6 capas de atención), habilitando razonamiento, generación de código y uso de herramientas en hardware consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 SSM + GQA (6 capas de atención), MoE con top_k=6 en 23 capas |
| Parametros totales | 24.232.259.168 (24,23B) tras poda REAP; 31,58B en el modelo base |
| Parametros activos | 3,6B por token (top_k=6) |
| Longitud de contexto | Hasta 1M máximo nominal; probado y viable en 64K/128K `f16` y 256K `q8_0` |
| Tipos de cuantizacion | `IQ4_NL` (block-32, imatrix) en 163/163 tensores, `Q8_0` en `output.weight`, `F32` exacto en normas/gates/SSM |
| Idiomas soportados | en |
| Licencia | openmdw-1.1 (tags: license:other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un híbrido Mamba-2 con 23 capas SSM, 6 capas de atención GQA (`num_key_value_heads=2`, `head_dim=128`) y 23 capas MoE con 128 expertos enrutados y 23 expertos compartidos. La poda REAP de verycoololiver reduce los expertos enrutados de 128 a 96 eliminando el 25% menos saliente según masa de activación enrutada, preservando el 97,25% de la masa de activación total (98,1-99,8% en capas profundas L13-L51). Todos los expertos compartidos, las capas SSM y las capas de atención permanecen intactos.

La cuantización usa `IQ4_NL` con matriz de calibración imatrix de bloque 32, sin ningún fallback (163/163 tensores), más `Q8_0` en `output.weight` y `F32` exacto en normas, gates y parámetros SSM. El autor indica que una poda más agresiva de 72 expertos (10,00 GiB) fue descartada porque degradaba severamente el modelo (PPL de 18,27 en WikiText-2, GSM8K 3/12). No se dispone de datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento, con modo thinking activado por defecto mediante etiquetas think en la plantilla de chat.
- Programación y agentic coding (`coding`, `agentic-coding` en los tags).
- Uso de herramientas / tool calling (`tool-use`).
- Razonamiento multi-paso para agentes.
- Conversación multirretorno (pipeline `conversational`).
- Contexto largo real (KV cache de ~0,38 GiB a 64K en `f16`, ~0,75 GiB a 128K).
- Idiomas: solo inglés.

## Casos de uso

- Codificación asistida en local: en una GPU de 16 GB se puede ejecutar el modelo completo con 64K-128K de contexto para autocompletado y refactorización de código sin enviar datos a la nube. El autor reporta 83,3% en HumanEval (12 tareas) frente al 58,3% del `Q4_0` sin podar.
- Agentes autónomos multi-paso: los tags `agentic-coding` y `tool-use` y la ventana de contexto permiten mantener el estado de tareas largas con tool calling integrado en el bucle del agente.
- Asistentes de razonamiento con modo thinking: la plantilla activa etiquetas think por defecto (`temperature=1.0`, `top_p=0.95`, `top_k=0`, `--jinja`), adecuado para tareas de análisis sobre documentación técnica en inglés.
- Despliegue en laptops y estaciones con 12 GB de VRAM: con descarga selectiva de 5 tensores MoE (opción del autor) el modelo cabe en GPUs de 12 GB, lo que permite uso offline en portátiles gaming o Mac de 24 GB.
- Análisis de repositorios y documentación extensa: el caché KV híbrido (solo 6 capas de atención) mantiene el coste de contexto bajo incluso a 256K con KV en `q8_0`, útil para resúmenes y Q&A sobre ficheros muy largos.
- Evaluación e investigación de técnicas de poda MoE: el repositorio incluye el imatrix de calibración y un JSON de evaluación, permitiendo reproducir o experimentar con repodas o recuantizaciones.
- Atención técnica con contexto largo en inglés: 64K tokens con ~13,8 GB totales de VRAM hacen viable atender tickets o hilos extensos sin truncar contexto.

## Benchmarks y rendimiento

Datos del autor con `llama.cpp` (commit `333ab2e`), `enable_thinking=False`, mismo split de WikiText-2 (10×512) y mismas 12 tareas de GSM8K y HumanEval:

| Modelo | Expertos | Tamaño disco | ¿Cabe en 16 GB? | WikiText-2 PPL ↓ | GSM8K (12) ↑ | HumanEval (12) ↑ | Parada limpia | Velocidad CPU |
|---|---:|---:|:---:|---:|---:|---:|---:|---:|
| REAP-24B (96E) IQ4_NL (este) | 96/128 (97,25% masa) | 12,89 GiB | Sí (hasta 128K `f16`) | 14,26 ± 0,82 | 9/12 (75,0%) | 10/12 (83,3%) | 24/24 | 6,8 tok/s |
| Base sin podar Q4_0 (`bartowski`) | 128/128 | 17,02 GiB | No (requiere offload) | 12,64 ± 0,72 | 7/12 (58,3%) | 7/12 (58,3%) | 24/24 | 6,0 tok/s |
| Otro sin podar IQ4_NL (`FiskQ`) | 128/128 | 17,25 GiB | No (requiere offload) | — | — | — | — | — |
| Otro sin podar IQ2_XXS (`bartowski`) | 128/128 | 16,84 GiB | No (requiere offload) | — | — | — | — | — |

Observación del autor: la poda con 72 expertos (10,00 GiB, 43,75% podado) fue probada y descartada; las capas MoE tempranas L01/L03 distribuyen el enrutado de forma casi uniforme y retienen solo el 68% de masa a 72E, lo que eleva la PPL a 18,27 y baja GSM8K a 3/12.

## Requisitos de hardware

- VRAM estimada: 12,89 GiB de pesos + ~0,38 GiB de KV a 64K (`f16`) y ~0,05 GiB de estado SSM → ~13,8 GiB totales en 16 GB, o ~14,3 GiB con 128K en `f16`. A 256K con KV en `q8_0` el KV ocupa ~0,75 GiB, cabe en 16 GB.
- GPUs de 16 GB: RTX 4080, RTX 4060 Ti 16 GB, RTX 5070 Ti 16 GB, A4000 16 GB, etc. (inferencia 100% en GPU).
- GPUs de 12 GB: RTX 3060 12 GB, RTX 4070 12 GB, RTX 4070 SUPER; requiere descargar 5 tensores MoE según el autor.
- Macs de 24 GB: soportado según el repositorio.
- No cabe en GPUs de 8 GB.
- Despliegue: `llama.cpp`, LM Studio, Ollama. Opciones de servidor con llama.cpp con `--jinja` habilitado; el autor no documenta vLLM ni TGI para esta cuantización.
- Velocidad reportada: 6,8 tok/s en CPU (el autor no publica tok/s en GPU). Sin datos de latencia.
- Muestreo recomendado por NVIDIA: `temperature=1.0`, `top_p=0.95`, `top_k=0`.

## Comparativa con modelos similares

| Modelo | Parámetros relevantes | Contexto | Rendimiento eval. autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este REAP-24B (96E) IQ4_NL | 24,23B totales, 3,6B activos | Hasta 128K `f16` en 16 GB | GSM8K 75%, HumanEval 83,3%, PPL 14,26 | openmdw-1.1 | GGUF en HF |
| Base sin podar Q4_0 (`bartowski`) | 31,58B totales, 3,6B activos | Contexto completo solo con offload | GSM8K 58,3%, HumanEval 58,3%, PPL 12,64 | openmdw-1.1 | GGUF en HF (17,02 GiB) |
| Base sin podar IQ2_XXS (`bartowski`) | 31,58B totales | Requiere offload | No disponible | openmdw-1.1 | GGUF en HF (16,84 GiB) |
| Qwen4-35B-A3B-REAP-20B-12GB-GGUF (mismo autor) | 20B totales | No disponible | No disponible en la información proporcionada | No disponible | GGUF en HF |

## Limitaciones y advertencias

- Idioma: solo inglés; el resto de idiomas no están soportados de forma declarada.
- La poda introduce degradación frente al modelo base: PPL 14,26 frente a 12,64 del `Q4_0` sin podar en WikiText-2.
- Las evaluaciones reportadas son del propio autor, con muestras pequeñas (12 tareas de GSM8K y 12 de HumanEval) y sin paridad en cuantización (compara `IQ4_NL` podado contra `Q4_0` sin podar).
- Modelo cuantizado y podado por un tercero respecto al original de NVIDIA; conviene validar la calidad en la tarea de destino antes de uso en producción.
- Licencia `openmdw-1.1`: es una licencia de modelo abierto con condiciones; revisar los términos para uso comercial antes de desplegar.
- Riesgo de alucinación inherente a modelos MoE de este tamaño, agravado por la cuantización y la poda de expertos.
- El modo thinking está activado por defecto en la plantilla de chat; si se desea respuesta directa debe desactivarse explícitamente (el autor usó `enable_thinking=False` en sus evaluaciones).
- El tamaño de contexto máximo disponible depende de la memoria y del backend (`llama.cpp`/GGUF), no de un valor absoluto universal.
- No hay GPU real benchmarkeada: los tiempos de 6,8 tok/s son solo en CPU.

## Enlaces

- Repositorio GGUF: https://huggingface.co/verycoololiver/Nemotron-Labs-Cascade-3-30B-A3B-REAP-24B-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Perfil del autor: https://huggingface.co/verycoololiver
- Modelo hermano (Qwen4-35B-A3B-REAP-20B-12GB-GGUF): https://huggingface.co/verycoololiver/Qwen4-35B-A3B-REAP-20B-12GB-GGUF
- Modelo hermano (Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-GGUF): https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-GGUF
- Modelo hermano (Muse-Glimmer-1.5-30B-8GB-GGUF): https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-8GB-GGUF
- Evaluación y auditoría de tensores (JSON): https://huggingface.co/verycoololiver/Nemotron-Labs-Cascade-3-30B-A3B-REAP-24B-GGUF/blob/main/cascade3_96e_eval.json
