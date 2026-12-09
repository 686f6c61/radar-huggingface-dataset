# pfnet/plamo-3-translate-0.8b-MLX-4bit

## Resumen

PLaMo 3 Translate 0.8B MLX-4bit es la variante cuantizada a 4 bits para MLX del modelo de traducción PLaMo 3 Translate 0.8B, desarrollado por Preferred Networks (PFN). Está construido sobre PLaMo 3 NICT, un modelo preentrenado fruto de la investigación conjunta entre PFN y el National Institute of Information and Communications Technology (NICT) de Japón, y posteriormente afinado con decenas de miles de millones de tokens de datos orientados a traducción. El resultado es un modelo especializado exclusivamente en traducción, no en diálogo.

El modelo cubre 53 idiomas, admite contexto y glosarios adicionales como entrada, y permite elegir entre estilo llano y estilo cortés en la salida en japonés. La longitud máxima durante el entrenamiento fue de 32.768 tokens combinando entrada y salida, lo que permite traducir pasajes largos en una sola pasada. Con 890 millones de parámetros reales, esta versión MLX-4bit está pensada para ejecutarse de forma eficiente en hardware Apple Silicon mediante la librería MLX.

Su relevancia actual radica en que ofrece calidad de traducción de nivel competitivo en un tamaño muy reducido y con licencia comunitaria que permite uso personal, académico y no comercial sin registro previo, lo que facilita su integración en aplicaciones locales y pipelines de traducción de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (PLaMo 3 NICT), especializado en traducción |
| Parametros totales | 890.344.960 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (entrada + salida combinadas durante entrenamiento) |
| Tipos de cuantizacion | 4 bits (MLX-4bit); el modelo base ofrece BF16, FP8, W4A16, W4AFP8, NVFP4, GGUF y MLX |
| Idiomas soportados | 53 idiomas (ar, az, be, bg, bn, ca, ceb, de, en, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, ja, jv, ka, kk, km, ko, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, si, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, zh) |
| Licencia | PLaMo Community License |
| Formato de pesos | safetensors (MLX), librería mlx; repo de 1.0 GB |

## Arquitectura y entrenamiento

El modelo se basa en PLaMo 3 NICT, un transformer decoder-only preentrenado por PFN y NICT. Sobre esa base, PFN realizó un entrenamiento adicional con decenas de miles de millones de tokens de datos centrados en traducción, lo que da lugar a un modelo dedicado exclusivamente a la tarea de traducción. No se trata de un modelo instruido para chat ni para seguir instrucciones: cualquier texto de entrada se interpreta como material a traducir, incluso si contiene órdenes.

La longitud máxima manejada durante el entrenamiento fue de 32.768 tokens sumando entrada y salida. El modelo admite contexto circundante y glosarios como parte de la entrada, y en el caso del japonés permite seleccionar entre estilo llano y estilo cortés en la salida. La información disponible no detalla la composición exacta del dataset, el uso de RLHF/DPO ni innovaciones de decodificación específicas. Esta variante MLX-4bit aplica cuantización a 4 bits de los pesos para su ejecución con MLX en hardware Apple.

## Capacidades

- Traducción entre 53 idiomas, incluyendo pares como japonés-inglés, inglés-chino, español-alemán y combinaciones con lenguas de bajos recursos como ceb, sw, ka o my.
- Traducción de pasajes largos en una sola pasada gracias a la ventana de 32.768 tokens combinados de entrada y salida.
- Uso de contexto circundante para desambiguar la traducción de fragmentos.
- Uso de glosarios para forzar terminología concreta en la salida.
- Selección de estilo de salida en japonés: llano o cortés.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No está instruido para diálogo ni para seguir instrucciones.
- Capacidad multilingüe amplia limitada a la tarea de traducción.

## Casos de uso

- Traducción de documentación técnica en local: el modelo puede traducir manuales y guías largas en una sola pasada dentro de la ventana de 32.768 tokens, ejecutándose en un Mac con MLX sin depender de servicios en la nube.
- Localización de productos con glosario: al aceptar glosarios como entrada, se puede forzar terminología de marca o términos técnicos consistentes en la traducción de interfaz y materiales de marketing.
- Traducción de subtítulos y guiones: el uso de contexto circundante permite traducir diálogos manteniendo coherencia entre líneas consecutivas, útil para series y vídeos.
- Atención al cliente multilingüe interna: traducción de tickets y correos entre 53 idiomas para equipos de soporte que operan en varias regiones, con estilo cortés en japonés cuando se requiera formalidad.
- Traducción de artículos académicos y preprints: el modelo traduce textos largos de investigación entre inglés y japonés o español, y el contexto adicional ayuda a resolver terminología especializada.
- Procesamiento por lotes en pipelines de datos: al ser un modelo de 0,8B en 4 bits, se puede desplegar en Apple Silicon para traducir grandes volúmenes de texto de forma económica antes de indexarlos o analizarlos.
- Traducción de correspondencia legal o administrativa: el glosario y el estilo cortés en japonés permiten adaptar el registro a comunicaciones formales.

