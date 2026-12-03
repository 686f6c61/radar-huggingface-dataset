# Serkan007/TranslateGemma-27B

## Resumen

TranslateGemma-27B es un modelo de traducción automática desarrollado por Google Translate, construido sobre la familia Gemma 3. Se distribuye como un modelo multimodal de tipo image-text-to-text capaz de traducir texto plano y de extraer y traducir texto contenido en imágenes, cubriendo 55 idiomas. El repositorio analizado (Serkan007/TranslateGemma-27B) es una redistribución no oficial del modelo original `google/translategemma-27b-it`, con 27.432.406.640 parámetros reales según los pesos en safetensors y un tamaño de repositorio de 54,9 GB.

El modelo resuelve el problema de la traducción multilingüe de alta calidad en entornos con recursos limitados, ya que su tamano relativamente contenido permite desplegarlo en portátiles, estaciones de trabajo o infraestructura cloud propia. Frente a los grandes modelos generalistas, TranslateGemma está especializado: su plantilla de chat es deliberadamente restrictiva y exige códigos de idioma de origen y destino en formato ISO 639-1 (con variantes regionalizadas ISO 3166-1), lo que reduce la ambigüedad en la dirección de la traducción.

La relevancia actual del modelo radica en su combinación de especialización, multimodalidad y licencia abierta Gemma. No obstante, conviene senalar que el repositorio de Hugging Face consultado registra solo 79 descargas y 0 likes, y que la información pública disponible sobre benchmarks es escasa, por lo que esta ficha distingue en todo momento entre los datos confirmados y los no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Gemma 3 (image-text-to-text) |
| Parametros totales | 27.432.406.640 (27,4 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2K tokens de entrada total (las imágenes se codifican a 256 tokens cada una, a resolución 896 x 896) |
| Tipos de cuantizacion | no disponible en la información proporcionada (pesos en safetensors, presumiblemente bfloat16) |
| Idiomas soportados | 55 idiomas (lista concreta no disponible) |
| Licencia | Gemma (con acceso restringido mediante aceptación de la licencia de uso de Google) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 54,9 GB |
| Autoria | Google Translate (redistribuido por Serkan007) |

## Arquitectura y entrenamiento

TranslateGemma se basa en la familia Gemma 3, una arquitectura transformer multimodal que procesa entradas de texto e imagen. Las imágenes se normalizan a 896 x 896 píxeles y se codifican en 256 tokens cada una, lo que se suma al presupuesto total de contexto de 2K tokens. El modelo emplea una plantilla de chat específica implementada sobre el sistema de chat templating de transformers, compatible con `apply_chat_template()` y con el procesador Gemma 3. Esta plantilla solo admite los roles User y Assistant, y el rol User exige una lista de contenido con exactamente una entrada que especifique tipo (texto o imagen), código de idioma de origen y código de idioma de destino.

El modelo está especializado en traducción mediante instrucciones y fue desarrollado por el equipo de Google Translate. La model card menciona un informe técnico (arXiv:2601.09012) y remite al informe técnico de Gemma 3 (arXiv:2503.19786) para los detalles de arquitectura y los tokens de control especiales. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones como decodificación especulativa o atención lineal. La model card sí indica que el modelo puede responder a otras técnicas de prompting (por ejemplo, posedición automática de traducciones), aunque no están oficialmente soportadas y deben construirse manualmente con los tokens de control de Gemma 3.

## Capacidades

- Traducción de texto directa entre 55 idiomas, con dirección especificada mediante códigos ISO 639-1 o variantes regionalizadas (por ejemplo, `en`, `en_US`, `de-DE`).
- Extracción y traducción de texto contenido en imágenes (OCR implícito seguido de traducción), con imágenes normalizadas a 896 x 896 y codificadas a 256 tokens.
- Procesamiento multimodal de entrada image-text-to-text mediante el pipeline de transformers.
- Soporte de conversación multi-turno limitado a los roles User y Assistant según la plantilla oficial.
- Capacidad potencial de posedición automática de traducciones mediante prompts personalizados con tokens de control, aunque no está oficialmente soportada.
- No se documentan en la información disponible capacidades de tool calling, function calling, razonamiento multi-paso, agentes, modo thinking, audio ni generación de código.

## Casos de uso

- Traducción de documentación técnica multilingüe: el modelo traduce directamente entre pares de idiomas especificando códigos ISO, lo que permite integrarlo en pipelines de localización que procesan ficheros de documentación por lotes con una ventana de 2K tokens por segmento.
- Traducción de carteles y senalética en imágenes: gracias a su capacidad image-text-to-text, puede procesar fotografías de carteles (por ejemplo, senales de tráfico en checo) y devolver el texto traducido al idioma destino, útil en aplicaciones de viaje o realidad aumentada.
- Atención al cliente multilingüe: el modelo puede traducir mensajes entrantes de usuarios en 55 idiomas antes de pasarlos a un sistema de gestión de tickets, con la ventaja de que su especialización reduce el riesgo de respuestas conversacionales no deseadas.
- Localización de interfaces de software: traducción de cadenas cortas de UI entre idiomas con control explícito de la dirección mediante la plantilla de chat, lo que facilita la automatización de flujos de internacionalización.
- Digitalización y traducción de documentos escaneados: al aceptar imágenes como entrada, puede extraer y traducir texto de facturas, formularios o contratos escaneados, integrándose en flujos de procesamiento documental.
- Investigación en traducción automática: su licencia abierta y su tamano de 27,4 mil millones de parámetros lo hacen adecuado como base para experimentos de evaluación, comparación de técnicas de prompting o estudios de posedición automática.
- Despliegue en infraestructura propia: al caber en entornos con recursos limitados según la model card, puede alojarse en estaciones de trabajo con GPU de gama alta para organizaciones que necesitan confidencialidad y no pueden enviar datos a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en el tamano (27,4 mil millones de parámetros), en bfloat16 los pesos ocuparían aproximadamente 55 GB, lo que exige GPUs con 80 GB (A100, H100) o configuraciones multi-GPU; en cuantizaciones de 8 bits o 4 bits el requisito bajaría a rangos de 28 GB y 14-16 GB respectivamente, aunque no se confirman cuantizaciones publicadas para este repositorio.
- GPU recomendadas: A100 80 GB, H100 80 GB para precisión completa; GPUs consumer de gama alta (RTX 4090 con 24 GB) solo serían viables con cuantización agresiva, dato no confirmado.
- Cabe en consumer GPU: no disponible de forma confirmada; probablemente solo con cuantización de 4 bits en GPUs de 24 GB o superiores.
- Opciones de despliegue: transformers (pipeline image-text-to-text y AutoModelForImageTextToText), text-generation-inference (tag `text-generation-inference` en el repositorio) y endpoints compatibles. No se confirma soporte de llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TranslateGemma-27B | 27,4 mil millones | 2K tokens | 55 | Gemma | Hugging Face (acceso con aceptación de licencia) |
| Gemma 3 (familia base) | no disponible en la información | no disponible en la información | multilingüe general | Gemma | Hugging Face |
| Alternativas especializadas en traducción de otros proveedores | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoría, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; como modelo de traducción entrenado por Google, puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: no cuantificado; en tareas de traducción el riesgo se manifiesta como traducciones inventadas o adaptaciones no fieles, especialmente en idiomas de bajos recursos.
- Limitaciones de contexto: la ventana de entrada es de solo 2K tokens, lo que restringe la traducción de documentos largos sin segmentación previa; cada imagen consume 256 tokens del presupuesto.
- Limitaciones de idioma: se anuncian 55 idiomas, pero la lista concreta y la calidad por par de idiomas no están disponibles en la información proporcionada.
- Restricciones de licencia: la licencia Gemma exige aceptar los términos de uso de Google y tiene condiciones específicas para uso comercial que deben revisarse antes de desplegar el modelo en producción.
- Redistribución no oficial: el repositorio analizado (Serkan007/TranslateGemma-27B) no es el repositorio oficial de Google; se recomienda verificar la integridad de los pesos y preferir `google/translategemma-27b-it` para uso en producción.
- Plantilla de chat restrictiva: solo admite los roles User y Assistant, y el contenido debe seguir una estructura estricta; un uso incorrecto provoca errores en la aplicación de la plantilla.
- Escasa adopción verificable: 79 descargas y 0 likes en el repositorio consultado, sin datos de benchmarks publicados en la información disponible.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/Serkan007/TranslateGemma-27B
- Informe técnico de TranslateGemma: https://arxiv.org/pdf/2601.09012
- Informe técnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Responsible Generative AI Toolkit: https://ai.google.dev/responsible
- TranslateGemma en Kaggle: https://www.kaggle.com/models/google/translategemma/
- TranslateGemma en Vertex Model Garden: https://console.cloud.google.com/vertex-ai/publishers/google/model-garden/translategemma
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
