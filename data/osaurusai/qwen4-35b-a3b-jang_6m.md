# OsaurusAI/Qwen4-35B-A3B-JANG_6M

## Resumen

OsaurusAI/Qwen4-35B-A3B-JANG_6M es una cuantización de precisión mixta orientada a Apple Silicon del modelo multimodal Qwen/Qwen4-35B-A3B, un Vision-Language Mixture-of-Experts híbrido que combina bloques Gated DeltaNet con atención QSA de dispersión por bloques. Lo desarrolla OsaurusAI como parte del ecosistema de runtime Osaurus, y su propósito es hacer viable en Macs con memoria unificada un modelo que, en BF16, requeriría recursos muy superiores.

La innovación central es la separación entre RAM y SSD: el tronco del modelo y la torre de visión (28,32 GiB) se cargan en memoria unificada, mientras que la tabla Engram/PLE de n-gramas de 20,5 mil millones de parámetros (11,92 GiB) permanece en SSD y se lee bajo demanda mediante `pread`. El bundle completo ocupa 41,92 GiB en disco, pero solo 29,00 GiB de RAM (29,74 GiB con el drafter DFlash2 activado), lo que lo hace apto para Macs de 48 GB o más.

La cuantización JANG v2 (GPTQ afín de precisión mixta con Hessiano completo) alcanza 6,857 bits por peso en el conjunto del modelo y conserva la torre de visión en BF16 bit-exacta. El modelo base soporta contexto nativo de 1M de tokens, predicción multi-token, tool calling y niveles variables de esfuerzo de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido Gated DeltaNet + QSA block-sparse, con torre de visión |
| Parametros totales | 56.823.261.843 (según safetensors); 35B en el tronco + 20,5B en tabla Engram/PLE |
| Parametros activos | Top-8 de 256 expertos enrutados + experto compartido (no disponible el recuento exacto de activos) |
| Longitud de contexto | 1.000.000 tokens (contexto nativo) |
| Tipos de cuantizacion | JANG v2 GPTQ mixta: 8-bit (group_size=64) en tronco no-experto, 6.500 bpw en expertos enrutados, 4-bit (q4/g32) en tabla PLE residente en SSD; visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), shards alineados a 4 KiB; drafter DFlash2 en BF16 |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de 40 capas con 256 expertos enrutados (top-8) más un experto compartido, que intercala bloques Gated DeltaNet con atención QSA de dispersión por bloques, lo que permite manejar contextos de hasta 1M de tokens con coste sublineal. Incluye una torre de visión independiente que se mantiene en BF16 sin tocar en esta cuantización, y una tabla Engram/PLE de n-gramas de 20,5B parámetros que actúa como memoria léxica externa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base. La cuantización emplea GPTQ con Hessiano completo para las proyecciones de atención, GDN, QSA, expertos compartidos, `embed_tokens` y `lm_head`, dejando en BF16/FP32 routers, `in_proj_a`/`in_proj_b`, convoluciones cortas, `A_log`, `dt_bias`, RMSNorms y todos los pesos de visión. Incorpora predicción multi-token nativa con cabeza de propuesta calibrada a 4 bits y un drafter DFlash2 (block_size=8, target_layer_ids=[19,23,27,31,35]) para decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento con esfuerzo variable: modos `off`, `low`, `high` y `xhigh`, además de `preserve_thinking`.
- Codificación y agentes: soporte de tool calling con parser XML `qwen` y razonamiento multi-paso.
- Visión multimodal: pipeline image-text-to-text con torre visual BF16 intacta.
- Contexto largo: ventana nativa de 1M tokens con atención QSA de dispersión por bloques.
- Decodificación especulativa: drafter DFlash2 y cabeza MTP con aceptación medida del 72,32% en profundidad 1.
- Memoria léxica externa: tabla Engram/PLE de 20,5B parámetros transmitida desde SSD.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de código en local sobre Mac: el modelo puede integrarse en editores o CLI mediante tool calling y parser `qwen`, aprovechando el contexto de 1M tokens para indexar repositorios completos sin fragmentación agresiva.
- Análisis de documentos largos con imágenes: informes, contratos o papers escaneados pueden procesarse combinando la torre de visión BF16 y la ventana de 1M tokens, manteniendo fidelidad visual al no cuantizar la torre.
- Agentes autónomos de varias etapas: el modo `xhigh` de razonamiento y el soporte de tool use permiten cadenas de planificación-ejecución-verificación en local, con la tabla PLE en SSD reduciendo la presión de memoria.
- Copiloto de atención al cliente: conversaciones multi-turno largas se benefician del contexto extendido y de la coherencia del modo `off` o `low` para respuestas de baja latencia.
- Investigación en ciberseguridad: el dominio `cyber` del conjunto de evaluación retenido muestra 94,51% de acuerdo top-1 frente a BF16, adecuado para triaje de logs y análisis de código malicioso en entornos aislados.
- Prototipado de investigación en razonamiento: los cuatro niveles de esfuerzo permiten comparar calidad y coste computacional dentro del mismo checkpoint sin recargar pesos.
- Despliegue en estaciones de trabajo Apple Silicon: equipos de 48 GB o más pueden ejecutar el modelo íntegramente en local sin GPU dedicada, útil para entornos con requisitos de privacidad estrictos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí se aportan métricas de fidelidad de la cuantización frente al BF16 original sobre 90.600 posiciones retenidas:

