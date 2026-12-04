# tencent/Hy-MT3-7B-FP8

## Resumen

Hy-MT3-7B-FP8 es la variante cuantizada en FP8 del modelo de traducción multilingüe Hy-MT3-7B, desarrollado por Tencent dentro de su familia Hy (Hunyuan). Forma parte de la tercera generación de modelos de traducción de Tencent, que incluye tres tamaños (1.8B, 7B y 30B-A3B con arquitectura MoE) y amplía la cobertura lingüística de 38 a 102 idiomas respecto a Hy-MT2. El modelo resuelve el problema de la traducción automática de alta calidad con fidelidad a restricciones del usuario, y su variante FP8 reduce el peso del repositorio a 8 GB para facilitar el despliegue en hardware con menor VRAM.

La arquitectura declarada por el autor es `hunyuan_v1_dense`, un transformer denso de 7.504.568.320 parámetros (aproximadamente 7,5B). Frente a Hy-MT2, Tencent reporta reducciones del 43% en muestras con mistraducciones, del 74% en omisiones o adiciones y del 40% en errores de seguimiento de instrucciones sobre datos de escenarios reales. El modelo está optimizado especialmente para dos escenarios industriales: localización de videojuegos e traducción de imágenes en cascada con OCR.

La relevancia actual del modelo radica en su licencia Apache 2.0, que permite uso comercial sin restricciones, y en su enfoque en la fidelidad a instrucciones de traducción (terminología, placeholders, formato enriquecido), aspectos críticos en pipelines de producción. La versión FP8 mantiene la licencia permisiva y el pipeline de traducción, lo que la hace atractiva para despliegues con requisitos de memoria ajustados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hunyuan_v1_dense (transformer denso) |
| Parametros totales | 7.504.568.320 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (compressed-tensors) |
| Idiomas soportados | 102 idiomas (familia Hy-MT3) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, FP8) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer densa identificada como `hunyuan_v1_dense`, con 7.504.568.320 parámetros totales. La variante FP8 utiliza el formato `compressed-tensors` para almacenar los pesos cuantizados a 8 bits en coma flotante, lo que reduce el tamaño del repositorio a 8 GB frente a los aproximadamente 15 GB que ocuparía la versión en BF16. El modelo base es `tencent/Hy-MT3-7B`.

Según la model card, el entrenamiento de la familia Hy-MT3 incorpora datos de alta calidad del dominio de videojuegos (desarrollados con el equipo de Honor of Kings) y un sistema de evaluación profesional. También se optimiza para tolerar errores de OCR en traducción de imágenes en cascada. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. El informe técnico está disponible en el arXiv con identificador 2611.27673.

Como innovación destacable, Tencent publica junto al modelo la suite de evaluación automática TransRubric, basada en rúbricas, que según el autor supera a otros esquemas de evaluación en el test set de la tarea de métricas de WMT26 y es más estable que la evaluación humana, con mayor precisión por pares que la mayoría de anotadores profesionales.

## Capacidades

- Traducción automática multilingüe entre 102 idiomas, con especial énfasis en fidelidad a restricciones del usuario (terminología, formato, placeholders).
- Seguimiento de instrucciones de traducción (IFMTBench), con una reducción del 40% en errores respecto a Hy-MT2.
- Localización de videojuegos: métricas de tasa de fuera de objetivo, errores de placeholder, errores de texto enriquecido y errores de terminología.
- Traducción de imágenes en cascada con OCR, tolerando errores de OCR y mejorando la comprensión de contexto.
- Modo thinking (etiquetas think) disponible en la familia, aunque las evaluaciones principales se ejecutan en modo no-thinking.
- Integración en pipelines de desarrollo de videojuegos mediante la herramienta open source TiMiHOKGameTranslator.
- Soporte de despliegue mediante formato compressed-tensors FP8.
- No se dispone de información sobre soporte de tool calling, function calling, agentes o multi-step reasoning en la documentación proporcionada.

## Casos de uso

