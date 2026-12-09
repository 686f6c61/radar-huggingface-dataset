# pfnet/plamo-3-translate-0.8b-W4AFP8

## Resumen

PLaMo 3 Translate 0.8B W4AFP8 es la variante cuantizada del modelo de traducción especializado PLaMo 3 Translate 0.8B, desarrollado por Preferred Networks (PFN). Se trata de un LLM de 890 millones de parámetros construido sobre PLaMo 3 NICT, un modelo preentrenado fruto de la investigación conjunta entre PFN y el National Institute of Information and Communications Technology (NICT) de Japón, y afinado posteriormente con decenas de miles de millones de tokens de datos orientados a traducción.

La versión W4AFP8 aplica cuantización de pesos a INT4 y de activaciones a FP8 mediante la librería compressed-tensors, lo que reduce el peso del repositorio a aproximadamente 1 GB frente al formato BF16. El modelo cubre traducción entre 53 idiomas, admite contexto y glosarios, y permite elegir entre estilo llano y cortés en la salida en japonés. La longitud máxima durante el entrenamiento fue de 32.768 tokens combinando entrada y salida.

Su relevancia radica en que ofrece calidad de traducción de primer nivel en un tamaño muy reducido, apto para despliegue en hardware modesto, y con soporte nativo en vLLM usando el mismo comando de lanzamiento que la versión BF16. No está orientado a chat ni a instrucciones generales: todo el texto de entrada se trata como material a traducir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (PLaMo 3), pesos INT4 y activaciones FP8 (W4AFP8) |
| Parametros totales | 890.344.960 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (entrada + salida combinadas durante entrenamiento) |
| Tipos de cuantizacion | W4AFP8 (INT4 pesos, FP8 activaciones); el modelo base dispone de BF16, FP8, W4A16, NVFP4, GGUF y MLX-4bit |
| Idiomas soportados | 53 idiomas (ar, az, be, bg, bn, ca, ceb, de, en, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, ja, jv, ka, kk, km, ko, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, si, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, zh) |
| Licencia | PLaMo Community License (uso personal, académico y no comercial gratuito; uso comercial sujeto a condiciones) |
| Formato de pesos | safetensors con compressed-tensors, compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de la familia PLaMo 3. Parte de PLaMo 3 NICT, un modelo preentrenado desarrollado conjuntamente por PFN y NICT, sobre el que se realizó un ajuste adicional con decenas de miles de millones de tokens de datos centrados en traducción. La longitud máxima manejada durante el entrenamiento fue de 32.768 tokens contando entrada y salida de forma conjunta, lo que permite traducir pasajes largos en una sola pasada siempre que el total no exceda ese límite.

La variante W4AFP8 no modifica la arquitectura, sino que cuantiza los pesos a INT4 y las activaciones a FP8 usando compressed-tensors, manteniendo la compatibilidad con vLLM. El modelo está especializado exclusivamente en traducción: no ha recibido ajuste por instrucciones (RLHF/DPO) para diálogo ni para tareas de seguimiento de instrucciones, y el texto de entrada se interpreta siempre como contenido a traducir. La model card no detalla la composición exacta del dataset de entrenamiento ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Traducción entre 53 idiomas, incluyendo combinaciones con japonés, inglés, español, chino, árabe, coreano, hindi, tailandés, vietnamita y ruso, entre otros.
- Traducción bidireccional y multilingüe en una sola pasada, con soporte de pasajes largos hasta el límite combinado de 32.768 tokens.
- Uso de contexto circundante para desambiguar la traducción.
- Soporte de glosarios para imponer terminología concreta.
- Elección de estilo de salida en japonés: llano o cortés.
- No soporta tool calling ni function calling.
- No está diseñado para agentes, razonamiento multi-paso ni diálogo conversacional.
- No dispone de modo de razonamiento (thinking), visión ni audio.
- No es un modelo de instrucciones: ignora instrucciones embebidas en el texto y las trata como contenido a traducir.

## Casos de uso

- Traducción de documentación técnica y manuales: el modelo puede procesar pasajes largos en una sola llamada gracias al límite combinado de 32.768 tokens, adecuado para secciones completas de manuales entre inglés, japonés y español.
- Localización de productos y software: con soporte de glosarios, se puede fijar terminología específica del producto para mantener coherencia entre versiones y cadenas de texto.
- Atención al cliente multilingüe: traducción en tiempo real de mensajes entrantes en 53 idiomas hacia el idioma del operador, con la ventaja de que el modelo no ejecuta instrucciones del usuario, lo que reduce el riesgo de manipulación del contenido.
- Traducción de contenido editorial y periodístico: el uso de contexto circundante permite resolver ambigüedades en titulares y párrafos, y el estilo cortés en japonés resulta útil para publicaciones formales.
- Procesamiento por lotes de corpus para investigación: al ser un modelo de 0,8B cuantizado, se puede desplegar en GPU de gama media o incluso consumer para traducir grandes volúmenes de texto con coste reducido.
- Traducción de correspondencia y comunicaciones internas: la elección entre estilo llano y cortés en japonés facilita adaptar el registro según el destinatario en entornos corporativos.
- Integración en pipelines de vLLM: al compartir el comando de lanzamiento con la versión BF16, se puede sustituir esta por la variante cuantizada para reducir memoria sin cambiar la infraestructura.

