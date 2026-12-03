# tencent/Hy-MT2-1.8B-GGUF

## Resumen

Hy-MT2-1.8B-GGUF es la versión cuantizada en formato GGUF del modelo de traducción automática Hy-MT2-1.8B, desarrollado por Tencent como parte de la familia Hy-MT2 de modelos de traducción multilingüe "fast-thinking". Esta familia incluye tres tamaños (1.8B, 7B y 30B-A3B MoE) y está diseñada para escenarios de traducción del mundo real, incluyendo dominios específicos y seguimiento de instrucciones de traducción. El modelo base cuenta con 1.791.080.448 parámetros y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial.

La relevancia de esta variante GGUF radica en que permite desplegar el modelo en llama.cpp y entornos de inferencia local, incluyendo dispositivos con recursos limitados. Tencent ha publicado variantes de cuantización extrema (2-bit y 1.25-bit) mediante AngelSlim que reducen el almacenamiento del modelo 1.8B a solo 440 MB y mejoran la velocidad de inferencia 1.5x, lo que habilita su uso on-device. El modelo soporta traducción entre 33 idiomas y sigue instrucciones de traducción en múltiples lenguas.

Con 432.311 descargas y 265 likes en Hugging Face, esta variante GGUF es una de las distribuciones más populares de la familia. Tencent ya ha publicado una generación posterior, Hy-MT3, que amplía el soporte a 102 idiomas, por lo que Hy-MT2 debe considerarse la generación anterior, aún mantenida y ampliamente desplegada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de traducción tipo transformer, detalles no especificados en la información proporcionada) |
| Parámetros totales | 1.791.080.448 |
| Parámetros activos | no aplica (no es MoE; la variante MoE es Hy-MT2-30B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (esta variante); el autor publica además FP8, 2-bit GGUF y 1.25-bit GGUF |
| Idiomas soportados | 33 idiomas (según la model card de la familia Hy-MT2) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base en safetensors) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base (tipo de transformer, mecanismos de atención, composición del dataset de entrenamiento ni número de tokens). La model card describe Hy-MT2 como una familia de modelos de traducción "fast-thinking" orientados a escenarios reales complejos, con soporte para 33 idiomas y seguimiento de instrucciones de traducción en múltiples lenguas. El informe técnico está disponible en arXiv (2605.22064), pero sus contenidos no se incluyen en los datos proporcionados.

La innovación técnica destacable documentada es la cuantización extrema AngelSlim 1.25-bit, que reduce el requisito de almacenamiento del modelo 1.8B a 440 MB y mejora la velocidad de inferencia 1.5x para despliegue on-device. Esta variante GGUF está pensada para llama.cpp. No se especifica si el entrenamiento incluyó RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Traducción automática entre 33 idiomas.
- Seguimiento de instrucciones de traducción en múltiples idiomas (prompts en chino e inglés documentados).
- Traducción con terminología personalizada: permite proporcionar pares de referencia término-traducción antes del texto a traducir.
- Traducción por defecto con instrucción de salida limpia (solo el resultado, sin explicaciones adicionales).
- Modo "fast-thinking" orientado a baja latencia.
- Capacidad conversacional (etiqueta `conversational` en Hugging Face).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Traducción de documentación técnica: el modelo acepta instrucciones con terminología específica, lo que permite fijar glosarios de términos técnicos y obtener traducciones consistentes en manuales y APIs.
- Localización de productos multilingüe: con soporte para 33 idiomas, se puede integrar en pipelines de localización para generar versiones en múltiples mercados desde un único texto fuente.
- Traducción on-device: la variante 1.25-bit GGUF (440 MB) permite desplegar traducción en dispositivos con almacenamiento y cómputo limitados, sin conexión a la nube.
- Procesamiento por lotes en servidores modestos: el tamaño de 1.8B y el formato GGUF permiten ejecutar traducción masiva en CPU o GPU de gama media mediante llama.cpp.
- Atención al cliente multilingüe: el modelo puede traducir mensajes entrantes y salientes en conversaciones multi-turno, aprovechando su naturaleza conversacional.
- Traducción de subtítulos y contenido audiovisual: Tencent promociona la familia Hy-MT en el contexto de la tarea de traducción de subtítulos de vídeo de WMT26, lo que sugiere idoneidad para este tipo de contenido.
- Integración en herramientas de desarrollo: el "Hy-MT2-Translator Skill" publicado por Tencent facilita integrar la serie Hy-MT2 en flujos de trabajo de traducción.

## Benchmarks y rendimiento

