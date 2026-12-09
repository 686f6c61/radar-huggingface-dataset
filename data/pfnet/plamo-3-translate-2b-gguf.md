# pfnet/plamo-3-translate-2b-GGUF

## Resumen

PLaMo 3 Translate 2B GGUF es la versión cuantizada en formato GGUF del modelo de traducción PLaMo 3 Translate 2B, desarrollado por Preferred Networks (PFN). Se trata de un modelo de lenguaje especializado exclusivamente en traducción, construido sobre PLaMo 3 NICT, un modelo preentrenado fruto de la investigación conjunta entre PFN y el National Institute of Information and Communications Technology (NICT) de Japón. Sobre esa base, PFN continuó el entrenamiento con decenas de miles de millones de tokens de datos orientados a traducción.

El modelo cubre 53 idiomas, incluidos el castellano, el catalán, el euskera y el gallego dentro del ámbito peninsular, y permite aprovechar contexto circundante y glosarios para mejorar la coherencia terminológica. Además, ofrece la posibilidad de elegir entre estilo llano y estilo cortés en la salida en japonés. La longitud máxima durante el entrenamiento fue de 32.768 tokens sumando entrada y salida, lo que permite traducir pasajes largos en una sola pasada.

Esta variante GGUF está pensada para su uso con llama.cpp, lo que facilita el despliegue en entornos locales y en hardware de consumo sin necesidad de GPUs de datacenter. Es relevante porque acerca un modelo de traducción de calidad competitiva a flujos de trabajo autoalojados, con cuantizaciones que reducen drásticamente los requisitos de memoria frente a la versión BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (no disponible el detalle exacto de capas y dimensiones) |
| Parametros totales | 2.878.595.584 (aproximadamente 2,88 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE según la informacion proporcionada) |
| Longitud de contexto | 32.768 tokens (entrada y salida combinadas durante el entrenamiento) |
| Tipos de cuantizacion | GGUF cuantizado para llama.cpp; el repositorio incluye variantes derivadas del modelo base (BF16, FP8, W4A16, W4AFP8, NVFP4, MLX-4bit en repos separados) |
| Idiomas soportados | 53 idiomas: ar, az, be, bg, bn, ca, ceb, de, en, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, ja, jv, ka, kk, km, ko, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, si, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, zh |
| Licencia | plamo-community-license (other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de un transformer decoder-only de aproximadamente 2,88 mil millones de parámetros. El modelo deriva de PLaMo 3 NICT, un modelo preentrenado desarrollado conjuntamente por PFN y NICT, sobre el que se aplicó un entrenamiento adicional con decenas de miles de millones de tokens de datos centrados en traducción. No se especifica en la documentación proporcionada si hubo fases de RLHF o DPO, ni la composición exacta del dataset más allá de su orientación a tareas de traducción.

Una innovación destacable es el soporte de contexto y glosario en la entrada, que permite condicionar la traducción a terminología específica y a texto circundante para resolver ambigüedades. También se ofrece control de estilo (llano o cortés) en la salida japonesa. La ventana de 32.768 tokens combinada entre entrada y salida durante el entrenamiento habilita la traducción de documentos largos en una sola pasada, aunque el autor recomienda dividir textos que excedan ese límite conjunto.

## Capacidades

- Traducción entre 53 idiomas, incluyendo combinaciones directas entre japonés, inglés y el resto de lenguas soportadas.
- Traducción bidireccional evaluada entre japonés o inglés y 14 idiomas adicionales (árabe, indonesio, italiano, neerlandés, coreano, español, tailandés, chino simplificado y tradicional, alemán, francés, vietnamita y ruso).
- Aprovechamiento de contexto circundante para mejorar la coherencia de la traducción.
- Soporte de glosarios para forzar terminología concreta.
- Control de estilo de salida en japonés: llano o cortés.
- Manejo de pasajes largos en una sola pasada gracias a la ventana de 32.768 tokens (entrada más salida).
- No es un modelo de chat ni está ajustado por instrucciones: el texto de entrada se trata siempre como material a traducir, incluso si contiene instrucciones.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Traducción de documentación técnica y manuales: el modelo puede procesar secciones largas en una sola pasada gracias a su ventana de 32.768 tokens combinados, manteniendo coherencia terminológica mediante glosarios específicos del dominio.
- Localización de productos multilingües: con 53 idiomas soportados, un mismo pipeline puede generar versiones en castellano, catalán, euskera, francés, alemán o japonés sin cambiar de modelo, simplificando la infraestructura de localización.
- Traducción de atención al cliente y correos: al aceptar contexto circundante, puede traducir hilos de conversación manteniendo el registro y las referencias entre mensajes.
- Subtitulado y traducción de contenido audiovisual: la capacidad de manejar pasajes largos y de conservar contexto permite traducir guiones o transcripciones completas con coherencia entre segmentos.
- Despliegue autoalojado en hardware de consumo: al estar en formato GGUF y pesar alrededor de 2,88 mil millones de parámetros, puede ejecutarse con llama.cpp en equipos locales, lo que resulta adecuado para organizaciones que no pueden enviar datos a servicios en la nube por motivos de privacidad.
- Traducción jurídica o administrativa con glosario: la posibilidad de imponer terminología concreta mediante glosario facilita la coherencia en documentos con vocabulario especializado y repetitivo.
- Integración en pipelines de CI/CD de documentación: al ser un modelo pequeño y cuantizado, puede incorporarse a flujos automatizados que traduzcan READMEs, changelogs o documentación técnica en cada release sin costes elevados de inferencia.

## Benchmarks y rendimiento

La model card indica que PLaMo 3 Translate alcanza calidad de traducción de primer nivel tanto en japonés-inglés como en traducción multilingüe, y que incluso el modelo de 2B supera a los LLM especializados en traducción comparados en todas las métricas de la figura publicada. Las métricas empleadas son:

- Fila superior: calidad japonés-inglés como media de PFTB, SaaS y WMT24++ COMET-22.
- Fila central: traducción entre japonés y otros 14 idiomas, media de FLORES+ chrF++ en ambas direcciones.
- Fila inferior: traducción entre inglés y otros 14 idiomas, media de FLORES+ chrF++ en ambas direcciones.

No se proporcionan los valores numéricos concretos de estas métricas en la información disponible, por lo que no es posible presentar una tabla comparativa con cifras. Los modelos de comparación mencionados son TranslateGemma y HY-MT2.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de aproximadamente 2,88 mil millones de parámetros, las cuantizaciones GGUF de 4 bits suelen requerir del orden de 2 a 3 GB, mientras que las de 8 bits se acercan a 3-4 GB, aunque estas cifras son estimaciones generales y no datos publicados por el autor.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, el modelo es apto para GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores, así como para GPUs de datacenter (A100, H100) si se busca mayor throughput.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de GPUs con 6 GB o más de VRAM en cuantizaciones de 4 bits, aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: llama.cpp (formato nativo de esta variante), y por extensión entornos compatibles con GGUF como Ollama o servidores basados en llama.cpp. El modelo base también está disponible en otros formatos (BF16, FP8, W4A16, W4AFP8, NVFP4, MLX-4bit) para vLLM, TGI u otros runners.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| PLaMo 3 Translate 2B GGUF | ~2,88 mil millones | 32.768 tokens (entrada + salida) | 53 | plamo-community-license | GGUF |
| PLaMo 3 Translate 0.8B | no disponible | no disponible | 53 (misma familia) | plamo-community-license | BF16, FP8, GGUF, MLX, etc. |
| PLaMo 3 Translate 8B | no disponible | no disponible | 53 (misma familia) | plamo-community-license | BF16, FP8, GGUF, MLX, etc. |
| PLaMo 3 Translate 31B | no disponible | no disponible | 53 (misma familia) | plamo-community-license | BF16, FP8, GGUF, MLX, etc. |
| TranslateGemma | no disponible | no disponible | no disponible | no disponible | no disponible |
| HY-MT2 | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona TranslateGemma y HY-MT2 como modelos de comparación en la evaluación de calidad, pero no se proporcionan sus especificaciones técnicas en la información disponible. Dentro de la propia familia PLaMo 3 Translate, el 2B se sitúa entre el 0.8B y el 8B, ofreciendo un equilibrio entre calidad y requisitos de recursos.

## Limitaciones y advertencias

- El modelo está dedicado exclusivamente a traducción y no ha sido ajustado por instrucciones para diálogo u otras tareas; el texto de entrada se trata siempre como material a traducir, incluso si contiene instrucciones.
- No debe emplearse como chatbot ni como asistente general: no sigue instrucciones ni realiza tareas distintas de la traducción.
- La ventana de 32.768 tokens es la suma de entrada y salida; los textos más largos deben dividirse para no superar ese límite conjunto.
- La licencia plamo-community-license permite uso personal, educativo y no comercial sin registro previo, pero el uso comercial está sujeto a condiciones adicionales que deben consultarse en el enlace oficial de la licencia.
- No se documentan sesgos específicos ni tasas de alucinación en la información proporcionada; como todo modelo generativo, existe riesgo de producir traducciones plausibles pero incorrectas, especialmente en dominios muy especializados o idiomas con menos recursos.
- La información sobre la arquitectura interna, el proceso de entrenamiento (RLHF/DPO) y los requisitos de hardware es limitada en la documentación disponible.
- Al ser una cuantización GGUF, puede haber una ligera degradación de calidad respecto a la versión BF16, aunque el autor no cuantifica esa diferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pfnet/plamo-3-translate-2b-GGUF
- Modelo base: https://huggingface.co/pfnet/plamo-3-translate-2b
- Blog técnico de PFN: https://www.preferred.jp/en/blog/tech/plamo-3-translate-weight-release
- Licencia PLaMo Community (inglés): https://plamo.preferredai.jp/info/plamo-community-license-en
- llama.cpp: https://github.com/ggml-org/llama.cpp
- README en japonés: https://huggingface.co/pfnet/plamo-3-translate-2b-GGUF/blob/main/README_ja.md
- Variante 0.8B: https://huggingface.co/pfnet/plamo-3-translate-0.8b
- Variante 8B: https://huggingface.co/pfnet/plamo-3-translate-8b
- Variante 31B: https://huggingface.co/pfnet/plamo-3-translate-31b
