# tencent/Hy-MT3-30B-A3B-FP8

## Resumen

Hy-MT3-30B-A3B-FP8 es la variante cuantizada en FP8 del modelo de traducción multilingüe Hy-MT3-30B-A3B, desarrollado por Tencent Hunyuan. Forma parte de la tercera generación de la familia Hy-MT de traducción automática, que incluye tres tamaños (1.8B, 7B y 30B-A3B) y amplía la cobertura lingüística de 38 idiomas en Hy-MT2 a 102 idiomas. El modelo emplea una arquitectura de mezcla de expertos (MoE) con 30.064 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, lo que le permite mantener un coste de inferencia reducido.

La relevancia del modelo radica en su enfoque específico hacia la traducción de calidad industrial: según la model card, reduce un 43% los errores de mistraducción, un 74% las omisiones o adiciones y un 40% los errores de seguimiento de instrucciones respecto a Hy-MT2 en datos de escenarios reales. Además, está optimizado para dos escenarios industriales concretos: localización de videojuegos e traducción de imágenes en cascada con OCR.

Esta versión FP8 mantiene la licencia Apache 2.0 del modelo base y está pensada para despliegues con menor huella de memoria, aunque no se especifican en la información disponible los detalles exactos del proceso de cuantización ni las pérdidas de calidad asociadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia Hy-MT3 (tag `hy_v3`) |
| Parámetros totales | 30.064.725.984 |
| Parámetros activos | Aproximadamente 3B (según denominación 30B-A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP8 (esta variante); el modelo base admite otras cuantizaciones no especificadas |
| Idiomas soportados | 102 idiomas (según la model card de la familia Hy-MT3) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (FP8) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) con 30.064 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional de inferencia en comparación con modelos densos de tamaño equivalente. La model card indica que Hy-MT3-30B-A3B supera a modelos que consumen más de 30 veces su cómputo de inferencia en modo no-thinking, lo que sugiere un diseño eficiente orientado a traducción.

En cuanto al entrenamiento, la información disponible no detalla el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La model card sí menciona que el modelo se construyó con datos de alta calidad del dominio de videojuegos y un sistema de evaluación profesional del equipo de Honor of Kings, y que incorpora mejoras en comprensión de contexto y corrección de errores para tolerar fallos de OCR en traducción de imágenes. También se publica junto al modelo la suite de evaluación automática TransRubric, basada en rúbricas.

## Capacidades

- Traducción automática multilingüe en 102 idiomas, con especial énfasis en pares de baja recursos y mandarín frente a lenguas minoritarias.
- Seguimiento de instrucciones de traducción (restricciones de estilo, terminología, formato), con una reducción del 40% de errores de instruction-following respecto a Hy-MT2.
- Localización de videojuegos: control de tasa de fuera de objetivo, errores de marcadores, errores de texto enriquecido y errores de terminología.
- Traducción de imágenes en cascada con OCR, con tolerancia a errores de OCR y mejor comprensión de contexto.
- Modo thinking y modo no-thinking (la model card distingue ambos; el modelo destaca en modo no-thinking).
- Integración con la herramienta de código abierto TiMiHOKGameTranslator para pipelines de desarrollo de videojuegos.
- No se especifica en la información disponible soporte explícito de tool calling, function calling ni capacidades de agente multi-paso.

## Casos de uso

- Localización de videojuegos: el modelo puede integrarse en el pipeline de desarrollo mediante TiMiHOKGameTranslator para traducir diálogos, textos de interfaz y terminología específica del dominio, con control de errores de marcadores y texto enriquecido, lo que lo hace adecuado para equipos que necesitan consistencia terminológica.
- Traducción de documentación técnica multilingüe: con cobertura de 102 idiomas y seguimiento de instrucciones, puede traducir manuales y documentación respetando glosarios y restricciones de formato definidas por el usuario.
- Traducción de imágenes y capturas de pantalla: su tolerancia a errores de OCR lo hace adecuado para pipelines de traducción de imágenes en cascada, como la localización de capturas de interfaz o material promocional.
- Atención al cliente multilingüe: puede traducir conversaciones multi-turno entre agentes y clientes en 102 idiomas, aunque la longitud de contexto no está especificada en la información disponible.
- Traducción de contenido editorial y marketing: el modelo permite aplicar restricciones de estilo y terminología, útil para adaptar campañas a múltiples mercados manteniendo la voz de marca.
- Evaluación automática de traducciones: combinado con TransRubric, puede emplearse en flujos de control de calidad para puntuar traducciones de forma automática y estable.
- Investigación en traducción automática: al ser Apache 2.0 y estar disponible en FP8, sirve como base para experimentación académica en modelos MoE de traducción.

## Benchmarks y rendimiento

