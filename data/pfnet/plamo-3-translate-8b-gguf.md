# pfnet/plamo-3-translate-8b-GGUF

## Resumen

PLaMo 3 Translate 8B GGUF es la versión en formato GGUF, cuantizada para llama.cpp, del modelo de traducción PLaMo 3 Translate 8B desarrollado por Preferred Networks (PFN). Se trata de un LLM especializado exclusivamente en traducción, construido sobre PLaMo 3 NICT (modelo preentrenado fruto de la investigación conjunta entre PFN y el National Institute of Information and Communications Technology de Japón) y afinado posteriormente con decenas de miles de millones de tokens de datos orientados a traducción.

El modelo cubre traducción entre 53 idiomas, incluyendo pares que no involucran ni japonés ni inglés, y admite mecanismos avanzados como contexto circundante, glosarios terminológicos y selección de estilo llano o cortés en las salidas en japonés. La longitud máxima durante el entrenamiento fue de 32.768 tokens combinando entrada y salida, lo que permite traducir pasajes largos en una sola pasada.

La relevancia de esta ficha radica en que el formato GGUF habilita el despliegue en CPU, GPU de consumo y entornos con llama.cpp, Ollama y derivados, algo crítico para pipelines de traducción on-premise o con requisitos de privacidad. No es un modelo conversacional: no ha recibido ajuste por instrucciones y trata cualquier texto de entrada como contenido a traducir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalles especificos no disponibles) |
| Parametros totales | 8.531.750.912 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (entrada + salida combinadas durante entrenamiento) |
| Tipos de cuantizacion | GGUF (multiples niveles de cuantizacion propios de llama.cpp; niveles concretos no disponibles) |
| Idiomas soportados | 53 idiomas: ar, az, be, bg, bn, ca, ceb, de, en, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, ja, jv, ka, kk, km, ko, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, si, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, zh |
| Licencia | PLaMo Community License |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible confirma que PLaMo 3 Translate 8B parte de PLaMo 3 NICT, un modelo preentrenado desarrollado conjuntamente por PFN y NICT, sobre el que se realizó un entrenamiento adicional con decenas de miles de millones de tokens de datos centrados en traducción. No se detalla en la model card la arquitectura interna exacta (número de capas, dimensiones, tipo de atención) ni la composición pormenorizada del dataset de afinado, por lo que esos extremos quedan como no disponibles.

El modelo está diseñado específicamente para la tarea de traducción: acepta contexto circundante y glosarios como parte de la entrada, y permite elegir entre estilo llano y cortés para las salidas en japonés. La ventana de entrenamiento de 32.768 tokens combinados entrada-salida condiciona el diseño de los pipelines: los documentos más largos deben dividirse. Esta versión GGUF aplica cuantización post-entrenamiento sobre los pesos originales para su uso con llama.cpp; no se documentan innovaciones como decodificación especulativa o atención lineal en la información proporcionada.

## Capacidades

- Traducción multilingüe entre 53 idiomas, incluyendo pares sin japonés ni inglés (por ejemplo, español-alemán o árabe-coreano).
- Traducción de pasajes largos en una sola pasada gracias a la ventana de 32.768 tokens combinados.
- Uso de contexto circundante para desambiguar y mantener coherencia terminológica en documentos extensos.
- Soporte de glosarios para imponer traducciones concretas de términos técnicos o de marca.
- Control de estilo en japonés: salida en registro llano o cortés.
- Especialización en calidad de traducción japonés-inglés y entre japonés o inglés y otros 14 idiomas evaluados.
- No soporta tool calling, function calling ni razonamiento multi-paso: no está ajustado por instrucciones.
- No es un modelo conversacional ni de agentes; no se documentan capacidades de visión ni audio.

## Casos de uso

- Traducción de documentación técnica en pipelines CI/CD: el modelo puede traducir ficheros Markdown o reStructuredText completos en una sola pasada si caben en los 32.768 tokens, integrándose con llama.cpp en un paso de build para generar versiones localizadas.
- Localización de productos con glosario terminológico: al aceptar glosarios, garantiza que términos de marca y vocabulario técnico se traduzcan de forma consistente en toda la documentación y la interfaz.
- Traducción jurídica o administrativa con contexto: el soporte de contexto circundante permite mantener coherencia de referencias y registro en contratos o expedientes divididos en fragmentos con solapamiento.
- Atención al cliente multilingüe on-premise: desplegado con llama.cpp u Ollama en infraestructura propia, traduce mensajes entrantes y salientes sin enviar datos a servicios externos, útil por requisitos de privacidad.
- Subtitulado y traducción de contenido audiovisual: la ventana larga permite procesar transcripciones completas de episodios o charlas y preservar coherencia de nombres y términos a lo largo del texto.
- Traducción de artículos científicos o prensa entre pares sin inglés: cubre combinaciones como español-japonés o ruso-coreano que muchos modelos generalistas tratan con menor calidad.
- Generación de corpus paralelos: uso por equipos de investigación para producir traducciones a gran escala en 53 idiomas con un modelo de licencia comunitaria y ejecución local.

