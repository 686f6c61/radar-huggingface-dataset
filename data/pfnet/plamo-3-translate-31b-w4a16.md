# pfnet/plamo-3-translate-31b-W4A16

## Resumen

PLaMo 3 Translate 31B W4A16 es la variante cuantizada a INT4 (pesos INT4, activaciones BF16) del modelo de traducción especializado PLaMo 3 Translate 31B, desarrollado por Preferred Networks (PFN). El modelo base se construye sobre PLaMo 3 NICT, un modelo preentrenado fruto de la investigación conjunta entre PFN y el National Institute of Information and Communications Technology (NICT) de Japón, y se ha entrenado adicionalmente con decenas de miles de millones de tokens de datos centrados en traducción.

El modelo cubre traducción entre 53 idiomas, admite contexto adicional y glosarios, y permite elegir entre estilo llano y cortés para la salida en japonés. La longitud máxima durante el entrenamiento fue de 32.768 tokens sumando entrada y salida, lo que permite traducir pasajes largos en una sola pasada. Esta variante W4A16 reduce el peso del repositorio a 17,2 GB y está pensada para servir el modelo con vLLM usando `--dtype bfloat16` para mantener las activaciones en BF16 tal como en la evaluación del autor.

Es relevante porque ofrece calidad de traducción de primer nivel (según el autor, superior a TranslateGemma y HY-MT2 en las métricas evaluadas) en un formato cuantizado compatible con `compressed-tensors` y vLLM, lo que abarata el despliegue en producción. No es un modelo de chat: no ha recibido ajuste por instrucciones y trata cualquier texto de entrada como material a traducir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia PLaMo 3; detalles finos no disponibles) |
| Parametros totales | 4.696.331.776 (dato real de safetensors; la denominacion comercial es 31B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (entrada + salida combinadas, maximo durante entrenamiento) |
| Tipos de cuantizacion | W4A16 (pesos INT4, activaciones BF16); variantes adicionales del modelo base: FP8, W4AFP8, NVFP4, GGUF, MLX-4bit |
| Idiomas soportados | 53 idiomas (ar, az, be, bg, bn, ca, ceb, de, en, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, ja, jv, ka, kk, km, ko, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, si, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, zh) |
| Licencia | PLaMo Community License (uso no comercial gratuito sin registro; condiciones comerciales aparte) |
| Formato de pesos | safetensors con `compressed-tensors` (INT4); requiere `custom_code` y `transformers` |

## Arquitectura y entrenamiento

El modelo base PLaMo 3 Translate 31B deriva de PLaMo 3 NICT, un modelo preentrenado desarrollado conjuntamente por PFN y NICT, y se ha afinado con decenas de miles de millones de tokens de datos orientados específicamente a traducción. La model card no detalla la arquitectura interna (número de capas, cabezas, tipo de atención ni si emplea innovaciones como decodificación especulativa o atención lineal), por lo que esos datos figuran como no disponibles. El entrenamiento está orientado a una tarea única de traducción, sin ajuste por instrucciones ni diálogo.

La variante W4A16 aplica cuantización de pesos a INT4 manteniendo las activaciones en BF16, empaquetada con `compressed-tensors` para su uso con vLLM. El autor indica que debe lanzarse con `--dtype bfloat16` para reproducir las condiciones de evaluación. El modelo admite contexto adicional y glosarios como parte de la entrada, y permite seleccionar registro llano o cortés en la salida japonesa. La ventana efectiva es de 32.768 tokens sumando entrada y salida, por lo que pasajes más largos deben dividirse.

## Capacidades

- Traducción entre 53 idiomas, incluyendo combinaciones con japonés, chino simplificado y tradicional, coreano, árabe, hindi, tailandés, vietnamita y lenguas europeas.
- Traducción bidireccional evaluada entre japonés o inglés y otros 14 idiomas en FLORES+.
- Uso de contexto circundante para desambiguar y mantener coherencia terminológica.
- Soporte de glosarios para forzar terminología concreta.
- Selección de estilo de salida en japonés: llano o cortés.
- Traducción de pasajes largos en una sola pasada dentro del límite de 32.768 tokens.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; no está diseñado para ello.
- No dispone de modo thinking, visión ni audio.
- No sigue instrucciones: el texto de entrada se trata siempre como material a traducir.

## Casos de uso

- Localización de documentación técnica: traducir manuales y referencias de API manteniendo terminología consistente mediante glosarios, aprovechando la ventana de 32.768 tokens para secciones completas.
- Traducción de contratos y textos jurídicos: usar contexto adicional y glosario para fijar términos legales y evitar variaciones terminológicas entre pasajes.
- Subtitulado y doblaje: traducir guiones con contexto de escena para resolver referencias y registrar el estilo cortés o llano en japonés según el público.
- Atención al cliente multilingüe: traducir mensajes entrantes y salientes en 53 idiomas como capa de traducción previa a un sistema de gestión de tickets, sin exponer el modelo a instrucciones del usuario.
- Comercio electrónico internacional: traducir fichas de producto y descripciones con glosario de marca para mantener nombres y términos comerciales coherentes.
- Investigación y publicación académica: traducir artículos y resúmenes entre japonés, inglés y lenguas europeas, usando el contexto del documento para preservar citas y notación.
- Migración de bases de conocimiento: traducir por lotes artículos de ayuda internos con vLLM en W4A16 para reducir coste de VRAM frente a BF16.

## Benchmarks y rendimiento

El autor publica una figura comparativa (PFTB, SaaS y WMT24++ COMET-22 para japonés–inglés; FLORES+ chrF++ para combinaciones con 14 idiomas) frente a TranslateGemma y HY-MT2, indicando que incluso el modelo de 2B supera a los LLM especializados comparados en todas las métricas. Los valores numéricos concretos no están disponibles en la información proporcionada.

| Evaluacion | Metricas | Resultado |
|---|---|---|
| Japones–ingles | Media de PFTB, SaaS y WMT24++ COMET-22 | no disponible (solo figura comparativa) |
| Japones–14 idiomas | Media de FLORES+ chrF++ en ambas direcciones | no disponible (solo figura comparativa) |
| Ingles–14 idiomas | Media de FLORES+ chrF++ en ambas direcciones | no disponible (solo figura comparativa) |

## Requisitos de hardware

- Peso del repositorio: 17,2 GB en safetensors INT4, lo que permite cargar el modelo en GPUs de 24 GB con margen para KV cache moderada.
- VRAM estimada: aproximadamente 18–20 GB para pesos y overhead en BF16 activaciones; el KV cache crece con la longitud de contexto hasta 32.768 tokens, por lo que contextos largos requieren 24–48 GB según lote.
- GPU recomendadas: A100 40/80 GB, H100, L40S y RTX 4090/RTX 5090 (24–32 GB) para lotes pequeños y contextos moderados.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y RTX 5090 (32 GB) con lotes pequeños; en 16 GB no es viable sin cuantización adicional del modelo base (variantes GGUF o MLX-4bit de menor tamaño).
- Despliegue: vLLM con `--dtype bfloat16` (soporte indicado por el tag `vllm`); también es posible usar `transformers` con `trust_remote_code`. Para entornos sin GPU, recurrir a las variantes GGUF o MLX-4bit del modelo base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| PLaMo 3 Translate 31B W4A16 | 4,7B reales (31B comercial) | 32.768 (entrada + salida) | 53 | PLaMo Community License | safetensors INT4 |
| PLaMo 3 Translate 8B | 8B (comercial) | 32.768 | 53 | PLaMo Community License | BF16, FP8, W4A16, GGUF, MLX |
| PLaMo 3 Translate 2B | 2B (comercial) | 32.768 | 53 | PLaMo Community License | BF16, FP8, W4A16, GGUF, MLX |
| TranslateGemma | no disponible | no disponible | no disponible | no disponible | no disponible |
| HY-MT2 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de chat ni sigue instrucciones: cualquier instrucción presente en el texto de entrada se traduce como contenido, no se ejecuta.
- Riesgo de alucinación y de traducciones plausibles pero incorrectas en dominios muy especializados o con terminología no cubierta por el glosario.
- Límite estricto de 32.768 tokens sumando entrada y salida; los documentos más largos deben dividirse y pueden perder coherencia entre fragmentos.
- La licencia PLaMo Community License permite uso personal, académico y no comercial sin registro, pero el uso comercial requiere condiciones adicionales; conviene revisar los términos antes de desplegar en producción.
- El dato de parámetros reales (4,7B) difiere de la denominación comercial (31B); verificar el dimensionado de infraestructura con el repositorio real y no con la etiqueta.
- La cuantización W4A16 puede degradar ligeramente la calidad frente a BF16; el autor recomienda `--dtype bfloat16` en vLLM para reproducir su evaluación.
- No se han publicado datos de sesgos en la información disponible; al ser un modelo entrenado sobre corpus multilingües, es esperable que herede sesgos de esas fuentes.
- Requiere `trust_remote_code` y `custom_code`, lo que implica ejecutar código del autor al cargar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pfnet/plamo-3-translate-31b-W4A16
- Modelo base BF16: https://huggingface.co/pfnet/plamo-3-translate-31b
- Variante FP8: https://huggingface.co/pfnet/plamo-3-translate-31b-FP8
- Variante W4AFP8: https://huggingface.co/pfnet/plamo-3-translate-31b-W4AFP8
- Blog técnico de PFN: https://www.preferred.jp/en/blog/tech/plamo-3-translate-weight-release
- Licencia PLaMo Community (inglés): https://plamo.preferredai.jp/info/plamo-community-license-en
- README en japonés: https://huggingface.co/pfnet/plamo-3-translate-31b-W4A16/blob/main/README_ja.md
