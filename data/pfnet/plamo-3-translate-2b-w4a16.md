# pfnet/plamo-3-translate-2b-W4A16

## Resumen

PLaMo 3 Translate 2B W4A16 es la variante cuantizada a INT4 de PLaMo 3 Translate 2B, un modelo de lenguaje especializado en traducción desarrollado por Preferred Networks (PFN). Se construye sobre PLaMo 3 NICT, un modelo preentrenado fruto de la investigación conjunta entre PFN y el National Institute of Information and Communications Technology (NICT), que después se afinó con decenas de miles de millones de tokens de datos centrados en traducción. Su propósito es ofrecer traducción de alta calidad entre 53 idiomas, incluyendo pares que no implican al inglés, con la particularidad de que admite contexto circundante y glosarios, y permite elegir entre estilo llano y estilo cortés en la salida en japonés.

La relevancia de esta variante concreta reside en su formato de cuantización: los pesos están almacenados en INT4 mediante compressed-tensors (W4A16), con activaciones en BF16, lo que reduce el tamaño del repositorio a 2,3 GB y facilita el despliegue en GPUs con poca memoria. El modelo base declara 859.923.136 parámetros reales según los safetensors, pese a la denominación comercial "2B", y una longitud máxima de 32.768 tokens para entrada y salida combinadas durante el entrenamiento.

No es un modelo conversacional: no ha recibido ajuste de instrucciones para diálogo ni para otras tareas posteriores al entrenamiento. Cualquier texto de entrada se interpreta como material a traducir, incluso si contiene instrucciones, por lo que no debe emplearse como asistente general. Está publicado bajo la licencia comunitaria PLaMo, que permite uso personal, académico y no comercial sin registro previo, con condiciones específicas para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia PLaMo 3; detalles de capas y atención no disponibles) |
| Parámetros totales | 859.923.136 (según safetensors) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 32.768 tokens (entrada y salida combinadas durante el entrenamiento) |
| Tipos de cuantización | W4A16 (pesos INT4, activaciones BF16); existen también FP8, W4AFP8, NVFP4, GGUF y MLX-4bit en repositorios separados |
| Idiomas soportados | 53 idiomas: ar, az, be, bg, bn, ca, ceb, de, en, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, ja, jv, ka, kk, km, ko, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, si, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, zh |
| Licencia | plamo-community-license (uso personal, académico y no comercial gratuito; condiciones para uso comercial) |
| Formato de pesos | safetensors con compressed-tensors (INT4 W4A16), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo se basa en PLaMo 3 NICT, un modelo preentrenado desarrollado conjuntamente por PFN y NICT, sobre el que se realizó un entrenamiento adicional con decenas de miles de millones de tokens de datos orientados específicamente a traducción. La model card no detalla la composición exacta del dataset ni si hubo fases de RLHF o DPO; lo que sí se indica es que no se aplicó ajuste de instrucciones para diálogo, de modo que el modelo conserva un comportamiento puramente traductor. La longitud máxima manejada durante el entrenamiento fue de 32.768 tokens sumando entrada y salida, lo que permite traducir pasajes largos en una sola pasada siempre que se respete ese límite.

La variante W4A16 aplica cuantización de solo pesos a INT4 mediante la librería compressed-tensors, manteniendo las activaciones en BF16. Según la model card, para reproducir la evaluación del autor en vLLM debe añadirse `--dtype bfloat16` al comando de lanzamiento, de forma que las activaciones se ejecuten en BF16. La información disponible no especifica innovaciones adicionales como decodificación especulativa o mecanismos de atención lineal; la arquitectura concreta (número de capas, dimensión oculta, tipo de atención) no está detallada en la información proporcionada.

## Capacidades

