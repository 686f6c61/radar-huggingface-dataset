# qwegnai/ERNIE-5.5-Flash-Base-hq8g32-shvq15g64-shvq3g64

## Resumen

ERNIE-5.5-Flash-Base es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Baidu, con 280.000 millones de parámetros totales y 14.000 millones activos por token. Esta ficha corresponde a un empaquetado cuantizado publicado por el usuario `qwegnai` (paquete nativo de Qwegn), no al checkpoint original de Baidu: se trata de una versión comprimida a 81,61 GiB (2,52 bits por parámetro de media) del checkpoint BF16 original, que ocupa 533,59 GiB.

El empaquetado combina cuantización vectorial esférica mixta (SHVQ) en los expertos enrutados con un tronco denso en `HQ8_G32`, y está diseñado para ejecutarse íntegramente en memoria unificada de un Apple Silicon de 128 GB mediante el motor de inferencia Qwegn (Swift + Metal 4). Su relevancia radica en que permite mantener residente un modelo de 280B con contexto nativo de 1.048.576 tokens en hardware de consumo de gama alta, con decodificación especulativa integrada (ECHO) y caché de prefijo caliente.

Es importante señalar que se trata de un checkpoint **Base** (preentrenado, no instruido) y que el formato de pesos es propietario (`QWP1`), por lo que no es compatible con safetensors, GGUF ni MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 43 capas de backbone (1 FFN densa + 42 Latent-MoE), HCA y MLA-DSA |
| Parametros totales | 280B |
| Parametros activos | 14B por token (+0,36B capa compartida ECHO) |
| Longitud de contexto | 1.048.576 tokens (1M), residente en UMA |
| Tipos de cuantizacion | SHVQ15_G64 (1,75 bpw), SHVQ3_G64 (3,25 bpw), HQ8_G32 (8,50 bpw); 2,52 bpw global |
| Idiomas soportados | no disponible |
| Licencia | ernie-5.5-flash-base-model-license-v1.0 (other) |
| Formato de pesos | QWP1 (contenedor nativo de Qwegn; no safetensors, no GGUF, no MLX) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE latente de 43 capas: una capa FFN densa y 42 capas Latent-MoE con `moe_latent_size=2048`, 512 expertos enrutados con enrutamiento dual-split sigmoide `top-10` (`moe_split_feature_routing`) más un experto compartido, y activación `SituAndMul` (`beta=4.0`, `linear_beta=25.0`). La atención se reparte entre 37 capas de Heavily Compressed Attention (HCA) con compresión KV 128:1, anillo SWA de 128 tokens y YaRN con `theta=160.000` (`o_groups=8`, `o_lora_rank=1024`, VHA), y 6 capas MLA-DSA con RoPE desacoplado (64 cabezas, `index_topk=2048`, Walsh-Hadamard `H_128`). Incluye un módulo `mHC` de 4 flujos con Sinkhorn-20 (`hc_eps=1e-6`, `hc_head`), una cabeza `MultiMax` con vocabulario de 201.216 tokens y una capa compartida ECHO en la capa 43.

El empaquetado cuantizado aplica una transformación ortonormal de Walsh-Hadamard a cada tensor de experto enrutado (capas 1-42) antes de empaquetarlo en códebooks SHVQ esféricos 4D: `w1` y `w3` en SHVQ15_G64 (1,75 bpw) y `w2` en SHVQ3_G64 (3,25 bpw), con una media de 2,26 bpw en expertos enrutados. El tronco denso, la atención, los routers, el experto compartido y la cabeza `MultiMax` permanecen en HQ8_G32 (8,50 bpw). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto autoregresiva en modo Base (no instruido): no está ajustado para seguir instrucciones ni para formato conversacional.
- Contexto largo nativo de hasta 1.048.576 tokens, con recuperación verificada de 3 agujas a 18,7K, 147,6K y 296K tokens.
- Razonamiento y matemáticas: capacidad implícita del modelo base, sin benchmarks publicados en la información disponible.
- Generación de código: no se documenta soporte específico en la model card.
- Tool calling / function calling: no disponible (checkpoint Base sin ajuste para ello).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (los idiomas no están listados).
- Decodificación especulativa integrada ECHO (`--mtp-drafts 1`) en el motor Qwegn.
- Caché de prefijo caliente y formato `.qwcache` para reutilización de contexto.
- Visión: la CLI de Qwegn incluye la opción `--no-load-vision`, lo que sugiere soporte opcional de visión no detallado en la model card.

## Casos de uso

