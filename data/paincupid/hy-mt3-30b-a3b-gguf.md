# paincupid/Hy-MT3-30B-A3B-GGUF

## Resumen

Hy-MT3-30B-A3B es la tercera generación de la familia de modelos de traducción multilingüe Hy de Tencent, publicada junto a las variantes Hy-MT3-1.8B y Hy-MT3-7B. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 30.064.725.888 parámetros totales y aproximadamente 3B parámetros activos por token, diseñado específicamente para traducción automática de alta calidad en 102 idiomas, frente a los 38 de la generación anterior (Hy-MT2). El repositorio aquí descrito es una cuantización GGUF del modelo base original `tencent/Hy-MT3-30B-A3B`, publicada por el usuario `paincupid` bajo licencia Apache 2.0.

El modelo aborda dos problemas principales: la traducción general de alta fidelidad y la localización industrial. Según la model card, en datos de escenarios reales reduce un 43% la proporción de muestras con errores de traducción, un 74% las omisiones o adiciones y un 40% los errores de seguimiento de instrucciones respecto a Hy-MT2. Además, con solo 3B parámetros activos, el modelo afirma obtener el mejor rendimiento global en modo no-thinking entre todos los modelos evaluados, incluyendo modelos propietarios de gran tamaño, y acercarse a los modelos de razonamiento cerrados más potentes.

La relevancia actual del modelo reside en su eficiencia computacional: al activar solo una fracción de sus parámetros, ofrece calidad de traducción comparable a modelos mucho mayores con un coste de inferencia muy inferior. La versión GGUF facilita su despliegue en entornos con recursos limitados, incluyendo GPUs de consumo, mediante herramientas como llama.cpp u Ollama.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer (detalles internos no disponibles) |
| Parámetros totales | 30.064.725.888 |
| Parámetros activos | ~3B |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (variantes específicas no disponibles; el repo incluye ficheros con imatrix) |
| Idiomas soportados | 102 idiomas (según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantización); safetensors en el modelo base |

## Arquitectura y entrenamiento

Hy-MT3-30B-A3B emplea una arquitectura Mixture of Experts con 30B parámetros totales y aproximadamente 3B activos por token, lo que permite un equilibrio entre capacidad y eficiencia computacional. La model card no detalla la composición exacta del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de RLHF o DPO. Sin embargo, se menciona que el modelo ha sido optimizado con datos de alta calidad del dominio de videojuegos, desarrollados junto al equipo de Honor of Kings, y que incorpora mejoras en comprensión de contexto y corrección de errores para tolerar fallos de OCR en pipelines de traducción de imágenes.

Entre las innovaciones destacables, el modelo soporta un modo de razonamiento (thinking mode) opcional, aunque los resultados principales reportados corresponden al modo no-thinking. La familia Hy-MT3 también incluye TransRubric, un sistema de evaluación automática basado en rúbricas que, según la model card, supera a otros esquemas de evaluación en el conjunto de test de la tarea de métricas de WMT26 y es más estable que la evaluación humana. No se dispone de información sobre técnicas como decodificación especulativa o atención lineal en la información proporcionada.

## Capacidades

- Traducción multilingüe de alta calidad en 102 idiomas, con especial énfasis en idiomas de bajos recursos y traducción mandarín-minorías.
- Traducción con seguimiento de instrucciones (instruction-following), optimizada para respetar restricciones del usuario como terminología, formato o estilo.
- Localización de videojuegos: manejo de marcadores de posición (placeholders), texto enriquecido y terminología específica del dominio.
- Traducción de imágenes en pipelines OCR: tolerancia a errores de OCR y corrección contextual.
- Modo de razonamiento (thinking mode) opcional, con etiquetas think, que permite un procesamiento más profundo a costa de mayor cómputo.
- Capacidad conversacional (tag `conversational`), lo que sugiere soporte para interacción multi-turno.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su integración en infraestructuras de inferencia estándar.
- No se dispone de información sobre soporte de tool calling, function calling o capacidades de agente en la documentación proporcionada.

## Casos de uso

- Traducción automática de documentación técnica y artículos: el modelo puede traducir grandes volúmenes de texto entre los 102 idiomas soportados, manteniendo terminología consistente gracias a su capacidad de seguimiento de instrucciones y su entrenamiento en dominios técnicos.
- Localización de videojuegos: integrado en el toolchain TiMiHOKGameTranslator, el modelo gestiona placeholders, texto enriquecido y terminología específica del juego, reduciendo errores en la localización de diálogos, menús y elementos de interfaz.
- Traducción de imágenes en aplicaciones de OCR: al tolerar errores de OCR y corregir el contexto, el modelo es adecuado para traducir capturas de pantalla, documentos escaneados o señales en tiempo real, integrándose en pipelines de visión por computador.
- Atención al cliente multilingüe: con capacidad conversacional y 102 idiomas, el modelo puede gestionar conversaciones de soporte en múltiples idiomas, respetando restricciones de tono y terminología definidas por la empresa.
- Traducción de contenido web y marketing: el modelo puede adaptar mensajes publicitarios y contenido web a diferentes mercados, respetando restricciones de estilo y formato gracias a su instruction-following optimizado.
- Investigación en traducción automática: la disponibilidad de pesos GGUF y del sistema de evaluación TransRubric permite a investigadores reproducir resultados, comparar cuantizaciones y evaluar el rendimiento en entornos con recursos limitados.
- Generación de subtítulos y doblaje: el modelo puede traducir guiones y subtítulos con coherencia contextual, manteniendo consistencia terminológica a lo largo de series o películas.

## Benchmarks y rendimiento

