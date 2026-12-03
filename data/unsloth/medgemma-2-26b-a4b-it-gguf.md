# unsloth/medgemma-2-26B-A4B-it-GGUF

## Resumen

MedGemma 2 26B A4B (instruction-tuned) es un modelo multimodal de Google especializado en texto e imagen médica, construido sobre la arquitectura Gemma 4 sin modificaciones estructurales de la base. Se distribuye como un checkpoint ajustado por instrucciones con arquitectura Mixture-of-Experts: 26 mil millones de parámetros totales y aproximadamente 4 mil millones activos por token, lo que permite desplegarlo en servidores on-premise hospitalarios y nubes privadas con un coste computacional contenido. Esta ficha describe la versión cuantizada en GGUF publicada por Unsloth (formato dinámico 3.0), pensada para inferencia local con llama.cpp, Ollama y motores compatibles.

El modelo resuelve el salto de MedGemma 1 y 1.5 (respuesta multimodal pasiva) a un modelo con capacidad de razonamiento orientado a flujos clínicos reales, con ventana de contexto de hasta 256K tokens y soporte nativo de imágenes 2D y 3D (radiología, histopatología, oftalmología, dermatología) además de documentos médicos y datos EHR basados en FHIR. El encoder visual es el nativo de Gemma 4, sin preentrenamiento médico adicional del mismo, a diferencia de las versiones anteriores que usaban un encoder derivado de MedSigLIP.

La relevancia actual reside en que ofrece un modelo médico abierto (bajo licencia HAI-DEF) con contexto muy largo, capacidad de razonamiento y un perfil MoE que reduce el coste de inferencia frente a un denso de 26B. La cuantización GGUF de Unsloth facilita su despliegue en hardware modesto sin renunciar a la ventana de contexto completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), Mixture-of-Experts; atencion local/global 5:1, p-RoPE (p=0.25) en capas globales, RoPE en locales (frecuencias 1M global / 10k local) |
| Parametros totales | 25.233.142.046 (aprox. 26B) |
| Parametros activos | Aproximadamente 4B por token (variante A4B) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic 3.0); niveles concretos no disponibles en la informacion |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF) Terms of Use |
| Formato de pesos | GGUF (repo de 413,2 GB); safetensors en el modelo base |
| Entrada | Texto e imagen (image-text-to-text) |
| Modelo base | google/medgemma-2-26B-A4B-it |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Gemma 4 sin modificaciones: transformer decoder-only con atención local y global en proporción 5 a 1, codificación posicional p-RoPE con p=0,25 en las capas de atención global y RoPE estándar en las locales, con frecuencias de 1M y 10k respectivamente. La variante 26B es Mixture-of-Experts con aproximadamente 4B parámetros activos por token, lo que reduce el coste de cómputo respecto a un denso equivalente. El encoder visual es el nativo de Gemma 4, sin preentrenamiento médico adicional, a diferencia de MedGemma 1 y 1.5 que usaban un encoder derivado de MedSigLIP.

El post-entrenamiento parte de Gemma 4 y utiliza un conjunto diverso de datos médicos deidentificados y con licencia: texto médico, pares pregunta-respuesta clínicos, datos EHR basados en FHIR, imágenes de radiología 2D y 3D, histopatología, oftalmología, dermatología y documentos médicos. La variante de 4B incorpora además audio médico; la de 26B no lo menciona. No se detalla en la información disponible el número exacto de tokens de entrenamiento ni la composición porcentual del dataset, ni si se aplicaron etapas específicas de RLHF o DPO más allá del ajuste por instrucciones.

## Capacidades

- Generación de texto y razonamiento clínico multi-paso sobre contenido médico.
- Comprensión de imágenes médicas: radiología 2D y 3D, histopatología, oftalmología y dermatología.
- Procesamiento de documentos médicos y datos EHR estructurados en formato FHIR.
- Respuesta multimodal imagen-texto (pipeline image-text-to-text).
- Ventana de contexto de hasta 256K tokens, apta para historiales clínicos extensos y series de imágenes.
- Capacidad de razonamiento orientada a flujos de trabajo clínicos (el modelo se describe como "reasoning-capable").
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente y multi-step reasoning: no confirmadas explícitamente en la información disponible.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Modo thinking con etiquetas think: no confirmado en la información disponible.
- Audio: solo en la variante 4B, no en la 26B.

## Casos de uso

