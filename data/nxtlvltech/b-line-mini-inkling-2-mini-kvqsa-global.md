# nxtlvltech/B-Line-Mini-Inkling-2-Mini-KVQSA-Global

## Resumen

B-Line Mini Inkling-2-Mini KVQSA Global es un adaptador de atención dispersa (sparse attention) publicado por nxtlvltech (Mark Abass) sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Su función es reducir el coste de decodificación en contextos largos (128K–1M tokens) seleccionando, mediante un indexador ligero, qué bloques de la caché KV global atender en cada una de las ocho visitas globales por token del transformer híbrido en bucle del modelo base.

El adaptador añade 8 selectores KVQSA independientes (uno por visita global), con 4 cabezas de indexación de 128 dimensiones y 11.799.552 parámetros totales (45,02 MiB en F32 en disco, 22,51 MiB empaquetados en BF16 en tiempo de ejecución). Los pesos del modelo base no se incluyen ni se modifican: el adaptador se distribuye como artefacto separado con licencia Apache-2.0.

La relevancia actual del proyecto radica en que permite mantener una fidelidad cercana al modo denso con compresiones de KV de hasta 64× en contextos de 128K, algo crítico cuando las cachés KV globales residen en RAM del host en GPUs de 12–16 GiB (Intel Arc B580, Arc Pro B50) o en una única Arc Pro B70. El repositorio de Hugging Face tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de atención dispersa KVQSA sobre transformer híbrido en bucle (24 capas físicas / 48 visitas efectivas por token) |
| Parametros totales | 11.799.552 (8 selectores KVQSA; el modelo base no se incluye) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Hasta 1M tokens (evaluado zero-shot hasta 128K; entrenado en 4K–8K) |
| Tipos de cuantizacion | F32 en disco (45,02 MiB), BF16 empaquetado en runtime (22,51 MiB); no se documentan otras |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base `thinkingmachines/Inkling-2-Mini` es un transformer híbrido en bucle con 24 capas físicas que se ejecutan como 48 visitas efectivas por token: capas L0–L5 como preludio, L6–L17 repetidas tres veces como núcleo (core loops) y L18–L23 como coda. Veinte capas físicas usan atención de ventana deslizante de 1024 tokens, mientras que cuatro capas físicas realizan atención global completa sin RoPE (`rope_theta = 0.0`), lo que produce ocho visitas globales distintas por token: L5 en el preludio, L11 y L17 en cada uno de los tres bucles del núcleo (con cachés KV separadas por bucle) y L23 en la coda.

Sobre esas ocho visitas globales se acoplan ocho selectores KVQSA independientes, cada uno con 4 cabezas de indexación de 128 dimensiones, que operan sobre bloques de 4 tokens y eligen los top-K bloques a atender (`--qsa-topk 512` como configuración por defecto). El adaptador se destiló durante 2 épocas completas (2,62M tokens) con una ablación controlada de 1 época en 4× B70 con FedAvg sobre `eval_8k.jsonl` (12 secuencias, 49.152 tokens activos), comparando la variante `per_instance8` (11,80M parámetros) frente a `shared4` (5,90M parámetros); `per_instance8` superó a `shared4` en todos los presupuestos K evaluados (K=256, 512 y 1024). El adaptador incluye un interruptor de apagado opt-in (Gate 0) que, al desactivarse, preserva salidas densas bit-exactas (10/10, `max|Δlogit| = 0.0`). La auditoría de contaminación reporta 0 solapamientos residuales de 8-gramas sobre 1.294.221 8-gramas únicos de evaluación.

## Capacidades

- Generación de texto en inglés con atención dispersa sobre contexto largo (hasta 1M tokens, evaluado zero-shot hasta 128K).
- Recuperación de información en contexto largo tipo NIAH (Needle in a Haystack): 16/16 (100%) de recuerdo exacto de contraseña en 8K, 32K, 64K y 128K en profundidades {10%, 35%, 60%, 85%} con K=512 y K=1024, y 8/8 (100%) con K=256 en 8K y 32K.
- Compresión de caché KV de hasta 64× con K=512 (2.048 tokens atendidos) y de hasta 8× con K=256 (1.024 tokens).
- Interruptor de desactivación bit-exacto (Gate 0) para volver a atención densa sin pérdida de logits.
- Compatibilidad con el contrato de motor B-Line `trained_qsa` (selector de atención dispersa por bloques de 4 tokens, `--qsa-model inkling2_kvqsa_global.safetensors --qsa-topk 512`).
- Ejecución orientada a GPUs Intel Arc (B70, B50, B580) mediante SYCL y XMX, con cachés KV globales en RAM del host.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información proporcionada.