## Benchmarks y rendimiento

La model card incluye una figura comparativa con TranslateGemma y HY-MT2, pero no proporciona los valores numéricos en texto. Los ejes de evaluación son los siguientes:

| Evaluacion | Metricas | Ambito |
|---|---|---|
| Japones-ingles | Media de PFTB, SaaS y WMT24++ COMET-22 | Un par de idiomas |
| Japones-14 idiomas | Media de FLORES+ chrF++ en ambas direcciones | 14 pares |
| Ingles-14 idiomas | Media de FLORES+ chrF++ en ambas direcciones | 14 pares |

Los 15 idiomas evaluados en FLORES+ son: japonés, inglés, árabe, indonesio, italiano, neerlandés, coreano, español, tailandés, chino simplificado y tradicional, alemán, francés, vietnamita y ruso. La model card afirma que incluso el modelo de 2B supera a los LLM especializados en traducción comparados en todas las métricas de la figura, pero los valores concretos no están disponibles en el texto.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; para 8.530 millones de parámetros, en cuantización de 4 bits se requieren aproximadamente 5-6 GB de pesos, y en 8 bits en torno a 9-10 GB, más overhead de contexto (la ventana de 32.768 tokens incrementa el consumo de KV cache de forma notable).
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090 en cuantizaciones de 4-8 bits; para FP16 completo se necesitarían GPUs de 24 GB o más (RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en cuantizaciones de 4 y 5 bits con GPUs de 8-12 GB, siempre que se limite la longitud de contexto para contener la KV cache.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; también servidores compatibles con la API de OpenAI según la etiqueta endpoints_compatible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| PLaMo 3 Translate 8B GGUF | 8,53B | 32.768 (entrada+salida) | 53 | PLaMo Community License | GGUF |
| PLaMo 3 Translate 2B GGUF | no disponible | 32.768 (entrada+salida) | 53 | PLaMo Community License | GGUF |
| PLaMo 3 Translate 31B GGUF | no disponible | 32.768 (entrada+salida) | 53 | PLaMo Community License | GGUF |
| TranslateGemma | no disponible | no disponible | no disponible | no disponible | no disponible |
| HY-MT2 | no disponible | no disponible | no disponible | no disponible | no disponible |

TranslateGemma y HY-MT2 aparecen como referencias de comparación en la model card, pero no se detallan sus especificaciones ni sus resultados numéricos en la información disponible.

## Limitaciones y advertencias

- El modelo no está ajustado por instrucciones: cualquier texto de entrada se trata como contenido a traducir, incluso si contiene órdenes; no debe usarse como chatbot ni para tareas distintas de la traducción.
- La ventana de 32.768 tokens cubre entrada y salida combinadas; los documentos más largos deben dividirse, con el riesgo de perder coherencia entre fragmentos si no se aporta contexto.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en pares de idiomas con pocos datos o en terminología muy especializada; conviene validar con glosarios y revisión humana en dominios críticos.
- Sesgos no documentados en la información disponible; al entrenarse con corpus de traducción, puede reproducir sesgos de género, registro o culturales presentes en esos datos.
- La licencia PLaMo Community License permite uso personal, educativo y no comercial sin registro previo, pero el uso comercial está sujeto a condiciones adicionales que deben consultarse en el enlace oficial antes de desplegar en producción.
- La cuantización GGUF introduce pérdida de precisión respecto a BF16; para máxima calidad en traducción sensible conviene evaluar variantes de mayor bits o el modelo original en BF16.
- No se documentan niveles de cuantización concretos en la información disponible, por lo que hay que revisar los ficheros del repositorio para elegir el adecuado.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/pfnet/plamo-3-translate-8b-GGUF
- Modelo base BF16: https://huggingface.co/pfnet/plamo-3-translate-8b
- Blog tecnico de PFN: https://www.preferred.jp/en/blog/tech/plamo-3-translate-weight-release
- Licencia PLaMo Community License: https://plamo.preferredai.jp/info/plamo-community-license-en
- llama.cpp: https://github.com/ggml-org/llama.cpp
- README en japones: https://huggingface.co/pfnet/plamo-3-translate-8b-GGUF/blob/main/README_ja.md
- Variante 0.8B: https://huggingface.co/pfnet/plamo-3-translate-0.8b
- Variante 2B: https://huggingface.co/pfnet/plamo-3-translate-2b
- Variante 31B: https://huggingface.co/pfnet/plamo-3-translate-31b
