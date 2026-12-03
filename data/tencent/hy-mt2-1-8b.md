# tencent/Hy-MT2-1.8B

## Resumen

Hy-MT2-1.8B es un modelo de traducción automática multilingüe desarrollado por Tencent dentro de la familia Hy-MT2, que también incluye variantes de 7B y 30B-A3B (MoE). El modelo resuelve el problema de la traducción entre 33 idiomas con instrucciones de traducción flexibles (terminología, formato, registro), y está diseñado para despliegue en entornos con recursos limitados, incluyendo dispositivos finales gracias a cuantizaciones extremas.

La arquitectura es un transformer denso (`hunyuan_v1_dense`) con 2.038.515.712 parámetros totales, empaquetado en safetensors (repo de 4,1 GB). Se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y está integrado en el ecosistema `transformers` con pipeline de `translation`. Según la model card, la variante de 1.8B supera de forma global a APIs comerciales mainstream como las de Microsoft y Doubao en tareas de traducción general, de negocio y de dominio específico.

Su relevancia actual radica en tres factores: el soporte de 33 idiomas (incluyendo lenguas de bajos recursos como tibetano, mongol, uigur o jemer), la disponibilidad de cuantizaciones GGUF de 2 bits y 1,25 bits que reducen el modelo a 440 MB, y la publicación del benchmark IFMTBench para evaluar el seguimiento de instrucciones de traducción. Tencent recomienda ya la generación Hy-MT3 (102 idiomas) para nuevos despliegues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (`hunyuan_v1_dense`) |
| Parametros totales | 2.038.515.712 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8, GGUF (estandar), GGUF 2 bits, GGUF 1,25 bits (AngelSlim) |
| Idiomas soportados | 33: zh, en, fr, pt, es, ja, tr, ru, ar, ko, th, it, de, vi, ms, id, tl, hi, pl, cs, nl, km, my, fa, gu, ur, te, mr, he, bn, ta, uk, bo, kk, mn, ug |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (principal), GGUF, FP8 |

## Arquitectura y entrenamiento

Hy-MT2-1.8B es un transformer denso de la familia Hunyuan, identificado en los metadatos como `hunyuan_v1_dense`. La model card lo describe como un modelo de "pensamiento rápido" (fast-thinking), es decir, orientado a latencia baja y generación directa de la traducción sin cadena de razonamiento extensa, a diferencia de modos de razonamiento más lentos. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

La innovación técnica destacable del release es la cuantización extrema AngelSlim 1.25-bit, que reduce el almacenamiento del modelo de 1.8B a 440 MB y mejora la velocidad de inferencia en 1,5x, habilitando despliegue en dispositivo. El modelo se controla mediante prompts de instrucción de traducción en los que se especifican idioma origen, idioma destino y, opcionalmente, glosarios de terminología; la model card indica que los nombres de idioma deben escribirse completos (en chino para prompts en chino, en inglés para prompts en inglés). Junto al modelo se publica IFMTBench, un benchmark para evaluar el seguimiento de instrucciones de traducción.

## Capacidades

- Traducción automática entre 33 idiomas, incluyendo pares con lenguas de bajos recursos (bo, kk, mn, ug, km, my).
- Seguimiento de instrucciones de traducción en varios idiomas (prompts en chino e inglés documentados).
- Control de terminología mediante glosarios incluidos en el prompt.
- Traducción con restricciones de formato (por ejemplo, salida solo del texto traducido, sin explicaciones).
- Adaptación a dominios específicos y escenarios de negocio reales, según la model card.
- Modo "fast-thinking": generación directa de traducción con latencia reducida.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Traducción de documentación técnica multilingüe: el modelo puede traducir guías y manuales a los 33 idiomas soportados en una sola pasada, con glosarios de terminología inyectados en el prompt para mantener consistencia de términos entre documentos.
- Localización de productos de software: integración en pipelines de CI/CD para traducir ficheros de recursos y cadenas de interfaz, con la variante GGUF ejecutándose en runners sin GPU dedicada.
- Traducción de subtítulos y contenido audiovisual: el formato de instrucción permite forzar salida limpia sin explicaciones adicionales, adecuada para generar ficheros de subtítulos directamente consumibles.
- Atención al cliente multilingüe: traducción en tiempo real de conversaciones entre agentes y clientes en idiomas como árabe, hindi, tailandés o vietnamita, con latencia baja gracias al modo fast-thinking.
- Despliegue en dispositivo: la cuantización de 1,25 bits (440 MB) permite ejecutar traducción offline en portátiles, móviles o equipos embebidos mediante llama.cpp, sin conexión a servicios en la nube.
- Traducción de documentación legal o médica con terminología controlada: el soporte de glosarios en el prompt permite fijar traducciones obligatorias de términos sensibles.
- Procesamiento por lotes de corpus multilingües: al ser un modelo de 1.8B con licencia Apache 2.0, puede desplegarse en clústeres con vLLM o TGI para traducir grandes volúmenes a coste marginal bajo.

## Benchmarks y rendimiento