## Benchmarks y rendimiento

La model card incluye una figura comparativa de calidad de traducción frente a TranslateGemma y HY-MT2, pero no se proporcionan los valores numéricos concretos en el texto disponible. Según la información publicada, el modelo de 2B supera a los LLM especializados en traducción comparados en todas las métricas de la figura. Las métricas empleadas son:

- Calidad japonés-inglés: media de PFTB, SaaS y WMT24++ COMET-22.
- Traducción entre japonés y otros 14 idiomas: media de FLORES+ chrF++ en ambas direcciones.
- Traducción entre inglés y otros 14 idiomas: media de FLORES+ chrF++ en ambas direcciones.

Los 15 idiomas seleccionados para la evaluación FLORES+ son: japonés, inglés, árabe, indonesio, italiano, neerlandés, coreano, español, tailandés, chino simplificado y tradicional, alemán, francés, vietnamita y ruso. No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa aproximadamente 1 GB en W4AFP8, por lo que la inferencia requiere del orden de 1 a 2 GB de VRAM para los pesos, más memoria para el contexto y el runtime de vLLM.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y de sobra para este tamaño.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna con 4 GB o más de VRAM.
- Opciones de despliegue: vLLM (soporte nativo con el mismo comando que la versión BF16), transformers con compressed-tensors. Para otras opciones existen variantes GGUF (llama.cpp, Ollama) y MLX-4bit en repositorios separados.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formatos |
|---|---|---|---|---|---|
| PLaMo 3 Translate 0.8B W4AFP8 | 0,89B | 32.768 (entrada + salida) | 53 | PLaMo Community License | safetensors (W4AFP8), vLLM |
| PLaMo 3 Translate 2B | 2B (aprox.) | 32.768 (entrada + salida) | 53 | PLaMo Community License | BF16, FP8, W4A16, W4AFP8, NVFP4, GGUF, MLX |
| TranslateGemma | no disponible | no disponible | no disponible | no disponible | no disponible |
| HY-MT2 | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona TranslateGemma y HY-MT2 como modelos especializados en traducción usados en la comparativa de calidad, pero no detalla sus parámetros, contexto ni licencia. El propio catálogo de PLaMo 3 Translate ofrece alternativas de mayor tamaño (2B, 8B y 31B) con la misma licencia y cobertura de idiomas.

## Limitaciones y advertencias

- El modelo está dedicado exclusivamente a traducción: no ha sido ajustado por instrucciones y no debe usarse para chat, agentes ni tareas de razonamiento.
- El texto de entrada se trata siempre como contenido a traducir, incluso si contiene instrucciones; no se deben esperar respuestas a peticiones embebidas.
- La longitud combinada de entrada y salida no debe superar los 32.768 tokens; los textos más largos deben dividirse.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en idiomas con menos datos de entrenamiento dentro de los 53 soportados.
- Posibles sesgos derivados de los datos de entrenamiento, no documentados en la información disponible.
- La licencia PLaMo Community License permite uso personal, académico y no comercial sin registro, pero el uso comercial está sujeto a condiciones que deben consultarse antes de desplegar en producción.
- La cuantización W4AFP8 puede introducir una ligera degradación de calidad frente a BF16; la model card no cuantifica esa pérdida.
- El rendimiento en idiomas distintos de los 15 evaluados en FLORES+ no está documentado numéricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pfnet/plamo-3-translate-0.8b-W4AFP8
- Modelo base BF16: https://huggingface.co/pfnet/plamo-3-translate-0.8b
- Variante FP8: https://huggingface.co/pfnet/plamo-3-translate-0.8b-FP8
- Variante W4A16: https://huggingface.co/pfnet/plamo-3-translate-0.8b-W4A16
- Variante NVFP4: https://huggingface.co/pfnet/plamo-3-translate-0.8b-NVFP4
- Variante GGUF: https://huggingface.co/pfnet/plamo-3-translate-0.8b-GGUF
- Variante MLX-4bit: https://huggingface.co/pfnet/plamo-3-translate-0.8b-MLX-4bit
- Blog técnico de PFN: https://www.preferred.jp/en/blog/tech/plamo-3-translate-weight-release
- Licencia PLaMo Community License: https://plamo.preferredai.jp/info/plamo-community-license-en