- Localización de videojuegos en producción: el modelo se integra mediante la toolchain TiMiHOKGameTranslator para traducir textos de juego manteniendo placeholders, texto enriquecido y terminología específica, con métricas optimizadas para este dominio.
- Traducción de documentación técnica multilingüe: con 102 idiomas y capacidad de seguir restricciones de terminología, puede generar versiones localizadas de manuales manteniendo glosarios consistentes.
- Traducción de imágenes en pipelines OCR: el modelo tolera errores de OCR en la cascada de traducción, lo que lo hace adecuado para digitalizar y traducir capturas, cómics o interfaces.
- Atención al cliente multilingüe: puede traducir conversaciones en tiempo real entre agentes y clientes en 102 idiomas, con fidelidad a restricciones de formato.
- Traducción de contenido web y extensiones de navegador: Tencent ofrece la extensión Tencent Hy Translate (Chrome y Edge) que usa esta familia de modelos para traducción de selección, página completa y panel lateral.
- Evaluación automática de traducciones: combinado con TransRubric, permite construir pipelines de control de calidad en proyectos de localización sin depender exclusivamente de revisión humana.
- Despliegue en hardware con VRAM limitada: la variante FP8 de 8 GB permite servir el modelo en GPUs de consumo alto o en instancias cloud con memoria ajustada, manteniendo la calidad del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card incluye gráficos (main_result.png y efficiency.png) con comparativas frente a modelos como Qwen3.8-Max, Kimi-K3.1-Pro, DeepSeek-V4.1-Flash, GPT-6.1-Sol y Gemini-4-Argon, pero los valores concretos no se recogen en el texto proporcionado. El autor afirma que Hy-MT3-30B-A3B logra el mejor rendimiento global en modo no-thinking entre los modelos evaluados, y que Hy-MT3-1.8B supera a APIs comerciales como iFlytek Translator, Microsoft Translator y Qwen-MT-Flash en traducción general. No se dispone de cifras específicas para la variante 7B-FP8.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-10 GB en FP8 para los pesos, más memoria adicional para el contexto y el estado de inferencia; el repositorio ocupa 8,0 GB.
- GPU recomendadas: A100, H100, L40S para despliegue en servidor; RTX 4090 (24 GB) y RTX 4080 (16 GB) para inferencia en GPU de consumo.
- Cabe en GPU de consumo: sí, en GPUs con al menos 12-16 GB de VRAM en FP8; en GPUs de 8 GB puede requerir offloading parcial.
- Opciones de despliegue: al usar formato compressed-tensors FP8, es compatible con vLLM y TGI; para llama.cpp/Ollama sería necesaria una conversión a GGUF, no incluida en el repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Hy-MT3-7B-FP8 | 7,5B | no disponible | 102 | Apache 2.0 | safetensors FP8 |
| Hy-MT3-7B (base) | 7,5B | no disponible | 102 | Apache 2.0 | safetensors BF16 |
| Hy-MT3-1.8B | 1,8B | no disponible | 102 | Apache 2.0 | safetensors |
| Hy-MT3-30B-A3B (MoE) | 30B totales, 3B activos | no disponible | 102 | Apache 2.0 | safetensors |

La comparativa con modelos de otras familias (Qwen-MT-Flash, Microsoft Translator, iFlytek Translator) solo está disponible de forma cualitativa en la model card, sin cifras concretas en la información proporcionada.

## Limitaciones y advertencias

- No se dispone de información detallada sobre sesgos conocidos del modelo en la documentación proporcionada.
- Riesgo de alucinación inherente a los modelos generativos; en traducción puede manifestarse como adiciones u omisiones, aunque el autor reporta una reducción del 74% en estos errores respecto a Hy-MT2.
- La longitud de contexto no está especificada, lo que limita la planificación de despliegues con documentos largos.
- La variante FP8 puede presentar una degradación menor de calidad respecto al modelo base BF16; no se han publicado métricas comparativas específicas.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene revisar las condiciones de los datos de entrenamiento del dominio de videojuegos si se usa en ese sector.
- El modelo está especializado en traducción; no se documentan capacidades generales de razonamiento, código o matemáticas.
- La información sobre soporte de tool calling y agentes no está disponible, lo que limita su uso en pipelines agénticos sin validación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/Hy-MT3-7B-FP8
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Colección Hy-MT3 en Hugging Face: https://huggingface.co/collections/tencent/hy-mt3
- Colección en ModelScope: https://modelscope.cn/collections/Tencent-Hunyuan/Hy-MT3
- Informe técnico (arXiv): https://arxiv.org/pdf/2611.27673
- Repositorio GitHub: https://github.com/Tencent-Hunyuan/Hy-MT3
- Suite de evaluación TransRubric: https://github.com/Tencent-Hunyuan/Hy-MT3/blob/main/TransRubric/README.md
- Herramienta de traducción de videojuegos: https://github.com/Tencent/TiMiHOKGameTranslator
- Sitio oficial: https://aistudio.tencent.ai/chat/HunyuanDefault?from=modelSquare&modelId=hunyuan-translation-pro-chat-g
- Extensión Chrome: https://chromewebstore.google.com/detail/tencent-hy-translate-a-pe/plkeongecagdacbbldjkoaijdogfkhof?hl=en
- Extensión Edge: https://microsoftedge.microsoft.com/addons/detail/npohaablejgdcokflkffadojdconaacm
- App Android: https://a.app.qq.com/o/simple.jsp?pkgname=com.tencent.hunyuan.translate
- App iOS: https://apps.apple.com/cn/app/%E8%85%BE%E8%AE%AFhy%E7%BF%BB%E8%AF%91/id6768870541
