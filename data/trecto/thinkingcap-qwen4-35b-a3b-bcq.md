# Trecto/ThinkingCap-Qwen4-35B-A3B-BCQ

## Resumen

ThinkingCap-Qwen4-35B-A3B-BCQ es una cuantización en formato BCQ v3.0 del modelo bottlecapai/ThinkingCap-Qwen4-35B-A3B, un modelo MoE multimodal (image-text-to-text) de tipo Qwen4 con 20.480.458.752 parámetros en el checkpoint cuantizado y una arquitectura que combina atención con GatedDeltaNet, expertos enrutados, hyper-connections y una tabla PLE (per-layer embeddings) de n-gramas. Lo publica el usuario Trecto y está específicamente optimizado para ejecutarse en la GPU AMD BC-250 de 16 GB mediante el runtime PreonStar (`p36`).

El modelo hereda la tarea base de ThinkingCap (generación de texto y razonamiento conversacional con capacidades de visión mediante el proyector mmproj) y la empaqueta en un formato propietario que reduce el consumo de VRAM a 11,81 GiB residentes, permitiendo contextos seguros de ~128K tokens con cuantizaciones Q8/Q4 del KV cache y hasta ~180K con Q4/Q4. Su relevancia actual reside en que habilita inferencia de un MoE de 35B (A3B activos) en hardware de gama baja no convencional (BC-250 con Vulkan), con velocidades de decodificación de 95,9–96,5 t/s sin decodificación especulativa y 110,9–111,7 t/s con MTP.

La licencia es Apache 2.0 y el modelo cubre ocho idiomas declarados (en, zh, pt, es, ja, ko, ru, ar) más etiqueta multilingüe. No obstante, el formato de pesos es exclusivo de PreonStar, lo que limita su portabilidad frente a GGUF.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE híbrida (atención + GatedDeltaNet, hyper-connections) con MTP head y tabla PLE |
| Parámetros totales | 20.480.458.752 (metadatos del Hub) |
| Parámetros activos | 3B (A3B, según nombre del modelo) |
| Longitud de contexto | ~128K seguro con KV Q8/Q4; ~180K seguro con KV Q4/Q4 (BC-250, 16 GB) |
| Tipos de cuantización | BCQ v3.0 (cabeza bucketizada q8r/nf4b); PLE opcional q8_0; visión q6r o q8r |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | BCQ v3.0 nativo (no GGUF); safetensors para expertos, trunk, head, mtp y conexiones PLE |

## Arquitectura y entrenamiento

El modelo base ThinkingCap-Qwen4-35B-A3B emplea una arquitectura Qwen4 MoE con 40 capas, 256 expertos enrutados por capa, routers, normas e hyper-connections, más un bloque de atención con proyecciones q/k/v/o y GatedDeltaNet en las proyecciones de entrada/salida. La cuantización BCQ v3.0 mantiene intactos los 256 expertos enrutados, routers, normas, hyper-connections, `lm_head`, `embed_tokens`, tablas PLE de n-gramas y la cabeza MTP; solo modifica atención, GatedDeltaNet y el experto compartido en una magnitud relativa ≤ 0,25 %.

Según la model card, ThinkingCap retrenó el cuerpo del modelo pero conservó sin cambios la cabeza MTP de Qwen, por lo que la decodificación especulativa acepta menos borradores (aun así aporta ~16 % sobre decodificación plana). La cabeza LM está bucketizada: 72.791 filas calientes en `q8r` (28.193 filas con 99,5 % de la masa eval6 + 44.598 para 99,5 % en calibración Wikipedia de 20 idiomas) y 175.529 filas frías en `nf4b`, sin pérdida medible frente a cabeza completa (KL 0,0694 idéntico, IC 95 % [−0,0001; 0,0000]). No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto conversacional multi-turno con contexto extenso (~128K–180K según configuración KV).
- Razonamiento y matemáticas (evaluado en dominios math y agentic_code con KL bajo).
- Capacidades multimodales image-text-to-text mediante proyector mmproj opcional (q6r o q8r).
- Soporte multilingüe en ocho idiomas declarados (en, zh, pt, es, ja, ko, ru, ar).
- Agentes y uso de herramientas: el dominio tools obtuvo KL 0,0323 y top-1 97,09 %.
- Decodificación especulativa MTP (multi-token prediction) opcional.
- Gestión eficiente de memoria mediante tabla PLE mapeada en host.

