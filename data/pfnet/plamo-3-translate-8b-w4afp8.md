# pfnet/plamo-3-translate-8b-W4AFP8

## Resumen

PLaMo 3 Translate 8B W4AFP8 es la variante cuantizada del modelo de traducción especializado PLaMo 3 Translate 8B, desarrollado por Preferred Networks (PFN). Se construye sobre PLaMo 3 NICT, un modelo preentrenado fruto de la investigación conjunta entre PFN y el National Institute of Information and Communications Technology (NICT) de Japón, y se ha entrenado adicionalmente con decenas de miles de millones de tokens de datos orientados a traducción. El resultado es un modelo de 8.531.750.912 parámetros (8B) capaz de traducir entre 53 idiomas con calidad de referencia.

La relevancia de esta variante concreta radica en su formato de cuantización W4AFP8: pesos en INT4 y activaciones en FP8, gestionado mediante compressed-tensors y compatible con vLLM. Esto reduce el espacio de almacenamiento a aproximadamente 5,7 GB frente a los ~17 GB del BF16, manteniendo el mismo comando de lanzamiento en vLLM que la versión BF16. Es, por tanto, una opción atractiva para despliegues con VRAM limitada o para servir traducción a alto throughput.

El modelo no es un asistente conversacional: está dedicado exclusivamente a traducción y no ha recibido ajuste de instrucciones para diálogo u otras tareas. Cualquier texto de entrada se trata como material a traducir, incluso si contiene instrucciones. La longitud máxima durante el entrenamiento fue de 32.768 tokens combinando entrada y salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia PLaMo 3), con código personalizado (`custom_code`) |
| Parametros totales | 8.531.750.912 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (entrada + salida combinadas, máximo de entrenamiento) |
| Tipos de cuantizacion | W4AFP8 (pesos INT4, activaciones FP8); el modelo base dispone además de FP8, W4A16, NVFP4, GGUF y MLX-4bit |
| Idiomas soportados | 53 idiomas: ar, az, be, bg, bn, ca, ceb, de, en, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, ja, jv, ka, kk, km, ko, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, si, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, zh |
| Licencia | PLaMo Community License (uso no comercial gratuito; uso comercial sujeto a condiciones) |
| Formato de pesos | safetensors con compressed-tensors (INT4/FP8), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia PLaMo 3, distribuido con código personalizado (`custom_code`) y pesos en safetensors. El modelo base PLaMo 3 NICT se desarrolló mediante investigación conjunta entre PFN y NICT; sobre él se realizó un entrenamiento adicional con decenas de miles de millones de tokens de datos centrados en traducción, lo que especializa el modelo para la tarea y no para instrucciones generales. La ventana de entrenamiento alcanza los 32.768 tokens sumando entrada y salida, lo que permite traducir pasajes largos de una sola vez siempre que el total no exceda ese límite.

La innovación técnica más destacable de esta variante es la cuantización W4AFP8: pesos en INT4 y activaciones en FP8, implementada con compressed-tensors y compatible con vLLM sin cambios en el comando de lanzamiento respecto a BF16. Esta combinación busca reducir el coste de memoria y aumentar el throughput manteniendo la calidad de traducción. Además, el modelo admite contexto circundante y glosarios como entradas auxiliares, y permite elegir entre estilo llano y cortés para la salida en japonés.

## Capacidades

- Traducción entre 53 idiomas, incluyendo combinaciones con japonés, inglés, español, chino, árabe, coreano, tailandés, vietnamita y ruso, entre otros.
- Traducción de pasajes largos en una sola pasada, hasta 32.768 tokens combinando entrada y salida.
- Uso de contexto circundante para desambiguar y mejorar la coherencia de la traducción.
- Uso de glosarios para forzar terminología concreta.
- Selección de estilo de salida en japonés: llano o cortés.
- Capacidades multilingües amplias (53 idiomas), con evaluación específica en 15 de ellos.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.
- No es un modelo de chat: no sigue instrucciones y trata cualquier entrada como texto a traducir.

## Casos de uso

- Traducción automática de documentación técnica: el modelo puede procesar secciones completas de manuales o guías dentro de su ventana de 32.768 tokens, manteniendo coherencia terminológica mediante glosarios, lo que resulta adecuado para equipos que localizan documentación a varios idiomas.
- Localización de productos y software: con soporte para 53 idiomas y control de estilo en japonés, se puede usar para traducir cadenas de interfaz, textos de marketing y materiales de soporte, aplicando glosarios para respetar la terminología de marca.
- Traducción de artículos y contenido editorial: la capacidad de tener en cuenta el contexto circundante permite traducir párrafos con referencias anafóricas y ambigüedades, algo útil en medios digitales y editoriales que publican en varios idiomas.
- Atención al cliente multilingüe: integrado en un pipeline de traducción previa o posterior a un sistema de gestión de tickets, el modelo puede traducir conversaciones y correos entre clientes y agentes en distintos idiomas, aprovechando su cobertura de 53 lenguas.
- Subtitulado y traducción de transcripciones: para contenidos de audio ya transcritos, el modelo puede traducir segmentos largos de una vez, manteniendo la coherencia entre intervenciones gracias al contexto compartido.
- Investigación lingüística y evaluación de sistemas de traducción: al ser un modelo especializado con evaluación publicada en FLORES+, PFTB, SaaS y WMT24++, sirve como referencia o componente en estudios comparativos de traducción automática.
- Despliegue en infraestructura con VRAM limitada: la cuantización W4AFP8 reduce el peso a unos 5,7 GB, lo que permite servir el modelo en GPUs de gama media o en instancias con memoria ajustada mediante vLLM, manteniendo el mismo comando que la versión BF16.

## Benchmarks y rendimiento

