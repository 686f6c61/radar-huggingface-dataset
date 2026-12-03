# tencent/Hy-MT2-30B-A3B

## Resumen

Hy-MT2-30B-A3B es un modelo de traducción automática multilingüe desarrollado por Tencent dentro de la familia Hy-MT2, que también incluye variantes de 1.8B y 7B. El modelo emplea una arquitectura Mixture of Experts (MoE) con 30.064 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (de ahí la denominación A3B), lo que le permite ofrecer una capacidad de cómputo próxima a un modelo denso de gran tamaño con un coste de inferencia mucho menor. Está diseñado para escenarios de traducción del mundo real: dominios especializados, terminología controlada, subtitulado y seguimiento de instrucciones de traducción.

La familia Hy-MT2 se presenta como modelos de "pensamiento rápido" (fast-thinking), orientados a latencia baja y a una ejecución directa de la tarea de traducción sin cadenas de razonamiento largas. El modelo cubre 33 idiomas, incluidos pares poco habituales como tibetano, mongol, uigur, jemer o birmano, y sigue instrucciones de traducción formuladas en varios idiomas. Según la model card, las variantes de 7B y 30B-A3B superan a modelos abiertos como DeepSeek-V4-Pro y Kimi K2.6 en modo fast-thinking en tareas de traducción, y el modelo ligero de 1.8B supera globalmente a APIs comerciales como las de Microsoft y Doubao.

La relevancia actual del modelo reside en dos factores: por un lado, la licencia Apache 2.0 permite uso comercial sin restricciones adicionales; por otro, Tencent ha publicado junto al modelo el benchmark IFMTBench para evaluar el seguimiento de instrucciones de traducción, además de una skill de integración (Hy-MT2-Translator Skill) y una colaboración oficial con la tarea de traducción de subtítulos de vídeo de WMT26. Existe una generación posterior, Hy-MT3, que amplía la cobertura a 102 idiomas y que el propio autor recomienda para nuevas integraciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), tag `hy_v3` |
| Parámetros totales | 30.064.725.888 (≈30B) |
| Parámetros activos | ≈3B (denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 (variante oficial Hy-MT2-30B-A3B-FP8); el resto de cuantizaciones no disponibles para esta variante |
| Idiomas soportados | 33: zh, en, fr, pt, es, ja, tr, ru, ar, ko, th, it, de, vi, ms, id, tl, hi, pl, cs, nl, km, my, fa, gu, ur, te, mr, he, bn, ta, uk, bo, kk, mn, ug |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); FP8 en repositorio separado |

## Arquitectura y entrenamiento

Hy-MT2-30B-A3B es un transformer con capas de mezcla de expertos (MoE), identificado en Hugging Face con la arquitectura `hy_v3`. Con 30.064 millones de parámetros totales y aproximadamente 3.000 millones activos por token, el modelo activa solo una fracción de sus expertos en cada paso de decodificación, lo que reduce el coste computacional y la VRAM efectiva respecto a un modelo denso del mismo tamaño. La model card no detalla el número de expertos, la estrategia de enrutamiento ni la proporción de expertos compartidos.

En cuanto a los datos de entrenamiento, la información disponible no especifica el volumen de tokens, la composición del corpus ni si se aplicaron fases de RLHF o DPO. La model card sí describe el modelo como de "pensamiento rápido", pensado para producir la traducción directamente sin cadenas de razonamiento extensas, y menciona que el modelo sigue instrucciones de traducción con prompts en varios idiomas, incluyendo plantillas para traducción por defecto y para glosarios o terminología controlada. Tencent publica además el informe técnico en arXiv (2605.22064) y el benchmark IFMTBench para evaluar el seguimiento de instrucciones de traducción.

## Capacidades

