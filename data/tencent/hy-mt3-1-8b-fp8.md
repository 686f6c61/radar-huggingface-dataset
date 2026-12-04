# tencent/Hy-MT3-1.8B-FP8

## Resumen

Hy-MT3-1.8B-FP8 es la versión cuantizada en FP8 del modelo de traducción multilingüe Hy-MT3-1.8B, desarrollado por Tencent dentro de su familia de modelos de traducción Hy. Se trata de la tercera generación de la familia Hy-MT, que amplía la cobertura lingüística de 38 idiomas (en Hy-MT2) hasta 102 idiomas. El modelo base está entrenado específicamente para traducción automática, no como un modelo de propósito general, y esta variante FP8 reduce el peso del repositorio a aproximadamente 2 GB manteniendo la precisión de la cuantización de 8 bits.

El modelo resuelve el problema de la traducción automática de alta calidad en un rango amplio de idiomas, incluyendo escenarios industriales como la localización de videojuegos y la traducción de imágenes en cascada con OCR. Según la model card, el modelo base supera a APIs comerciales de traducción como iFlytek Translator, Microsoft Translator y Qwen-MT-Flash en traducción general, a pesar de contar con solo 1.791 millones de parámetros.

La relevancia actual radica en su licencia Apache 2.0, que permite uso comercial sin restricciones, y en su reducido tamaño, que lo hace desplegable en hardware de consumo. La versión FP8 está pensada para inferencia eficiente con menor huella de memoria, manteniendo la arquitectura densa `hunyuan_v1_dense` del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hunyuan_v1_dense (transformer denso) |
| Parametros totales | 1.791.080.448 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (compressed-tensors); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | 102 idiomas (según la model card de la familia Hy-MT3) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `hunyuan_v1_dense`, un transformer denso de 1.791 millones de parámetros. Esta variante FP8 ha sido cuantizada mediante la librería `compressed-tensors`, que permite almacenar y ejecutar los pesos en precisión de 8 bits. No se dispone de información detallada sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

La model card de la familia Hy-MT3 indica que el entrenamiento del modelo base está orientado específicamente a traducción, con datos de alta calidad del dominio de videojuegos (colaboración con el equipo de Honor of Kings) y optimización para tolerar errores de OCR en traducción de imágenes. La familia incluye tres tamaños (1.8B, 7B y 30B-A3B MoE) y, según el autor, el modelo de 30B-A3B alcanza el mejor rendimiento global en modo no-thinking entre los modelos evaluados. No se detallan innovaciones arquitectónicas específicas como decodificación especulativa o atención lineal para esta variante.

## Capacidades

- Traducción automática multilingüe entre 102 idiomas, con especial énfasis en pares chino-inglés y chino-lenguas minoritarias.
- Traducción general de alta calidad, superando según el autor a APIs comerciales como iFlytek Translator, Microsoft Translator y Qwen-MT-Flash.
- Localización de videojuegos: manejo de marcadores de posición (placeholders), texto enriquecido y terminología específica del dominio.
- Traducción de imágenes en cascada con OCR: tolerancia a errores de OCR y corrección de contexto.
- Seguimiento de instrucciones de traducción (IFMTBench), con restricciones de estilo y formato.
- No se documenta soporte de tool calling, function calling ni capacidades de agente en la información disponible.
- No se documenta modo thinking ni capacidades de visión o audio nativas en esta variante.

## Casos de uso

- Localización de videojuegos: el modelo está entrenado con datos del dominio y una herramienta de traducción de juegos open source (TiMiHOKGameTranslator), lo que permite integrarlo en pipelines de localización para manejar placeholders y texto enriquecido con baja tasa de errores.
- Traducción de documentación técnica: con 102 idiomas soportados y licencia Apache 2.0, se puede desplegar en servidores propios para traducir manuales y documentación sin enviar datos a APIs externas.
- Traducción de imágenes con OCR: al tolerar errores de OCR, es adecuado para digitalizar y traducir capturas de pantalla, señales o documentos escaneados en pipelines de OCR + traducción.
- Atención al cliente multilingüe: el modelo puede traducir conversaciones en tiempo real en centros de soporte, aunque se desconoce la longitud de contexto exacta.
- Subtitulado y traducción de contenido audiovisual: su tamaño reducido permite ejecutarlo en hardware de consumo para traducir subtítulos por lotes.
- Traducción en el navegador o en el dispositivo: la versión FP8 de 2 GB es viable para extensiones de navegador (la familia incluye Tencent Hy Translate para Chrome y Edge) y aplicaciones móviles.
- Investigación en evaluación de traducción: junto con TransRubric, el modelo sirve como referencia para experimentos de evaluación automática de traducción.