La model card incluye una figura de resultados principales y otra de eficiencia, pero no proporciona una tabla con valores numéricos concretos de benchmarks como MMLU, HumanEval o GSM8K. Se mencionan las siguientes afirmaciones cualitativas:

- Hy-MT3-30B-A3B logra el mejor rendimiento global en modo no-thinking entre todos los modelos evaluados, incluyendo Qwen3.8-Max, Kimi-K3.1-Pro y DeepSeek-V4.1-Flash.
- Se aproxima a modelos cerrados de razonamiento como GPT-6.1-Sol y Gemini-4-Argon, superando a modelos que consumen más de 30 veces su cómputo de inferencia.
- En localización de videojuegos, iguala o supera a Gemini 3.1 Pro en todas las métricas principales (tasa de fuera de objetivo, errores de placeholder, errores de texto enriquecido y errores de terminología).
- En traducción de imágenes, obtiene el mejor resultado entre modelos de tamaño comparable en VISTA-Bench.
- Hy-MT3-1.8B supera a APIs comerciales como iFlytek Translator, Microsoft Translator y Qwen-MT-Flash en traducción general.

No se han publicado resultados numéricos detallados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo MoE de 30B parámetros totales, los requisitos dependen de la cuantización. En GGUF Q4, el modelo puede ocupar aproximadamente 18-20 GB, lo que permite su ejecución en GPUs de consumo de gama alta como la RTX 4090 (24 GB). En cuantizaciones más bajas (Q3, Q2), podría caber en GPUs de 12-16 GB, aunque con pérdida de calidad.
- GPU recomendadas: para cuantizaciones altas (Q8, FP16), se requieren GPUs profesionales como A100 (40/80 GB) o H100 (80 GB). Para cuantizaciones Q4/Q5, una RTX 4090 o RTX 3090 (24 GB) es suficiente. Para cuantizaciones más agresivas, GPUs de 16 GB como la RTX 4080 o 4070 Ti Super podrían ser viables.
- Cabe en GPU de consumo: sí, en cuantizaciones Q4 o inferiores, en GPUs con 16-24 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, y potencialmente vLLM o TGI si se convierte a formatos compatibles. El tag `endpoints_compatible` sugiere compatibilidad con APIs de inferencia estándar.
- Latencia y throughput estimados: no disponibles. Al ser un modelo MoE con solo 3B parámetros activos, se espera una latencia significativamente menor que un modelo denso de 30B, pero no se proporcionan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|---|
| Hy-MT3-30B-A3B | 30B | ~3B | no disponible | 102 | Apache 2.0 | GGUF, safetensors |
| Hy-MT3-7B | 7B | 7B (denso) | no disponible | 102 | Apache 2.0 | no disponible |
| Hy-MT3-1.8B | 1.8B | 1.8B (denso) | no disponible | 102 | Apache 2.0 | no disponible |
| Qwen-MT-Flash | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Gemini 3.1 Pro | no disponible | no disponible | no disponible | no disponible | propietaria | API |

La comparativa se limita a la información disponible. No se dispone de datos de rendimiento numérico para establecer comparaciones cuantitativas con alternativas como Qwen-MT-Flash o Gemini 3.1 Pro.

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de información específica sobre sesgos en la model card. Como modelo entrenado con datos web y de dominio de videojuegos, puede heredar sesgos presentes en esos datos.
- Riesgo de alucinación: aunque el modelo está optimizado para traducción, podría generar traducciones inventadas o inexactas en contextos ambiguos o idiomas de muy bajos recursos.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada. Aunque soporta 102 idiomas, la calidad puede variar significativamente entre pares de idiomas, especialmente en idiomas de bajos recursos.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, modificación y distribución, siempre que se incluya el aviso de licencia y la atribución correspondiente. No se especifican restricciones adicionales.
- Caveats para producción: al ser una cuantización GGUF no oficial (publicada por un tercero, `paincupid`), la calidad puede diferir de la del modelo base original. Se recomienda validar el rendimiento en el dominio específico antes de desplegarlo en producción. La fecha de creación del repositorio (2026-11-30) y el bajo número de descargas (79) sugieren que la cuantización es reciente y no ha sido ampliamente validada por la comunidad.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/paincupid/Hy-MT3-30B-A3B-GGUF
- Modelo base original: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Colección Hy-MT3 en Hugging Face: https://huggingface.co/collections/tencent/hy-mt3
- Colección Hy-MT3 en ModelScope: https://modelscope.cn/collections/Tencent-Hunyuan/Hy-MT3
- Informe técnico (arXiv): https://arxiv.org/pdf/2611.27673
- Repositorio GitHub: https://github.com/Tencent-Hunyuan/Hy-MT3
- TransRubric (evaluación automática): https://github.com/Tencent-Hunyuan/Hy-MT3/blob/main/TransRubric/README.md
- Toolchain de traducción de videojuegos TiMiHOKGameTranslator: https://github.com/Tencent/TiMiHOKGameTranslator
- Extensión de navegador Tencent Hy Translate (Chrome): https://chromewebstore.google.com/detail/tencent-hy-translate-a-pe/plkeongecagdacbbldjkoaijdogfkhof
- Extensión de navegador Tencent Hy Translate (Edge): https://microsoftedge.microsoft.com/addons/detail/npohaablejgdcokflkffadojdconaacm
- Aplicación Android: https://a.app.qq.com/o/simple.jsp?pkgname=com.tencent.hunyuan.translate
- Aplicación iOS: https://apps.apple.com/cn/app/%E8%85%BE%E8%AE%AFhy%E7%BF%BB%E8%AF%91/id6768870541
- Sitio web oficial: https://aistudio.tencent.ai/chat/HunyuanDefault?from=modelSquare&modelId=hunyuan-translation-pro-chat-g