## Benchmarks y rendimiento

La model card indica que PLaMo 3 Translate supera a los LLM especializados en traducción comparados (TranslateGemma y HY-MT2) en todas las métricas de la figura publicada, incluso con el modelo de 2B. Las métricas empleadas son:

| Evaluacion | Metrica |
|---|---|
| Japones-ingles | Media de PFTB, SaaS y WMT24++ COMET-22 |
| Japones frente a 14 idiomas | Media de FLORES+ chrF++ en ambas direcciones |
| Ingles frente a 14 idiomas | Media de FLORES+ chrF++ en ambas direcciones |

Los 15 idiomas evaluados en FLORES+ son: japonés, inglés, árabe, indonesio, italiano, neerlandés, coreano, español, tailandés, chino simplificado y tradicional, alemán, francés, vietnamita y ruso. No se han publicado los valores numéricos concretos de los benchmarks en la información disponible; solo se describe la comparación gráfica.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de una cuantización a 4 bits de un modelo de 890M de parámetros, el peso ocupa aproximadamente 0,5 GB; el repo completo es de 1,0 GB. La memoria necesaria para el contexto de 32.768 tokens añade overhead adicional no especificado.
- GPU recomendadas: hardware Apple Silicon con soporte MLX (series M1, M2, M3, M4 y posteriores). No está pensado para GPU NVIDIA en este formato.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; el formato MLX no aplica a GPU de consumo NVIDIA.
- Opciones de despliegue: mlx-lm y MLX. Para otros entornos existen variantes GGUF (llama.cpp/Ollama), W4A16, W4AFP8, NVFP4, FP8 y BF16 en repositorios separados.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formatos |
|---|---|---|---|---|---|
| PLaMo 3 Translate 0.8B MLX-4bit | 890M | 32.768 | 53 | PLaMo Community License | MLX-4bit, safetensors |
| PLaMo 3 Translate 2B | no disponible | 32.768 | 53 | PLaMo Community License | BF16, FP8, W4A16, W4AFP8, NVFP4, GGUF, MLX |
| TranslateGemma | no disponible | no disponible | no disponible | no disponible | no disponible |
| HY-MT2 | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona TranslateGemma y HY-MT2 como modelos de traducción comparados, pero no se proporcionan sus especificaciones ni resultados numéricos en la información disponible.

## Limitaciones y advertencias

- El modelo está dedicado exclusivamente a traducción: no está instruido para diálogo ni para seguir instrucciones, y trata cualquier texto de entrada como material a traducir.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- La ventana de 32.768 tokens es la suma de entrada y salida; pasajes más largos deben dividirse.
- Riesgo de alucinación y de errores en idiomas de bajos recursos no cuantificado en la información disponible.
- La licencia PLaMo Community License permite uso personal, académico y no comercial sin registro, pero el uso comercial está sujeto a condiciones adicionales que deben consultarse en el enlace de licencia.
- Esta variante MLX-4bit está limitada a hardware Apple Silicon con MLX; para otros entornos debe recurrirse a las variantes alternativas del modelo base.
- No se han publicado datos sobre sesgos específicos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pfnet/plamo-3-translate-0.8b-MLX-4bit
- Modelo base BF16: https://huggingface.co/pfnet/plamo-3-translate-0.8b
- Variante FP8: https://huggingface.co/pfnet/plamo-3-translate-0.8b-FP8
- Variante W4A16: https://huggingface.co/pfnet/plamo-3-translate-0.8b-W4A16
- Variante W4AFP8: https://huggingface.co/pfnet/plamo-3-translate-0.8b-W4AFP8
- Variante NVFP4: https://huggingface.co/pfnet/plamo-3-translate-0.8b-NVFP4
- Variante GGUF: https://huggingface.co/pfnet/plamo-3-translate-0.8b-GGUF
- Modelo 2B: https://huggingface.co/pfnet/plamo-3-translate-2b
- Modelo 8B: https://huggingface.co/pfnet/plamo-3-translate-8b
- Modelo 31B: https://huggingface.co/pfnet/plamo-3-translate-31b
- Blog técnico: https://www.preferred.jp/en/blog/tech/plamo-3-translate-weight-release
- Licencia PLaMo Community License: https://plamo.preferredai.jp/info/plamo-community-license-en
- Repositorio MLX: https://github.com/ml-explore/mlx
- README en japonés: https://huggingface.co/pfnet/plamo-3-translate-0.8b-MLX-4bit/blob/main/README_ja.md