- Traducción automática entre 33 idiomas, incluidos pares de bajos recursos como tibetano (bo), mongol (mn), uigur (ug), jemer (km), birmano (my), guyaratí (gu), urdu (ur), telugu (te), maratí (mr), cingalés y otros.
- Seguimiento de instrucciones de traducción en varios idiomas, con plantillas específicas para prompts en chino e inglés.
- Traducción con terminología controlada: admite prompts que incluyen glosarios o traducciones de referencia para forzar terminología concreta.
- Modo de "pensamiento rápido" orientado a latencia baja, sin cadenas de razonamiento largas.
- Traducción de subtítulos de vídeo, área en la que Tencent colabora oficialmente con la tarea de WMT26.
- Generación de texto en sentido general (pipeline `text-generation`), aunque el modelo está especializado en traducción.
- Integración mediante la skill Hy-MT2-Translator publicada en ClawHub y SkillHub.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni matemáticas avanzadas.

## Casos de uso

- Traducción de documentación técnica y productos: el modelo puede procesar documentación multiidioma con prompts que fijen terminología mediante glosarios, lo que resulta adecuado para mantener consistencia de términos entre versiones y equipos.
- Localización de software y webs: con 33 idiomas cubiertos, incluidos mercados poco atendidos (tailandés, vietnamita, malayo, indonesio, filipino), permite localizar interfaces y contenidos con un único modelo en lugar de encadenar servicios por idioma.
- Subtitulado y traducción de vídeo: la colaboración con WMT26 en la tarea de subtítulos y la orientación a latencia baja hacen del modelo un candidato para pipelines de subtitulado automático, donde el coste por token y el tiempo de respuesta son críticos.
- Atención al cliente multilingüe: el modelo puede traducir conversaciones de soporte en tiempo real entre el idioma del cliente y el del agente; el tamaño MoE con ~3B activos reduce el coste de servir muchas conversaciones concurrentes frente a un modelo denso de 30B.
- Traducción jurídica o administrativa con terminología fija: el soporte de glosarios y traducciones de referencia en el prompt permite forzar terminología legal o institucional, útil en despachos y administraciones que exigen consistencia terminológica.
- Investigación en traducción automática: la publicación de IFMTBench y del informe técnico permite usar el modelo como baseline en experimentos de seguimiento de instrucciones de traducción y en evaluaciones multilingües de bajos recursos.
- Procesamiento de contenido generado por usuarios: moderación y traducción de comentarios, reseñas o mensajes en plataformas con audiencias en múltiples países, aprovechando la licencia Apache 2.0 para uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card indica de forma cualitativa que los modelos de 7B y 30B-A3B superan a DeepSeek-V4-Pro y Kimi K2.6 en modo fast-thinking en tareas de traducción, y que el modelo de 1.8B supera globalmente a APIs comerciales como Microsoft y Doubao, pero no se incluyen cifras concretas (BLEU, COMET, MMLU, etc.) en el material proporcionado. Los resultados completos se remiten al informe técnico en arXiv (2605.22064).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repositorio ocupa 61,1 GB, por lo que se necesitan aproximadamente 60-64 GB de VRAM para cargar los pesos completos, más memoria para el KV cache.
- VRAM estimada en FP8: la variante oficial Hy-MT2-30B-A3B-FP8 reduce el peso a unos 30-32 GB, asequible en una GPU de 40 GB o 48 GB.
- GPU recomendadas: A100 80 GB o H100 para BF16; A100 40 GB, L40S 48 GB o A6000 48 GB para FP8. En GPUs de consumo (RTX 4090 24 GB) no cabe en BF16 ni FP8 sin cuantización adicional.
- Despliegue: transformers (librería declarada), con soporte de endpoints compatible; para producción se recomienda vLLM o TGI por el soporte de MoE y FP8. No se publica variante GGUF para esta talla en la información disponible (solo para 1.8B y 7B), por lo que llama.cpp u Ollama no están confirmados para el 30B-A3B.
- Latencia y throughput: no disponibles en la información proporcionada. Al activar ~3B parámetros por token, el coste por token debería aproximarse al de un modelo denso de 3B, aunque no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Hy-MT2-30B-A3B | 30B (MoE) | ≈3B | no disponible | 33 | Apache 2.0 | Hugging Face, ModelScope, FP8 |
| Hy-MT2-7B | 7B (denso) | 7B | no disponible | 33 | Apache 2.0 | Hugging Face, ModelScope, FP8, GGUF |
| Hy-MT2-1.8B | 1.8B (denso) | 1.8B | no disponible | 33 | Apache 2.0 | Hugging Face, ModelScope, FP8, GGUF, 2-bit y 1.25-bit |
| DeepSeek-V4-Pro | no disponible | no disponible | no disponible | no disponible | no disponible | mencionado como comparación en la model card |
| Kimi K2.6 | no disponible | no disponible | no disponible | no disponible | no disponible | mencionado como comparación en la model card |

