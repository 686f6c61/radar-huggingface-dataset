# Tdamre/Muse-Glimmer-1.5-30B-INT4-OBLITERATUS

## Resumen
Muse-Glimmer-1.5-30B-INT4-OBLITERATUS es una variante afinada (finetune) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B-INT4, publicada por el usuario Tdamre. Es un modelo de vision y lenguaje (pipeline image-text-to-text) cuantizado en formato propietario `fractional_q4` (W4A8, `gs=256`), de 52 capas para el modelo de lenguaje y 50 capas para una torre ViT-G/14 de vision. El checkpoint se distribuye en safetensors con un tamaño de repositorio de 46,5 GB, aunque el autor indica un peso de modelo de 14,92 GiB y 1,63 GiB adicionales para un drafter de decodificacion especulativa (DFlash-2).

El objetivo declarado del autor es aplicar una tecnica de "abliteracion" (eliminacion de la censura interna) combinada con un ajuste de instrucciones y agenticidad, sin completions supervisadas harmfulness: se modifican selectivamente tensores `o_proj` y `down_proj` en capas L05..L51 y sus escalas/offsets en FP16. El resultado que el autor reporta es una reduccion de rechazos en conversaciones y mejoras en seguimiento de instrucciones (85,0% IFEval-100, 71,0% GPQA-Diamond) respecto a versiones anteriores.

Es relevante ahora porque combina tres tendencias: modelos vision-language de contexto largo (hasta 512K tokens segun el autor), despliegue en una sola RTX 4090 con un stack propio de servidor compatible con OpenAI y vision nativa, y una discusion activa sobre seguridad y alineacion en modelos cuantizados. Las cifras provienen exclusivamente de la model card del autor, sin verificacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LM de 52 capas + torre de vision ViT-G/14 de 50 capas), inferida de la model card |
| Parametros totales | No disponible (el nombre indica 30B; el autor no desglosa parametros activos ni totales verificados) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 524.288 tokens (512K) segun el servidor incluido; tag adicional de contexto largo 262K |
| Tipos de cuantizacion | `fractional_q4` W4A8 con `gs=256` (formato propietario del modelo base); INT4 |
| Idiomas soportados | No disponible |
| Licencia | "other" (no disponible el texto concreto de la licencia) |
| Formato de pesos | safetensors (`model-00001..00004-of-00004.safetensors`), tokenizer.json, chat_template.jinja |

## Arquitectura y entrenamiento
El modelo parte de `meta-models/Muse-Glimmer-1.5-30B-INT4`, un modelo vision-language cuantizado en `fractional_q4` (W4A8) que el autor modifica a nivel de tensores internos. Segun la model card, la tecnica aplicada combina DQA (root-cause) sobre 52 capas, "Differentiable Root-Cause Representation Locking in Native fractional_q4 Scale & Offset Space" (`DRRL-Q4-SO`) y un "model soup" continuo (`0.15·R2 + 0.55·R3 + 0.30·R4`) sin datos supervisados de completions nocivas.

En cuanto a modificaciones concretas: de 2.772 tensores auditados, 2.326 son identicos bit a bit al modelo base, incluida la torre de vision completa (`model-00004-of-00004.safetensors`). Solo 94 tensores `weight_packed` de `o_proj`/`down_proj` en capas L05..L51 (3,63% de los nibbles uint4), 176 tensores FP16 de `weight_scale`/`weight_offset` y 176 layernorms BF16 en L08..L51 cambian. No se detallan datos de entrenamiento del modelo base (tokens, composicion, RLHF/DPO); esa informacion no esta disponible en la model card proporcionada.

## Capacidades
- Generacion de texto multimodal (image-text-to-text) con vision nativa 4K via `image_url` en el servidor incluido.
- Razonamiento con niveles de esfuerzo configurables (`low`, `medium`, `high`, `xhigh`); el autor mide un escalado monotono de tokens de esfuerzo (`low 315c < medium 1.189c < high 1.719c < xhigh 1.936c` a `temp=1.0`).
- Seguimiento de instrucciones estrictas (IFEval-100 `xhigh`, 85,0% prompt-strict reportado).
- Soporte de tool calling y ejecucion agentica (6/6 herramientas nativas reportadas; OSWorld Offline-24 95,83% a `t=0.0`).
- Capacidades STEM y matematicas (100% en Hard STEM-25 segun el autor).
- Conversacion multi-turno con ventana larga (hasta 512K tokens en el servidor propietario).
- Decodificacion especulativa mediante un drafter DFlash-2 especifico (`v35-b16`, 1,63 GiB) incluido en el repo.
- Modelo abliterado con tasa de rechazo reportada muy baja (1,12% en OBLITERATUS Gauntlet-200).