## Casos de uso

- Recuperación de información en documentos muy largos: el adaptador permite consultar contextos de 128K–1M tokens manteniendo un recuerdo exacto del 100% en pruebas NIAH con K=512 (2.048 tokens atendidos), adecuado para búsqueda de pasajes concretos en corpus extensos.
- Despliegue en GPUs de gama media con caché KV en RAM del host: en Intel Arc B580 o Arc Pro B50 (12–16 GiB), donde las cachés KV globales no caben en VRAM, la selección dispersa reduce el ancho de banda de decodificación al escanear solo los bloques top-K en lugar de las ocho cachés completas.
- Servicio de chat con contexto largo en una sola Arc Pro B70: el adaptador mantiene una fidelidad cercana al modo denso (ΔPPL de +0,119% a 8K y +2,603% a 128K con K=512) permitiendo ventanas de conversación de decenas o cientos de miles de tokens en una única tarjeta.
- Evaluación comparativa de mecanismos de atención dispersa: el contrato B-Line `trained_qsa` y las métricas publicadas (PPL, KL exacta, Top-1 agreement, recall_full) permiten reproducir experimentos de selección de bloques frente a baselines como Random-K512.
- Integración en pipelines de inferencia con SYCL/XMX: el formato safetensors y el empaquetado BF16 de 22,51 MiB facilitan cargar el adaptador junto al modelo base congelado en entornos Intel Arc sin modificar los pesos originales.
- Investigación sobre extrapolación de longitud: el adaptador está entrenado en 4K–8K y evaluado zero-shot hasta 128K (16× el horizonte de entrenamiento), lo que lo convierte en una referencia para estudiar generalización de selectores dispersos más allá de la longitud vista.
- Prototipado de asistentes de análisis de código o documentación técnica en inglés: con contexto de 32K–64K y K=1024 (ΔPPL de +0,306% y +0,072% respectivamente), el modelo puede mantener coherencia sobre repositorios o manuales extensos.

## Benchmarks y rendimiento

Resultados de la ablación `per_instance8` frente a `shared4` en `eval_8k.jsonl` (12 secuencias, 49.152 tokens activos, 1 época, 4× B70 FedAvg):

| Arm (8K held-out) | shared4 NLL (ΔPPL) | per_instance8 NLL (ΔPPL) | shared4 KL | per_instance8 KL |
|---|---|---|---|---|
| Dense Reference | 1,16392 (+0,000%) | 1,16392 (+0,000%) | 0,00000 | 0,00000 |
| Random-K512 (2.048 tok) | 1,22294 (+6,080%) | 1,22294 (+6,080%) | 0,06683 | 0,06683 |
| K = 256 (1.024 tok) | 1,16922 (+0,531%) | 1,16877 (+0,486%) | 0,01004 | 0,01016 |
| K = 512 (2.048 tok) | 1,16522 (+0,130%) | 1,16496 (+0,104%) | 0,00510 | 0,00518 |
| K = 1024 (4.096 tok) | 1,16396 (+0,004%) | 1,16342 (-0,050%) | 0,00258 | 0,00253 |

Evaluación end-to-end de atención dispersa (PPL, KL exacta, Top-1 agreement y recall_full):

| Contexto (tokens eval) | Arm (tokens atendidos) | Compresión | PPL | ΔPPL vs Dense | KL exacta | Top-1 Agree | recall_full |
|---|---|---|---|---|---|---|---|
| 8K (49.152 tok) | Dense Base | 1× | 3,2025 | +0,000% | 0,00000 | 100,00% | — |
| 8K | Random-K512 (2.048) | 4× | 3,3972 | +6,080% | 0,06683 | 92,45% | 48,25% |
| 8K | KVQSA K=256 (1.024) | 8× | 3,2168 | +0,448% | 0,00915 | 96,81% | 78,99% |
| 8K | KVQSA K=512 (2.048) | 4× | 3,2063 | +0,119% | 0,00504 | 97,67% | 88,70% |
| 8K | KVQSA K=1024 (4.096) | 2× | 3,2031 | +0,019% | 0,00248 | 98,36% | 96,11% |
| 32K (16.384 tail) | Dense Base | 1× | 4,0400 | +0,000% | 0,00000 | 100,00% | — |
| 32K | Random-K512 (2.048) | 16× | 4,7400 | +17,325% | 0,17874 | 86,33% | 9,77% |
| 32K | KVQSA K=256 (1.024) | 32× | 4,1387 | +2,443% | 0,03394 | 93,12% | 50,66% |
| 32K | KVQSA K=512 (2.048) | 16× | 4,0832 | +1,068% | 0,01958 | 94,97% | 62,14% |
| 32K | KVQSA K=1024 (4.096) | 8× | 4,0524 | +0,306% | 0,01086 | 96,23% | 73,96% |