- Traducción entre 53 idiomas, incluyendo pares directos que no pasan por el inglés.
- Traducción con contexto circundante: el modelo puede tener en cuenta el texto previo o posterior para desambiguar.
- Traducción asistida por glosario: admite términos o traducciones preferidas para mantener consistencia terminológica.
- Control de estilo en la salida en japonés: elección entre estilo llano y estilo cortés.
- Traducción de pasajes largos en una sola pasada, hasta 32.768 tokens combinados de entrada y salida.
- Especialización exclusiva en traducción: no soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No es un modelo de chat ni sigue instrucciones; el texto de entrada se trata siempre como material a traducir.
- Capacidades multilingües limitadas a la tarea de traducción; no se documentan capacidades de visión, audio ni generación de código.

## Casos de uso

- Traducción de documentación técnica y manuales: el modelo puede procesar secciones largas en una sola pasada gracias a su ventana de 32.768 tokens combinados, manteniendo coherencia terminológica si se le proporciona un glosario con los términos clave del dominio.
- Localización de productos y software: con el soporte de glosario y la posibilidad de fijar términos, encaja en flujos de localización donde la consistencia entre cadenas es crítica; la cuantización W4A16 reduce el coste de servir múltiples idiomas en paralelo.
- Traducción de correspondencia y documentos corporativos con contexto: al aceptar contexto circundante, puede traducir correos o informes teniendo en cuenta el hilo previo, lo que mejora la desambiguación de referencias y el tono.
- Atención al cliente multilingüe en modo traducción: integrado como capa de traducción en un sistema de soporte, traduce mensajes entrantes y salientes entre 53 idiomas; no debe usarse como generador de respuestas, sino como motor de traducción dentro de un pipeline mayor.
- Traducción editorial y de contenidos con control de estilo en japonés: para publicaciones dirigidas a audiencias japonesas, la opción de estilo llano o cortés permite ajustar el registro sin postprocesado manual.
- Procesamiento por lotes de corpus multilingües: su tamaño reducido (2,3 GB en INT4) y su compatibilidad con vLLM permiten desplegarlo en GPUs de gama media para traducir grandes volúmenes de texto de forma económica, por ejemplo para investigación lingüística o construcción de datasets paralelos.
- Traducción de subtítulos y transcripciones: con pasajes de longitud moderada y contexto previo, puede traducir diálogos manteniendo coherencia entre intervenciones, aunque requiere dividir el material para respetar el límite de tokens.

## Benchmarks y rendimiento

La model card incluye una figura comparativa (benchmark_en.png) con la calidad de traducción de PLaMo 3 Translate frente a TranslateGemma y HY-MT2, pero no se proporcionan los valores numéricos en el texto disponible. Según el autor, el modelo de 2B supera a los LLM especializados en traducción comparados en todas las métricas de la figura. Las métricas empleadas son:

- Calidad japonés–inglés: media de PFTB, SaaS y WMT24++ COMET-22.
- Traducción entre japonés y 14 idiomas adicionales: media de FLORES+ chrF++ en ambas direcciones.
- Traducción entre inglés y 14 idiomas adicionales: media de FLORES+ chrF++ en ambas direcciones.

Los 15 idiomas seleccionados para la evaluación FLORES+ son: japonés, inglés, árabe, indonesio, italiano, neerlandés, coreano, español, tailandés, chino simplificado y tradicional, alemán, francés, vietnamita y ruso.

No se han publicado resultados numéricos de benchmarks en la información disponible más allá de la descripción cualitativa anterior.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 2,3 GB en INT4 (W4A16); con activaciones BF16 y overhead de KV cache para contextos largos, se recomienda al menos 6-8 GB de VRAM para uso cómodo con secuencias de varios miles de tokens.
- GPU recomendadas: cualquier GPU con soporte BF16 y al menos 8 GB de VRAM; para producción con vLLM, GPUs de centro de datos como A100, H100 o L40S ofrecen mayor throughput, aunque el tamaño del modelo permite GPUs mucho menores.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, así como en Apple Silicon mediante la variante MLX-4bit.
- Opciones de despliegue: vLLM (con `--dtype bfloat16` para reproducir la evaluación del autor), transformers con custom_code, y variantes GGUF para llama.cpp/Ollama y MLX para Apple Silicon en repositorios separados.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formatos |
|---|---|---|---|---|---|
| PLaMo 3 Translate 2B W4A16 | 859,9 M (INT4) | 32.768 (entrada + salida) | 53 | PLaMo Community License | safetensors W4A16, además de FP8, NVFP4, GGUF, MLX |
| PLaMo 3 Translate 2B (BF16) | 859,9 M | 32.768 (entrada + salida) | 53 | PLaMo Community License | safetensors BF16 |
| TranslateGemma | no disponible | no disponible | no disponible | no disponible | no disponible |
| HY-MT2 | no disponible | no disponible | no disponible | no disponible | no disponible |

