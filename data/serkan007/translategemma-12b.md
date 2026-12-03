# Serkan007/TranslateGemma-12B

## Resumen

TranslateGemma-12B es un modelo de traducción automática desarrollado por Google Translate, construido sobre la familia Gemma 3. El modelo está diseñado específicamente para tareas de traducción entre 55 idiomas, tanto a partir de texto plano como de imágenes (traducción con extracción de texto, por ejemplo carteles o documentos escaneados). Esta ficha corresponde al repositorio `Serkan007/TranslateGemma-12B`, una redistribución del modelo original `google/translategemma-12b-it` publicada por un tercero.

El modelo emplea una arquitectura transformer multimodal derivada de Gemma 3, con 12.187.325.040 parámetros totales (aproximadamente 12,2 mil millones) y un contexto de entrada de 2K tokens. Las imágenes se normalizan a 896 x 896 píxeles y se codifican en 256 tokens cada una. Su tamaño relativamente contenido permite desplegarlo en entornos con recursos limitados, como portátiles, estaciones de trabajo o infraestructura cloud propia.

La relevancia de este modelo radica en su especialización: frente a modelos generalistas que traducen como capacidad secundaria, TranslateGemma está entrenado y empaquetado con una plantilla de chat específica que obliga a declarar el código de idioma origen y destino (ISO 639-1, opcionalmente regionalizado), lo que reduce ambigüedades y mejora la consistencia en pipelines de traducción automatizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en Gemma 3 (image-text-to-text) |
| Parametros totales | 12.187.325.040 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2K tokens de entrada (total, incluyendo imagen codificada en 256 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 55 idiomas (códigos ISO 639-1, con variantes regionalizadas ISO 3166-1) |
| Licencia | Gemma (requiere aceptación de los términos de uso de Google) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

TranslateGemma se basa en la arquitectura Gemma 3, un transformer multimodal que procesa entradas de texto e imagen. El modelo incorpora un codificador visual que normaliza las imágenes a 896 x 896 píxeles y las proyecta en 256 tokens, que se concatenan con el texto de entrada. La plantilla de chat es fuertemente restrictiva: solo admite roles User y Assistant, y el contenido del mensaje de usuario debe ser una lista con exactamente una entrada que declare el tipo (`text` o `image`), el código de idioma origen (`source_lang_code`) y el código de idioma destino (`target_lang_code`).

Los detalles concretos sobre el número de tokens de entrenamiento, la composición del dataset y si se aplicaron técnicas de RLHF o DPO no están disponibles en la información proporcionada. La model card remite al informe técnico (arXiv:2601.09012) para los detalles de entrenamiento. Como innovación destacable, el modelo soporta traducción directa de texto y extracción-traducción desde imagen mediante una única plantilla de chat, y puede responder a técnicas de prompting alternativas (como postedición automática) usando los tokens de control especiales descritos en el informe técnico de Gemma 3 (arXiv:2503.19786), aunque estas no están oficialmente soportadas.

## Capacidades

- Traducción de texto entre 55 idiomas, con soporte de códigos ISO 639-1 y variantes regionalizadas (por ejemplo, `en-US`, `pt-BR`).
- Extracción de texto a partir de imágenes y traducción del mismo en una sola pasada (image-text-to-text).
- Procesamiento de imágenes normalizadas a 896 x 896 píxeles, codificadas en 256 tokens.
- Conversación multi-turno limitada a los roles User y Assistant.
- Posible soporte de postedición automática de traducciones mediante prompting manual con tokens de control especiales (no oficialmente soportado).
- Capacidades multilingües restringidas a los 55 idiomas declarados; no se especifica la lista completa en la información disponible.
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Traducción de documentación técnica: el modelo puede traducir manuales y guías entre los 55 idiomas soportados declarando explícitamente el par de idiomas, lo que resulta adecuado para pipelines de localización automatizada.
- Traducción de carteles y señales en imagen: gracias a su pipeline image-text-to-text, puede extraer el texto de una fotografía (por ejemplo, una señal de tráfico o un menú) y traducirlo en una sola llamada, útil en aplicaciones de viaje o realidad aumentada.
- Localización de interfaz de usuario: con un contexto de 2K tokens, puede procesar cadenas cortas y medianas de forma iterativa dentro de un pipeline de CI/CD de localización, manteniendo consistencia mediante los códigos de idioma explícitos.
- Atención al cliente multilingüe: puede traducir mensajes de usuarios entre idiomas en un sistema de ticketing, aunque su contexto de 2K tokens limita la longitud de las conversaciones que puede manejar en una sola pasada.
- Digitalización de documentos escaneados: combinando extracción de texto desde imagen y traducción, es adecuado para procesar facturas, formularios o contratos en formato imagen y obtener la versión traducida.
- Postedición asistida: equipos de traducción pueden usar el modelo para generar borradores y aplicar postedición manual, aprovechando la plantilla de chat para fijar el par de idiomas y reducir ambigüedades.
- Traducción en dispositivos con recursos limitados: su tamaño de 12,2B parámetros permite desplegarlo en estaciones de trabajo o portátiles con GPU de gama alta, sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 12,2B parámetros en bfloat16 requiere aproximadamente 24,4 GB solo para los pesos, a los que hay que sumar la caché KV y el codificador visual.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar que funcione en GPU con 24 GB o más de VRAM (por ejemplo, RTX 4090, A100 40GB, H100), pero no se confirma en la documentación.
- ¿Cabe en GPU de consumo? No confirmado. El tamaño del repositorio (24,4 GB) sugiere que los pesos en bfloat16 no caben en GPU de consumo con menos de 24 GB de VRAM sin cuantización.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`) y endpoints compatibles (tag `endpoints_compatible`). No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| TranslateGemma-12B | 12,2B | 2K tokens | 55 | Gemma | Traducción texto e imagen, plantilla de chat específica |
| Gemma 3 (modelo base) | No disponible | No disponible | No disponible | Gemma | Modelo generalista del que deriva; no especializado en traducción |
| Alternativas de traducción open source | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa cuantitativa con modelos de traducción alternativos.

## Limitaciones y advertencias

- Contexto de entrada limitado a 2K tokens, lo que restringe la longitud de los textos que puede traducir en una sola pasada.
- La plantilla de chat solo admite los roles User y Assistant, y exige declarar los códigos de idioma origen y destino; si el par de idiomas no está soportado, se produce un error al aplicar la plantilla.
- Solo se soportan 55 idiomas; no se especifica la lista completa en la información disponible.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado para tareas de agente general.
- La licencia Gemma requiere aceptación de los términos de uso de Google y puede imponer restricciones adicionales para uso comercial; es necesario revisar los términos antes de desplegarlo en producción.
- Este repositorio es una redistribución de terceros (`Serkan007/TranslateGemma-12B`) del modelo original `google/translategemma-12b-it`; no es una publicación oficial de Google, lo que introduce un riesgo de integridad y de desactualización respecto al original.
- Riesgo de alucinación y de errores de traducción en textos ambiguos, dominios muy especializados o idiomas con pocos recursos; no se han publicado evaluaciones de sesgo en la información disponible.
- No se dispone de información sobre sesgos conocidos ni sobre el comportamiento del modelo fuera de la plantilla de chat oficial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Serkan007/TranslateGemma-12B
- Modelo original (referenciado en la model card): https://huggingface.co/google/translategemma-12b-it
- Informe técnico de TranslateGemma: https://arxiv.org/pdf/2601.09012
- Informe técnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Responsible Generative AI Toolkit: https://ai.google.dev/responsible
- TranslateGemma en Kaggle: https://www.kaggle.com/models/google/translategemma/
- TranslateGemma en Vertex Model Garden: https://console.cloud.google.com/vertex-ai/publishers/google/model-garden/translategemma
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
