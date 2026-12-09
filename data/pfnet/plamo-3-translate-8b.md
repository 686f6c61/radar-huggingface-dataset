# pfnet/plamo-3-translate-8b

## Resumen

PLaMo 3 Translate 8B es un modelo de lenguaje especializado en traducción desarrollado por Preferred Networks (PFN), construido sobre PLaMo 3 NICT, un modelo preentrenado fruto de la investigación conjunta entre PFN y el National Institute of Information and Communications Technology (NICT) de Japón. Sobre esa base, PFN realizó un entrenamiento adicional con decenas de miles de millones de tokens de datos orientados específicamente a traducción, lo que da como resultado un modelo dedicado exclusivamente a esa tarea.

El modelo cubre la traducción entre 53 idiomas, incluyendo pares que rara vez reciben atención en modelos generalistas (cebuano, javanés, georgiano, jemer, pastún, entre otros). Una de sus características diferenciales es la capacidad de incorporar contexto circundante y glosarios en la petición, además de permitir elegir entre estilo llano y estilo cortés para la salida en japonés. El límite de longitud manejado durante el entrenamiento es de 32.768 tokens sumando entrada y salida.

Con 8.531.750.912 parámetros en pesos BF16 (17,1 GB de repositorio), se sitúa en el rango medio de la familia PLaMo 3 Translate, que también incluye variantes de 0,8B, 2B y 31B. Es relevante ahora porque ofrece una alternativa open weight de calidad competitiva frente a modelos de traducción propietarios, con distribución en múltiples formatos cuantizados (FP8, W4A16, W4AFP8, NVFP4, GGUF y MLX) y bajo una licencia comunitaria que permite uso no comercial sin registro previo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia PLaMo 3, requiere `custom_code` y `trust_remote_code`) |
| Parametros totales | 8.531.750.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (entrada + salida combinadas durante entrenamiento) |
| Tipos de cuantizacion | BF16, FP8, W4A16, W4AFP8, NVFP4, GGUF, MLX-4bit |
| Idiomas soportados | 53 idiomas (ar, az, be, bg, bn, ca, ceb, de, en, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, ja, jv, ka, kk, km, ko, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, si, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, zh) |
| Licencia | PLaMo Community License (uso no comercial gratuito sin registro; uso comercial sujeto a condiciones) |
| Formato de pesos | safetensors (BF16 y variantes cuantizadas), GGUF, MLX |
| Libreria | transformers (con codigo personalizado) |
| Pipeline | translation |

## Arquitectura y entrenamiento

El modelo se apoya en PLaMo 3 NICT como base preentrenada, desarrollada conjuntamente por PFN y NICT. Sobre esa base, PFN aplicó un entrenamiento adicional de ajuste fino con decenas de miles de millones de tokens de datos centrados en traducción, en lugar de un ajuste instruccional general. La arquitectura es de tipo transformer decoder-only con atención estándar; la model card no detalla innovaciones como atención lineal, decodificación especulativa ni mecanismos híbridos SSM, por lo que esos detalles deben considerarse no disponibles.

Un aspecto técnico relevante es que el modelo no ha sido ajustado para seguir instrucciones ni para diálogo: todo el texto de entrada se interpreta como material a traducir, incluso si contiene órdenes. El entrenamiento admite contexto adicional (texto circundante) y glosarios como parte de la petición, y distingue entre registro llano y cortés en japonés. No se especifica en la información disponible si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Traducción entre 53 idiomas, incluyendo pares de bajos recursos como cebuano, javanés, georgiano, jemer, pastún, urdu o uzbeko.
- Traducción bidireccional con japonés e inglés como ejes principales de evaluación.
- Incorporación de contexto circundante para desambiguar fragmentos cortos o mantener coherencia terminológica en documentos largos.
- Soporte de glosarios para forzar terminología concreta (nombres propios, marcas, términos técnicos).
- Control de estilo en japonés: salida en registro llano o cortés.
- Traducción de pasajes largos en una sola pasada dentro del límite de 32.768 tokens combinados.
- No soporta tool calling, function calling, razonamiento multi-paso ni modo thinking: es un modelo dedicado exclusivamente a traducción.
- No soporta visión ni audio.

## Casos de uso

- Localización de documentación técnica: traducir manuales y guías de referencia manteniendo terminología consistente mediante glosarios, aprovechando el contexto largo para procesar secciones completas sin fragmentar.
- Traducción de artículos y prensa multilingüe: el modelo cubre idiomas poco habituales en otros sistemas (cebuano, jemer, pastún), útil para medios que publican en varias lenguas.
- Atención al cliente multilingüe: traducir mensajes de usuarios en tiempo real entre 53 idiomas, con la ventaja de que el modelo trata la entrada como texto a traducir y no ejecuta instrucciones incrustadas, lo que reduce el riesgo de inyección de prompts.
- Subtitulado y doblaje: traducir guiones y diálogos con contexto circundante para resolver referencias y elipsis, y con control de estilo cortés o llano en japonés según el registro del hablante.
- Traducción jurídica o administrativa asistida: usar glosarios para fijar terminología legal y mantener coherencia en contratos y formularios, siempre con revisión humana dado el riesgo de error.
- Procesamiento por lotes de corpus: desplegar la variante cuantizada W4A16 o GGUF en pipelines de ingesta para traducir grandes volúmenes de texto a bajo coste, dado el tamaño manejable de 8B.
- Investigación en traducción automática: servir como referencia open weight para comparar con sistemas propietarios en evaluaciones tipo FLORES+ o WMT24++.