- Procesamiento de documentos extensos: el modelo puede analizar libros completos, expedientes o bases de código de hasta 1M tokens en una sola pasada, con recuperación verificada de información a 296K tokens de profundidad, lo que lo hace adecuado para resumen y extracción sobre corpus largos.
- Investigación sobre cuantización extrema: el empaquetado sirve como referencia reproducible para estudiar el impacto de SHVQ a 2,52 bpw frente a BF16, con métricas de fidelidad Teacher-KL publicadas (0,1757 nats/token de media, 79,69% de acuerdo top-1).
- Inferencia local en Apple Silicon de gama alta: con 81,61 GiB de pesos y residencia 100% en UMA de 128 GB, permite ejecutar un modelo de 280B sin descargas a SSD ni asignaciones en estado estacionario, útil para laboratorios sin acceso a GPUs de datacenter.
- Evaluación de decodificación especulativa: el modo ECHO `d=1` eleva la decodificación de 35,81 a 52,55 tok/s con salida SHA-256 idéntica, un escenario práctico para medir el beneficio de draft models en MoE cuantizados.
- Servicio de generación de texto de baja latencia con caché de prefijo: la caché caliente reduce el TTFT de 8.087 ms a 12 ms (673,9×), adecuado para aplicaciones con prompts repetidos o system prompts largos.
- Base para fine-tuning o destilación: al ser un checkpoint Base, puede servir como punto de partida para ajuste posterior en tareas específicas, siempre que se respete la licencia del modelo original.
- Benchmarking de motores de inferencia: los datos de prefill (1.420,5 tok/s a 4,4K; 480,3 tok/s a 296K) permiten comparar el rendimiento de Qwegn frente a otros runtimes en hardware Apple.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Prefill CLI 4,4K | 1.420,5 tok/s GPU (1.408,9 wall) |
| Prefill CLI 17,2K (ECHO) | 1.138,8 tok/s |
| Prefill CLI 18,7K | 1.024,2 tok/s |
| Prefill CLI 147,6K | 902,0 tok/s |
| Prefill CLI 296K | 480,3 tok/s |
| TTFT en frio / caché caliente | 167 ms servidor / 12 ms (673,9×) |
| `.qwcache` (19,3K tokens) | 0,29 s (78,59×), 111,42 MiB |
| Decodificación serial (d=0) | 35,81 tok/s |
| Decodificación ECHO (d=1) | 52,55 tok/s CLI emparejado |
| Servidor `qwg serve` (ECHO d=1) | 53,6 tok/s mediana (54,5 predicho) |
| Fidelidad Teacher-KL vs BF16 (64 posiciones) | 0,1757 nats/token medio, p95 0,6654, máx 0,9323 |
| Acuerdo top-1 vs BF16 | 79,69% |
| Recuerdo 3 agujas (18,7K / 147,6K / 296K) | 3/3 en los tres casos |
| Residencia UMA a 1M (KV q4) | 100% residente, 85,07 GiB RAM, 0 fallos SSD |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 81,61 GiB de pesos; 80,67 GiB de RAM base; 81,95 GiB planificados y 85,07 GiB de RAM a 1M de contexto con KV en q4.
- GPU recomendadas: Apple M5 Max (Mac17,6) con 128 GB de memoria unificada y GPU Apple10 NAX de 40 núcleos, macOS 26.2 o superior. No hay datos para GPUs NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en Apple Silicon de 128 GB de memoria unificada; no se documenta compatibilidad con RTX 4090 ni otras GPUs de consumo.
- Opciones de despliegue: exclusivamente el motor Qwegn (Swift + Metal 4), versión recomendada v0.52.0+, mínima v0.18.0+. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 1.420,5 tok/s a 4,4K y 480,3 tok/s a 296K; decodificación de 35,81 tok/s en serie y 52,55-53,6 tok/s con ECHO; TTFT en frío de 167 ms y 12 ms con caché caliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ERNIE-5.5-Flash-Base (este pack, Qwegn) | 280B totales / 14B activos | 1.048.576 | QWP1 (2,52 bpw) | ernie-5.5-flash-base-model-license-v1.0 | Solo motor Qwegn en Apple Silicon |
| baidu/ERNIE-5.5-Flash-Base-BF16 | 280B totales / 14B activos | 1.048.576 | BF16 (533,59 GiB) | ernie-5.5-flash-base-model-license-v1.0 | Hugging Face, requiere hardware de datacenter |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint Base (preentrenado), no instruido: no sigue instrucciones ni mantiene formato conversacional sin ajuste posterior.
- El formato de pesos QWP1 es propietario y solo carga en el motor Qwegn; no es utilizable con safetensors, GGUF, MLX, vLLM ni llama.cpp.
- La cuantización a 2,52 bpw introduce pérdida de fidelidad: 0,1757 nats/token de KL medio y 79,69% de acuerdo top-1 frente a BF16, con un máximo de 0,9323 nats/token.
- Licencia `ernie-5.5-flash-base-model-license-v1.0` (categoría "other"): las restricciones de uso comercial no están detalladas en la información disponible y deben consultarse en el archivo LICENSE del repositorio.
- Los idiomas soportados no están documentados, lo que impide garantizar cobertura multilingüe.
- Los benchmarks publicados son de rendimiento del motor y fidelidad de cuantización, no de calidad de tarea (MMLU, HumanEval, GSM8K no disponibles).
- El rendimiento medido corresponde a un Apple M5 Max concreto; no hay datos de otros chips Apple ni de GPUs NVIDIA.
- El repositorio tiene 76 descargas y 0 likes, por lo que la validación comunitaria es escasa.
- Riesgo de alucinación: no cuantificado en la información disponible; es esperable en un modelo Base sin ajuste de alineamiento.

## Enlaces

- Hugging Face (este pack): https://huggingface.co/qwegnai/ERNIE-5.5-Flash-Base-hq8g32-shvq15g64-shvq3g64
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Base-BF16
- Repositorio del motor Qwegn: https://github.com/qwegnai/qwegn