## Benchmarks y rendimiento

La model card incluye una figura de resultados principales (`main_result.png`) y una figura de eficiencia (`efficiency.png`), pero no se proporcionan tablas numéricas con valores concretos en la información disponible. La model card indica cualitativamente que:

- Hy-MT3-1.8B supera a APIs comerciales (iFlytek Translator, Microsoft Translator, Qwen-MT-Flash) en traducción general.
- Hy-MT3-30B-A3B logra el mejor rendimiento global en modo no-thinking entre los modelos evaluados.
- En localización de videojuegos, Hy-MT3-30B-A3B iguala o supera a Gemini 3.1 Pro en métricas clave (tasa de fuera de objetivo, errores de placeholder, errores de texto enriquecido y errores de terminología).
- En VISTA-Bench, el modelo logra el mejor resultado entre modelos de tamaño comparable.

No se han publicado resultados numéricos de benchmarks en la información disponible para esta variante FP8.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB para los pesos FP8, más overhead de activaciones y caché KV (estimación orientativa; no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para FP8; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son compatibles.
- Cabe en GPU de consumo: sí, en la mayoría de GPU consumer modernas con soporte FP8 (Ada Lovelace y posteriores) o mediante conversión a otros formatos.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversión de formato) y Ollama; la model card no detalla los comandos de despliegue.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-FP8 | 1.791 M | no disponible | 102 | Apache 2.0 | Versión FP8 del modelo base; supera a APIs comerciales según el autor |
| Hy-MT3-7B | no disponible | no disponible | 102 | Apache 2.0 | Misma familia, mayor tamaño |
| Hy-MT3-30B-A3B | 30B totales (3B activos) | no disponible | 102 | Apache 2.0 | MoE; mejor rendimiento global en modo no-thinking según el autor |
| Qwen-MT-Flash | no disponible | no disponible | no disponible | no disponible | API comercial; superada por Hy-MT3-1.8B según el autor |

No se dispone de datos numéricos de benchmarks para una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo especializado en traducción: no está diseñado para generación de texto general, razonamiento, código o matemáticas.
- No se documentan sesgos conocidos ni evaluaciones de sesgo en la información disponible.
- Riesgo de alucinación en traducción: aunque el autor reporta reducciones del 43% en mistranslaciones y 74% en omisiones/adiciones respecto a Hy-MT2, persiste el riesgo de errores en textos ambiguos o de baja资源.
- Longitud de contexto no documentada: limita el uso en documentos largos sin segmentación previa.
- La cuantización FP8 puede introducir degradación de calidad respecto al modelo base, aunque no se cuantifica en la información disponible.
- Licencia Apache 2.0 permite uso comercial sin restricciones, pero se recomienda verificar los términos de los datos de entrenamiento no documentados.
- Idiomas: aunque se anuncian 102 idiomas, no se detalla el rendimiento por idioma ni la calidad en lenguas de bajos recursos.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/Hy-MT3-1.8B-FP8
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Colección Hy-MT3 en Hugging Face: https://huggingface.co/collections/tencent/hy-mt3
- ModelScope: https://modelscope.cn/collections/Tencent-Hunyuan/Hy-MT3
- GitHub del proyecto: https://github.com/Tencent-Hunyuan/Hy-MT3
- Informe técnico (arXiv): https://arxiv.org/pdf/2611.27673
- Herramienta de traducción de juegos: https://github.com/Tencent/TiMiHOKGameTranslator
- TransRubric: https://github.com/Tencent-Hunyuan/Hy-MT3/blob/main/TransRubric/README.md
- Web oficial: https://aistudio.tencent.ai/chat/HunyuanDefault?from=modelSquare&modelId=hunyuan-translation-pro-chat-g
- Extensión Chrome: https://chromewebstore.google.com/detail/tencent-hy-translate-a-pe/plkeongecagdacbbldjkoaijdogfkhof
- Extensión Edge: https://microsoftedge.microsoft.com/addons/detail/npohaablejgdcokflkffadojdconaacm
- App Android: https://a.app.qq.com/o/simple.jsp?pkgname=com.tencent.hunyuan.translate
- App iOS: https://apps.apple.com/cn/app/%E8%85%BE%E8%AE%AFhy%E7%BF%BB%E8%AF%91/id6768870541
