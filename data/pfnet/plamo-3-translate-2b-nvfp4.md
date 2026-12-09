# pfnet/plamo-3-translate-2b-NVFP4

## Resumen

PLaMo 3 Translate 2B NVFP4 es la variante cuantizada a NVFP4 (pesos y activaciones en coma flotante de 4 bits) del modelo de traducción PLaMo 3 Translate 2B, desarrollado por Preferred Networks (PFN). El modelo base se construye sobre PLaMo 3 NICT, un modelo preentrenado fruto de la investigación conjunta entre PFN y el National Institute of Information and Communications Technology (NICT) de Japón, y se ha entrenado adicionalmente con decenas de miles de millones de tokens de datos centrados en traducción.

Se trata de un modelo especializado exclusivamente en traducción, con 1.860.166.336 parámetros y soporte para 53 idiomas, incluyendo el castellano. No está ajustado para instrucciones ni para diálogo: cualquier texto de entrada se trata como material a traducir, incluso si contiene instrucciones. Esta característica lo hace predecible en producción, pero lo descarta para tareas conversacionales.

La relevancia de esta variante NVFP4 radica en que reduce el peso del repositorio a 2,4 GB y permite aprovechar las unidades de cómputo FP4 de las GPU NVIDIA Blackwell, manteniendo el mismo comando de lanzamiento en vLLM que la versión BF16. Para GPU anteriores a Blackwell, el autor documenta un modo de emulación de la ruta de activaciones FP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia PLaMo 3, derivada de PLaMo 3 NICT); requiere `custom_code` |
| Parametros totales | 1.860.166.336 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en entrenamiento (entrada y salida combinadas) |
| Tipos de cuantizacion | NVFP4 (pesos y activaciones a 4 bits); el modelo base ofrece BF16, FP8, W4A16, W4AFP8, GGUF y MLX-4bit |
| Idiomas soportados | 53 idiomas: ar, az, be, bg, bn, ca, ceb, de, en, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, ja, jv, ka, kk, km, ko, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, si, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, zh |
| Licencia | PLaMo Community License (uso no comercial gratuito; uso comercial sujeto a condiciones) |
| Formato de pesos | safetensors con `compressed-tensors`; compatible con vLLM |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia PLaMo 3, construido sobre PLaMo 3 NICT, un modelo preentrenado desarrollado conjuntamente por PFN y NICT. Sobre esa base, PFN realizó un entrenamiento adicional con decenas de miles de millones de tokens de datos específicos de traducción. La ventana máxima durante el entrenamiento fue de 32.768 tokens contando entrada y salida de forma conjunta, lo que permite traducir pasajes largos en una sola pasada siempre que el total no exceda ese límite.

La variante NVFP4 aplica cuantización de pesos y activaciones a 4 bits en formato NVFP4 mediante la librería `compressed-tensors`, pensada para las unidades de tensor FP4 de las GPU NVIDIA Blackwell. En GPU anteriores a Blackwell, el autor indica que puede reproducirse la misma ruta de activaciones FP4 que en su evaluación añadiendo `--linear-backend=emulation --enforce-eager` al lanzamiento en vLLM. No se detalla en la información disponible la composición exacta del dataset ni si hubo etapas de RLHF o DPO; el modelo no está ajustado para seguir instrucciones.

## Capacidades

- Traducción entre 53 idiomas, incluyendo combinaciones con castellano, catalán y euskera.
- Traducción de pasajes largos en una sola pasada, hasta 32.768 tokens combinados de entrada y salida.
- Uso de contexto circundante para desambiguar la traducción.
- Soporte de glosario para imponer terminología concreta.
- Selección de estilo de salida en japonés: llano o cortés.
- Traducción bidireccional entre cualquier par de los idiomas soportados (la evaluación pública cubre japonés e inglés contra otros 14 idiomas).
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No soporta modo thinking, visión ni audio.
- No está ajustado para seguir instrucciones: el texto de entrada se traduce, no se obedece.

## Casos de uso

- Localización de documentación técnica: el modelo traduce manuales y guías largas en una sola pasada gracias a su ventana de 32.768 tokens combinados, manteniendo coherencia terminológica si se le pasa un glosario con los términos del producto.
- Traducción de artículos y prensa multilingüe: con 53 idiomas y soporte de contexto circundante, encaja en pipelines editoriales que necesitan versiones en castellano, catalán o euskera de contenidos originales en inglés, japonés o coreano.
- Subtitulado y doblaje asistido: la capacidad de recibir contexto previo permite traducir diálogos manteniendo referencias y registro, y el modo de estilo cortés en japonés resulta útil en contenido audiovisual dirigido a ese mercado.
- Atención al cliente multilingüe: se puede desplegar como servicio de traducción previo o posterior a un LLM conversacional, traduciendo mensajes de usuario y respuestas con terminología fija mediante glosario, sin riesgo de que el modelo obedezca instrucciones incrustadas en el texto.
- Traducción de contratos y textos legales con glosario: la imposición de terminología controlada y el tratamiento del texto como material a traducir (no como instrucciones) reducen el riesgo de manipulación por prompt injection en documentos de terceros.
- Procesamiento por lotes de alto rendimiento: la variante NVFP4 ocupa 2,4 GB de repositorio y aprovecha FP4 en Blackwell, lo que permite servir muchos flujos de traducción concurrentes en una sola GPU con vLLM.
- Traducción en el borde o en estaciones de trabajo: con 1,86 mil millones de parámetros, cabe en GPU de consumo y puede ejecutarse en local para flujos con requisitos de privacidad, usando la variante GGUF o MLX del modelo base cuando no haya GPU NVIDIA.