La model card indica que el modelo 1.8B supera en evaluación global a APIs comerciales mainstream como las de Microsoft y Doubao, y que los modelos 7B y 30B-A3B superan a DeepSeek-V4-Pro y Kimi K2.6 en modo fast-thinking. Sin embargo, los datos numéricos concretos de benchmarks (MMLU, HumanEval, GSM8K, BLEU, COMET, etc.) no se incluyen en la información proporcionada; solo se referencia la figura `main_result.png` y el informe en arXiv.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Para un modelo de 1.8B en GGUF, las variantes de 4-bit suelen ocupar aproximadamente 1-1.5 GB, pero este dato no se confirma en la información proporcionada.
- Variante 1.25-bit: 440 MB de almacenamiento según la model card, lo que permite despliegue en dispositivos muy limitados.
- GPU recomendadas: no especificadas en la información disponible.
- Compatibilidad con GPU de consumo: probable dada la cuantización GGUF y el tamaño reducido, pero no confirmada con datos concretos.
- Opciones de despliegue: llama.cpp (formato GGUF); el autor menciona también FP8 para otras variantes. No se documentan vLLM, TGI ni Ollama en la información proporcionada.
- Latencia y throughput: la model card indica una mejora de 1.5x en velocidad de inferencia para la variante 1.25-bit respecto a la versión sin cuantización extrema; no se aportan cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Hy-MT2-1.8B-GGUF | 1.791.080.448 | 33 | GGUF | Apache 2.0 | Variante cuantizada para llama.cpp |
| Hy-MT2-7B | no disponible | 33 | safetensors/FP8/GGUF | Apache 2.0 | Mayor tamaño, supera a DeepSeek-V4-Pro y Kimi K2.6 según el autor |
| Hy-MT2-30B-A3B | 30B totales (3B activos, MoE) | 33 | safetensors/FP8 | Apache 2.0 | Variante MoE de la misma familia |
| Hy-MT3 | no disponible | 102 | no disponible | no disponible | Generación posterior recomendada por el autor |

No se dispone de datos de benchmarks comparativos numéricos en la información proporcionada para establecer una comparación cuantitativa con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Modelo especializado en traducción: no está diseñado como modelo de propósito general; su uso para otras tareas no está documentado.
- Generación anterior: el autor recomienda migrar a Hy-MT3 (102 idiomas); Hy-MT2 queda como generación previa.
- Idiomas: 33 idiomas soportados; el rendimiento por par de idiomas no se detalla en la información disponible.
- Longitud de contexto: no disponible, lo que impide evaluar su idoneidad para documentos largos.
- Riesgo de alucinación: no cuantificado en la información proporcionada.
- Sesgos: no documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia y las atribuciones correspondientes.
- Formato GGUF: las herramientas de inferencia deben soportar el formato; no se garantiza compatibilidad con todos los runners.
- Cuantizaciones extremas (1.25-bit, 2-bit): pueden degradar la calidad de traducción; la model card no aporta métricas de degradación por nivel de cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/Hy-MT2-1.8B-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT2-1.8B
- Variante FP8: https://huggingface.co/tencent/Hy-MT2-1.8B-FP8
- Variante 2-bit GGUF: https://huggingface.co/tencent/Hy-MT2-1.8B-2bit-GGUF
- Variante 1.25-bit GGUF: https://huggingface.co/tencent/Hy-MT2-1.8B-1.25bit-GGUF
- Colección Hy-MT2: https://huggingface.co/collections/tencent/hy-mt2
- Colección Hy-MT3: https://huggingface.co/collections/tencent/hy-mt3
- Colección en ModelScope: https://modelscope.cn/collections/Tencent-Hunyuan/Hy-MT2
- Informe técnico (arXiv): https://arxiv.org/pdf/2605.22064
- GitHub: https://github.com/Tencent-Hunyuan/Hy-MT2
- AngelSlim (cuantización): https://github.com/Tencent/AngelSlim/tree/main
- Web oficial: https://aistudio.tencent.com/llm/en?tabIndex=0
- Hy-MT2-Translator Skill (ClawHub): https://clawhub.ai/tencent-adm/hy-mt2-translator-skill
- Hy-MT2-Translator Skill (SkillHub): https://skillhub.cn/skills/hy-mt2-translator
- WMT26 tarea de traducción general: https://www2.statmt.org/wmt26/translation-task.html
- WMT26 tarea de subtítulos de vídeo: https://www2.statmt.org/wmt26/video-subtitle-translation.html
