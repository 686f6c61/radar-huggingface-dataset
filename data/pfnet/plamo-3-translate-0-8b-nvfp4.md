# pfnet/plamo-3-translate-0.8b-NVFP4

## Resumen

PLaMo 3 Translate 0.8B NVFP4 es una versión cuantizada en NVFP4 (pesos y activaciones en coma flotante de 4 bits) del modelo de traducción PLaMo 3 Translate 0.8B, desarrollado por Preferred Networks (PFN). El modelo base se construye sobre PLaMo 3 NICT, un modelo preentrenado fruto de la investigación conjunta entre PFN y el National Institute of Information and Communications Technology (NICT) de Japón, y se ha entrenado adicionalmente con decenas de miles de millones de tokens de datos orientados a traducción.

El modelo está especializado exclusivamente en traducción y cubre 53 idiomas, con especial énfasis en la calidad japonés-inglés y en combinaciones multilingües. Admite contexto adicional y glosarios para desambiguar terminología, y permite elegir entre estilo llano y estilo cortés en las salidas en japonés. La longitud máxima de entrenamiento fue de 32.768 tokens sumando entrada y salida.

Esta variante NVFP4 resulta relevante porque reduce el peso del repositorio a aproximadamente 1 GB para 890 millones de parámetros, lo que facilita el despliegue en GPUs con poca memoria y en hardware Blackwell con aceleración nativa de FP4, manteniendo el mismo comando de lanzamiento en vLLM que la versión BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia PLaMo 3, código personalizado `plamo3`) |
| Parametros totales | 890.344.960 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (entrada + salida combinadas durante entrenamiento) |
| Tipos de cuantizacion | NVFP4 (pesos y activaciones en FP4, formato compressed-tensors) |
| Idiomas soportados | 53 idiomas (ar, az, be, bg, bn, ca, ceb, de, en, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, ja, jv, ka, kk, km, ko, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, si, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, zh) |
| Licencia | PLaMo Community License |
| Formato de pesos | safetensors (compressed-tensors, NVFP4) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia PLaMo 3, con 890 millones de parámetros y un máximo de 32.768 tokens combinando entrada y salida. El modelo base PLaMo 3 Translate 0.8B parte de PLaMo 3 NICT, un modelo preentrenado desarrollado conjuntamente por PFN y NICT, y se afinó posteriormente con decenas de miles de millones de tokens de datos centrados en traducción. No se detalla en la información disponible la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación principal de esta variante es la cuantización NVFP4 de pesos y activaciones mediante el formato compressed-tensors, con soporte para vLLM. En GPUs anteriores a NVIDIA Blackwell puede ejecutarse la misma ruta de activación FP4 que en la evaluación oficial añadiendo los parámetros `--linear-backend=emulation --enforce-eager`. El modelo no está afinado para instrucciones ni para diálogo: cualquier texto de entrada se trata como material a traducir, incluidas las posibles instrucciones que contenga.

## Capacidades

- Traducción entre 53 idiomas, con calidad destacada en japonés-inglés y en combinaciones multilingües.
- Uso de contexto circundante para desambiguar la traducción de fragmentos.
- Soporte de glosarios para imponer terminología concreta.
- Selección de estilo de salida en japonés: llano o cortés.
- Traducción de pasajes largos en una sola pasada, siempre que entrada y salida no superen los 32.768 tokens.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No soporta visión ni audio.
- No es un modelo de chat ni sigue instrucciones: cualquier texto se interpreta como contenido a traducir.

## Casos de uso

- Localización de documentación técnica: el modelo puede traducir manuales y guías largas en una sola pasada gracias a su ventana de 32.768 tokens combinados, manteniendo coherencia terminológica mediante glosarios.
- Traducción de sitios web y aplicaciones multilingües: con 53 idiomas cubiertos, se puede integrar como servicio de traducción en pipelines de contenido para generar versiones en árabe, hindi, coreano, tailandés o vietnamita, entre otros.
- Atención al cliente multilingüe: traducción de mensajes entrantes y salientes en soporte por correo o chat, usando el contexto de la conversación para resolver ambigüedades.
- Subtitulado y traducción de contenido audiovisual: traducción de guiones y subtítulos por segmentos, con control del estilo cortés en japonés para registros formales.
- Traducción jurídica y administrativa con glosario: imposición de terminología corporativa o legal mediante el mecanismo de glosario para mantener consistencia en contratos y comunicaciones oficiales.
- Procesamiento por lotes en infraestructura con GPUs de gama media: el tamaño reducido (aproximadamente 1 GB) permite desplegar el modelo en vLLM sobre GPUs con poca VRAM y procesar grandes volúmenes de texto a bajo coste.
- Investigación en traducción automática: evaluación y experimentación con un modelo especializado de 0.8B que compite con modelos mayores en métricas COMET-22 y chrF++.