La model card incluye una figura comparativa de calidad de traducción frente a TranslateGemma y HY-MT2, pero no se proporcionan los valores numéricos en la información disponible. Los ejes de evaluación son:

| Evaluación | Métrica | Idiomas |
|---|---|---|
| Japonés–inglés | Media de COMET-22 en PFTB, SaaS y WMT24++ | ja, en |
| Japonés y 14 idiomas | Media de FLORES+ chrF++ en ambas direcciones | ja + 14 idiomas |
| Inglés y 14 idiomas | Media de FLORES+ chrF++ en ambas direcciones | en + 14 idiomas |

Los 15 idiomas seleccionados para FLORES+ son: japonés, inglés, árabe, indonesio, italiano, neerlandés, coreano, español, tailandés, chino simplificado y tradicional, alemán, francés, vietnamita y ruso. La model card afirma que incluso el modelo de 2B supera a los LLM especializados en traducción comparados en todas las métricas de la figura, pero no se han publicado los valores numéricos concretos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 5,7 GB en W4AFP8 (pesos INT4), por lo que se necesita aproximadamente 6–8 GB de VRAM para pesos y overhead de activaciones FP8 y KV cache; con contexto de 32.768 tokens la VRAM adicional por KV cache puede ser significativa.
- GPU recomendadas: tarjetas con soporte de FP8 e INT4, como NVIDIA H100, H200, L40S o A100 (esta última con soporte parcial de FP8 según generación); para servir a mayor escala, GPUs de centro de datos con vLLM.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 (24 GB), RTX 4080 (16 GB) y modelos con 8–12 GB, siempre que el backend soporte la cuantización W4AFP8; conviene verificar la compatibilidad de compressed-tensors en el runtime elegido.
- Opciones de despliegue: vLLM es el backend indicado explícitamente por el autor, con el mismo comando que la versión BF16; también transformers con `custom_code`. Para otras opciones (llama.cpp, Ollama, TGI) no se indica soporte en la información disponible; el modelo base ofrece variantes GGUF y MLX-4bit si se necesita ese formato.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formatos |
|---|---|---|---|---|---|
| PLaMo 3 Translate 8B W4AFP8 | 8,53B | 32.768 (entrada+salida) | 53 | PLaMo Community License | safetensors W4AFP8 |
| PLaMo 3 Translate 8B (BF16) | 8B | 32.768 (entrada+salida) | 53 | PLaMo Community License | safetensors BF16, FP8, W4A16, NVFP4, GGUF, MLX |
| PLaMo 3 Translate 2B | 2B | 32.768 (entrada+salida) | 53 | PLaMo Community License | safetensors, cuantizaciones, GGUF, MLX |
| TranslateGemma | no disponible | no disponible | no disponible | no disponible | no disponible |
| HY-MT2 | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona TranslateGemma y HY-MT2 como modelos de traducción comparados en la figura de benchmarks, pero no se detallan sus especificaciones en la información disponible. Dentro de la propia familia PLaMo 3 Translate, las alternativas directas son las versiones de 0,8B, 2B y 31B, disponibles en BF16, FP8, W4A16, W4AFP8, NVFP4, GGUF y MLX-4bit.

## Limitaciones y advertencias

- El modelo está dedicado exclusivamente a traducción y no ha sido ajustado para diálogo ni para seguir instrucciones; cualquier instrucción incluida en la entrada se tratará como texto a traducir.
- No dispone de tool calling, agentes, razonamiento multi-paso, visión ni audio.
- El límite de 32.768 tokens es combinado de entrada y salida; los textos más largos deben dividirse, lo que puede afectar a la coherencia entre fragmentos.
- La licencia PLaMo Community License permite uso personal, académico y no comercial sin registro, pero el uso comercial está sujeto a condiciones que deben revisarse en el enlace oficial.
- Riesgo de alucinación y de errores de traducción en dominios muy especializados o con terminología no cubierta por glosarios; se recomienda validación humana en contextos críticos.
- Los sesgos concretos no se detallan en la información disponible; como modelo entrenado con datos multilingües, puede reflejar sesgos presentes en dichos datos.
- La cuantización W4AFP8 puede introducir degradación de calidad frente a BF16; no se han publicado métricas comparativas de calidad entre variantes en la información disponible.
- El soporte de la cuantización depende del backend (vLLM con compressed-tensors); otros runtimes pueden no estar soportados.
- La model card no proporciona cifras numéricas de benchmarks, solo una figura comparativa, lo que limita la verificación independiente del rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pfnet/plamo-3-translate-8b-W4AFP8
- Modelo base BF16: https://huggingface.co/pfnet/plamo-3-translate-8b
- Variante FP8: https://huggingface.co/pfnet/plamo-3-translate-8b-FP8
- Variante W4A16: https://huggingface.co/pfnet/plamo-3-translate-8b-W4A16
- Variante NVFP4: https://huggingface.co/pfnet/plamo-3-translate-8b-NVFP4
- Variante GGUF: https://huggingface.co/pfnet/plamo-3-translate-8b-GGUF
- Variante MLX-4bit: https://huggingface.co/pfnet/plamo-3-translate-8b-MLX-4bit
- Modelo de 31B (BF16): https://huggingface.co/pfnet/plamo-3-translate-31b
- Modelo de 2B (BF16): https://huggingface.co/pfnet/plamo-3-translate-2b
- Modelo de 0,8B (BF16): https://huggingface.co/pfnet/plamo-3-translate-0.8b
- Blog técnico de PFN: https://www.preferred.jp/en/blog/tech/plamo-3-translate-weight-release
- Licencia PLaMo Community License (inglés): https://plamo.preferredai.jp/info/plamo-community-license-en
- README en japonés: https://huggingface.co/pfnet/plamo-3-translate-8b-W4AFP8/blob/main/README_ja.md