## Casos de uso

- Despliegue en GPU AMD BC-250 de 16 GB: el modelo está afinado para ese hardware, ocupando 11,81 GiB residentes con Vulkan y PreonStar, lo que permite servir un MoE de 35B en un equipo de gama baja.
- Asistente conversacional con contexto largo: con ~128K tokens seguros en KV Q8/Q4 puede mantener conversaciones o procesar documentos extensos sin truncamiento agresivo.
- Agentes con uso de herramientas y código: el dominio tools/agentic_code muestra KL bajo (0,0323 y 0,0598) y top-5 > 99,5 %, adecuado para pipelines de llamadas a función y razonamiento multi-paso.
- Análisis multimodal de imágenes: usando el proyector mmproj q6r (338 MiB) se obtiene codificación de imagen ~2× más rápida que con el GGUF equivalente (586 MiB), útil para clasificación o VQA sobre capturas y documentos.
- Evaluación de modelos en entornos de investigación: la `bcq_eval6.py` y los informes de perplejidad/KL permiten reproducir comparativas de cuantización frente a BF16 o frente a Qwen4-35B-A3B BCQ v2.0/v3.0.
- Soporte multilingüe en producción europea: cubre español, portugués, alemán no declarado pero con multilingüe, y otros idiomas con KL ≤ 0,0038 en los siete idiomas medidos (pt/es/zh/ja/ru/ar/ko).
- Razonamiento matemático offline: el dominio math (14.916 tokens evaluados) presenta KL 0,0734 y top-1 94,63 %, suficiente para tutoring o generación de problemas en entornos sin conectividad.

## Benchmarks y rendimiento

Evaluación eval6 en tokens de turno de asistente frente al teacher BF16 ThinkingCap, top-4096, runtime `p36` con KV Q8_0 K / Q4_0 V:

| Dominio | Tokens | PPL BF16 | PPL BCQ | KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,440 | 1,460 | 0,0323 | 97,09 % | 99,93 % |
| agentic_code | 10.013 | 2,430 | 2,447 | 0,0598 | 92,23 % | 99,53 % |
| math | 14.916 | 1,862 | 1,858 | 0,0734 | 94,63 % | 99,83 % |
| chat | 17.080 | 3,083 | 3,103 | 0,0833 | 89,85 % | 99,72 % |
| Todos los tokens | 47.398 | 2,294 | 2,305 | 0,0694 | 92,68 % | 99,74 % |

Evaluador torch (`bcq_eval6.py`, sin cuantización KV en runtime):

| Modelo | KL todos | Top-1 |
|---|---:|---:|
| ThinkingCap BCQ | 0,0663 | 92,93 % |
| Qwen4-35B-A3B BCQ v2.0/v3.0 | 0,0671 | 92,79 % |

Rendimiento de decodificación en AMD BC-250 (`p36-bench`, contexto 2K, 128 tokens, 3 repeticiones intercaladas):

| Decodificación | Qwen4-35B-A3B-BCQ v3.0 | ThinkingCap BCQ |
|---|---:|---:|
| MTP off | 95,7–96,0 t/s | 95,9–96,5 t/s |
| MTP on (`--mtp-draft 5 --mtp-margin 1.0`) | 150,1–154,0 t/s | 110,9–111,7 t/s |

