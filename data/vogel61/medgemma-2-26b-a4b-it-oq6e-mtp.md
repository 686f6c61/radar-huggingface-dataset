# vogel61/medgemma-2-26B-A4B-it-oQ6e-mtp

## Resumen

MedGemma 2 26B MoE (A4B) es un modelo multimodal de tipo image-text-to-text desarrollado por Google dentro de la familia MedGemma 2, construido sobre la arquitectura Gemma 4 sin modificaciones estructurales de la base. Está especializado en comprensión de texto e imagen de ámbito médico y se distribuye como checkpoint instruction-tuned orientado a flujos de trabajo clínicos reales, tanto en despliegues de servidor como en entornos con recursos limitados.

La variante A4B emplea una arquitectura Mixture-of-Experts con 25,2B parámetros totales y aproximadamente 3,8B parámetros activos por token, lo que permite un equilibrio entre capacidad y coste de inferencia. Soporta entrada de texto y visión (imágenes, volúmenes y vídeo) con salida únicamente de texto, y su ventana de contexto está validada en 128K tokens, con soporte declarado de hasta 256K en la documentación de la colección.

El modelo es relevante porque traslada MedGemma de la respuesta multimodal pasiva a modelos con capacidad de razonamiento y uso de herramientas, e incorpora los codificadores de visión nativos de Gemma 4 en lugar del codificador MedSigLIP de versiones anteriores. Esta ficha describe la publicación de terceros `vogel61/medgemma-2-26B-A4B-it-oQ6e-mtp`, una cuantización de 6 bits (oQ6e) con decodificación especulativa MTP, no el checkpoint oficial de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Mixture-of-Experts (base Gemma 4, sin modificaciones arquitectónicas) |
| Parametros totales | 26.225.647.442 (según safetensors); 25,2B según model card |
| Parametros activos | ~3,8B por token (8 expertos activos de 128 totales más 1 compartido) |
| Longitud de contexto | Validada en 128K tokens; hasta 256K declarados en la documentación de la colección |
| Tipos de cuantizacion | 6 bits (oQ6e) en esta publicación; el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF) Terms of Use, etiquetada como "other" |
| Formato de pesos | safetensors (repo de 22,9 GB) |

## Arquitectura y entrenamiento

El modelo sigue el diseño Gemma 4 26B MoE (A4B): 30 capas, atención local/global en proporción 5 a 1, ventana deslizante de 1.024 tokens, codificación posicional p-RoPE con p = 0,25 en capas de atención global y RoPE en capas locales, con frecuencias de 1M y 10k respectivamente. El vocabulario es de 262K tokens y el codificador de visión aporta unos 550M parámetros. La variante A4B no incluye codificador de audio, a diferencia de la variante E4B de 4B.

El post-entrenamiento parte de Gemma 4 y utiliza datos médicos desidentificados y con licencia: texto médico, pares pregunta-respuesta, datos EHR basados en FHIR, imágenes de radiología 2D y 3D, histopatología, oftalmología, dermatología y documentos médicos. A diferencia de MedGemma 1 y 1.5, no se realiza pre-entrenamiento médico adicional del codificador de visión, sino que se emplean los codificadores nativos de Gemma 4. La model card no detalla el número de tokens de entrenamiento ni si se aplicaron RLHF o DPO.

La publicación concreta analizada aplica una cuantización de 6 bits (oQ6e) e incorpora decodificación especulativa MTP (multi-token prediction), lo que reduce el coste de memoria y puede mejorar el throughput respecto al checkpoint original en precisión completa.

## Capacidades

- Generación de texto y razonamiento clínico sobre contenido médico.
- Comprensión de imágenes médicas 2D (radiología, dermatología, oftalmología, histopatología).
- Procesamiento de volúmenes 3D y vídeo como entrada visual.
- Respuesta a preguntas médicas multimodales (image-text-to-text).
- Razonamiento multi-paso y uso de herramientas en tareas agénticas, según la evaluación declarada por el autor.
- Capacidad de grounding sobre evidencia visual.
- Manejo de contexto largo para datos EHR (hasta 128K tokens validados).
- Salida exclusivamente textual (no genera imágenes ni audio).
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada.