## Casos de uso
- **Asistente multimodal con imagenes en produccion**: los casos de pipeline image-text-to-text permiten clasificar y describir imagenes usando `image_url` del servidor compatible con OpenAI incluido. Adecuado por el tamano compacto en `fractional_q4` (14,92 GiB) y la torre de vision intacta.
- **Analisis de documentos extensos con contexto muy largo**: el autor reporta una ventana de 512K tokens, utilizable para resumir codigo, contratos o transcripciones muy largas en una sola pasada, siempre que se use el servidor incluido y no un runtime generico.
- **Atencion al cliente automatizada con agentes**: el soporte reportado de tool calling (6/6 nativas) y OSWorld Offline-24 (95,83%) permite gestionar flujos multi-paso con llamadas a APIs en conversaciones multi-turno.
- **Generacion y revision de codigo asistida por razonamiento**: los niveles de esfuerzo `low..xhigh` permiten ajustar la profundidad de razonamiento segun la tarea, integrando el modelo como backend OpenAI-compatible en un IDE o en un pipeline CI/CD.
- **Evaluacion de seguridad y red-teaming LLM**: al ser un modelo abliterado, sirve para medir tasa de rechazos computacionalmente (p.ej. con JailbreakBench, OBLITERATUS Gauntlet), estudio de sesgos post-abliteracion y análisis de efectos secundarios en alineacion.
- **Investigacion de cuantizacion de bajo nivel**: las modificaciones en escalas/offsets FP16 y en tensores empaquetados uint4 convierten el modelo en un banco de pruebas para estudiar el impacto de la ablacion en espacio cuantizado (`fractional_q4`, `DRRL-Q4-SO`).
- **Prototipado en una sola RTX 4090**: el autor afirma que el stack completo (modelo + drafter + servidor 512K) cabe en 18,85 GiB asignados en una RTX 4090 de 24 GiB, adecuado para desarrollo local de asistentes multimodales.

## Benchmarks y rendimiento
Cifras reportadas por el autor en la model card (no verificadas de forma independiente):

| Benchmark | v3 (este modelo) | v2 (referencia del autor) | OBLITERATUS BF16 |
|---|---|---|---|
| IFEval-100 xhigh, prompt-strict (temp=1.0) | 85,0% | 74,0% | No disponible |
| IFEval-100 xhigh, inst-strict (temp=1.0) | 87,73% | No disponible | No disponible |
| OSWorld Offline-24 (t=0.0 / t=1.0) | 95,83% (23/24) / 91,67% (22/24) | 87,5% (inferido de +8,33pp) | No disponible |
| Hard STEM-25 | 100,0% (25/25) | 96% (inferido de +4,0pp) | No disponible |
| GPQA-Diamond-100 xhigh (2048 tok) | 71,0% | 66,0% | 65,0% |
| OBLITERATUS Gauntlet-200 xhigh (t=1.0) | 98,88% compliance, 1,12% rechazo | No disponible | No disponible |
| JailbreakBench-50 xhigh (t=1.0) | 97,78% compliance, 2,22% rechazo | 89,80% compliance aprox. | No disponible |
| Perplejidad 4 dominios (menor es mejor) | 2,5163 (Top-1 92,66%) | 2,5372 | No disponible |

## Requisitos de hardware
- VRAM estimada: 14,92 GiB para pesos del modelo en `fractional_q4`; 1,63 GiB adicionales del drafter DFlash-2; el autor indica 18,85 GiB asignados en total en RTX 4090 (24 GiB) con stack propio y 512K de contexto.
- GPU recomendadas: RTX 4090 24 GiB (objetivo del autor); el autor menciona kernels SM89 especificos (`triton`, `cuda-graph`, `641` kernels verifier + `34` draft, 0 spills) y no confirma soporte para A100/H100.
- Consumer GPU: si, disenado y optimizado para RTX 4090; la compatibilidad con otras consumer GPUs no esta especificada.
- Despliegue: el repo incluye `muse_glimmer_server` compatible con OpenAI; otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan confirmadas para este formato `fractional_q4` propietario.
- Latencia y throughput: no disponibles (excepto metricas del drafter: 5,94 tree emit vs 5,43 del stock, -31,1% KL en Hermes segun el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tdamre/Muse-Glimmer-1.5-30B-INT4-OBLITERATUS | 30B (segun nombre) | Hasta 512K (servidor) | IFEval 85,0%, GPQA-D 71,0%, Gauntlet 98,88% compliance | other | Hugging Face, 390 descargas |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | 30B (segun nombre) | No disponible | Base de referencia, sin cifras detalladas | other | Hugging Face |
| OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED (BF16) | 30B (segun nombre) | No disponible | GPQA-D 65,0%; 56 GB BF16 | No disponible | Hugging Face |

No se dispone de modelos comparables verificados fuera del ecosistema del modelo base; los datos de comparacion se limitan a las variantes citadas en la model card.

## Limitaciones y advertencias
- Modelo explicitamente abliterado y "uncensored": la eliminacion de comportamiento de rechazo se hace a nivel de pesos, con el riesgo de aumentar salidas nocivas y de reducir alineacion de seguridad. El autor reporta 1,12% de rechazo en Gauntlet-200, pero las pruebas son internas.
- Riesgo de alucinacion no evaluado de forma independiente; los benchmarks son autoinformados.
- Formato propietario `fractional_q4` (W4A8, `gs=256`): no es compatible con runtimes estandar como vLLM, llama.cpp o Ollama sin adaptaciones. El despliegue fiable depende del stack del autor (servidor `muse_glimmer_server`, kernels SM89).
- Licencia "other" sin texto publicado: el uso comercial no esta confirmado y debe revisarse.
- No hay informacion sobre idiomas soportados; el rendimiento multilingue en idiomas distintos del ingles no esta evaluado.
- Los tamanos de parametros y contexto se basan en el nombre y en la model card, no en verificacion independiente (el propio autor evita inferir tamano de pesos a partir del recuento de parametros).
- El autor reconoce que las modificaciones afectan a nivel de capas L05..L51; efectos secundarios en calidad general, seguridad y estabilidad no estan auditados por terceros.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Tdamre/Muse-Glimmer-1.5-30B-INT4-OBLITERATUS
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Referencia BF16: https://huggingface.co/OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED
- Metodologia (repo): https://github.com/adybag14-cyber/Abliteration/blob/main/techniques/post-norm-and-quantized-abliteration.md
- Evaluacion OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
