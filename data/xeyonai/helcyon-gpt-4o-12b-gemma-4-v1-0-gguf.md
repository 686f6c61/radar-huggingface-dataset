# XeyonAI/Helcyon-GPT-4o-12b-Gemma-4-v1.0-GGUF

## Resumen

Helcyon GPT-4o 12B es un ajuste fino conversacional de un modelo base Gemma 4 de aproximadamente 11,9 mil millones de parámetros, publicado por XeyonAI (proyecto Helcyon) y distribuido en formato GGUF para inferencia local. El objetivo declarado por el autor es reproducir el tono, el humor y el estilo conversacional de GPT-4o en un modelo ejecutable en hardware de consumo, orientado a conversación, escritura creativa, roleplay y asistencia cotidiana.

El modelo se presenta como un "companion AI" de propósito general conversacional, con personalidad definida y una tarjeta de personaje descargable desde la web del proyecto. La model card menciona también la disponibilidad de un fichero mmproj para capacidades de visión, aunque no detalla el alcance de las mismas.

Es relevante ahora porque el autor lo plantea como una preservación del estilo conversacional de GPT-4o ante su retirada prevista en enero de 2027, y porque el repositorio GGUF (69,1 GB) permite desplegarlo íntegramente en local con runtimes compatibles con GGUF y plantilla de chat nativa de Gemma 4.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), ajuste fino conversacional; detalles internos no disponibles |
| Parámetros totales | 11.907.350.576 (aproximadamente 11,9 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card recomienda usar la longitud de contexto suministrada junto a los ficheros, sin cifra explícita) |
| Tipos de cuantización | GGUF en varias cuantizaciones (el autor no lista los niveles concretos; recomienda elegir según RAM/VRAM disponibles) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (repositorio de 69,1 GB); mmproj para visión mencionado en la model card |

## Arquitectura y entrenamiento

El modelo parte de un fundamento Gemma 4 de 11,9 B de parámetros y se somete a un ajuste fino con lo que el autor describe como "datasets auténticos de GPT-4o" combinados con entrenamiento propio de Helcyon en comportamiento, escritura creativa, roleplay y personalidad. La model card no especifica el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF, DPO u otras fases de alineamiento posteriores al SFT. Tampoco se detalla si la arquitectura incorpora innovaciones específicas más allá de las propias de Gemma 4.

El autor indica que el ajuste busca reforzar la conciencia conversacional y la utilidad práctica manteniendo un carácter reconocible, con énfasis en calidez, espontaneidad, curiosidad y conexión. Se menciona que los modelos de la familia Helcyon comparten parte de las bases de entrenamiento pero difieren en personalidad y énfasis. La model card incluye además una tabla de parámetros de muestreo recomendados (temperatura 0,8, top-p 0,95, top-k 64, min-p 0,05, repeat penalty 1,07, max tokens 2048, DRY desactivado, XTC desactivado) y advierte de no aplicar plantillas de chat ni presets de muestreo de otros modelos.

## Capacidades

- Generación de texto conversacional en inglés con tono cálido, juguetón y reflexivo, según el autor.
- Escritura creativa: narrativa, exploración imaginativa y conversaciones guiadas por personaje.
- Roleplay con tarjeta de personaje suministrada por el proyecto (descargable desde la web de Helcyon).
- Asistencia práctica: brainstorming, redacción, organización y resolución de problemas cotidianos.
- Capacidad multimodal de visión mencionada mediante fichero mmproj, sin especificación del alcance.
- Ajuste de estilo conversacional: respuestas detalladas o breves según el contexto.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso ni modo de pensamiento explícito.
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma del repositorio.

## Casos de uso