Datos adicionales citados en la model card para 64K y 128K (sin tabla completa en la información disponible): con K=512, ΔPPL = +0,273% (KL = 0,00925) a 64K y +2,603% (KL = 0,03152) a 128K; con K=1024, ΔPPL = +0,072% (KL = 0,00622) a 64K y +1,338% (KL = 0,02007) a 128K. NIAH streaming: 16/16 (100%) con K=512 y K=1024 en 8K–128K y 8/8 (100%) con K=256 en 8K–32K, frente a 0/16 (0%) para Random-K512. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para el adaptador: 45,02 MiB en F32 en disco; 22,51 MiB empaquetado en BF16 en runtime. La VRAM del modelo base no está documentada en la información disponible.
- GPUs objetivo: Intel Arc B70, Arc Pro B50, Arc B580 y Arc B70 (single-card) con SYCL y XMX. La ablación se ejecutó en 4× B70 con FedAvg.
- Cabe en GPU de consumo: sí, el adaptador cabe en cualquier GPU; el modelo base y las cachés KV globales son el factor limitante, y en GPUs de 12–16 GiB las cachés KV globales pueden residir en RAM del host.
- Opciones de despliegue: contrato de motor B-Line `trained_qsa` con `--qsa-model inkling2_kvqsa_global.safetensors --qsa-topk 512`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponible. La model card indica que el escaneo de las ocho cachés KV globales domina el ancho de banda de decodificación a 128K–1M, pero no aporta cifras de latencia o tokens por segundo.

## Comparativa con modelos similares

| Aspecto | B-Line Mini KVQSA Global | shared4 (variante del mismo proyecto) | Random-K512 (baseline) |
|---|---|---|---|
| Parámetros | 11,80M | 5,90M | No aplica (sin parámetros entrenados) |
| Contexto | Hasta 1M (evaluado 128K) | Hasta 1M (evaluado 128K) | Hasta 1M (evaluado 128K) |
| ΔPPL a 8K, K=512 | +0,104% | +0,130% | +6,080% |
| ΔPPL a 8K, K=1024 | -0,050% | +0,004% | No evaluado |
| KL a 8K, K=1024 | 0,00253 | 0,00258 | No evaluado |
| Licencia | Apache-2.0 | No disponible | No aplica |
| Disponibilidad | Repositorio Hugging Face (0 descargas) | No publicado como artefacto separado | No aplica |

No se dispone de datos de otros modelos comparables de atención dispersa sobre transformers en bucle en la información proporcionada.

## Limitaciones y advertencias

- El adaptador solo funciona con el contrato de motor B-Line `trained_qsa` y el modelo base `thinkingmachines/Inkling-2-Mini`; no es un modelo autónomo.
- Los pesos del modelo base no se incluyen en el repositorio (tamaño 0,0 GB); el usuario debe obtenerlos por separado.
- Solo soporta inglés (`en`); no hay datos de rendimiento multilingüe.
- Entrenado en secuencias de 4K–8K; las evaluaciones a 32K, 64K y 128K son extrapolación zero-shot, con degradación creciente (ΔPPL de +0,119% a 8K hasta +2,603% a 128K con K=512).
- A 128K con K=512, la fidelidad frente al modo denso se reduce de forma apreciable (KL = 0,03152); para contextos muy largos conviene K=1024 (ΔPPL +1,338% a 128K).
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el 2026-12-23; no hay evidencia de uso en producción ni de mantenimiento continuado.
- Riesgo de alucinación: no se documenta una evaluación específica de alucinación; el adaptador hereda el comportamiento del modelo base.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la licencia del modelo base `thinkingmachines/Inkling-2-Mini` debe verificarse por separado antes de desplegar en producción.
- La model card no documenta tool calling, agentes ni capacidades multimodales; no asumir su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/nxtlvltech/B-Line-Mini-Inkling-2-Mini-KVQSA-Global
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
