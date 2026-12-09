# pfnet/plamo-3-translate-31b-GGUF

## Resumen

PLaMo 3 Translate 31B GGUF es la variante cuantizada en formato GGUF del modelo de traducción PLaMo 3 Translate 31B, desarrollado por Preferred Networks (PFN). Se trata de un LLM especializado exclusivamente en traducción, construido sobre PLaMo 3 NICT, un modelo preentrenado fruto de la investigación conjunta entre PFN y el National Institute of Information and Communications Technology (NICT) de Japón. Sobre esa base, PFN realizó un entrenamiento adicional con decenas de miles de millones de tokens de datos centrados en traducción.

El modelo cubre traducción entre 53 idiomas, con especial énfasis en pares japonés-inglés y japonés-otras lenguas, e incorpora funcionalidades poco habituales en modelos de traducción: acepta contexto circundante y glosarios, y permite elegir entre estilo llano y estilo cortés en la salida en japonés. La longitud máxima durante el entrenamiento fue de 32.768 tokens sumando entrada y salida, lo que permite traducir pasajes largos de una sola pasada.

Esta versión GGUF está pensada para su uso con llama.cpp, lo que facilita el despliegue en entornos locales y en hardware de consumo mediante cuantización. El modelo cuenta con 31.757.456.384 parámetros (aproximadamente 31,8 mil millones) y se distribuye bajo la PLaMo Community License, que permite uso personal, académico y no comercial sin registro previo, con condiciones específicas para uso comercial. Es importante subrayar que no está ajustado para instrucciones ni para diálogo: todo texto de entrada se trata como material a traducir.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (no se detalla variante específica en la información disponible) |
| Parámetros totales | 31.757.456.384 (≈31,8 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (entrada + salida combinadas durante entrenamiento) |
| Tipos de cuantización | GGUF (varias cuantizaciones; el repo ocupa 192,0 GB en total); la familia también ofrece FP8, W4A16, W4AFP8, NVFP4 y MLX-4bit en repos separados |
| Idiomas soportados | 53 idiomas: ar, az, be, bg, bn, ca, ceb, de, en, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, ja, jv, ka, kk, km, ko, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, si, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, zh |
| Licencia | plamo-community-license (PLaMo Community License) |
| Formato de pesos | GGUF (modelo base original en safetensors/BF16) |

## Arquitectura y entrenamiento

La información disponible confirma que PLaMo 3 Translate 31B se construye sobre PLaMo 3 NICT, un modelo preentrenado desarrollado conjuntamente por PFN y NICT. Sobre esa base, PFN aplicó un entrenamiento adicional con "decenas de miles de millones de tokens" de datos orientados a traducción. No se especifica en la model card el número exacto de tokens, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO; estos datos no están disponibles en la información proporcionada.

El modelo está especializado exclusivamente en traducción y no ha sido ajustado para instrucciones ni para diálogo conversacional. La longitud máxima de entrenamiento fue de 32.768 tokens combinando entrada y salida, lo que define el límite práctico para traducir pasajes largos en una sola pasada. La model card menciona que el modelo puede tener en cuenta contexto circundante y glosarios, y que permite seleccionar el estilo de salida en japonés (llano o cortés). No se detallan innovaciones arquitectónicas adicionales como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Traducción entre 53 idiomas, con calidad destacada en pares japonés-inglés y japonés-otras lenguas.
- Traducción multilingüe en ambos sentidos entre japonés o inglés y 14 lenguas evaluadas (árabe, indonesio, italiano, neerlandés, coreano, español, tailandés, chino simplificado y tradicional, alemán, francés, vietnamita y ruso).
- Uso de contexto circundante para desambiguar y mantener coherencia en la traducción.
- Soporte de glosarios para forzar terminología concreta.
- Selección de estilo de salida en japonés: llano o cortés.
- Traducción de pasajes largos de una sola pasada, hasta 32.768 tokens sumando entrada y salida.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: está dedicado exclusivamente a traducción.
- No está ajustado para seguir instrucciones ni para mantener diálogo conversacional.

## Casos de uso

- Traducción de documentación técnica y manuales: el modelo puede procesar pasajes largos de hasta 32.768 tokens combinados, lo que permite traducir secciones completas manteniendo coherencia terminológica mediante glosarios.
- Localización de productos y software: el soporte de glosarios y de 53 idiomas permite mantener terminología consistente en interfaces, textos legales y material de marketing en múltiples mercados.
- Traducción jurídica y administrativa con contexto: la capacidad de tener en cuenta el contexto circundante ayuda a resolver ambigüedades en textos densos, y el estilo cortés en japonés es adecuado para comunicaciones formales.
- Atención al cliente multilingüe: integrado en un pipeline de traducción (no como chatbot), puede traducir mensajes entrantes y salientes entre el idioma del cliente y el del operador, apoyándose en glosarios de producto.
- Subtitulado y traducción de contenido audiovisual: la ventana de 32.768 tokens permite traducir guiones o transcripciones largas de una sola pasada, manteniendo consistencia en nombres y términos a lo largo del texto.
- Investigación académica en traducción automática: al ser de uso gratuito para fines académicos y no comerciales, sirve como modelo de referencia para evaluaciones multilingües y estudios comparativos.
- Despliegue local con llama.cpp: la versión GGUF permite ejecutar el modelo en estaciones de trabajo o servidores sin depender de servicios en la nube, útil para organizaciones con requisitos de privacidad de datos.

## Benchmarks y rendimiento

La model card incluye una figura comparativa (benchmark_en.png) que sitúa a PLaMo 3 Translate frente a TranslateGemma y HY-MT2, pero no se proporcionan los valores numéricos en la información disponible. Según la card, incluso el modelo de 2B supera a los LLM especializados en traducción comparados en todas las métricas de la figura. Las métricas empleadas son:

- Fila superior: calidad japonés-inglés como media de PFTB, SaaS y WMT24++ COMET-22.
- Fila central: traducción entre japonés y 14 lenguas, media de FLORES+ chrF++ en ambos sentidos.
- Fila inferior: traducción entre inglés y 14 lenguas, media de FLORES+ chrF++ en ambos sentidos.

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo GGUF ocupa 192,0 GB en total, lo que refleja múltiples cuantizaciones. Una cuantización de 4 bits de un modelo de ~31,8 B requeriría del orden de 16-20 GB, y una de 8 bits del orden de 32-35 GB, aunque estas cifras son estimaciones y no aparecen en la información proporcionada.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, un modelo de ~31,8 B en cuantización baja puede caber en GPU de consumo con 24 GB (por ejemplo, RTX 4090) y en GPU profesionales como A100 o H100 para cuantizaciones mayores o mayor throughput.
- ¿Cabe en GPU de consumo? Probablemente en cuantizaciones de 4 bits en GPU con 24 GB, pero no se confirma en la información disponible.
- Opciones de despliegue: llama.cpp (formato nativo de esta versión); la familia también ofrece FP8, W4A16, W4AFP8, NVFP4 y MLX-4bit en repos separados para otros motores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| PLaMo 3 Translate 31B GGUF | ≈31,8 B | 32.768 tokens (entrada + salida) | 53 | PLaMo Community License | GGUF |
| PLaMo 3 Translate 8B | ≈8 B (no confirmado) | 32.768 tokens (según familia) | 53 | PLaMo Community License | BF16, FP8, W4A16, W4AFP8, NVFP4, GGUF, MLX |
| PLaMo 3 Translate 2B | ≈2 B (no confirmado) | 32.768 tokens (según familia) | 53 | PLaMo Community License | BF16, FP8, W4A16, W4AFP8, NVFP4, GGUF, MLX |
| TranslateGemma | no disponible | no disponible | no disponible | no disponible | no disponible |
| HY-MT2 | no disponible | no disponible | no disponible | no disponible | no disponible |

Los modelos TranslateGemma y HY-MT2 se mencionan como comparadores en la figura de benchmarks de la model card, pero no se dispone de sus especificaciones en la información proporcionada.

## Limitaciones y advertencias

- El modelo está dedicado exclusivamente a traducción: no sigue instrucciones ni mantiene diálogo. Cualquier texto de entrada, incluidas posibles instrucciones, se trata como material a traducir.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- La longitud máxima de 32.768 tokens incluye entrada y salida combinadas; los textos más largos deben dividirse.
- Riesgo de alucinación inherente a los LLM: aunque especializado en traducción, puede generar contenido no presente en el original, especialmente en pasajes ambiguos o con terminología muy específica.
- Sesgos conocidos: no se detallan en la información disponible; como todo modelo entrenado con datos web y paralelos, puede reflejar sesgos de esos corpus.
- Licencia: la PLaMo Community License permite uso personal, académico y no comercial sin registro, pero el uso comercial está sujeto a condiciones específicas que deben consultarse en el enlace de la licencia.
- El rendimiento puede variar según la cuantización GGUF elegida; las cuantizaciones más agresivas pueden degradar la calidad de traducción.
- No se especifican limitaciones idiomáticas dentro de los 53 idiomas soportados; la evaluación se centró en 15 lenguas.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/pfnet/plamo-3-translate-31b-GGUF
- Modelo base: https://huggingface.co/pfnet/plamo-3-translate-31b
- Blog técnico de PFN: https://www.preferred.jp/en/blog/tech/plamo-3-translate-weight-release
- Licencia PLaMo Community (inglés): https://plamo.preferredai.jp/info/plamo-community-license-en
- llama.cpp: https://github.com/ggml-org/llama.cpp
- README en japonés: https://huggingface.co/pfnet/plamo-3-translate-31b-GGUF/blob/main/README_ja.md
- Variante 0.8B: https://huggingface.co/pfnet/plamo-3-translate-0.8b
- Variante 2B: https://huggingface.co/pfnet/plamo-3-translate-2b
- Variante 8B: https://huggingface.co/pfnet/plamo-3-translate-8b