La model card incluye gráficos de resultados (main_result.png y efficiency.png) pero no presenta una tabla numérica con valores concretos de benchmarks como MMLU, HumanEval o GSM8K en el texto proporcionado. Se indica cualitativamente que Hy-MT3-30B-A3B logra el mejor rendimiento global entre los modelos evaluados en modo no-thinking, incluyendo Qwen3.8-Max, Kimi-K3.1-Pro y DeepSeek-V4.1-Flash, y que se aproxima a modelos cerrados con thinking como GPT-6.1-Sol y Gemini-4-Argon. También se afirma que Hy-MT3-1.8B supera a APIs comerciales como iFlytek Translator, Microsoft Translator y Qwen-MT-Flash en traducción general, y que Hy-MT3-30B-A3B iguala o supera a Gemini 3.1 Pro en métricas de localización de videojuegos.

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de una variante FP8 con 30.064 millones de parámetros, los pesos ocupan aproximadamente 30 GB, por lo que se necesitan al menos 32 GB de VRAM solo para los pesos, más memoria para el contexto y el runtime.
- GPU recomendadas: no se especifican en la información disponible. Por el tamaño en FP8, serían necesarias GPU con 40-80 GB de VRAM (A100 40/80 GB, H100, L40S) para un despliegue cómodo.
- GPU de consumo: no cabe en GPUs de consumo típicas de 24 GB (RTX 4090) sin cuantizaciones adicionales más agresivas, que no se documentan en esta variante.
- Opciones de despliegue: no se especifican en la información disponible (vLLM, TGI, llama.cpp, Ollama, etc.).
- Latencia y throughput: no se proporcionan datos concretos; la model card solo indica que el modelo supera a alternativas que consumen más de 30 veces su cómputo de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hy-MT3-30B-A3B-FP8 | 30B totales / ~3B activos | No disponible | Apache 2.0 | Hugging Face, ModelScope | Especializado en traducción, 102 idiomas |
| Hy-MT3-1.8B | 1.8B | No disponible | Apache 2.0 | Hugging Face, ModelScope | Versión ligera de la misma familia |
| Hy-MT3-7B | 7B | No disponible | Apache 2.0 | Hugging Face, ModelScope | Versión intermedia de la misma familia |
| Hy-MT2-30B-A3B | 30B totales / ~3B activos | No disponible | Apache 2.0 | Hugging Face, ModelScope | Generación anterior, 38 idiomas |

No se dispone de datos numéricos de rendimiento comparativo en la información proporcionada para establecer una comparación cuantitativa con modelos de otras familias.

## Limitaciones y advertencias

- La información disponible no detalla sesgos conocidos del modelo; al ser un modelo de traducción entrenado por un desarrollador chino, puede presentar sesgos culturales o lingüísticos en determinados pares de idiomas.
- Riesgo de alucinación y de mistraducción inherente a los modelos generativos; la model card reporta reducciones de errores respecto a Hy-MT2, pero no elimina el riesgo.
- La longitud de contexto no está especificada, lo que limita la planificación de despliegues con documentos largos.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de uso comercial de los datos de entrenamiento y de las herramientas asociadas (TiMiHOKGameTranslator, TransRubric).
- Esta variante FP8 puede presentar pérdidas de calidad respecto al modelo base en FP16/BF16; no se documentan en la información disponible las métricas de degradación.
- No se especifican requisitos de hardware ni frameworks de despliegue soportados, lo que exige validación propia antes de producción.
- El modelo está especializado en traducción; no se documentan capacidades generales de razonamiento, código o matemáticas.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/Hy-MT3-30B-A3B-FP8
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Colección Hy-MT3 en Hugging Face: https://huggingface.co/collections/tencent/hy-mt3
- Colección Hy-MT3 en ModelScope: https://modelscope.cn/collections/Tencent-Hunyuan/Hy-MT3
- Informe técnico (arXiv): https://arxiv.org/pdf/2611.27673
- GitHub del proyecto: https://github.com/Tencent-Hunyuan/Hy-MT3
- TransRubric: https://github.com/Tencent-Hunyuan/Hy-MT3/blob/main/TransRubric/README.md
- TiMiHOKGameTranslator: https://github.com/Tencent/TiMiHOKGameTranslator
- Sitio oficial de traducción: https://aistudio.tencent.ai/chat/HunyuanDefault?from=modelSquare&modelId=hunyuan-translation-pro-chat-g
- Extensión Chrome: https://chromewebstore.google.com/detail/tencent-hy-translate-a-pe/plkeongecagdacbbldjkoaijdogfkhof?hl=en
- Extensión Edge: https://microsoftedge.microsoft.com/addons/detail/npohaablejgdcokflkffadojdconaacm
- App Android: https://a.app.qq.com/o/simple.jsp?pkgname=com.tencent.hunyuan.translate
- App iOS: https://apps.apple.com/cn/app/%E8%85%BE%E8%AE%AFhy%E7%BF%BB%E8%AF%91/id6768870541