| Dominio | Posiciones | KL mediana | KL media | Acuerdo top-1 | ΔNLL medio |
|---|---:|---:|---:|---:|---:|
| agentic | 6.587 | 0,00175 | 0,01287 | 96,69% | +0,00422 |
| coding | 35.853 | 0,00264 | 0,01332 | 96,06% | +0,00069 |
| cyber | 11.757 | 0,00395 | 0,03365 | 94,51% | +0,00873 |
| longctx | 15.216 | 0,00614 | 0,14709 | 91,53% | +0,02528 |
| reasoning | 20.855 | 0,00008 | 0,00975 | 97,56% | +0,00161 |
| vision | 332 | 0,00342 | 0,07835 | 93,37% | +0,05292 |
| **Global** | **90.600** | **0,00208** | **0,03780** | **95,48%** | **+0,00653** |

Por nivel de esfuerzo de razonamiento: `off` 97,24% de acuerdo top-1, `low` 95,41%, `high` 94,25% y `xhigh` 95,75%. La torre de visión se verificó con 333/333 tensores bit-exactos en BF16.

## Requisitos de hardware

- RAM unificada mínima: 29,00 GiB para el modelo base (29,74 GiB con DFlash2); recomendado Mac Apple Silicon de 48 GB o más para acomodar KV cache.
- Almacenamiento: 41,92 GiB de descarga, de los cuales 11,92 GiB corresponden a la tabla PLE que permanece en SSD y nunca se carga en RAM.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el formato es MLX y está diseñado para Apple Silicon; no hay soporte documentado para CUDA.
- Consumer GPU: no cabe en GPUs de consumo x86 por falta de backend MLX; en el ecosistema Apple, requiere chips M-series con 48 GB o más.
- Despliegue: runtime Osaurus v1.0.17 o superior (campo `required_osaurus_version` 1.0.17, `model_version` 1); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la aceptación de la cabeza MTP en profundidad 1 es del 72,32% (q8) y 72,22% (sidecar q4 calibrada), lo que da una idea del ahorro en decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OsaurusAI/Qwen4-35B-A3B-JANG_6M | 56,8B totales (35B tronco + 20,5B PLE) | 1M | Apache 2.0 | MLX / Osaurus | Cuantización JANG v2, visión BF16 intacta |
| Qwen/Qwen4-35B-A3B (BF16) | 35B tronco + 20,5B PLE | 1M | Apache 2.0 (según model card del derivado) | safetensors | Referencia de fidelidad; requiere mucha más memoria |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter | no aplica | no disponible | safetensors BF16 | Incluido como drafter opcional en este bundle |

No se dispone de datos de benchmarks comparativos frente a otras cuantizaciones (GGUF, AWQ, GPTQ estándar) en la información proporcionada.

## Limitaciones y advertencias

- Cuantización agresiva en expertos enrutados (6,500 bpw) y en la tabla PLE (4 bits): aunque el KL mediano global es bajo (0,00208), el dominio `longctx` cae al 91,53% de acuerdo top-1 y el ΔNLL medio en visión es +0,05292, lo que puede degradar tareas de contexto muy largo o descripción visual fina.
- Dependencia exclusiva del runtime Osaurus v1.0.17 o superior: no es portable a vLLM, llama.cpp u otros motores sin conversión adicional.
- Requiere Apple Silicon con 48 GB o más de memoria unificada; no es viable en Macs de 16 o 24 GB.
- El rendimiento depende de la velocidad del SSD NVMe para la tabla PLE; discos lentos o externos pueden introducir latencia en la generación.
- Sesgos conocidos del modelo base: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la model card; debe asumirse el habitual en modelos generativos de este tamaño.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe más allá de la del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B por si impone condiciones adicionales.
- Fecha de creación del repositorio (2026-12-04) y ausencia de descargas o likes: ecosistema muy reciente, sin validación comunitaria todavía.

## Enlaces

- Hugging Face: https://huggingface.co/OsaurusAI/Qwen4-35B-A3B-JANG_6M
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime Osaurus: https://osaurus.ai
