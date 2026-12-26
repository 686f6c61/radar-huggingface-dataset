# thepiratelab/NemoChonk-Nano-95B-A7B-HMQ

## Resumen

NemoChonk-Nano-95B-A7B-HMQ es un checkpoint cuantizado y empaquetado del modelo Mistral 5 Nano (`mistralai/NemoChonk-Nano-95B-A7B-Preview`), publicado por el usuario thepiratelab con el formato propio HeavyMetal HMQ ABI v2 (`5b6b`), pensado para inferencia nativa en Apple Silicon con Metal 4.1 NAX y el motor HeavyMetal (>= v0.4.0, Engine 8).

Se trata de un modelo MoE multimodal (image-text-to-text) de 95B parametros totales y aproximadamente 7B activos, con 40 bloques fusionados (72 sublayers) que combinan 32 Householder Gated Delta Product (GDP) con 8 capas de DeepSeek Sparse Attention (DSA), torre de vision Pixtral de 30 capas y Multi-Token Prediction (MTP) con profundidad 3. El checkpoint preserva los pesos MXFP4 oficiales de los expertos enrutados sin modificacion y aplica cuantizacion Hessian-calibrada (LDLQ con RHT128 y GPTQ AFFINE6) al tronco denso, con el objetivo de igualar o superar la calidad de la referencia MXFP8 oficial manteniendo el peso en unos 52,7 GB.

Su relevancia radica en que demuestra inferencia de un MoE de ~95B con contexto nativo de 1M en un solo Mac equipado con Apple Silicon, mediante descompresion cuantizada compilada para Metal 4.1 y decodificacion especulativa nativa, con velocidades medidas de 106-150 tok/s en generacion y 1.700-2.047 tok/s en prefill.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con 32 bloques GDP (Householder Gated Delta Product, H=3) y 8 bloques DSA (DeepSeek Sparse Attention, 16Q/1KV x 256, Lightning Indexer top-2048), WideResidual (S=3), MTP depth=3 y torre de vision Pixtral de 30 capas |
| Parametros totales | 95B (según nombre del modelo y del base model; ficha del base model: no disponible) |
| Parametros activos | Aproximadamente 7B (nombre A7B); expertos: 512 enrutados, top-10, expert_hidden_dim=4096 |
| Longitud de contexto | 1.000.000 tokens (nativa) |
| Tipos de cuantizacion | MXFP4 (E2M1 + UE8M0) bit-exacto en expertos enrutados; RHT128_LM5_G128 (5-bit Lloyd-Max con RHT, bloque 128) en tronco denso; AFFINE6_G64_T_INLINE (6-bit GPTQ) en DenseFFN w2 y Shared w2; AFFINE6_G64 en lm_head; BF16 sin perdida en embeddings y vision; KV cache Q8_0_G64 o Trellis-KV 4-bit L=12 |
| Idiomas soportados | Ingles, frances, aleman, espanol, polaco y chino |
| Licencia | `mistral-5-ecosystem-open-weight-license` (campo `license: other` en Hugging Face) |
| Formato de pesos | HMQ (HeavyMetal HMQ ABI v2, `5b6b`): `weights.hmq` (49,057 GiB), `vision.hmq` (3,110 GiB), `embed.bin` (1,500 GiB). Repo: 57,7 GB |
| Metadatos adicionales | Revision base: `mistralai/NemoChonk-Nano-95B-A7B-Preview`; libreria: heavymetal; pipeline: image-text-to-text; motor requerido: HeavyMetal >= v0.4.0 en macOS 26+ con Metal 4.1 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Mistral 5 Nano: 40 bloques fusionados (72 sublayers) con 32 bloques de Householder Gated Delta Product (H=3) que reemplazan la atencion estandar por mecanismos de estado lineal con producto de deltas, y 8 bloques de DeepSeek Sparse Attention con configuracion 16Q / 1KV x 256 y un Lightning Indexer con top-2048. Se acompana de WideResidual (S=3), prediccion multi-token MTP con profundidad 3, 28 capas MoE principales mas 1 capa MoE MTP, 512 expertos enrutados con top-10 y dimension oculta por experto de 4096. La torre visual es un Pixtral de 30 capas.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF/DPO) no estan disponibles en la informacion proporcionada. Este checkpoint no es un reentrenamiento: es un reempaquetado cuantizado del base model. Sobre el: los expertos enrutados conservan los pesos MXFP4 oficiales de Mistral sin diferencias de byte; las matrices `w2` se almacenan en layout neuron-major `MXFP4_G32_T`, lo que permite omision de ceros estricta (86,85% de omision sin perdida) sobre activaciones sparse con ReLU² acotada (`tanh(x/16)*16`); el tronco denso se calibra con una matriz Hessiana y cuantiza con LDLQ de 5 bits (Lloyd-Max con bloque 128 y Randomized Hadamard Transform); `DenseFFN w2` (72,1% ceros) y `Shared w2` (51,2% ceros) usan GPTQ de 6 bits en layout transposado con decodificacion sparse sin atomicos; `lm_head` (262.144 x 3.072) usa GPTQ de 6 bits en bloques de 64. La integridad se verifica con BLAKE3-256 mediante `manifest.json`.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo adaptativo configurable (`reasoning_effort`: off, low, medium, high, max) en la API OpenAI local.
- Comprension multimodal: entrada de imagen y texto a traves de la torre Pixtral de 30 capas, cargada de forma perezosa en 2,6 ms en la primera solicitud multimodal.
- Codigo y matematicas: el autor cita evaluacion en tareas de Python, matematicas y polaco para las pruebas de MTP.
- Multi-token prediction nativa (K = 1..3) para decodificacion especulativa sin perdida.
- Contexto nativo de 1M tokens con KV cache paginado (Q8_0_G64 por defecto o Trellis-KV 4-bit L=12, aproximadamente 2,06 GiB de KV y 1,16 GiB de indexer para 1M).
- Multilinguee: ingles, frances, aleman, espanol, polaco y chino.
- Soporte de batching continuo: hasta 8 slots en memoria (51,78 GiB activos).
- Interfaces: API OpenAI (`/v1/chat/completions`), API Anthropic Messages (`/v1/messages`, compatible con Claude Code mediante `ANTHROPIC_BASE_URL`) y CLI one-shot.
- Tool calling / function calling y uso como agente: no se documenta explicitamente en la informacion disponible; la compatibilidad con la API de OpenAI y de Anthropic sugiere que podria soportarse, pero no esta confirmado.

