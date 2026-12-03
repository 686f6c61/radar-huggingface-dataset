# Sakaoto23/Hy-MT2-30B-A3B

## Resumen

Hy-MT2-30B-A3B es un modelo de traducción automática multilingüe desarrollado por Tencent Hunyuan (el repositorio de Hugging Face está bajo la cuenta Sakaoto23, pero la model card lo atribuye a Tencent). Forma parte de la familia Hy-MT2, que incluye tres tamaños (1.8B, 7B y 30B-A3B MoE) y está diseñada para escenarios de traducción del mundo real, incluyendo instrucciones de traducción complejas, terminología específica y dominios especializados.

El modelo emplea una arquitectura Mixture of Experts (MoE) con 30.064.725.888 parámetros totales, de los cuales solo una fracción se activa por token (el sufijo A3B indica aproximadamente 3B de parámetros activos). Soporta traducción entre 33 idiomas y está optimizado para un modo de "pensamiento rápido" (fast-thinking), lo que lo hace adecuado para despliegues de baja latencia. Según la model card, los modelos de 7B y 30B-A3B superan a modelos open source como DeepSeek-V4-Pro y Kimi K2.6 en modo fast-thinking.

La relevancia actual del modelo radica en su especialización: no es un modelo generalista, sino un traductor de alto rendimiento con soporte para instrucciones multilingües, terminología controlada y un benchmark propio (IFMTBench) para evaluar el seguimiento de instrucciones de traducción. Se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Experts (MoE) |
| Parametros totales | 30.064.725.888 |
| Parametros activos | aproximadamente 3B (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (variante oficial Hy-MT2-30B-A3B-FP8); GGUF disponible para la variante de 1.8B, no confirmado para 30B-A3B |
| Idiomas soportados | 33 idiomas: zh, en, fr, pt, es, ja, tr, ru, ar, ko, th, it, de, vi, ms, id, tl, hi, pl, cs, nl, km, my, fa, gu, ur, te, mr, he, bn, ta, uk, bo, kk, mn, ug |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

Hy-MT2-30B-A3B es un modelo MoE (Mixture of Experts) con 30.064 millones de parámetros totales y aproximadamente 3B activos por token. La arquitectura exacta (número de expertos, capas, dimensión oculta, mecanismo de atención) no está detallada en la información proporcionada. El modelo está diseñado específicamente para traducción automática y sigue instrucciones de traducción en múltiples idiomas, incluyendo prompts en chino e inglés con especificación de idioma origen y destino, terminología controlada y formato de salida restringido.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona un informe técnico (arXiv:2605.22064) que contiene los detalles experimentales, pero los datos concretos no están incluidos en la información proporcionada. Una innovación destacable es el modo "fast-thinking", orientado a reducir la latencia en comparación con modelos de razonamiento extendido, y la publicación del benchmark IFMTBench para evaluar el seguimiento de instrucciones de traducción.

## Capacidades

- Traducción automática entre 33 idiomas, incluyendo pares poco comunes como bo (tibetano), ug (uigur), km (jemer), my (birmano) y mn (mongol).
- Seguimiento de instrucciones de traducción en chino e inglés, con especificación de idioma origen y destino mediante nombres completos de idioma.
- Traducción con terminología controlada: permite proporcionar pares de términos de referencia para forzar traducciones específicas.
- Modo de salida restringido: puede configurarse para emitir únicamente el texto traducido sin explicaciones adicionales.
- Modo "fast-thinking" para inferencia de baja latencia.
- Soporte de instrucciones multilingües (la model card indica que sigue instrucciones de traducción en múltiples idiomas).
- No se menciona soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Traducción de documentación técnica multilingüe: el modelo puede traducir manuales y documentación entre los 33 idiomas soportados, con la opción de forzar terminología específica mediante pares de referencia, lo que es útil para mantener coherencia en glosarios técnicos.
- Localización de productos y software: con soporte para idiomas como jemer, birmano, tibetano o uigur, cubre mercados que muchos traductores comerciales no atienden bien, y el modo de salida restringido facilita la integración en pipelines de localización automatizados.
- Traducción de subtítulos y vídeo: la model card menciona la colaboración con WMT26 en la tarea de traducción de subtítulos de vídeo, lo que sugiere que el modelo es adecuado para traducir diálogos con contexto y restricciones de formato.
- Atención al cliente multilingüe: el modelo puede traducir mensajes de usuarios en tiempo real gracias al modo fast-thinking y a su tamaño MoE con solo ~3B de parámetros activos, lo que reduce el coste computacional por token en comparación con un modelo denso de 30B.
- Traducción jurídica o administrativa con terminología controlada: la capacidad de proporcionar pares de términos de referencia permite fijar traducciones de términos legales o institucionales, reduciendo la variabilidad terminológica en documentos oficiales.
- Investigación en traducción automática: la publicación de IFMTBench y del informe técnico permite usar el modelo como baseline o componente en experimentos de seguimiento de instrucciones y evaluación de traducción.
- Procesamiento de contenido generado por usuarios en foros y redes: el modelo puede traducir publicaciones en 33 idiomas, incluyendo idiomas de bajos recursos, para moderación o accesibilidad.

## Benchmarks y rendimiento

La model card indica que los modelos de 7B y 30B-A3B superan a DeepSeek-V4-Pro y Kimi K2.6 en modo fast-thinking, y que el modelo de 1.8B supera a APIs comerciales como Microsoft y Doubao. Sin embargo, no se proporcionan cifras concretas de benchmarks (MMLU, HumanEval, GSM8K, BLEU, COMET, etc.) en la información disponible. Los resultados completos están en el informe técnico (arXiv:2605.22064), pero no se han incluido en los datos proporcionados.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 60 GB solo para pesos (30.064 millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; se recomienda al menos 80 GB.
- VRAM estimada en FP8: aproximadamente 30 GB para pesos, más overhead; cabe en una GPU de 40-48 GB.
- GPU recomendadas: A100 80GB, H100 80GB para FP16; A100 40GB o L40S 48GB para FP8. No se recomienda para GPUs de consumo con menos de 24 GB en precisión completa.
- No cabe en GPUs de consumo (RTX 4090 24GB, RTX 3090 24GB) en FP16 sin cuantización adicional; requeriría cuantización a 4 bits o inferior, no confirmada oficialmente para esta variante.
- Opciones de despliegue: transformers (librería indicada en la model card), vLLM y TGI previsiblemente compatibles al ser un modelo transformers, aunque no se confirma explícitamente; la variante FP8 oficial facilita el despliegue con menor huella de memoria. No se menciona soporte GGUF ni Ollama para la variante de 30B-A3B.
- Latencia y throughput: no disponibles. El modo fast-thinking y los ~3B de parámetros activos sugieren una latencia menor que un modelo denso de 30B, pero no se proporcionan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Hy-MT2-30B-A3B | 30B totales, ~3B activos (MoE) | no disponible | 33 | Apache 2.0 | Especializado en traducción, modo fast-thinking |
| Hy-MT2-7B | 7B | no disponible | 33 | Apache 2.0 | Misma familia, menor tamaño, supera a DeepSeek-V4-Pro y Kimi K2.6 según la model card |
| Hy-MT2-1.8B | 1.8B | no disponible | 33 | Apache 2.0 | Variante ligera con cuantización extrema 1.25-bit (440 MB), supera a APIs de Microsoft y Doubao según la model card |
| DeepSeek-V4-Pro | no disponible | no disponible | no disponible | no disponible | Mencionado como referencia comparativa en la model card |
| Kimi K2.6 | no disponible | no disponible | no disponible | no disponible | Mencionado como referencia comparativa en la model card |

No se dispone de datos numéricos de rendimiento para establecer una comparación cuantitativa con alternativas. La comparación se limita a las afirmaciones cualitativas de la model card.

## Limitaciones y advertencias

- El repositorio de Hugging Face está bajo la cuenta Sakaoto23, no bajo la cuenta oficial de Tencent; esto puede afectar a la trazabilidad y a la confianza en la procedencia de los pesos. La model card hace referencia a enlaces oficiales de Tencent, pero conviene verificar la integridad de los pesos.
- No se dispone de información sobre sesgos conocidos, tasas de alucinación ni evaluación de calidad por idioma; los 33 idiomas soportados pueden tener rendimientos muy dispares, especialmente los de bajos recursos (bo, ug, km, my).
- La longitud de contexto no está especificada, lo que impide evaluar su idoneidad para documentos largos o conversaciones multi-turno extensas.
- El modelo está especializado en traducción; no se debe esperar un rendimiento generalista en tareas de razonamiento, código o matemáticas.
- Aunque la licencia es Apache 2.0, conviene revisar el informe técnico y los términos de uso de Tencent por si existen restricciones adicionales no reflejadas en la etiqueta de licencia.
- El modelo tiene solo 35 descargas y 0 likes en el momento de la ficha, lo que indica una adopción muy baja y poca validación comunitaria.
- No se confirma soporte de tool calling, agentes ni integración con frameworks de orquestación; su uso en producción debe validarse empíricamente.
- La fecha de creación del repositorio (2026-11-29) es posterior a la fecha de la noticia de la model card (2026-05-21), lo que puede indicar una re-subida o un desfase en los metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/Sakaoto23/Hy-MT2-30B-A3B
- Model card oficial (referenciada): https://huggingface.co/tencent/Hy-MT2-30B-A3B
- Colección Hy-MT2 en Hugging Face: https://huggingface.co/collections/tencent/hy-mt2
- ModelScope: https://modelscope.cn/collections/Tencent-Hunyuan/Hy-MT2
- Informe técnico (arXiv): https://arxiv.org/pdf/2605.22064
- GitHub: https://github.com/Tencent-Hunyuan/Hy-MT2
- AngelSlim (cuantización): https://github.com/Tencent/AngelSlim/tree/main
- Sitio oficial: https://aistudio.tencent.com/modelSquare/home/list
- Benchmark IFMTBench: https://huggingface.co/Sakaoto23/Hy-MT2-30B-A3B/blob/main/IFMTBench/README.md (referenciado en la model card)
- Hy-MT2-Translator Skill en ClawHub: https://clawhub.ai/tencent-adm/hy-mt2-translator-skill
- Hy-MT2-Translator Skill en SkillHub: https://skillhub.cn/skills/hy-mt2-translator
- WMT26 Video Subtitle Translation Task: https://www2.statmt.org/wmt26/video-subtitle-translation.html
- WMT26 General Machine Translation Task: https://www2.statmt.org/wmt26/translation-task.html
