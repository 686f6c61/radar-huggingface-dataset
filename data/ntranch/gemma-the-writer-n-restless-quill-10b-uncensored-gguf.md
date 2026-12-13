# NTRanch/Gemma-The-Writer-N-Restless-Quill-10B-Uncensored-GGUF

## Resumen

Gemma-The-Writer-N-Restless-Quill-10B-Uncensored es un modelo de lenguaje de 10.034.486.784 parámetros (aproximadamente 10B) derivado de la familia Gemma de Google, publicado por el usuario DavidAU en Hugging Face y distribuido en este repositorio por NTRanch como espejo de un único archivo cuantizado. El repositorio que nos ocupa no contiene el modelo original ni una model card técnica: es un mirror de un solo fichero GGUF en cuantización Q5_K_M, de 7.200.394.784 bytes, subido sin modificar el 13 de diciembre de 2026. El autor del mirror declara explícitamente que no es un modelo de NTRanch.

El modelo base es un ajuste fino de Gemma de primera generación (arquitectura transformer decoder-only, 10B de parámetros) orientado a escritura creativa y liberado de los filtros de rechazo habituales, de ahí el apelativo "Uncensored". Está pensado para generación de prosa, narrativa y conversación, no para tareas de razonamiento matemático o código de alta exigencia.