## Benchmarks y rendimiento

La model card publica gráficas comparativas (no tablas numéricas) frente a TranslateGemma y HY-MT2, con las siguientes métricas agregadas:

| Evaluacion | Metricas | Cobertura |
|---|---|---|
| Japones-ingles | Media de PFTB, SaaS y WMT24++ COMET-22 | Par ja-en |
| Japones y 14 idiomas | Media de FLORES+ chrF++ en ambas direcciones | ja contra ar, en, id, it, nl, ko, es, th, zh (simplificado y tradicional), de, fr, vi, ru |
| Ingles y 14 idiomas | Media de FLORES+ chrF++ en ambas direcciones | en contra los mismos 14 idiomas |

El autor afirma que el modelo de 2B supera a los LLM especializados en traducción comparados en todas las métricas de la figura, pero no se proporcionan los valores numéricos en la información disponible. No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: en NVFP4, los pesos ocupan aproximadamente 1 GB (2,4 GB de repositorio incluyen otros artefactos); con overhead de activaciones y caché KV para 32.768 tokens, se recomienda al menos 4-6 GB de VRAM para uso cómodo.
- GPU recomendadas: NVIDIA Blackwell (B200, RTX 50) para aprovechar las unidades FP4 de forma nativa; en GPU anteriores (A100, H100, RTX 4090) funciona con `--linear-backend=emulation --enforce-eager`, con menor rendimiento.
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más; para FP4 nativo se requiere una GPU Blackwell.
- Opciones de despliegue: vLLM es la vía documentada por el autor, con el mismo comando que la versión BF16; el modelo base ofrece además GGUF (llama.cpp, Ollama) y MLX-4bit para Apple Silicon.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formatos |
|---|---|---|---|---|---|
| PLaMo 3 Translate 2B NVFP4 | 1,86 B | 32.768 (entrada + salida) | 53 | PLaMo Community License | safetensors NVFP4, vLLM |
| PLaMo 3 Translate 2B (BF16) | 1,86 B | 32.768 (entrada + salida) | 53 | PLaMo Community License | safetensors, GGUF, MLX |
| TranslateGemma | no disponible | no disponible | no disponible | no disponible | no disponible |
| HY-MT2 | no disponible | no disponible | no disponible | no disponible | no disponible |

TranslateGemma y HY-MT2 aparecen como referencias en las gráficas de benchmarks del autor, pero no se dispone de sus especificaciones en la información proporcionada. Dentro de la propia familia, PFN ofrece versiones de 0,8B, 8B y 31B con los mismos formatos, lo que permite escalar según requisitos de calidad y presupuesto de cómputo.

## Limitaciones y advertencias

- El modelo no está ajustado para instrucciones ni diálogo: cualquier instrucción contenida en el texto de entrada se traduce en lugar de obedecerse. No debe usarse como chatbot ni como agente.
- Riesgo de alucinación y de deriva terminológica en textos muy especializados sin glosario; conviene validar con revisión humana en dominios legales, médicos o financieros.
- Límite estricto de 32.768 tokens combinados de entrada y salida: los pasajes más largos deben dividirse, lo que puede romper la coherencia entre fragmentos.
- La evaluación pública se limita a 15 idiomas (japonés, inglés y 14 más); el rendimiento en el resto de los 53 idiomas no está cuantificado en la información disponible.
- La licencia PLaMo Community License permite uso personal, académico y no comercial sin registro previo, pero el uso comercial está sujeto a condiciones adicionales que deben revisarse antes de desplegar en producción.
- La cuantización NVFP4 puede introducir una degradación de calidad frente a BF16 no cuantificada en la información disponible; el autor no publica métricas comparativas entre formatos.
- El modelo requiere `custom_code` y `trust_remote_code` en transformers, lo que implica ejecutar código del autor.
- El rendimiento en GPU anteriores a Blackwell depende de emulación FP4, con coste adicional no especificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pfnet/plamo-3-translate-2b-NVFP4
- Modelo base BF16: https://huggingface.co/pfnet/plamo-3-translate-2b
- Blog técnico de PFN: https://www.preferred.jp/en/blog/tech/plamo-3-translate-weight-release
- Licencia PLaMo Community: https://plamo.preferredai.jp/info/plamo-community-license-en
- Variante FP8: https://huggingface.co/pfnet/plamo-3-translate-2b-FP8
- Variante W4A16: https://huggingface.co/pfnet/plamo-3-translate-2b-W4A16
- Variante W4AFP8: https://huggingface.co/pfnet/plamo-3-translate-2b-W4AFP8
- Variante GGUF: https://huggingface.co/pfnet/plamo-3-translate-2b-GGUF
- Variante MLX-4bit: https://huggingface.co/pfnet/plamo-3-translate-2b-MLX-4bit
- Modelo de 0,8B: https://huggingface.co/pfnet/plamo-3-translate-0.8b
- Modelo de 8B: https://huggingface.co/pfnet/plamo-3-translate-8b
- Modelo de 31B: https://huggingface.co/pfnet/plamo-3-translate-31b
