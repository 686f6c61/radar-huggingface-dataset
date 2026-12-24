# Xylolabs/medgemma-2-26B-A4B-it-Tenstorrent-Tensix

## Resumen

MedGemma 2 26B-A4B-it-Tenstorrent-Tensix es una exportación cuantizada del modelo médico multimodal google/medgemma-2-26B-A4B-it, adaptada específicamente para el acelerador de IA Tenstorrent Tensix. La desarrolla Xylolabs (proyecto comunitario independiente, no afiliado a Tenstorrent Inc.) mediante su pipeline tensix-bfp-gptq, que convierte los pesos originales a formatos de punto flotante en bloque (block-floating-point) propios del hardware: bfloat4_b y bfloat8_b.

El modelo base pertenece a la familia MedGemma 2 de Google, construida sobre la arquitectura Gemma 4 sin modificaciones, en su variante Mixture-of-Experts de 26B parámetros totales y 4B activos, con el sufijo -it indicando ajuste por instrucciones. El pipeline declarado es image-text-to-text, por lo que cubre comprensión conjunta de texto e imagen en el ámbito sanitario.

Su relevancia reside en dos frentes: por un lado, lleva un modelo médico multimodal de gran tamaño a hardware de lógica dedicada (Blackhole p300c) con alto ahorro energético —la configuración bfp4 en un solo chip reporta 55,4 W y 0,642 J/token en decodificación—; por otro, las exportaciones incluyen el codificador de visión calibrado (bfloat8_b, PCC medio de 0,998762), algo poco común en cuantizaciones comunitarias. El repositorio ocupa 44,0 GB y contiene dos carpetas empaquetadas (`bfp4-packed` de 17,926 GB y `bfp8-packed` de 30,168 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (Gemma 4, sin modificaciones en la arquitectura base) |
| Parametros totales | 26B |
| Parametros activos | 4B (sufijo A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (bfp4-packed), bfloat8_b (bfp8-packed), bf16 (router, head, norms); calibración GPTQ según el nombre del pipeline |
| Idiomas soportados | no disponibles |
| Licencia | other / health-ai-developer-foundations (HAI-DEF Terms of Use) |
| Formato de pesos | safetensors (empaquetado propio de Tenstorrent, carpetas bfp4-packed y bfp8-packed) |

Detalles adicionales del empaquetado:

| Carpeta | Precisión | Tamaño (GB) |
|---|---|---|
| `bfp4-packed/` | Expertos enrutados, atención densa y MLP compartido en bfloat4_b; visión en bfloat8_b; router, head y norms en bf16 | 17,926 |
| `bfp8-packed/` | Expertos enrutados, atención densa, MLP compartido y visión en bfloat8_b; router, head y norms en bf16 | 30,168 |

## Arquitectura y entrenamiento

El checkpoint base es google/medgemma-2-26B-A4B-it, un modelo multimodal de tipo Mixture-of-Experts sobre la arquitectura Gemma 4. Al ser MoE, de los 26B parámetros totales solo se activan aproximadamente 4B por token, lo que explica el rendimiento energético bajo. El modelo está ajustado por instrucciones (sufijo -it) y acepta entrada de texto e imagen (`image-text-to-text`).

La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens, ni si hubo fases de RLHF, DPO o entrenamiento por razones (la model card menciona que MedGemma 2 pasa de "respondida multimodal pasiva" a "modelos capaces de razonar", pero sin datos numéricos). La innovación técnica del repositorio Xylolabs es la cuantización en bloque a formatos bfloat4_b / bfloat8_b orientados a los núcleos Tensix, con calibración del codificador de visión (PCC medio de 0,998762). La model card también afirma que la arquitectura base de Gemma 4 se mantiene sin modificaciones.

## Capacidades

- Generación de texto con entrada multimodal: texto + imagen (pipeline image-text-to-text).
- Razonamiento clínico y respuesta a preguntas médicas por instrucciones (variante -it de MedGemma 2).
- Comprensión de imagen médica (codificador de visión calibrado incluido en las dos carpetas).
- Despliegue en hardware Tenstorrent Tensix mediante `tt-metal`, `ttnn` y `tt-forge`.
- Soporte de prompt de solo texto (`--image` opcional en runtime).
- Multilingüe: no disponible en la información almacenada.
- Tool calling / function calling: no disponible.
- Modo thinking o etiquetas think: no disponible.
- Audio: no disponible.

## Casos de uso

- Clasificación y descripción asistida de imágenes médicas en local: el modelo incluye el codificador de visión en bfloat8_b, permitiendo inferencia multimodal sobre Blackhole sin enviar datos clínicos a la nube.
- Asistente de triaje en entornos clínicos con requisitos de confidencialidad: al ejecutarse en hardware dedicado on-premise (TT-QuietBox 2) y con licencia HAI-DEF, el despliegue puede mantenerse dentro de la infraestructura del hospital.
- Documentación clínica asistida: generación de resúmenes y borradores de notas a partir de texto e informes con imagen, usando una ventana de contexto por confirmar.
- Evaluación de modelos médicos en banca de pruebas con presupuesto energético: la medición de 0,642 J/token en bfp4/1 chip (83,82 tok/s en tg128 d0) permite estimar coste energético por consulta, útil en validación de despliegues de borde.
- Prototipado en plataformas Tenstorrent: con `tensix-runner` y 2 chips en paralelo (TP2) se obtienen 112,92 tok/s en bfp4, suficiente para interacción en tiempo real con un usuario.
- Despliegue de alto rendimiento con TP4: en bfp4 con 4 chips se alcanza 3.492 tok/s en pp512, adecuado para lotes de preprocesado o evaluación masiva de casos clínicos offline.
- Investigación reproducible sobre cuantización bfp4 frente a bfp8: el repositorio publica KL y top-1 en WikiText-2 y en un conjunto held-out, útil para estudiar la pérdida de calidad de la cuantización en dominios médicos.
- Servicio de información al paciente: aplicación conversacional con entrada de imagen (por ejemplo, explicación de resultados) sobre infraestructura propia, sujeta a las restricciones de uso de HAI-DEF.

## Benchmarks y rendimiento

Calidad de cuantización (según la model card):

| Carpeta | Precisión | Tamaño (GB) | WikiText-2 KL | Top-1 WikiText-2 | Held-out KL | Top-1 held-out |
|---|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | bfloat4_b en expertos/atención/MLP, bfloat8_b en visión | 17,926 | 0,25566 | 79,22% | 0,24526 | 81,72% |
| `bfp8-packed/` | bfloat8_b en expertos/atención/MLP/visión | 30,168 | 0,09816 | 88,05% | 0,08545 | 90,23% |

Rendimiento en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, kernels trazados, ttnn 0,83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.491 | 83,82 | 76,93 | 55,4 | 0,642 |
| `bfp4-packed/` | 2 (TP2) | 3.269 | 112,92 | 105,30 | 113,9 | 0,903 |
| `bfp4-packed/` | 4 (TP4) | 3.492 | 105,77 | 101,41 | 196,4 | 1,699 |
| `bfp8-packed/` | 2 (TP2) | 2.845 | 93,60 | 88,11 | 119,0 | 1,164 |
| `bfp8-packed/` | 4 (TP4) | 3.195 | 96,37 | 92,23 | 204,9 | 1,881 |

No se han publicado resultados de benchmarks de tareas médicas (por ejemplo, preguntas clínicas o radiología) en la información disponible.

## Requisitos de hardware

- VRAM o memoria: no aplica estrictamente, ya que las exportaciones están pensadas para Tenstorrent Tensix; el tamaño en disco es de 17,926 GB (bfp4) y 30,168 GB (bfp8), lo que sirve como referencia de memoria de dispositivo necesaria.
- GPU recomendadas: no disponibles para este formato; no se ha validado el formato bfp para NVIDIA/AMD.
- Hardware objetivo: Tenstorrent Blackhole p300c; configuración medida en TT-QuietBox 2 (hasta 4 chips en TP4).
- Cabe en hardware de consumo: no disponible; el despliegue está orientado a tarjetas Tensix, no se menciona compatibilidad con GPUs de consumo.
- Opciones de despliegue: `tensix-runner` (repositorio XylolabsInc/tensix-runner) con descarga vía `hf download` y selección de carpeta (`bfp4-packed` o `bfp8-packed`) y número de chips; compatible con la librería `transformers` a nivel de metadatos del repo.
- Latencia y throughput: pp512 de 2.491 tok/s (bfp4, 1 chip) hasta 3.492 tok/s (TP4); decodificación tg128 de 83,82 tok/s a d0 y 76,93 tok/s a d4096 en un chip bfp4. En bfp8 TP2, 93,60 tok/s a d0.
- Consumo energético: 55,4 W en bfp4/1 chip; 113,9 W en TP2; 196,4 W en TP4.
- Requisito de software: `ttnn` 0,83.0 (versión medida), herramienta `hf download` para obtener los pesos.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato / hardware |
|---|---|---|---|---|---|
| MedGemma 2 26B-A4B-it (Google) | 26B | 4B | no disponible | HAI-DEF | Safetensors, GPUs estándar |
| MedGemma 2 26B-A4B-it Tenstorrent Tensix (este) | 26B | 4B | no disponible | HAI-DEF | bfp4/bfp8, Blackhole p300c |
| MedGemma 2 4B (E4B) | 4B | no aplica | no disponible | HAI-DEF | Safetensors, borde/móvil |
| MedGemma 1.5 | no disponible | no disponible | no disponible | HAI-DEF | Safetensors |

La comparación cuantitativa frente a las GPUs de referencia o frente a MedGemma 2 4B no está publicada en la información disponible, por lo que no se pueden ofrecer cifras de MMLU, HumanEval o GSM8K.

## Limitaciones y advertencias

- Es una exportación cuantizada: la variante bfp4 degrada la calidad respecto a bfp8 (KL 0,25566 frente a 0,09816 en WikiText-2; top-1 79,22% frente a 88,05%). En tareas médicas, la degradación puede ser sensible y conviene validar antes de uso clínico.
- Riesgo de alucinación: no hay datos publicados de alucinación o fidelidad en este checkpoint; el uso clínico requiere supervisión humana.
- Licencia HAI-DEF: se aplican las restricciones de la sección 3.2 de los términos, incluida la Política de Usos Prohibidos; el uso comercial está condicionado a dichos términos y debe revisarse antes de desplegar en producción.
- No es un dispositivo médico: la documentación de Google no lo declara con fines de diagnóstico; no debe utilizarse como fuente única de decisión clínica.
- Idiomas soportados no disponibles: no se puede garantizar calidad en castellano u otros idiomas de la colección.
- Longitud de contexto no disponible en este repositorio; el contexto efectivo dependerá del model card de Google.
- Despliegue restringido: la exportación está calibrada para Tensix (Blackhole); no se garantiza su uso en GPUs convencionales.
- Proyecto comunitario: Xylolabs no está afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Repositorio con 0 descargas y 0 me gusta en la fecha de consulta: no hay retroalimentación pública sobre robustez en producción.
- El pipeline de cuantización (tensix-bfp-gptq) es de terceros y no ha sido auditado por Google.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-Tenstorrent-Tensix
- Modelo base (Google): https://huggingface.co/google/medgemma-2-26B-A4B-it
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/medgemma-2-26b-a4b-it-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Pipeline de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Documentación MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- Model card de MedGemma 1.5: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5
- Model card de MedGemma 1: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1
- Colección Hugging Face de MedGemma 2: https://huggingface.co/collections/google/medgemma-2
- GitHub de Google Health MedGemma: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Google Cloud Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Paper Gemma: https://arxiv.org/abs/2408.00118 (referencia general de la familia; no figura en los tags del repositorio)
- Papeles citados en los tags del repositorio (no verificados en este documento): https://arxiv.org/abs/2604.05081, https://arxiv.org/abs/2405.03162, https://arxiv.org/abs/2601.13918, https://arxiv.org/abs/2308.16458, https://arxiv.org/abs/2410.21591, https://arxiv.org/abs/2605.20176, https://arxiv.org/abs/2506.04405, https://arxiv.org/abs/2505.11733, https://arxiv.org/abs/2412.19260, https://arxiv.org/abs/2203.14371, https://arxiv.org/abs/2009.13081, https://arxiv.org/abs/2603.09018, https://arxiv.org/abs/1909.06146, https://arxiv.org/abs/2511.15718, https://arxiv.org/abs/2510.01179, https://arxiv.org/abs/2411.15640, https://arxiv.org/abs/1605.01397, https://arxiv.org/abs/2404.05590, https://arxiv.org/abs/2102.09542
