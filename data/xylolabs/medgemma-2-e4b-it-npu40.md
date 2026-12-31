# Xylolabs/medgemma-2-E4B-it-NPU40

## Resumen
medgemma-2-E4B-it-NPU40 es una conversión cuantizada y compilada por Xylolabs del modelo médico multimodal google/medgemma-2-E4B-it, orientada a ejecutarse en tarjetas NPU PCIe mediante el compilador xylo-npu-compiler y el formato de empaquetado n40pack. Incluye el decodificador de texto, el codificador de visión y el codificador de audio del modelo base, cuantizados con la herramienta tensix-bfp-gptq. El paquete completo ocupa unos 8,8 GB en el repositorio.

El modelo subyacente, MedGemma 2 4B (E4B), es un modelo médico multimodal de Google construido sobre la arquitectura Gemma 4, con unos 4B de parámetros efectivos, una ventana de contexto de hasta 128K tokens y capacidad para texto, imagen y audio médico. Esta variante concreta no añade entrenamiento nuevo: es una reempaquetado con cuantización W8A16 (Global8) pensada para despliegue en hardware NPU de servidor o borde, no en GPU convencional.

Su relevancia radica en que permite ejecutar un modelo médico de 4B en tarjetas NPU dedicadas con requisitos de memoria reducidos (8,28 GB el decodificador, 313 MB el codificador de audio y 184 MB el de visión), aunque con restricciones de licencia importantes: las copias compiladas quedan bajo Xylolabs Proprietary License 1.0 y el modelo original bajo los HAI-DEF Terms of Use de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E4B dense) con codificadores de visión y audio |
| Parametros totales | 4B efectivos (variante E4B) |
| Parametros activos | No aplica (modelo dense) |
| Longitud de contexto | Hasta 128K tokens (según el modelo base) |
| Tipos de cuantizacion | W8A16 Global8 (decodificador y visión); W8A8 Global8 M=64 (audio) |
| Idiomas soportados | Inglés (en), coreano (ko), multilingüe |
| Licencia | Xylolabs Proprietary License 1.0 sobre los archivos compilados; HAI-DEF Terms of Use sobre el modelo original |
| Formato de pesos | n40pack (formato nativo del compilador xylo-npu-compiler) |

## Arquitectura y entrenamiento
El modelo base MedGemma 2 4B (E4B) emplea la arquitectura Gemma 4 sin modificaciones: transformer decoder-only con atención local y global en ratio 5 a 1, p-RoPE con p=0,25 en capas de atención global y RoPE con frecuencias 1M y 10k en capas globales y locales respectivamente. Dispone de codificadores nativos de visión de Gemma 4 (sin preentrenamiento médico adicional, a diferencia de MedGemma 1 y 1.5 que usaban MedSigLIP) y, en la variante 4B, de un codificador de audio.

El postentrenamiento del modelo base parte de Gemma 4 y se realizó con datos médicos desidentificados y con licencia: texto médico, pares pregunta-respuesta clínicos, datos FHIR de historiales electrónicos, imágenes de radiología 2D y 3D, histopatología, oftalmología, dermatología, documentos médicos y audio médico. La presente variante NPU40 no añade entrenamiento: Xylolabs aplicó cuantización tensix-bfp-gptq al decodificador, al codificador de visión y al codificador de audio, empaquetándolos en archivos n40pack compilados para tarjetas NPU PCIe.

