# norbertaberor/content-moderation

## Resumen

Content-moderation es un ajuste fino (fine-tuning) del modelo Gemma 4 E4B IT de Google DeepMind, publicado por el usuario norbertaberor en Hugging Face. Su propósito es la moderación de contenido contextual: clasifica un mensaje objetivo teniendo en cuenta la conversación circundante y una política de moderación proporcionada por el operador, y devuelve una decisión estructurada en JSON con nivel de riesgo, acción recomendada, evidencias y una marca de revisión humana. El modelo resuelve el problema de la moderación que depende del contexto, donde un mensaje aislado puede ser ambiguo pero resulta evaluable al considerar el hilo completo y las reglas del servicio.

El ajuste se realizó con QLoRA en Unsloth Studio sobre ejemplos sintéticos de moderación. El repositorio contiene únicamente el GGUF fusionado en cuantización Q4_K_M, con tokenizador y plantilla de chat embebidos, por lo que no requiere descargar adaptadores ni el modelo base. El modelo base cuenta con 7.463.013.674 parámetros según los safetensors del repositorio, y el autor lo describe como un experimento, no como un sistema listo para producción.

La relevancia actual radica en su enfoque: moderación contextual con salida JSON validable mediante esquema, orientada a integrarse en pipelines de plataformas que necesitan decisiones auditables. No obstante, se trata de un modelo con cero descargas y cero likes en el momento de la ficha, sin benchmarks publicados y con limitaciones documentadas por el propio autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4 E4B IT; detalles de la arquitectura base no disponibles) |
| Parámetros totales | 7.463.013.674 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (única publicada en el repositorio) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con tokenizador y plantilla de chat embebidos) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 E4B IT, un modelo de la familia Gemma de Google DeepMind. La información disponible no detalla la arquitectura interna del modelo base (número de capas, atención, etc.), más allá de que se trata de un transformer con 7.463.013.674 parámetros totales. El ajuste se realizó mediante QLoRA, una técnica de fine-tuning con cuantización de bajo rango que reduce los requisitos de memoria durante el entrenamiento, ejecutado en Unsloth Studio.

Los datos de entrenamiento consisten en ejemplos sintéticos de moderación, según la model card. No se especifica el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO. La innovación principal no está en la arquitectura sino en la tarea: clasificación contextual de mensajes con política de moderación explícita y salida JSON estructurada con evidencias y marca de revisión humana. El repositorio incluye archivos auxiliares como instrucciones de moderación, un esquema de salida y una imagen comparativa con el modelo base.

## Capacidades

- Generación de texto orientada a clasificación de contenido y moderación.
- Evaluación contextual: analiza un mensaje objetivo en el marco de la conversación circundante y una política de moderación suministrada.
- Salida estructurada en JSON con nivel de riesgo, acción recomendada, evidencias y flag de revisión humana.
- Soporte de respuesta con esquema JSON (json_schema) en servidores compatibles con la API de chat completions, como llama.cpp.
- Capacidad multilingüe limitada al inglés según la model card.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido; la ejecución recomendada desactiva el razonamiento (`--reasoning off`).

## Casos de uso

- Moderación de foros y comunidades: el modelo recibe el hilo de conversación y la política del foro, y devuelve una decisión JSON con acción recomendada y evidencias, lo que permite automatizar la primera pasada de revisión y derivar los casos dudosos a moderadores humanos.
- Filtrado de mensajes en chats de atención al cliente: se puede integrar en el backend para detectar contenido prohibido (contenido sexual, intercambio de contactos, etc.) antes de que el mensaje llegue al agente, usando la política específica del servicio.
- Triaje de reportes de usuarios: dado un reporte y el contexto del mensaje reportado, el modelo clasifica el riesgo y marca si requiere revisión humana, reduciendo la carga manual en colas de moderación.
- Cumplimiento de políticas en plataformas UGC: clasificación de contenido generado por usuarios contra políticas configurables (audiencia general, contacto permitido o prohibido, contenido sexual), con salida validable por esquema para auditoría.
- Detección de ambigüedad contextual: el modelo está diseñado para mensajes ambiguos que solo se entienden con el hilo completo, útil en sistemas donde la moderación por mensaje aislado genera falsos positivos.
- Prototipado e investigación en moderación: al ser un GGUF pequeño (5,3 GB de repositorio) ejecutable en local con llama.cpp, sirve para experimentar con políticas y prompts de moderación sin infraestructura en la nube.
- Generación de evidencias para revisión: la salida incluye evidencias en formato de cadenas, útil para que revisores humanos comprendan la decisión del modelo, aunque el esquema exige objetos con message_id y text, lo que obliga a validar el formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente menciona una prueba de humo (smoke test) local en llama.cpp con un ejemplo benigno que devolvió `allow` y pasó el esquema de salida, y una comparación cualitativa con el modelo base en un mensaje ambiguo donde el modelo ajustado recomienda bloquear pero incumple el formato de evidencias exigido por el esquema.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M ocupa aproximadamente 5,3 GB en disco; la VRAM necesaria para cargarlo en GPU ronda los 5-6 GB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponible en la información. Por tamaño, cabría en GPUs de consumo con 8 GB o más de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 3070), aunque no está confirmado por el autor.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del GGUF, pero sin confirmación oficial.
- Opciones de despliegue: llama.cpp (llama-server) es la opción documentada, con soporte de `--jinja` y `--reasoning off`. No se mencionan vLLM, Ollama o TGI; al ser un GGUF, Ollama y llama.cpp son las vías naturales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones cuantitativas con otros modelos de moderación en la información proporcionada. Como referencia cualitativa, el propio autor compara el modelo ajustado con su base, Gemma 4 E4B IT, en una captura incluida en el repositorio, pero sin métricas.

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| content-moderation (este) | 7,46 B | no disponible | Apache 2.0 | GGUF Q4_K_M | Fine-tuning QLoRA para moderación contextual; solo inglés |
| Gemma 4 E4B IT (base) | 7,46 B | no disponible | no disponible en la información | no disponible | Modelo base de Google DeepMind; sin ajuste específico de moderación |
| Alternativas de moderación | no disponible | no disponible | no disponible | no disponible | No se han identificado comparables en la información disponible |

## Limitaciones y advertencias

- Modelo experimental: el autor lo describe explícitamente como un experimento de moderación, no como un sistema listo para producción.
- Solo inglés: la model card declara únicamente el idioma inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Riesgo de alucinación y de incumplimiento de formato: la comparación incluida muestra que el modelo puede devolver evidencias como cadenas de texto cuando el esquema exige objetos con message_id y text, por lo que es imprescindible validar las respuestas contra el esquema antes de consumirlas.
- Datos sintéticos: el entrenamiento se basó en ejemplos sintéticos, lo que puede no reflejar la distribución real de contenido de una plataforma y generar sesgos o puntos ciegos.
- Sin benchmarks: no hay métricas publicadas de precisión, recall ni falsos positivos en moderación, lo que impide evaluar su fiabilidad frente a alternativas.
- Revisión humana necesaria: el propio autor recomienda usar revisión humana para decisiones de moderación consecuentes.
- Cero adopción: el repositorio no tiene descargas ni likes en el momento de la ficha, lo que limita la evidencia de uso en producción.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma 4 E4B IT, cuyos términos no se detallan en la información disponible.
- Contexto no documentado: se desconoce la longitud máxima de contexto, lo que dificulta planificar conversaciones largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/norbertaberor/content-moderation
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- llama.cpp (releases): https://github.com/ggml-org/llama.cpp/releases