## Casos de uso

- Triaje asistido en radiología: el modelo puede recibir imágenes 2D y volúmenes 3D junto con el historial clínico en texto y generar un informe preliminar estructurado, aprovechando su codificador de visión nativo y su contexto de 128K tokens para incluir antecedentes del paciente.
- Revisión de historiales EHR a gran escala: con contexto largo validado en 128K tokens y datos FHIR en su entrenamiento, permite resumir y extraer entidades de historiales extensos en un único paso de inferencia.
- Apoyo a la decisión clínica en servidores on-premise: la variante A4B está diseñada para servidores hospitalarios y nube privada, con solo ~3,8B parámetros activos por token, lo que reduce el coste de inferencia frente a un modelo denso de tamaño equivalente.
- Análisis dermatológico y oftalmológico: clasificación y descripción de lesiones o retinografías con salida textual que puede integrarse en sistemas de segunda lectura.
- Procesamiento de documentos médicos: extracción de información de informes, recetas y notas clínicas combinando texto e imágenes escaneadas.
- Asistentes clínicos con razonamiento multi-paso: el modelo puede encadenar consultas a herramientas externas (por ejemplo, bases de datos de fármacos) y razonar sobre los resultados, según las capacidades agénticas declaradas.
- Investigación traslacional: generación de borradores de descripciones de hallazgos en histopatología para revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que MedGemma 2 fue evaluado en tareas de clasificación multimodal, uso agéntico de herramientas, grounding, EHR de contexto largo y tareas textuales, pero la tabla de resultados no se incluye en el extracto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 22,9 GB en cuantización de 6 bits, por lo que se requiere al menos ~24 GB de VRAM para cargar los pesos, más memoria para KV cache y activaciones.
- GPU recomendadas: A100 (40/80 GB) o H100 para despliegues de producción con contexto largo; L40S o RTX 6000 Ada como alternativas de 48 GB.
- GPU de consumo: una RTX 4090 de 24 GB queda al límite y probablemente no permita contexto largo; una RTX 5090 o GPU con 32 GB o más sería más adecuada.
- Opciones de despliegue: transformers (librería declarada), con compatibilidad de endpoints; vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles. La decodificación especulativa MTP incluida en esta publicación debería reducir la latencia por token respecto a la inferencia autoregresiva estándar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Modalidad | Licencia |
|---|---|---|---|---|---|
| MedGemma 2 26B MoE (A4B) | 25,2B | ~3,8B | 128K validados / 256K declarados | Texto + visión | HAI-DEF |
| MedGemma 2 4B (E4B) | ~8B | 4,5B efectivos | 128K validados | Texto + visión + audio | HAI-DEF |
| MedGemma 1.5 | No disponible | No disponible | No disponible | Texto + visión | HAI-DEF |

La comparación con modelos de la misma categoría fuera de la familia MedGemma no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo de uso médico pero no validado como dispositivo médico: la model card lo presenta como base para desarrolladores, no para diagnóstico autónomo.
- Riesgo de alucinación en contenido clínico, especialmente en descripciones de hallazgos visuales.
- Idiomas soportados no especificados; el rendimiento fuera del inglés no está garantizado.
- La licencia HAI-DEF impone condiciones específicas de uso; es necesario revisar los términos antes de un despliegue comercial.
- Esta publicación es una cuantización de terceros (vogel61) con modificación MTP, no el checkpoint oficial; puede haber degradación de precisión respecto al original.
- La variante A4B no procesa audio, a diferencia de la E4B.
- El contexto declarado de 256K no está validado en la model card, que solo confirma 128K.
- El codificador de visión no recibió pre-entrenamiento médico adicional, lo que puede limitar el rendimiento en modalidades muy especializadas frente a versiones anteriores con MedSigLIP.

## Enlaces

- Hugging Face: https://huggingface.co/vogel61/medgemma-2-26B-A4B-it-oQ6e-mtp
- Colección MedGemma 2: https://huggingface.co/collections/google/medgemma-2
- GitHub: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentación: https://developers.google.com/health-ai-developer-foundations/medgemma
- Términos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Model card Gemma 4: https://gemma.ai/models/gemma-4/model-card/