La KL de la cabeza bucketizada frente a cabeza completa es 0,0021 en siete idiomas (pt/es/zh/ja/ru/ar/ko) con acuerdo top-1 99,09 %. No se han publicado benchmarks estándar tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM: 11,81 GiB residentes en BC-250 (16 GB) para pesos; contexto seguro ~128K con KV Q8/Q4 y ~180K con KV Q4/Q4 (MTP off).
- GPU objetivo: AMD BC-250 de 16 GB con Vulkan, único hardware validado en la model card.
- Memoria adicional: opcional PLE q8_0 (20,27 GiB en mmap de host) y proyector de visión q6r (338 MiB) o q8r (444 MiB).
- Despliegue: exclusivamente PreonStar (`p36-server` / `p36-bench`) en commit `4882b3d`+ para cabeza bucketizada y `9c7d94e`+ para PLE Q8_0. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 95,9–96,5 t/s sin MTP y 110,9–111,7 t/s con MTP en BC-250 (2K de contexto); no disponible en otras GPUs.
- No es compatible con GPUs NVIDIA consumer (RTX 4090, etc.) ni cuantización GGUF estándar.

## Comparativa con modelos similares

| Modelo | Params (checkpoint) | Activos | Contexto | Licencia | Formato | Runtime |
|---|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-BCQ | 20,48B | 3B | ~128K–180K | Apache 2.0 | BCQ v3.0 | PreonStar |
| Qwen4-35B-A3B-BCQ v2.0/v3.0 | no disponible en la información | 3B | ~128K–180K | Apache 2.0 (declarado en repo base) | BCQ | PreonStar |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B | no disponible en la información | 3B | no disponible | no disponible | safetensors BF16 | PyTorch/host |

En la evaluación torch, ThinkingCap-BCQ obtiene KL 0,0663 frente a 0,0671 de Qwen4-35B-A3B BCQ, lo que indica rendimiento casi idéntico tras cuantizar. La diferencia en runtime es de signo opuesto (0,0694 vs 0,0655), atribuida a ruido del camino de ejecución. La comparativa frente a modelos de otros ecosistemas (Llama, Mistral) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Formato propietario: los pesos BCQ v3.0 solo se ejecutan en PreonStar (`p36`); no hay conversión documentada a GGUF ni a safetensors estándar de uso general.
- Sesgos: no se documentan análisis de sesgos; el modelo base y la cuantización están calibrados en eval6 y Wikipedia en 20 idiomas, lo que no implica robustez fuera de esos dominios.
- Alucinaciones: la cabeza bucketizada produce cuantización nf4b en filas frías con pérdida no medible en eval6, pero la cola larga de tokens raros podría degradarse (no cuantificado).
- MTP: la cabeza MTP no se retrenó con el cuerpo de ThinkingCap, por lo que la decodificación especulativa rinde menos que en Qwen4 base (110,9–111,7 frente a 150,1–154,0 t/s). Se debe desactivar o usar con margen 1,0.
- Licencia: Apache 2.0 para la cuantización, pero el modelo base bottlecapai/ThinkingCap-Qwen4-35B-A3B requiere verificar su propia licencia antes de uso comercial (no disponible en esta ficha).
- Hardware: solo validado en BC-250; el rendimiento en GPUs NVIDIA/Intel o en otros consumidores Vulkan no está documentado.
- Idiomas: los ocho idiomas declarados están medidos en KL con evaluadores internos, no con benchmarks oficiales tipo MMMU o MMLU; puede haber degradación no capturada fuera de eval6.
- PLE: el uso de `ple_ngram_q8_0.gguf` requiere cambiar manualmente `bcq.json` y añade 20,27 GiB de mmap de host, lo que puede no ser viable en máquinas con poca RAM.

## Enlaces

- Hugging Face: https://huggingface.co/Trecto/ThinkingCap-Qwen4-35B-A3B-BCQ
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Runtime PreonStar (`p36`): https://github.com/Trecto34/PreonStar
- Evaluador `bcq_eval6.py`: mencionado en la model card (no disponible enlace directo)
- Banner y documentación técnica: incluidos en el repositorio del modelo