TranslateGemma y HY-MT2 se citan en la model card como modelos especializados en traducción frente a los que se compara PLaMo 3 Translate, pero la información disponible no incluye sus especificaciones técnicas ni sus resultados numéricos. Dentro de la propia familia, el modelo se ofrece en cuatro tamaños (0,8B, 2B, 8B y 31B) con variantes BF16, FP8, W4A16, W4AFP8, NVFP4, GGUF y MLX, lo que permite elegir el equilibrio entre calidad y coste de despliegue.

## Limitaciones y advertencias

- No es un modelo de instrucciones ni de chat: cualquier instrucción incluida en la entrada se traduce como texto, no se ejecuta. No debe usarse para tareas distintas de la traducción.
- Riesgo de alucinación y de traducciones inventadas en segmentos ambiguos, con jerga muy específica o en idiomas con pocos recursos dentro de los 53 soportados; conviene validar en dominios críticos.
- Límite estricto de 32.768 tokens combinados de entrada y salida: los textos más largos deben dividirse, lo que puede romper la coherencia entre fragmentos si no se gestiona el contexto.
- Sesgos no documentados: la información disponible no detalla sesgos conocidos por género, registro o variedades dialectales; es recomendable evaluarlos en el caso de uso concreto.
- Licencia PLaMo Community License: el uso personal, académico y no comercial es gratuito sin registro, pero el uso comercial está sujeto a condiciones adicionales que deben revisarse antes de desplegar en producción.
- La cuantización W4A16 puede introducir una degradación de calidad frente a BF16; la model card no publica una comparación numérica entre variantes, por lo que conviene evaluar la calidad en el par de idiomas y el dominio propios.
- Para reproducir la evaluación del autor en vLLM es necesario usar `--dtype bfloat16`; otras configuraciones de precisión de activaciones pueden dar resultados distintos.
- El modelo no incluye mecanismos de seguridad o moderación de contenido; el filtrado y la revisión deben implementarse en la capa de aplicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pfnet/plamo-3-translate-2b-W4A16
- Modelo base (BF16): https://huggingface.co/pfnet/plamo-3-translate-2b
- Variante FP8: https://huggingface.co/pfnet/plamo-3-translate-2b-FP8
- Variante W4AFP8: https://huggingface.co/pfnet/plamo-3-translate-2b-W4AFP8
- Variante NVFP4: https://huggingface.co/pfnet/plamo-3-translate-2b-NVFP4
- Variante GGUF: https://huggingface.co/pfnet/plamo-3-translate-2b-GGUF
- Variante MLX-4bit: https://huggingface.co/pfnet/plamo-3-translate-2b-MLX-4bit
- Modelo 0.8B: https://huggingface.co/pfnet/plamo-3-translate-0.8b
- Modelo 8B: https://huggingface.co/pfnet/plamo-3-translate-8b
- Modelo 31B: https://huggingface.co/pfnet/plamo-3-translate-31b
- Blog técnico de PFN: https://www.preferred.jp/en/blog/tech/plamo-3-translate-weight-release
- Licencia comunitaria PLaMo: https://plamo.preferredai.jp/info/plamo-community-license-en
- README en japonés: README_ja.md (en el repositorio de Hugging Face)
