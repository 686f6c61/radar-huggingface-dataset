# ThatsRight/Qwen3.8-Flash-Next-FITQ-5.40bpw

## Resumen

Qwen3.8-Flash-Next-FITQ-5.40bpw es una cuantización de precisión mixta del modelo Qwen3.8-Flash-Next (180B parámetros MoE con torre de visión), publicada por el usuario ThatsRight mediante el conversor FITQ 1.0 del proyecto Morrowmake. El modelo base pertenece a la familia Qwen y emplea una arquitectura de mezcla de expertos con componentes densos, atención, módulos GDN, expertos compartidos y una torre de visión. Esta ficha describe la versión cuantizada, que reduce los pesos a una media de 5,40 bits por peso manteniendo, según el autor, una calidad indistinguible del BF16 original.

La relevancia de esta publicación radica en su estrategia de asignación de precisión por experto basada en sensibilidad (water-filling de Lagrange): los expertos más sensibles reciben 6 bits (trellis t6), los de sensibilidad media 5 bits (t5) y los menos sensibles 4 bits (t4), mientras que capas densas, atención, expertos compartidos, `lm_head` y la capa 0 de expertos mantienen 8 bits o BF16 exacto. El resultado ocupa 139,58 GB en disco, con 81,26 GiB de pesos de texto en GPU y una tabla PLE de 51,8 GB alojada en RAM del host.

El modelo está pensado para despliegues multi-GPU en entornos con al menos 96 GiB de VRAM de texto, con compatibilidad nativa con TensorFold y paralelismo tensorial TP=1 y TP=2. La licencia es qwen-community-1.0, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con componentes densos, atención, GDN, expertos compartidos, mixers, PLE y torre de visión (modelo base Qwen3.8-Flash-Next) |
| Parametros totales | 180B (según model card del autor) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 1.0 mixta: exact (BF16), plain8 (8-bit), int8row (visión), trellis t4/t5/t6 (4/5/6 bits) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (license_name: qwen-community-1.0, license: other) |
| Formato de pesos | FITQ 1.0 (`model.fitq`), librería `fitq` |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer de mezcla de expertos de 180B parámetros con una torre de visión integrada. La arquitectura incluye capas densas, módulos de atención, bloques GDN, expertos compartidos, mixers, componentes PLE (probablemente "positional language embedding" o similar, no especificado) y 48.640 matrices de expertos enrutados. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esa información corresponde al modelo base y no se reproduce aquí.

La cuantización FITQ 1.0 se generó con el conversor oficial `Morrowmake/fitq` usando `quality=max`, Hessianos bilaterales (`H_in + H_out`), `effort=2x`, `--tp-safe 2`, `--vision int8` y `--mtp omit`. La asignación de precisión por experto se calculó mediante water-filling de Lagrange sobre la sensibilidad de cada matriz: 24.709 expertos (50,8%) en t6, 20.793 (42,7%) en t5 y 3.138 (6,5%) en t4, sin ningún experto en 3 bits. Las capas densas, atención, GDN, expertos compartidos, mixers, PLE, `lm_head` y la capa 0 de `experts.down` se mantienen en 8 bits o BF16 exacto. La torre de visión se cuantiza a int8 por filas (~2,3 GiB).

## Capacidades

- Generación de texto y razonamiento multi-turno, heredadas del modelo base Qwen3.8-Flash-Next.
- Procesamiento de visión: la torre de visión se conserva en int8row y puede alojarse en una GPU secundaria dedicada (por ejemplo, RTX 3060 12GB).
- Razonamiento matemático: en la evaluación held-out del autor, el dominio Math obtiene 98,73% de acuerdo Top-1 y KL de 0,00513 nats/tok.
- Generación de código: dominio Code con 98,25% Top-1 y KL de 0,00535 nats/tok.
- Tool calling y uso de herramientas: dominio Tools con 99,66% Top-1 y KL de 0,00188 nats/tok, el mejor de los seis dominios evaluados.
- Capacidades multilingües: dominio Multilingual con 93,61% Top-1 y KL de 0,01815 nats/tok.
- Salidas estructuradas: dominio Structured con 96,29% Top-1.
- Compatibilidad nativa con TensorFold y paralelismo TP=1, TP=2, 2TP×2PP y 2TP×3PP.
- No se mencionan en la información disponible capacidades de audio, modo thinking explícito ni decodificación especulativa más allá de la referencia a un "DFlash2 drafter" en el dimensionado de VRAM.

## Casos de uso

- Asistencia conversacional multi-turno: el modelo conserva el comportamiento del base en el dominio Chat (95,33% Top-1, KL 0,00810 nats/tok) y admite 4-8 flujos concurrentes en la configuración recomendada de 120-128 GiB, lo que permite desplegar chatbots con historial largo.
- Automatización de tool calling y agentes: el dominio Tools es el que menos degradación sufre (KL 0,00188, 0,7× del suelo BF16), por lo que es adecuado para pipelines de function calling, orquestación de APIs y agentes multi-paso donde la fiabilidad de la selección de herramienta es crítica.
- Generación de código en producción: con 98,25% de acuerdo Top-1 en Code y soporte de tool calling, puede integrarse en asistentes de IDE, revisión de parches y generación de tests dentro de CI/CD.
- Razonamiento matemático y resolución de problemas: el dominio Math mantiene 98,73% Top-1 con delta de perplejidad de -0,54%, útil para tutores automáticos, verificación de cálculos y generación de problemas con solución.
- Procesamiento de documentos con visión: la torre int8row (~2,3 GiB) permite OCR, extracción de tablas y comprensión de capturas o PDFs escaneados, pudiendo aislarse en una GPU secundaria de 12 GB.
- Extracción de datos estructurados: el dominio Structured (96,29% Top-1) lo hace apto para convertir texto libre en JSON, formularios o esquemas validables en pipelines ETL.
- Atención al cliente multilingüe: el dominio Multilingual mantiene 93,61% Top-1 con delta de perplejidad de +0,04%, suficiente para soporte en varios idiomas con revisión humana en los casos de baja confianza (0 flips de alta confianza en la evaluación).