## Benchmarks y rendimiento

La model card presenta resultados en forma de figura, no de tabla numérica, por lo que no se dispone de cifras exactas en la información proporcionada. Los ejes de evaluación son los siguientes:

| Evaluación | Métrica | Conjunto |
|---|---|---|
| Japonés–inglés | COMET-22 (media) | PFTB, SaaS, WMT24++ |
| Japonés ↔ 14 idiomas | chrF++ (media bidireccional) | FLORES+ |
| Inglés ↔ 14 idiomas | chrF++ (media bidireccional) | FLORES+ |

Los 14 idiomas adicionales evaluados son árabe, indonesio, italiano, neerlandés, coreano, español, tailandés, chino simplificado y tradicional, alemán, francés, vietnamita y ruso. La model card afirma que incluso la variante de 2B supera a los LLM especializados en traducción comparados (TranslateGemma y HY-MT2) en todas las métricas de la figura, pero no se publican los valores numéricos en el texto disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 17 GB de pesos más overhead de activaciones y caché KV; en la práctica, entre 20 y 24 GB para contextos moderados.
- VRAM estimada en FP8: en torno a 9-10 GB de pesos, viable en GPUs de 16 GB.
- VRAM estimada en W4A16 o W4AFP8: alrededor de 5-6 GB de pesos, apto para GPUs de consumo de 8 GB o más.
- NVFP4: pensado para GPUs Blackwell (serie RTX 50 y B200) con aceleración nativa de FP4.
- GPU recomendadas: A100 40/80 GB o H100 para BF16 con contexto largo; L40S o RTX 4090 (24 GB) para FP8; RTX 4060 Ti 16 GB, RTX 4070 o superiores para cuantizaciones de 4 bits.
- Consumer GPU: sí, en formato GGUF o MLX-4bit cabe en equipos con 8 GB de VRAM o en Apple Silicon con memoria unificada.
- Opciones de despliegue: transformers con `trust_remote_code=True`, vLLM y TGI para serving de alto throughput (verificar soporte del código personalizado), llama.cpp/Ollama con los GGUF publicados, y MLX para macOS.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formatos |
|---|---|---|---|---|---|
| PLaMo 3 Translate 8B | 8,53B | 32.768 | 53 | PLaMo Community License | BF16, FP8, W4A16, W4AFP8, NVFP4, GGUF, MLX |
| PLaMo 3 Translate 2B | no disponible | 32.768 | 53 | PLaMo Community License | mismos formatos |
| PLaMo 3 Translate 31B | no disponible | 32.768 | 53 | PLaMo Community License | mismos formatos |
| TranslateGemma | no disponible | no disponible | no disponible | no disponible | no disponible |
| HY-MT2 | no disponible | no disponible | no disponible | no disponible | no disponible |

TranslateGemma y HY-MT2 aparecen como referencias en la evaluación de la model card, pero no se proporcionan sus especificaciones técnicas en la información disponible. La comparación cuantitativa de rendimiento entre estos modelos tampoco está disponible en formato numérico.

## Limitaciones y advertencias

- El modelo no está ajustado para instrucciones ni diálogo: cualquier texto se traduce, incluidas posibles órdenes incrustadas. No debe usarse como asistente conversacional.
- Riesgo de alucinación en nombres propios, cifras y terminología especializada; se recomienda glosario y revisión humana en dominios sensibles.
- El límite de 32.768 tokens incluye entrada y salida combinadas; pasajes más largos deben dividirse, lo que puede romper la coherencia entre fragmentos.
- La licencia PLaMo Community License permite uso personal, educativo y académico sin registro, pero el uso comercial está sujeto a condiciones adicionales que deben revisarse antes de desplegar en producción.
- No se documentan sesgos específicos por idioma en la información disponible; cabe esperar sesgos heredados de los corpus de entrenamiento, especialmente en pares de bajos recursos.
- Requiere `trust_remote_code=True` por el código personalizado de la arquitectura PLaMo 3, lo que implica ejecutar código del repositorio y conviene auditar antes de usar en entornos restringidos.
- El soporte en frameworks de serving (vLLM, TGI) puede requerir versiones específicas o adaptaciones por el código personalizado; no está confirmado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pfnet/plamo-3-translate-8b
- Blog técnico de PFN: https://www.preferred.jp/en/blog/tech/plamo-3-translate-weight-release
- Licencia PLaMo Community: https://plamo.preferredai.jp/info/plamo-community-license-en
- Variante 0,8B: https://huggingface.co/pfnet/plamo-3-translate-0.8b
- Variante 2B: https://huggingface.co/pfnet/plamo-3-translate-2b
- Variante 31B: https://huggingface.co/pfnet/plamo-3-translate-31b
- Variante FP8: https://huggingface.co/pfnet/plamo-3-translate-8b-FP8
- Variante W4A16: https://huggingface.co/pfnet/plamo-3-translate-8b-W4A16
- Variante W4AFP8: https://huggingface.co/pfnet/plamo-3-translate-8b-W4AFP8
- Variante NVFP4: https://huggingface.co/pfnet/plamo-3-translate-8b-NVFP4
- Variante GGUF: https://huggingface.co/pfnet/plamo-3-translate-8b-GGUF
- Variante MLX-4bit: https://huggingface.co/pfnet/plamo-3-translate-8b-MLX-4bit
