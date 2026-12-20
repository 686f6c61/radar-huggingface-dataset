# smxzc/Hy-MT3-1.8B

## Resumen

Hy-MT3-1.8B es el modelo más pequeño de la tercera generación de la familia de modelos de traducción multilingüe Hy-MT3, desarrollada por Tencent Hunyuan. Se trata de un modelo denso de 1.791 millones de parámetros, con arquitectura `hunyuan_v1_dense`, especializado en traducción automática y publicado bajo licencia Apache 2.0. Su principal novedad frente a la generación anterior (Hy-MT2) es la ampliación de cobertura desde 38 hasta 102 idiomas, incluyendo lenguas de bajos recursos y variedades regionales como cantonés, tibetano, uigur o cebuano.

El modelo está optimizado para dos escenarios industriales concretos: localización de videojuegos (con datos de dominio del equipo de Honor of Kings y una cadena de herramientas open source asociada) y traducción de imágenes en cascada con OCR. Según la model card, Hy-MT3-1.8B supera a API comerciales de traducción como iFlytek Translator, Microsoft Translator y Qwen-MT-Flash en traducción general, lo que resulta relevante porque demuestra que un modelo de menos de 2.000 millones de parámetros puede competir con servicios propietarios en una tarea tan madura como la traducción.

Su relevancia práctica radica en la combinación de tamaño reducido, licencia permisiva y cobertura de 102 idiomas: permite desplegar traducción multilingüe de calidad en hardware modesto, sin depender de API externas ni de conexión a internet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hunyuan_v1_dense (transformer denso) |
| Parametros totales | 1.791.080.448 (~1,8B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | 102 idiomas (zh, en, es, fr, de, it, pt, ru, ja, ko, ar, hi, etc., mas lenguas de bajos recursos y variedades como yue, bo, ug, ckb, ceb, war, sa, eo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Hy-MT3-1.8B es un transformer denso identificado en los metadatos del Hub con la arquitectura `hunyuan_v1_dense`, la nomenclatura interna de Tencent Hunyuan para modelos densos de su familia. Al tratarse de un modelo denso de 1,8B, todos los parámetros se activan en cada paso de inferencia, a diferencia de la variante Hy-MT3-30B-A3B (MoE) de la misma familia, que activa 3B parámetros.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí se menciona que el modelo se construyó con datos de alta calidad del dominio de videojuegos (aportados por el equipo de Honor of Kings) y con un sistema de evaluación profesional, y que incorpora mejoras de comprensión de contexto y corrección de errores para tolerar fallos de OCR en traducción de imágenes. Respecto a la generación anterior, la model card reporta reducciones en datos del mundo real del 43% en muestras con errores de traducción, del 74% en omisiones o adiciones y del 40% en errores de seguimiento de instrucciones. No se documentan innovaciones de decodificación especulativa ni mecanismos de atención lineal.

## Capacidades

- Traducción automática multilingüe entre 102 idiomas, incluyendo pares con lenguas de bajos recursos y variedades regionales (cantonés, tibetano, uigur, kurdo sorani, cebuano, waray, sánscrito, esperanto).
- Traducción con seguimiento de instrucciones del usuario (evaluada mediante el benchmark IFMTBench), es decir, respeto de restricciones de estilo, terminología o formato.
- Localización de videojuegos: manejo de marcadores de posición (placeholders), texto enriquecido (rich-text) y terminología específica, con métricas de tasa de desvío (off-target rate) y errores de terminología.
- Traducción de imágenes en cascada con OCR: tolerancia a errores de reconocimiento óptico de caracteres y corrección de contexto.
- Generación de texto (pipeline `text-generation` declarado en los metadatos del Hub), aunque el caso de uso principal es la traducción.
- Capacidad multilingüe nativa en 102 idiomas, sin necesidad de modelos auxiliares por par de idiomas.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión nativa ni modo thinking en la información disponible.

## Casos de uso

- Localización de videojuegos: el modelo se entrenó con datos del dominio de Honor of Kings y puede integrarse en la cadena de herramientas open source TiMiHOKGameTranslator para traducir diálogos, cadenas de interfaz y textos enriquecidos, gestionando placeholders y terminología de forma consistente.
- Traducción de imágenes con OCR: en un pipeline de OCR seguido de traducción, el modelo tolera errores de reconocimiento y corrige el contexto, lo que lo hace adecuado para traducir capturas, carteles o documentos escaneados en 102 idiomas.
- Traducción de documentación técnica multilingüe: con 102 idiomas y seguimiento de instrucciones, puede traducir manuales y guías manteniendo restricciones de terminología y formato impuestas por el usuario.
- Atención al cliente multilingüe: su tamaño reducido (1,8B) permite desplegarlo en servidores modestos para traducir conversaciones en tiempo real entre clientes y agentes en decenas de idiomas, sin depender de API externas.
- Traducción de contenido para comercio electrónico: títulos de producto, descripciones y fichas en múltiples idiomas, con control de terminología para nombres de marca y categorías.
- Traducción para lenguas de bajos recursos: cobertura de idiomas como cebuano, waray, tibetano, uigur o kurdo sorani, donde muchos servicios comerciales tienen una oferta limitada o inexistente.
- Evaluación automática de traducciones: el ecosistema asociado incluye TransRubric, una suite de evaluación automática basada en rúbricas que puede combinarse con el modelo para validar traducciones en producción.

## Benchmarks y rendimiento

La model card incluye una figura (`imgs/main_result.png`) con resultados comparativos, pero los valores numéricos no están disponibles en el texto proporcionado. Según la descripción de la model card:

- Hy-MT3-1.8B supera a API comerciales de traducción como iFlytek Translator, Microsoft Translator y Qwen-MT-Flash en traducción general.
- La evaluación de traducción general promedia FLORES-200, FLORES-200 low-resource, WMT26 y traducción mandarín⇔minorías, puntuada con TransRubric.
- WildMTBench-202611 se construye con datos reales recientes y también se puntúa con TransRubric.
- IFMTBench mide el seguimiento de instrucciones de traducción.

No se han publicado en la información disponible los valores numéricos concretos de estos benchmarks para Hy-MT3-1.8B.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 7,2 GB solo para pesos (1,79B × 4 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en bf16/fp16: aproximadamente 3,6 GB para pesos, más overhead; encaja en GPUs consumer de 8 GB o superiores.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,8 GB para pesos; en 4 bits, alrededor de 0,9 GB.
- GPU recomendadas: cualquier GPU consumer moderna con 8 GB o más (RTX 3060 Ti, RTX 4070, RTX 4090) para bf16; A100, H100 o L40S para despliegues de alto throughput.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más en bf16, y en tarjetas de 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para serving de alto rendimiento; llama.cpp/Ollama si se dispone de conversión a GGUF (no confirmada en la información disponible).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-1.8B | 1,8B (denso) | no disponible | 102 | Apache 2.0 | Hugging Face, ModelScope |
| Hy-MT3-7B | 7B (denso) | no disponible | 102 | Apache 2.0 | Hugging Face, ModelScope |
| Hy-MT3-30B-A3B | 30B totales / 3B activos (MoE) | no disponible | 102 | Apache 2.0 | Hugging Face, ModelScope |
| Hy-MT2-1.8B | 1,8B (denso) | no disponible | 38 | Apache 2.0 | Hugging Face, ModelScope |
| Qwen-MT-Flash | no disponible | no disponible | no disponible | no disponible | API comercial |

Dentro de la propia familia Hy-MT3, el 1.8B es la variante más ligera; el 7B y el 30B-A3B ofrecen mayor capacidad a cambio de más recursos. Frente a Hy-MT2-1.8B, la mejora principal es la cobertura de 38 a 102 idiomas y las reducciones reportadas en errores de traducción, omisiones y seguimiento de instrucciones. Frente a API comerciales como Qwen-MT-Flash, la model card afirma superioridad en traducción general, aunque no se aportan los valores numéricos en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo de traducción entrenado con datos web y de dominio, es esperable la presencia de sesgos culturales y de género en los datos de entrenamiento.
- Riesgo de alucinación: en traducción, el riesgo se manifiesta como omisiones, adiciones o desviaciones del contenido original; la model card reporta reducciones del 74% en omisiones/adiciones respecto a Hy-MT2, pero el riesgo no es cero.
- Limitaciones de contexto: la longitud de contexto no está disponible en la información proporcionada, por lo que no se puede garantizar el rendimiento en documentos muy largos sin pruebas empíricas.
- Limitaciones de idioma: aunque se declaran 102 idiomas, la calidad puede variar notablemente entre lenguas de altos recursos y lenguas de bajos recursos; no se aportan métricas desglosadas por idioma en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no hay restricciones conocidas para producción.
- Caveats para producción: el modelo está especializado en traducción y generación de texto; no se documenta soporte de tool calling, agentes ni visión nativa, por lo que no debe asumirse su uso como modelo generalista. La fecha de creación del repositorio (diciembre de 2026) y el bajo número de descargas y likes sugieren un despliegue reciente con poca validación comunitaria todavía.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/smxzc/Hy-MT3-1.8B
- Hugging Face (repositorio original de Tencent): https://huggingface.co/tencent/Hy-MT3-1.8B
- Colección Hy-MT3 en Hugging Face: https://huggingface.co/collections/tencent/hy-mt3
- Colección Hy-MT3 en ModelScope: https://modelscope.cn/collections/Tencent-Hunyuan/Hy-MT3
- Informe técnico Hy-MT3 (arXiv): https://arxiv.org/pdf/2611.27673
- Repositorio GitHub Hy-MT3: https://github.com/Tencent-Hunyuan/Hy-MT3
- TransRubric (suite de evaluación): https://github.com/Tencent-Hunyuan/Hy-MT3/blob/main/TransRubric/README.md
- TiMiHOKGameTranslator (herramienta de traducción de videojuegos): https://github.com/Tencent/TiMiHOKGameTranslator
- Sitio oficial de Tencent AI Studio: https://aistudio.tencent.ai/chat/HunyuanDefault?from=modelSquare&modelId=hunyuan-translation-pro-chat-g
- Extensión de navegador Tencent Hy Translate (Chrome): https://chromewebstore.google.com/detail/tencent-hy-translate-a-pe/plkeongecagdacbbldjkoaijdogfkhof?hl=en
- Extensión de navegador Tencent Hy Translate (Edge): https://microsoftedge.microsoft.com/addons/detail/npohaablejgdcokflkffadojdconaacm