- Triaje asistido en urgencias: el modelo puede ingerir un historial clínico extenso junto con imágenes de radiología y generar un resumen estructurado para revisión por el clínico, aprovechando la ventana de 256K tokens para mantener todo el contexto en una sola pasada.
- Segunda lectura de radiología: análisis de imágenes 2D y 3D para generar descripciones preliminares y señalar hallazgos que el radiólogo debe verificar, adecuado por su entrenamiento específico en imagen médica.
- Análisis de histopatología y dermatología: clasificación y descripción de imágenes de tejido y piel para apoyar la priorización de casos en laboratorios con volumen alto.
- Procesamiento de documentación clínica: extracción y resumen de informes, notas y documentos médicos heterogéneos, útil para digitalización y estructuración de archivos históricos.
- Integración con sistemas EHR: consumo de datos FHIR para generar resúmenes de paciente y responder consultas sobre el registro clínico, desplegado on-premise para mantener los datos dentro del perímetro hospitalario.
- Asistente de formación médica: generación de explicaciones razonadas sobre casos clínicos con imágenes asociadas, para residentes y estudiantes, con la advertencia de que las salidas requieren verificación profesional.
- Despliegue en servidores hospitalarios privados: el perfil MoE (4B activos) y la cuantización GGUF permiten ejecutar el modelo en hardware on-premise sin GPU de gama alta, manteniendo la soberanía del dato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye gráficas de divergencia KL frente a tamaño para las cuantizaciones GGUF de Unsloth (chat general y chat médico), pero no se proporcionan valores numéricos de MMLU, HumanEval, GSM8K ni métricas clínicas en el texto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con cifras concretas; el repo GGUF ocupa 413,2 GB en total (incluye todos los niveles de cuantización), por lo que el nivel elegido determina el requisito real.
- GPU recomendadas: para despliegue a contexto completo (256K) se requiere hardware de clase servidor (A100/H100 o equivalentes con memoria suficiente); para cuantizaciones bajas puede caber en GPUs de consumo de gama alta, aunque el dato exacto no está disponible.
- Cabe en GPU de consumo: probable en cuantizaciones agresivas, pero no confirmado con cifras en la información disponible.
- Opciones de despliegue: llama.cpp, Ollama y motores compatibles con GGUF (el repo está marcado como endpoints_compatible); Unsloth publica una guía específica de ejecución.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma 2 26B A4B (esta ficha) | 26B totales / ~4B activos (MoE) | 256K | Texto + imagen médica | HAI-DEF | GGUF (Unsloth), base en HF |
| MedGemma 2 4B (E4B) | ~4B (denso) | 128K | Texto + imagen + audio médico | HAI-DEF | HF |
| MedGemma 1.5 | No disponible | No disponible | Texto + imagen médica (encoder MedSigLIP) | HAI-DEF | HF |
| MedGemma 1 | No disponible | No disponible | Texto + imagen médica | HAI-DEF | HF |

La comparación con modelos médicos abiertos de otros proveedores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No apto para uso clínico: el modelo no debe emplearse para diagnóstico, decisiones de tratamiento ni ninguna decisión directa sobre pacientes; las salidas pueden ser erróneas o incompletas y requieren verificación por profesionales cualificados.
- Riesgo de alucinación: inherente a los modelos generativos, especialmente crítico en contexto médico donde una salida incorrecta puede tener consecuencias graves.
- Licencia restrictiva: HAI-DEF Terms of Use impone condiciones específicas para uso comercial y sanitario; es necesario revisarlas antes de cualquier despliegue en producción.
- Idiomas soportados no especificados: no se puede garantizar un rendimiento adecuado fuera del inglés sin validación previa.
- Sesgos: no se documentan en la información disponible los sesgos conocidos del modelo; deben evaluarse específicamente en el dominio de despliegue.
- El encoder visual no tiene preentrenamiento médico adicional (es el nativo de Gemma 4), lo que puede afectar a la robustez en modalidades poco representadas.
- La variante 26B no incluye audio médico, a diferencia de la 4B.
- El tamaño del repo GGUF (413,2 GB) implica requisitos de almacenamiento considerables si se descargan todos los niveles de cuantización.

## Enlaces

- Hugging Face (esta versión GGUF): https://huggingface.co/unsloth/medgemma-2-26B-A4B-it-GGUF
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Guía de ejecución de Unsloth: https://unsloth.ai/docs/models/medgemma-2
- Benchmarks de cuantización Unsloth Dynamic 3.0: https://unsloth.ai/docs/basics/unsloth-dynamic-v3.0-gguf
- Repositorio Unsloth: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
- Google Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Colección MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- GitHub de Google Health: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentación HAI-DEF: https://developers.google.com/health-ai-developer-foundations/medgemma
- Términos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Model card de Gemma 4: https://gemma.ai/models/gemma-4/model-card/
- Model card de MedGemma 1.5: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5
- Model card de MedGemma 1: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1