La model card indica que el modelo se evaluó en tareas de traducción general, de negocio real, de dominio específico y de seguimiento de instrucciones, y que la variante de 1.8B supera globalmente a APIs comerciales como Microsoft y Doubao. Sin embargo, los resultados numéricos se presentan únicamente en una imagen (`imgs/main_result.png`) y en el informe técnico, no en forma de tabla en el texto disponible.

No se han publicado resultados de benchmarks en la información disponible en formato numérico.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 4-5 GB para pesos (2.038 M de parámetros) más overhead de activaciones y KV cache.
- VRAM estimada en FP8: aproximadamente 2-2,5 GB.
- VRAM estimada en GGUF de 2 bits: en torno a 0,6-0,8 GB; en 1,25 bits, unos 440 MB de almacenamiento según la model card.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más de VRAM para FP16 (RTX 3060, RTX 4060, RTX 4090); A100/H100 no son necesarias para este tamaño, aunque pueden usarse para servir muchas peticiones concurrentes.
- Cabe en GPU consumer: sí, incluidas GPUs de gama media e integradas para las variantes cuantizadas; la variante de 1,25 bits está pensada para despliegue en dispositivo.
- Opciones de despliegue: `transformers` (librería nativa), llama.cpp (variantes GGUF publicadas), y presumiblemente vLLM/TGI para las variantes safetensors y FP8, aunque no se confirma explícitamente en la información disponible.
- Latencia y throughput: la model card afirma una mejora de 1,5x en velocidad de inferencia con la cuantización AngelSlim 1.25-bit frente al modelo sin cuantizar; no se publican cifras absolutas de tokens por segundo ni latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Hy-MT2-1.8B | 1,8B (denso) | no disponible | 33 | Apache 2.0 | Variantes FP8, GGUF, 2 bits y 1,25 bits |
| Hy-MT2-7B | 7B (denso) | no disponible | 33 | Apache 2.0 | Misma familia; superior en calidad segun la model card |
| Hy-MT2-30B-A3B | 30B totales / 3B activos (MoE) | no disponible | 33 | Apache 2.0 | Mayor calidad de la familia; requiere mas VRAM |
| Hy-MT3 (generacion posterior) | no disponible | no disponible | 102 | no disponible | Recomendado por Tencent para nuevos despliegues |

No se dispone en la información proporcionada de datos cuantitativos de benchmarks que permitan comparar directamente con DeepSeek-V4-Pro, Kimi K2.6 u otras alternativas; la model card solo afirma cualitativamente que las variantes 7B y 30B-A3B superan a esos modelos en modo fast-thinking.

## Limitaciones y advertencias

- Modelo especializado en traducción: no está diseñado como modelo de propósito general y no se documentan capacidades de razonamiento, código o tool calling.
- Riesgo de alucinación y de omisión de contenido en textos largos: no se especifica la longitud de contexto, por lo que no se puede garantizar el comportamiento en documentos extensos.
- Idiomas de bajos recursos (bo, kk, mn, ug, km, my): la calidad esperada es inferior a la de pares de altos recursos, aunque no se publican métricas desglosadas en la información disponible.
- La model card recomienda migrar a Hy-MT3 (102 idiomas), lo que sugiere que Hy-MT2 puede quedar obsoleto a medio plazo.
- Las instrucciones de traducción requieren nombres de idioma completos y un formato específico de prompt; un prompt mal formado puede degradar la calidad de salida.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar los términos del informe técnico y de los datasets de entrenamiento (no detallados).
- Las cifras de rendimiento frente a APIs comerciales provienen del propio autor y no se han verificado de forma independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/Hy-MT2-1.8B
- Colección Hy-MT2 en Hugging Face: https://huggingface.co/collections/tencent/hy-mt2
- Colección Hy-MT3 en Hugging Face: https://huggingface.co/collections/tencent/hy-mt3
- Colección en ModelScope: https://modelscope.cn/collections/Tencent-Hunyuan/Hy-MT2
- Repositorio GitHub: https://github.com/Tencent-Hunyuan/Hy-MT2
- Informe técnico (arXiv): https://arxiv.org/pdf/2605.22064
- AngelSlim (cuantización): https://github.com/Tencent/AngelSlim/tree/main
- Benchmark IFMTBench: https://huggingface.co/tencent/Hy-MT2-1.8B/blob/main/IFMTBench/README.md
- Skill de traducción en ClawHub: https://clawhub.ai/tencent-adm/hy-mt2-translator-skill
- Skill de traducción en SkillHub: https://skillhub.cn/skills/hy-mt2-translator
- Sitio oficial: https://aistudio.tencent.com/llm/en?tabIndex=0
- WMT26 tarea de traducción general: https://www2.statmt.org/wmt26/translation-task.html
- WMT26 tarea de subtitulado de vídeo: https://www2.statmt.org/wmt26/video-subtitle-translation.html
- Variantes: [FP8](https://huggingface.co/tencent/Hy-MT2-1.8B-FP8), [GGUF](https://huggingface.co/tencent/Hy-MT2-1.8B-GGUF), [2bit GGUF](https://huggingface.co/tencent/Hy-MT2-1.8B-2bit-GGUF), [1.25bit GGUF](https://huggingface.co/tencent/Hy-MT2-1.8B-1.25bit-GGUF)