## Benchmarks y rendimiento

Evaluación held-out `fitq eval` del autor, comparando FITQ 5.40 bpw (ruta A8) con el suelo de ruido del profesor BF16:

| Métrica | FITQ 5.40 bpw (A8) | Suelo BF16 (bs=1 vs bs=4) |
|---|---|---|
| Forward KL (media) | 0,009147 nats/tok | 0,007954 nats/tok (1,15×) |
| Forward KL (macro) | 0,006733 nats/doc | no disponible |
| Reverse KL (media) | 0,008985 nats/tok | no disponible |
| Acuerdo Top-1 | 96,44% | 97,06% |
| Acuerdo Top-5 | 99,96% | no disponible |
| Flips de alta confianza (p ≥ 0,90) | 0,0000% (0 / 7.546) | no disponible |
| Perplejidad | 3,640 | 3,652 (-0,33%) |

Desglose por dominio:

| Dominio | Tokens | KL (media) | vs. suelo BF16 | Top-1 | Flips HC | ΔPPL |
|---|---|---|---|---|---|---|
| Tools | 583 | 0,00188 | 0,7× | 99,66% | 0 | -1,46% |
| Math | 3.396 | 0,00513 | 0,6× | 98,73% | 0 | -0,54% |
| Code | 2.463 | 0,00535 | 1,4× | 98,25% | 0 | +0,28% |
| Chat | 4.387 | 0,00810 | 1,6× | 95,33% | 0 | -0,61% |
| Structured | 1.160 | 0,01179 | 5,7× | 96,29% | 0 | -0,39% |
| Multilingual | 3.193 | 0,01815 | 1,2× | 93,61% | 0 | +0,04% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Tamaño en disco: 139,580 GB (`model.fitq`, incluyendo la tabla PLE n-gram de 51,8 GB en el lado host).
- Pesos de texto en GPU: 81,255 GiB; ~91 GiB con scratch de runtime y el drafter DFlash2.
- Torre de visión: ~2,3 GiB (opcional, puede ir en una GPU secundaria como RTX 3060 12GB).
- RAM del host: 64-128 GiB recomendados (tabla PLE de 51,8 GB en `/dev/shm` más caché de prompt opcional).
- VRAM mínima de texto: 96 GiB (por ejemplo, 4× 24GB RTX 3090/4090), con poco margen para KV.
- Configuración recomendada: 120-128 GiB (6× RTX 3080 20GB o 4× V100 32GB), con pool KV BF16 de ~840K tokens y 4-8 flujos concurrentes.
- Configuración amplia: 144-192+ GiB (2× A100/H100 80GB, 6× 24GB, 2× RTX PRO 6000 96GB o Mac Studio 192GB+), con pool KV de 1,5M-2M tokens.
- No cabe en una GPU de consumo individual; requiere agregación multi-GPU.
- Despliegue: compatible con TensorFold (TP=1, TP=2, 2TP×2PP, 2TP×3PP). La información no menciona soporte de vLLM, llama.cpp, Ollama ni TGI para el formato FITQ 1.0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-FITQ-5.40bpw (este) | 180B MoE | no disponible | qwen-community-1.0 | FITQ 1.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.8-Flash-Next (base) | 180B MoE + visión | no disponible | qwen-community-1.0 | safetensors (BF16) | Hugging Face |
| Otras cuantizaciones del mismo base | 180B MoE | no disponible | qwen-community-1.0 | no disponible | no disponible |

No se dispone de información sobre cuantizaciones alternativas del mismo modelo base ni de modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La licencia qwen-community-1.0 (license: other) impone condiciones específicas para uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en producción.
- El modelo es una cuantización, no un modelo entrenado desde cero: hereda los sesgos y riesgos de alucinación del base Qwen3.8-Flash-Next, no documentados en la información disponible.
- Aunque la evaluación reporta 0 flips de alta confianza y un delta de perplejidad de -0,33%, el acuerdo Top-1 global es del 96,44% frente al 97,06% del profesor, por lo que existe una degradación medible en la distribución de probabilidad.
- El dominio Structured muestra la mayor divergencia (KL 5,7× el suelo BF16), por lo que las tareas de extracción de esquemas estrictos pueden requerir validación adicional.
- El modelo requiere al menos 96 GiB de VRAM de texto y 64-128 GiB de RAM de host; no es desplegable en una sola GPU de consumo.
- La tabla PLE de 51,8 GB debe residir en `/dev/shm`; en sistemas con poca RAM o sin tmpfs configurado el rendimiento puede degradarse.
- El formato FITQ 1.0 es específico de la librería `fitq`; no hay confirmación de compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- La longitud de contexto y los idiomas soportados no se especifican en la información disponible, lo que impide garantizar su comportamiento en ventanas largas o en idiomas distintos de los evaluados.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de la comunidad sobre la calidad del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/ThatsRight/Qwen3.8-Flash-Next-FITQ-5.40bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Conversor FITQ: https://github.com/Morrowmake/fitq
- Informe de evaluación: `eval-5.40.json` (incluido en el repositorio)
- Mapa de anchos por experto: `opt540_map.json` (incluido en el repositorio)
- Estadísticas de cuantización: `fitq_stats.json` (incluido en el repositorio)
- Checksum: `model.fitq.sha256` (incluido en el repositorio)
- Licencia: `LICENSE` (incluido en el repositorio)