La model card sitúa a Hy-MT2-30B-A3B por encima de DeepSeek-V4-Pro y Kimi K2.6 en modo fast-thinking para traducción, pero no se aportan cifras que permitan verificar la comparación. Frente a las otras tallas de la propia familia, el 30B-A3B ofrece mayor capacidad a cambio de más VRAM y de no disponer (según la información disponible) de variantes GGUF de baja cuantización.

## Limitaciones y advertencias

- Es un modelo especializado en traducción; su uso como modelo generalista de razonamiento o código no está documentado y probablemente sea inferior a modelos generales del mismo tamaño.
- Riesgo de alucinación y de deriva terminológica en textos largos o dominios muy técnicos; el uso de glosarios en el prompt mitiga pero no elimina este riesgo.
- No se detalla la longitud de contexto soportada, lo que impide garantizar el rendimiento en documentos muy largos.
- La cobertura de 33 idiomas es amplia, pero la calidad por par de idiomas no se cuantifica en la información disponible; los pares de bajos recursos (bo, ug, mn, km, my) requieren validación propia antes de producción.
- Sesgos conocidos: no documentados en la información disponible; al ser un modelo entrenado por un autor chino, conviene evaluar sesgos culturales y políticos en contenidos sensibles.
- Licencia Apache 2.0: permite uso comercial y modificación sin restricciones adicionales, pero se recomienda revisar las condiciones de los datasets de entrenamiento, no detalladas.
- Existe una generación posterior (Hy-MT3, 102 idiomas) que el propio autor recomienda para nuevas integraciones; Hy-MT2 puede quedar en mantenimiento.
- No hay variante GGUF publicada para el 30B-A3B en la información disponible, lo que limita el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/Hy-MT2-30B-A3B
- Variante FP8: https://huggingface.co/tencent/Hy-MT2-30B-A3B-FP8
- Colección Hy-MT2: https://huggingface.co/collections/tencent/hy-mt2
- Colección Hy-MT3: https://huggingface.co/collections/tencent/hy-mt3
- ModelScope: https://modelscope.cn/collections/Tencent-Hunyuan/Hy-MT2
- GitHub: https://github.com/Tencent-Hunyuan/Hy-MT2
- Informe técnico (arXiv): https://arxiv.org/pdf/2605.22064
- Benchmark IFMTBench: https://huggingface.co/tencent/Hy-MT2-30B-A3B/blob/main/IFMTBench/README.md
- AngelSlim (cuantización): https://github.com/Tencent/AngelSlim/tree/main
- Skill Hy-MT2-Translator en ClawHub: https://clawhub.ai/tencent-adm/hy-mt2-translator-skill
- Skill Hy-MT2-Translator en SkillHub: https://skillhub.cn/skills/hy-mt2-translator
- WMT26 tarea de traducción general: https://www2.statmt.org/wmt26/translation-task.html
- WMT26 tarea de subtítulos de vídeo: https://www2.statmt.org/wmt26/video-subtitle-translation.html
- Plataforma oficial: https://aistudio.tencent.com/modelSquare/home/list