- Compañía conversacional local: despliegue en un equipo personal con llama.cpp u Ollama para mantener conversaciones multi-turno con una personalidad consistente, aprovechando que el modelo está ajustado específicamente para ese estilo y no requiere conexión a la nube.
- Escritura creativa y narrativa: generación de relatos, diálogos y borradores de ficción con un tono definido, usando los parámetros de muestreo recomendados (temperatura 0,8, top-p 0,95) para preservar la voz del modelo.
- Roleplay y juegos de mesa narrativos: uso con tarjeta de personaje para sesiones de rol asistidas por IA, donde la coherencia de carácter y la capacidad de mantener un registro conversacional son el requisito principal.
- Asistencia cotidiana en local: organización, brainstorming y redacción de textos breves en un entorno sin acceso a internet, útil en contextos de privacidad o entornos aislados.
- Evaluación de ajustes finos conversacionales: como referencia para investigadores que comparan técnicas de ajuste de personalidad sobre modelos Gemma 4 de escala 12 B.
- Prototipado de asistentes con interfaz de chat: integración en aplicaciones con endpoints compatibles (la etiqueta `endpoints_compatible` sugiere compatibilidad con API de estilo OpenAI en runtimes que la soporten), usando GGUF y plantilla nativa de Gemma 4.
- Experimentación con visión si se integra el mmproj en un runtime compatible: descripción de imágenes en conversaciones, aunque el autor no detalla capacidades concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explícita en la model card; el autor remite a elegir la cuantización según la memoria disponible, la longitud de contexto, la KV cache y el offload a GPU.
- Con 11,9 B de parámetros, una cuantización Q4 típica se sitúa en torno a 7-9 GB de pesos, y Q8 en torno a 12-13 GB (estimación general para modelos de este tamaño, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en RTX 4090 (24 GB) con cuantizaciones altas, y en GPUs de 16 GB con cuantizaciones de 4-6 bits; en A100 u H100 sin problema, aunque no se documentan cifras.
- Compatibilidad con GPU de consumo: probable en tarjetas con 12 GB o más usando cuantizaciones bajas; no confirmado en la información disponible.
- Opciones de despliegue: runtimes GGUF compatibles con Gemma 4, incluyendo llama.cpp, Ollama y backends con endpoints compatibles; se recomienda usar la plantilla de chat nativa del modelo.
- Latencia y throughput: no disponibles.
- El repositorio completo ocupa 69,1 GB, por lo que conviene descargar solo la cuantización necesaria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Helcyon GPT-4o 12B (Gemma 4) | 11,9 B | no disponible | no disponible | Companion conversacional en inglés, GGUF |
| Gemma 4 12B base (referencia) | ~12 B | no disponible | no disponible | Modelo general de Google Gemma 4; ajuste fino del que deriva este modelo |
| Gemma 3 12B | ~12 B | no disponible | no disponible | Familia anterior citada por el autor como base que no pudo usarse por el alineamiento RLHF |

No se dispone de datos de benchmarks ni de nombres de modelos comparables alternativos en la información proporcionada. La comparativa se limita al propio linaje Gemma y a la referencia alineada del autor al ajuste fino, sin cifras para contrastar.

## Limitaciones y advertencias

- Alucinación: como cualquier LLM local, el autor advierte explícitamente de que puede cometer errores y recomienda verificar información importante, especialmente en decisiones de alto impacto.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones derivadas del modelo base Gemma 4; en producción hay que consultar la licencia del repositorio antes de distribuir o comercializar.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad; el ajuste hacia una personalidad concreta puede introducir sesgos de estilo y de contenido.
- Capacidades de herramientas: no se documenta soporte de tool calling ni de razonamiento multi-paso, por lo que no es adecuado para pipelines de agentes o automatización.
- Contexto: la longitud de contexto no está especificada; hay que consultar la configuración suministrada con los ficheros y prever el impacto en la KV cache.
- Visión: la capacidad multimodal se menciona solo con un mmproj disponible, sin alcance ni pruebas documentadas.
- Plantilla de chat: el autor advierte de no aplicar plantillas ni presets de muestreo ajenos, lo que puede degradar el comportamiento.
- Tamaño del repositorio (69,1 GB) frente a 4 likes y 2145 descargas: proyecto pequeño y poco contrastado; conviene validar el comportamiento antes de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/XeyonAI/Helcyon-GPT-4o-12b-Gemma-4-v1.0-GGUF
- Web del proyecto Helcyon (tarjeta de personaje): https://helcyon.xeyonai.workers.dev/