## Benchmarks y rendimiento

La model card incluye una figura comparativa con TranslateGemma y HY-MT2, pero no proporciona los valores numéricos en texto. Los ejes de evaluación son:

| Evaluación | Métrica | Idiomas |
|---|---|---|
| Japonés-inglés | Media de PFTB, SaaS y WMT24++ COMET-22 | ja-en |
| Japonés y 14 idiomas | Media de FLORES+ chrF++ en ambas direcciones | ja + ar, en, id, it, nl, ko, es, th, zh (simplificado y tradicional), de, fr, vi, ru |
| Inglés y 14 idiomas | Media de FLORES+ chrF++ en ambas direcciones | en + ar, id, it, nl, ko, es, th, zh, de, fr, vi, ru, ja |

La model card afirma que incluso el modelo de 2B supera a los LLM especializados en traducción comparados en todas las métricas de la figura. No se han publicado los valores numéricos concretos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1 GB para los pesos NVFP4, más overhead de activaciones y KV cache; con contexto de 32.768 tokens el consumo de KV cache crece de forma apreciable.
- GPU recomendadas: GPUs NVIDIA Blackwell (serie RTX 50, B200, GB200) para aceleración nativa FP4; en GPUs anteriores se puede usar la ruta de emulación con `--linear-backend=emulation --enforce-eager`.
- Cabe en GPUs de consumo: sí, en cualquier GPU con al menos 2-4 GB de VRAM libre, incluidas RTX 3060, RTX 4060, RTX 4090 y superiores.
- Opciones de despliegue: vLLM (soporte nativo del formato NVFP4 y compressed-tensors), transformers con `trust_remote_code=True`. Existe una variante GGUF en el repositorio `pfnet/plamo-3-translate-0.8b-GGUF` para llama.cpp/Ollama y una variante MLX-4bit para Apple Silicon.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formatos |
|---|---|---|---|---|---|
| PLaMo 3 Translate 0.8B NVFP4 | 0,89B | 32.768 (entrada + salida) | 53 | PLaMo Community License | safetensors NVFP4, GGUF, MLX |
| PLaMo 3 Translate 2B | 2B (aprox.) | 32.768 (entrada + salida) | 53 | PLaMo Community License | BF16, FP8, W4A16, W4AFP8, NVFP4, GGUF, MLX |
| TranslateGemma | no disponible | no disponible | no disponible | no disponible | no disponible |
| HY-MT2 | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card cita TranslateGemma y HY-MT2 como modelos comparados en las evaluaciones de calidad de traducción, pero no detalla sus parámetros, contexto ni licencia en la información disponible.

## Limitaciones y advertencias

- El modelo está dedicado exclusivamente a traducción: no sigue instrucciones ni mantiene diálogo, y trata cualquier texto como material a traducir, incluidas posibles instrucciones maliciosas en la entrada.
- No dispone de tool calling, agentes ni razonamiento multi-paso.
- La ventana de 32.768 tokens es combinada de entrada y salida; los textos más largos deben dividirse.
- Riesgo de alucinación en terminología especializada si no se proporciona glosario, especialmente en pares de idiomas con menos datos.
- La licencia PLaMo Community License permite uso personal, académico y no comercial sin registro previo, pero impone condiciones para uso comercial que deben revisarse en el enlace oficial.
- La cuantización NVFP4 puede introducir una degradación de calidad respecto a la versión BF16; conviene validar en el dominio concreto de uso.
- En GPUs anteriores a Blackwell, la ruta de emulación FP4 puede reducir el rendimiento respecto a la ejecución nativa.
- No se han publicado métricas numéricas de sesgo en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pfnet/plamo-3-translate-0.8b-NVFP4
- Modelo base BF16: https://huggingface.co/pfnet/plamo-3-translate-0.8b
- Variante FP8: https://huggingface.co/pfnet/plamo-3-translate-0.8b-FP8
- Variante W4A16: https://huggingface.co/pfnet/plamo-3-translate-0.8b-W4A16
- Variante W4AFP8: https://huggingface.co/pfnet/plamo-3-translate-0.8b-W4AFP8
- Variante GGUF: https://huggingface.co/pfnet/plamo-3-translate-0.8b-GGUF
- Variante MLX-4bit: https://huggingface.co/pfnet/plamo-3-translate-0.8b-MLX-4bit
- Modelo 2B: https://huggingface.co/pfnet/plamo-3-translate-2b
- Modelo 8B: https://huggingface.co/pfnet/plamo-3-translate-8b
- Modelo 31B: https://huggingface.co/pfnet/plamo-3-translate-31b
- Blog técnico: https://www.preferred.jp/en/blog/tech/plamo-3-translate-weight-release
- Licencia PLaMo Community License: https://plamo.preferredai.jp/info/plamo-community-license-en