## Casos de uso

- Asistente de codigo local en Mac: el modelo puede servir peticiones de `/v1/chat/completions` o `/v1/messages` en `localhost:8080` y conectarse a Claude Code con `ANTHROPIC_BASE_URL`, sustituyendo a un modelo en la nube con una tasa medida de 132-147 tok/s con MTP activado.
- Chat multilingue en produccion: soporta seis idiomas (incluido espanol) con ventana de 1M tokens, adecuado para asistentes que requieren historial extenso sin truncar.
- Analisis documental de gran volumen: con 1M de contexto y KV Trellis de 4 bits (aproximadamente 2,06 GiB mas 1,16 GiB de indexer), puede procesar informes largos o bases de codigo completas en un solo prompt.
- Descripcion y analisis de imagenes: la torre Pixtral procesa imagenes de 224x224 en 20,23 ms y de 448x448 en 85,44 ms (coseno 0,99989), util para clasificacion o resumen visual en aplicaciones locales.
- Servicio multiusuario en un Mac de 128 GB: el batching continuo con 8 slots alcanza 293,7 tok/s agregados, suficiente para un pequeno equipo interno con peticiones de texto.
- Despliegue offline con privacidad: al ejecutarse integramente en el dispositivo (`hm serve`, demonio con 0,00 GiB en reposo), resulta idoneo para entornos donde los datos no pueden salir del equipo.
- Razonamiento ajustable por coste: `reasoning_effort` permite reducir latencia en tareas simples (low/off) y aumentarla en tareas complejas (high/max), con un trade-off claro de tokens generados.
- Procesos agenticos con verificacion: el modo MTP con aceptacion del 78,3% en HTTP en vivo (`K=2`, paridad exacta con `K=0`) permite mantener respuestas rapidas en bucles de herramientas, aunque el soporte formal de tool calling no esta documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo aporta datos de calidad frente a la referencia MXFP8 y cifras de rendimiento de inferencia en un Apple M5 Max de 128 GB con Metal 4.1 NAX.

| Metrica (evaluacion en 8 dominios retenidos) | Valor |
|---|---|
| KL (KV Q8_0) | 0,00836 |
| KL (KV Trellis 4-bit L=12) | 0,00935 |
| Referencia KL oficial MXFP8 | 0,00967 |
| Top-1 | 96,23% |
| Top-5 | 100,00% |
| Flips HC@0,80 | 0,00% |

| Carga de trabajo (Apple M5 Max, 128 GB) | KV | Resultado |
|---|---|---|
| Decodificacion M=1, sin MTP | Q8_0 / Trellis-KV 4b | 106,4 tok/s (9,40 ms) / 102,6 tok/s (9,75 ms) |
| MTP nativo K=1..3 (un flujo) | Q8_0 | 130,5–149,6 tok/s (1,30–1,48x) |
| MTP nativo K=1..3 (1M-ctx ready) | Trellis-KV 4b | 128,4–141,9 tok/s |
| Batching continuo C=4 / C=8 | Q8_0 | 283,4 tok/s (70,8/slot) / 293,7 tok/s |
| Prefill en frio chunk=512 (1K / 4K / 16K) | Q8_0 | 2.046,9 / 1.934,6 / 1.702,0 tok/s |
| Vision Pixtral BF16 (224x224 / 448x448) | BF16 | 20,23 ms / 85,44 ms (cos=0,99989) |
| HTTP `hm serve` K=0 vs K=2 (accept=78,3%) | Q8_0 | 91,6 -> 132,0–147,3 tok/s |