Su relevancia práctica es limitada pero concreta: al estar empaquetado en GGUF, puede ejecutarse en hardware de consumo mediante llama.cpp u Ollama, y su licencia Apache-2.0 permite uso comercial sin las restricciones de la licencia Gemma original. No obstante, la información técnica publicada en este repositorio es mínima y la mayoría de datos de entrenamiento, contexto y benchmarks no están disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma, primera generación) |
| Parámetros totales | 10.034.486.784 (~10B) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q5_K_M (único fichero publicado en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (según la model card del repositorio upstream) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Gemma de Google en su primera generación: un transformer decoder-only denso con atención multi-cabeza, normalización RMSNorm y activación GeGLU, en una variante de aproximadamente 10B parámetros. El ajuste fino lo realizó DavidAU sobre el checkpoint Gemma base, con el objetivo declarado de potenciar la escritura creativa y eliminar los comportamientos de rechazo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el ajuste.

La única innovación documentada en este repositorio es la cuantización Q5_K_M, que reduce el peso del modelo a 7,2 GB manteniendo una calidad cercana a la del modelo en precisión completa. El fichero pasó un escaneo de integridad denominado gguf-radar con resultado CLEAN antes de su subida, y su hash sha256 está publicado para verificación. No hay información sobre decodificación especulativa, atención lineal ni otras optimizaciones de inferencia.

## Capacidades

- Generación de texto y prosa creativa: narrativa, relatos, diálogo y escritura de ficción, que es el propósito principal del ajuste fino.
- Conversación multi-turno: el repositorio está etiquetado como "conversational" y es compatible con endpoints de inferencia.
- Escritura sin filtros de contenido: el ajuste "Uncensored" elimina los rechazos automáticos del modelo base, lo que permite contenido adulto o controvertido.
- Razonamiento general y conocimiento factual: heredado del Gemma base, aunque no se han publicado evaluaciones específicas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Escritura creativa y narrativa: el modelo está ajustado específicamente para generar prosa de ficción, relatos y diálogos con estilo literario, lo que lo hace adecuado para autores que necesitan borradores o variaciones de texto.
- Generación de contenido para juegos de rol: al no tener filtros de rechazo, puede mantener conversaciones en personaje y narrar escenas sin interrupciones por contenido sensible, dentro de un entorno controlado.
- Asistente de escritura en local: con 7,2 GB en Q5_K_M cabe en una GPU de consumo de 8-12 GB de VRAM, por lo que puede desplegarse con Ollama o llama.cpp en un equipo personal sin conexión a servicios en la nube.
- Prototipado de chatbots conversacionales: la etiqueta "conversational" y la compatibilidad con endpoints permiten integrarlo en un backend de chat para pruebas de concepto antes de migrar a un modelo mayor.
- Generación de guiones y material de marketing creativo: para equipos que necesitan producir textos con tono libre y sin restricciones de contenido, con la ventaja de la licencia Apache-2.0 para uso comercial.
- Investigación sobre alineación y filtros de seguridad: al ser un modelo "uncensored" con licencia permisiva, sirve como referencia para estudiar el comportamiento de modelos sin RLHF de rechazo en tareas de evaluación de sesgos y seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,5-8 GB para el fichero Q5_K_M de 7,2 GB, más overhead de contexto y caché KV.
- GPU recomendadas: RTX 3090, RTX 4090, RTX 4080, A100 o H100 para mayor throughput; una RTX 3060 de 12 GB o una RTX 4070 de 12 GB son suficientes para el fichero Q5_K_M.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM (RTX 3060 Ti 8 GB, RTX 3070, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090). En 8 GB el contexto disponible será limitado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con la API de OpenAI (el repo está etiquetado como endpoints_compatible).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-The-Writer-N-Restless-Quill-10B-Uncensored (este) | ~10B | no disponible | Apache-2.0 | GGUF Q5_K_M | Ajuste creativo sin filtros, mirror de un solo fichero |
| Gemma 7B (Google) | 7B | 8K | Gemma License | safetensors, GGUF | Modelo base oficial, con filtros de seguridad |
| Mistral 7B Instruct | 7B | 32K | Apache-2.0 | safetensors, GGUF | Alternativa permisiva con contexto mayor y amplia comunidad |
| Llama 3 8B Instruct | 8B | 8K | Llama 3 License | safetensors, GGUF | Mayor rendimiento general, licencia con restricciones de uso |

La comparación es aproximada: no hay benchmarks publicados para este modelo, por lo que la elección frente a las alternativas debe basarse en el propósito creativo y la licencia, no en métricas de rendimiento.

## Limitaciones y advertencias

- Ausencia de model card técnica: no se documentan datos de entrenamiento, contexto, idiomas ni evaluación, lo que dificulta valorar su calidad frente al Gemma base.
- Riesgo de alucinación: al ser un ajuste fino creativo sin RLHF documentado, la fidelidad factual puede ser menor que la del modelo base.
- Contenido sin filtros: el ajuste "Uncensored" elimina los rechazos de seguridad, por lo que puede generar contenido ofensivo, adulto o dañino sin advertencia; requiere moderación externa en producción.
- Sesgos: no se han publicado análisis de sesgos; al heredar el corpus de Gemma, es probable que arrastre sesgos de género, culturales y lingüísticos del modelo original.
- Contexto e idiomas desconocidos: no hay información sobre la ventana de contexto efectiva ni sobre el soporte multilingüe, lo que limita su uso en tareas que requieran contexto largo o idiomas distintos del inglés.
- Licencia: aunque el repositorio declara Apache-2.0, el modelo base Gemma de Google se distribuye bajo la Gemma License; conviene verificar la compatibilidad legal antes de un uso comercial, ya que la relicenciación de un derivado puede ser discutible.
- Mirror no oficial: este repositorio es un espejo de un único fichero de un tercero, no una release del autor original; para producción conviene descargar desde el repositorio upstream y verificar el hash sha256 publicado.

## Enlaces

- Repositorio del mirror: https://huggingface.co/NTRanch/Gemma-The-Writer-N-Restless-Quill-10B-Uncensored-GGUF
- Repositorio upstream del autor: https://huggingface.co/DavidAU/Gemma-The-Writer-N-Restless-Quill-10B-Uncensored-GGUF
- Modelo base sin cuantizar: https://huggingface.co/DavidAU/Gemma-The-Writer-N-Restless-Quill-10B-Uncensored
- Familia Gemma de Google: https://huggingface.co/google/gemma-7b
