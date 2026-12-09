# pfnet/plamo-3-translate-0.8b

## Resumen

PLaMo 3 Translate 0.8B es un modelo de lenguaje especializado en traducción desarrollado por Preferred Networks (PFN), construido sobre el modelo preentrenado PLaMo 3 NICT, fruto de una investigación conjunta entre PFN y el National Institute of Information and Communications Technology (NICT) de Japón. Con 890 millones de parámetros, es la variante más pequeña de una familia que también incluye versiones de 2B, 8B y 31B, todas disponibles en múltiples formatos de cuantización.

El modelo resuelve el problema de la traducción automática de alta calidad entre 53 idiomas, con especial énfasis en pares que involucran japonés e inglés. A diferencia de los LLM de propósito general, ha sido entrenado específicamente con decenas de miles de millones de tokens de datos orientados a traducción, lo que le permite superar a modelos especializados de mayor tamaño en métricas como COMET-22 y chrF++.

Su relevancia actual radica en que ofrece calidad de traducción de nivel competitivo en un paquete de menos de 1 GB en BF16, desplegable en hardware modesto. Además, incorpora funcionalidades poco habituales en modelos de traducción, como el uso de contexto circundante, glosarios terminológicos y la selección entre estilo llano y cortés para la salida en japonés. La longitud máxima de entrenamiento fue de 32.768 tokens combinando entrada y salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia PLaMo 3, requiere `custom_code` y `trust_remote_code`) |
| Parametros totales | 890.344.960 (aproximadamente 0,89B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (entrada + salida combinadas durante entrenamiento) |
| Tipos de cuantizacion | BF16, FP8, W4A16, W4AFP8, NVFP4, GGUF, MLX-4bit (repositorios separados) |
| Idiomas soportados | 53 idiomas (ar, az, be, bg, bn, ca, ceb, de, en, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, ja, jv, ka, kk, km, ko, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, si, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, zh) |
| Licencia | PLaMo Community License (uso no comercial gratuito sin registro; uso comercial sujeto a condiciones) |
| Formato de pesos | safetensors (BF16, FP8, W4A16, W4AFP8, NVFP4), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura PLaMo 3, un transformer decoder-only desarrollado por PFN en colaboración con NICT. La model card no detalla el número de capas, dimensión oculta ni configuración de atención, por lo que esos datos concretos no están disponibles. El modelo requiere cargar código personalizado (`custom_code`) mediante `trust_remote_code=True` en la librería Transformers.

El entrenamiento partió del modelo preentrenado PLaMo 3 NICT y se continuó con decenas de miles de millones de tokens de datos centrados en traducción. No se especifica en la información disponible si hubo fases de RLHF o DPO, ni la composición exacta del dataset. La longitud máxima de entrenamiento fue de 32.768 tokens combinando entrada y salida, lo que permite traducir pasajes largos en una sola pasada siempre que la suma de ambos extremos no supere ese límite. Una innovación destacable es la capacidad de incorporar contexto circundante y glosarios terminológicos en la traducción, así como la selección de registro (llano o cortés) para la salida en japonés.

## Capacidades

- Traducción entre 53 idiomas, con calidad destacada en pares japonés-inglés y en combinaciones multilingües que incluyen español, árabe, chino, coreano, francés, alemán, ruso, tailandés, vietnamita, entre otros.
- Traducción con contexto: puede tener en cuenta el texto circundante para resolver ambigüedades y mantener coherencia terminológica.
- Traducción con glosario: permite imponer términos concretos en la salida.
- Control de estilo en japonés: elección entre registro llano y cortés.
- Traducción de pasajes largos en una sola pasada gracias a su ventana de 32.768 tokens (entrada + salida).
- Modelo dedicado exclusivamente a traducción: no está ajustado para diálogo, instrucciones ni otras tareas downstream.
- No dispone de soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Traducción de documentación técnica y manuales: el modelo puede procesar secciones completas de hasta decenas de miles de tokens en una sola pasada, manteniendo coherencia terminológica mediante glosarios, lo que reduce la fragmentación y los errores de consistencia en textos largos.
- Localización de productos y software: con 53 idiomas y control de glosario, encaja en pipelines de localización donde se exige terminología fija y registro adecuado, especialmente en combinaciones con japonés.
- Traducción de atención al cliente multilingüe: puede traducir conversaciones y correos con contexto circundante para resolver referencias y ambigüedades, aunque no debe usarse como chatbot conversacional.
- Subtitulado y traducción de contenido audiovisual: su capacidad de procesar pasajes largos y su ventana de contexto permiten traducir guiones o transcripciones completas manteniendo coherencia entre intervenciones.
- Traducción jurídica o administrativa con terminología controlada: el soporte de glosarios permite fijar términos legales o institucionales, y el control de estilo en japonés facilita adaptar el registro al destinatario.
- Investigación en traducción automática: al ser un modelo pequeño con variantes cuantizadas (FP8, W4A16, GGUF, MLX), es adecuado para experimentación académica y evaluación comparativa en hardware modesto.
- Traducción en dispositivos con recursos limitados: la variante de 0,8B en GGUF o MLX-4bit puede ejecutarse en portátiles y equipos de consumo, útil para traducción offline o en el borde.

## Benchmarks y rendimiento

La model card presenta resultados gráficos (no tabulares) en la figura `figures/benchmark_en.png`, comparando PLaMo 3 Translate con TranslateGemma y HY-MT2. Las métricas empleadas son:

- Calidad japonés-inglés: media de PFTB, SaaS y WMT24++ COMET-22.
- Traducción entre japonés y 14 idiomas adicionales: media de FLORES+ chrF++ en ambas direcciones.
- Traducción entre inglés y 14 idiomas adicionales: media de FLORES+ chrF++ en ambas direcciones.

Los 15 idiomas evaluados en FLORES+ son: japonés, inglés, árabe, indonesio, italiano, neerlandés, coreano, español, tailandés, chino simplificado y tradicional, alemán, francés, vietnamita y ruso. La model card afirma que incluso el modelo de 2B supera a los LLM especializados en traducción comparados en todas las métricas de la figura, pero no se proporcionan los valores numéricos concretos en el texto disponible, por lo que no es posible reproducir una tabla de resultados con cifras exactas.

No se han publicado resultados numéricos detallados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,8 GB solo para pesos, más memoria para el contexto (KV cache). Con 32.768 tokens de contexto la demanda adicional puede ser significativa; para contextos cortos, menos de 4 GB en total.
- VRAM estimada en cuantizaciones de 4 bits (W4A16, GGUF Q4, MLX-4bit): en torno a 0,5-0,7 GB para pesos, más KV cache.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para BF16 en contextos moderados; RTX 3060, RTX 4060, RTX 4090, A100, H100 son válidas. Para contextos largos conviene disponer de 8 GB o más.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU modernas con 6 GB o más en BF16, y en equipos con 4 GB usando cuantización de 4 bits.
- Opciones de despliegue: Transformers (con `trust_remote_code=True`), vLLM y TGI si soportan la arquitectura PLaMo 3, llama.cpp/Ollama mediante la variante GGUF, MLX para Apple Silicon mediante la variante MLX-4bit.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo (0,89B), se espera una latencia baja en GPU modernas, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formatos |
|---|---|---|---|---|---|
| PLaMo 3 Translate 0.8B | 0,89B | 32.768 (entrada + salida) | 53 | PLaMo Community License | BF16, FP8, W4A16, W4AFP8, NVFP4, GGUF, MLX |
| PLaMo 3 Translate 2B | 2B (aprox.) | 32.768 (entrada + salida) | 53 | PLaMo Community License | BF16, FP8, W4A16, W4AFP8, NVFP4, GGUF, MLX |
| TranslateGemma | No disponible en la información | No disponible | No disponible | No disponible | No disponible |
| HY-MT2 | No disponible en la información | No disponible | No disponible | No disponible | No disponible |

La model card menciona TranslateGemma y HY-MT2 como modelos de comparación en sus benchmarks, pero no proporciona sus especificaciones técnicas ni sus resultados numéricos en el texto disponible. No se dispone de datos suficientes para una comparativa detallada con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo dedicado exclusivamente a traducción: no está ajustado para diálogo, seguimiento de instrucciones ni otras tareas. El texto de entrada se trata siempre como texto a traducir, incluso si contiene instrucciones; no debe usarse como chatbot ni como agente.
- Riesgo de alucinación y de traducciones incorrectas en dominios muy especializados o con terminología fuera del glosario proporcionado; se recomienda revisión humana en contextos críticos.
- Límite de 32.768 tokens combinando entrada y salida: los pasajes más largos deben dividirse, lo que puede afectar a la coherencia entre fragmentos.
- Sesgos: no se documentan en la información disponible sesgos específicos de género, cultura o dominio; como todo modelo entrenado con datos web y paralelos, puede heredar sesgos presentes en esos corpus.
- Licencia PLaMo Community License: el uso personal, educativo y no comercial es gratuito sin registro previo; el uso comercial está sujeto a condiciones que deben consultarse en el enlace de la licencia antes de desplegar en producción.
- Requiere `trust_remote_code=True` por el código personalizado de la arquitectura PLaMo 3, lo que implica ejecutar código del repositorio; conviene revisar y fijar la revisión concreta.
- La calidad puede variar según el par de idiomas; la evaluación publicada se centra en 15 idiomas, aunque el modelo declara soporte para 53.
- No se dispone de información sobre latencia, throughput ni resultados numéricos de benchmarks en el texto proporcionado, lo que limita la planificación de capacidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pfnet/plamo-3-translate-0.8b
- README en japonés: https://huggingface.co/pfnet/plamo-3-translate-0.8b/blob/main/README_ja.md
- Blog técnico de PFN: https://www.preferred.jp/en/blog/tech/plamo-3-translate-weight-release
- Licencia PLaMo Community License: https://plamo.preferredai.jp/info/plamo-community-license-en
- Variante 2B: https://huggingface.co/pfnet/plamo-3-translate-2b
- Variante 8B: https://huggingface.co/pfnet/plamo-3-translate-8b
- Variante 31B: https://huggingface.co/pfnet/plamo-3-translate-31b
- Variante GGUF: https://huggingface.co/pfnet/plamo-3-translate-0.8b-GGUF
- Variante MLX-4bit: https://huggingface.co/pfnet/plamo-3-translate-0.8b-MLX-4bit
- Variante FP8: https://huggingface.co/pfnet/plamo-3-translate-0.8b-FP8
- Variante W4A16: https://huggingface.co/pfnet/plamo-3-translate-0.8b-W4A16
- Variante W4AFP8: https://huggingface.co/pfnet/plamo-3-translate-0.8b-W4AFP8
- Variante NVFP4: https://huggingface.co/pfnet/plamo-3-translate-0.8b-NVFP4