## Requisitos de hardware

- Plataforma: exclusivamente Apple Silicon con macOS 26+ y Metal 4.1 (NAX), mediante el motor HeavyMetal >= v0.4.0. No hay soporte documentado para NVIDIA, AMD ni CPU x86.
- VRAM / memoria activa de GPU: 49,58 GiB en modo texto con un slot, 51,78 GiB con 8 slots, y +3,11 GiB adicionales al cargar la torre de vision en la primera peticion multimodal. El demonio en reposo ocupa 0,00 GiB.
- Memoria recomendada del Mac: 64 GB o mas para texto con contexto ajustado; 96-128 GB para multiusuario, vision y contexto largo.
- Peso en disco: 57,7 GB (repo); `weights.hmq` 49,057 GiB, `vision.hmq` 3,110 GiB, `embed.bin` 1,500 GiB.
- GPUs compatibles: la referencia medida es un Apple M5 Max de 128 GB; no se detallan modelos M1/M2/M3/M4 en la informacion disponible.
- Opciones de despliegue: HeavyMetal (`hm pull nemochonk`, `hm service restart`, `hm doctor`, `hm serve`) con API OpenAI y Anthropic, mas CLI one-shot. Al ser un formato HMQ propietario, no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 9,40-9,75 ms por token en decodificacion M=1, 11,3 ms/token con MTP K=2 en HTTP, prefill de 2.046,9 tok/s para 1K de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-HMQ (este checkpoint) | 95B totales, ~7B activos (nombre A7B) | 1M | Calidad supera KL de MXFP8 oficial (0,00836 vs 0,00967); 106-150 tok/s en Apple M5 Max | mistral-5-ecosystem-open-weight-license | Hugging Face (5 descargas, 0 likes) |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (base) | 95B totales, ~7B activos | 1M | Referencia de calidad MXFP8 (KL 0,00967) | No disponible en la informacion | Hugging Face |
| Mistral 5 Nano en MXFP8 oficial (formato de referencia) | No disponible | No disponible | KL 0,00967 | No disponible | No disponible |
| Otras alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Restriccion de hardware severa: solo funciona en Apple Silicon con Metal 4.1 (macOS 26+) y HeavyMetal >= v0.4.0; no hay soporte para GPUs NVIDIA, AMD ni inferencia en CPU, y formatos GGUF o safetensors no aplicables.
- Formato propietario: el ABI HMQ `5b6b` no es portable a otros motores; migrar a vLLM, llama.cpp o servidores clasicos requiere convertir de nuevo desde un checkpoint del base model.
- Licencia: `mistral-5-ecosystem-open-weight-license`; aunque el campo de Hugging Face marca `license: other`, las condiciones comerciales concretas no estan detalladas en la informacion disponible y deben revisarse en `LICENSE.md` antes de uso en produccion.
- Riesgo de alucinacion: no se proporcionan evaluaciones de factualidad ni tasas de alucinacion; la evaluacion de calidad se limita a metricas de divergencia de distribucion (KL, Top-1/Top-5), que miden fidelidad a la cuantizacion, no a la verdad factual del modelo base.
- Sesgos: no se documenta ninguna evaluacion de sesgo o seguridad.
- Cobertura idiomatica: seis idiomas (en, fr, de, es, pl, zh); el rendimiento por idioma solo se menciona cualitativamente (polaco aparece en las pruebas de MTP) y no hay metricas por idioma.
- Contexto de 1M: requiere KV Trellis 4-bit y un Mac con memoria suficiente (96-128 GB recomendado); con Q8_0 por defecto y 8 slots el consumo sube a 51,78 GiB mas KV.
- Soporte de tool calling/agentes no documentado explicitamente, aunque las APIs compatibles con OpenAI y Anthropic facilitan su integracion.
- Modelo con muy poca traccion (5 descargas, 0 likes) y creado y actualizado el mismo dia: no hay historial de mantenimiento ni de comunidad que valide el caso de uso.
- La vision se carga de forma perezosa en memoria; el primer uso multimodal anade latencia de 2,6 ms y +3,11 GiB de GPU, a tener en cuenta en dimensionamiento.

## Enlaces

- Hugging Face: https://huggingface.co/thepiratelab/NemoChonk-Nano-95B-A7B-HMQ
- Base model: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- HeavyMetal (repositorio del motor): https://github.com/kacper-daftcode/HeavyMetal
- Licencia: LICENSE.md en el repositorio de Hugging Face (enlace relativo de la model card)
- Otros enlaces (papers, blogs, demos) no disponibles en la informacion proporcionada.