## Capacidades
- Comprensión y generación de texto médico con razonamiento clínico de múltiples pasos.
- Comprensión de imágenes médicas: radiología 2D y 3D, histopatología, oftalmología, dermatología.
- Comprensión de audio médico (solo en la variante 4B, marca E4B).
- Generación multimodal imagen-texto-a-texto (pipeline image-text-to-text).
- Razonamiento clínico y respuesta a preguntas médicas con contexto de hasta 128K tokens en el modelo base.
- Capacidad multilingüe con soporte explícito de inglés y coreano.
- Ejecución en hardware NPU PCIe mediante el runtime npu40-rt y el compilador xylo-npu-compiler.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso
- Análisis de estudios de radiología en un servidor hospitalario con NPU PCIe: el modelo puede procesar una imagen de tórax o TC 3D y generar un informe estructurado, aprovechando el codificador de visión cuantizado de 184 MB y la ventana de 128K tokens para incluir contexto del historial del paciente.
- Asistencia a la lectura de láminas de histopatología en el borde: con 184 MB de codificador de visión y 8,28 GB de decodificador W8A16, se ejecuta en tarjetas NPU de borde o puestos de laboratorio, permitiendo clasificar y describir muestras sin enviar imágenes a la nube.
- Dictado y resumen de notas clínicas de voz: el codificador de audio W8A8 (313 MB) permite transcribir y estructurar grabaciones de consulta, generando notas de alta o derivaciones con el decodificador.
- Triaje de imágenes dermatológicas en dispositivos móviles junto a una NPU dedicada: el modelo describe lesiones y sugiere categorías de derivación, con la ventaja de que los datos no salen del dispositivo.
- Preguntas y respuestas sobre guías clínicas y literatura médica: con 128K tokens de contexto, se pueden introducir protocolos completos o varios artículos y formular preguntas específicas con razonamiento clínico.
- Soporte a codificación clínica con datos FHIR: el modelo base se postentrenó con datos FHIR de historiales electrónicos, por lo que puede asistir en la extracción de códigos diagnósticos y la normalización de registros.
- Investigación médica offline en entornos con requisitos de confidencialidad: el despliegue en NPU local permite usar el modelo en hospitales sin conexión a servicios externos, cumpliendo con los términos de HAI-DEF que prohíben usos clínicos directos sin validación regulatoria.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM NPU estimada para inferencia: aproximadamente 8,28 GB para el decodificador W8A16 Global8, 313 MB para el codificador de audio W8A8 y 184 MB para el codificador de visión W8A16, con espacio adicional para KV cache según la longitud de contexto.
- Hardware objetivo: tarjetas NPU PCIe compatibles con xylo-npu-compiler y el runtime npu40-rt. No está diseñado para GPUs convencionales (A100, H100, RTX 4090) ni para aceleración por CPU estándar.
- No cabe en GPU de consumo: el formato n40pack es específico de NPU; requiere instalación de hardware NPU dedicado.
- Opciones de despliegue: runtime npu40-rt con los archivos n40pack. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Nota importante de la model card: los archivos actuales usan el contenedor de layout anterior y npu40-rt solo podrá cargarlos después de que copias convertidas los reemplacen en el repositorio, por lo que la carga directa desde esta revisión no es posible en el estado actual.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| medgemma-2-E4B-it-NPU40 (esta ficha) | 4B efectivos | 128K (modelo base) | NPU PCIe (n40pack) | Xylolabs Proprietary 1.0 + HAI-DEF | Hugging Face (0 descargas, 0 likes) |
| google/medgemma-2-E4B-it | 4B efectivos | 128K | GPU convencional | HAI-DEF Terms of Use | Hugging Face y Google Model Garden |
| MedGemma 2 26B MoE (A4B) | 26B totales, ~4B activos | 256K | Servidores on-premise / nube privada | HAI-DEF Terms of Use | Hugging Face y Google Model Garden |
| MedGemma 1 / 1.5 | No disponible | No disponible | GPU convencional | HAI-DEF Terms of Use | Documentación de Google |

## Limitaciones y advertencias
- Restricciones de licencia dobles: los archivos compilados y textos están bajo Xylolabs Proprietary License 1.0, y el modelo original bajo los HAI-DEF Terms of Use. La Sección 3.2 de dichos términos, incluyendo la Prohibited Use Policy, aplica a cualquiera que use o redistribuya los archivos.
- Uso clínico restringido: HAI-DEF prohíbe usos clínicos directos sin validación regulatoria y otros usos recogidos en su política de uso prohibido.
- El estado de carga es limitado: según la model card, los archivos actuales usan el contenedor de layout anterior y npu40-rt no los cargará hasta que se reemplacen por copias convertidas, por lo que el despliegue directo está condicionado.
- Dependencia de hardware propietario: no funciona en GPU convencionales ni en stacks estándar (vLLM, llama.cpp, Ollama, TGI), lo que limita la portabilidad.
- Sin benchmarks publicados para esta cuantización: la cuantización W8A16/W8A8 puede degradar la precisión clínica respecto del modelo base, y no hay métricas disponibles que lo cuantifiquen.
- Riesgo de alucinación habitual en modelos médicos: se recomienda validación humana y no usar las salidas como diagnóstico.
- Cobertura de idiomas limitada a inglés, coreano y multilingüe genérico; no se garantiza un rendimiento homogéneo en castellano.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso ni de estabilidad en producción.

## Enlaces
- Hugging Face (esta variante): https://huggingface.co/Xylolabs/medgemma-2-E4B-it-NPU40
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Repositorio del compilador: https://github.com/XylolabsInc/xylo-npu-compiler
- Repositorio de tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Colección MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- Repositorio GitHub de MedGemma: https://github.com/google-health/medgemma
- Blog de lanzamiento de MedGemma 2: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentación de MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- Términos de uso HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Model card de Gemma 4: https://gemma.ai/models/gemma-4/model-card/
- Model Garden de MedGemma 2: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
