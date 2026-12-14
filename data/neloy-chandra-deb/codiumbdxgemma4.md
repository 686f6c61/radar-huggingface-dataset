# Neloy-chandra-deb/codiumbdXgemma4

## Resumen

codiumbdXgemma4 es una conversión al formato GGUF de un modelo de la familia Gemma 4, concretamente la variante identificada en los ficheros como `gemma-4-E2B-it`. El trabajo de conversión lo ha realizado el usuario Neloy-chandra-deb empleando la herramienta Unsloth, y el resultado se publica en Hugging Face bajo el identificador `Neloy-chandra-deb/codiumbdXgemma4`. Se trata, por tanto, de un artefacto de redistribución y cuantización, no de un modelo entrenado desde cero por este autor.

El modelo subyacente es un vision-language model de tipo instruction-tuned (el sufijo `it`), con un total de 4.647.450.147 parámetros según los metadatos del repositorio. La inclusión del fichero `mmproj` confirma que conserva la torre de visión y que puede procesar imágenes además de texto, algo que la model card refleja al ofrecer tanto la ruta de uso solo texto (`llama-cli`) como la multimodal (`llama-mtmd-cli`).

Su relevancia práctica es acotada pero concreta: permite ejecutar un modelo multimodal de aproximadamente 4,6 mil millones de parámetros en local mediante llama.cpp, con cuantizaciones que van desde BF16 hasta Q4_1, lo que lo hace desplegable en hardware de consumo. La información publicada es muy escasa (sin licencia declarada, sin idiomas, sin benchmarks y con cero descargas), por lo que debe evaluarse con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de la familia Gemma 4, multimodal texto+visión; detalles de capas y atención no publicados en la información disponible) |
| Parametros totales | 4.647.450.147 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (proyección multimodal `mmproj`), Q4_1, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors no incluidos en el repo) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo subyacente. Por la nomenclatura (`gemma-4-E2B-it`) y los tags, se trata de una variante de la familia Gemma 4 en su configuración E2B, en versión instruction-tuned y con capacidad de visión, distribuida en formato GGUF. El repositorio incluye un fichero de proyección multimodal (`gemma-4-E2B-it.BF16-mmproj.gguf`) que actúa como adaptador entre el codificador visual y el modelo de lenguaje, lo que confirma la naturaleza vision-language del artefacto.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas (atención lineal, decodificación especulativa u otras). El valor técnico de este repositorio reside en la conversión y cuantización con Unsloth para su uso con llama.cpp, no en aportaciones arquitectónicas propias.

## Capacidades

- Generación de texto conversacional en modo instruction-tuned (sufijo `it`).
- Procesamiento de imágenes junto con texto (vision-language model), mediante el fichero `mmproj` y el binario `llama-mtmd-cli`.
- Compatibilidad con llama.cpp y ecosistema llama-cpp, incluyendo el flag `--jinja` para plantillas de chat.
- Ejecución local en CPU/GPU a través de llama.cpp con múltiples niveles de cuantización.
- Soporte de tool calling / function calling: no disponible en la información publicada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información publicada.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo thinking, audio u otras capacidades especiales: no disponible en la información publicada.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse con `llama-cli` en una máquina de sobremesa para mantener conversaciones multi-turno sin conexión, gracias a su tamaño de ~4,6 mil millones de parámetros y a las cuantizaciones Q4_1/Q5_K_M que reducen los requisitos de memoria.
- Descripción y análisis de imágenes en local: usando `llama-mtmd-cli` con el fichero `mmproj`, se puede pasar una imagen junto con una pregunta para obtener descripciones, extracción de texto visible o respuestas sobre el contenido visual, sin enviar datos a servicios externos.
- Prototipado de aplicaciones multimodales: sirve como base para validar pipelines de visión-lenguaje en entornos de desarrollo antes de migrar a modelos mayores, dado que el formato GGUF se integra fácilmente con llama.cpp y librerías derivadas.
- Procesamiento de documentos con capturas o escaneos: combinando entrada de imagen y texto, puede emplearse para resumir o responder preguntas sobre material visual en flujos de trabajo internos.
- Evaluación comparativa de cuantizaciones: al ofrecer Q4_1, Q5_K_M, Q6_K y Q8_0, permite medir el equilibrio entre calidad y consumo de memoria para decidir qué variante desplegar en un hardware concreto.
- Educación y experimentación: útil en entornos docentes o de investigación para estudiar el comportamiento de modelos multimodales pequeños ejecutados en local, con la advertencia de que la licencia no está declarada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia orientativa por tamaño de pesos, Q4_1 ronda los 2,6-3 GB, Q5_K_M los 3,2-3,6 GB, Q6_K los 3,8-4,2 GB y Q8_0 los 5-5,5 GB, a los que se suma el fichero `mmproj` en BF16 para el modo multimodal (estimaciones aproximadas, no confirmadas por el autor).
- GPU recomendadas: no disponible en la información publicada.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más de VRAM para las cuantizaciones Q4-Q8, aunque el dato no está confirmado por el autor.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), y por compatibilidad de formato, herramientas que consumen GGUF como Ollama o llama-cpp-python (no verificadas explícitamente en la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información publicada no incluye comparaciones con otros modelos ni datos de rendimiento que permitan establecer una comparativa rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican los términos de uso, por lo que el uso comercial no está autorizado de forma explícita y requiere contactar con el autor o con el titular original del modelo Gemma 4.
- Idiomas no declarados: se desconoce el soporte multilingüe real y la calidad en castellano.
- Ausencia total de benchmarks: no hay evidencia publicada sobre MMLU, HumanEval, GSM8K ni métricas multimodales, lo que impide evaluar su calidad frente a alternativas.
- Riesgo de alucinación: inherente a los modelos generativos; sin datos de evaluación no puede cuantificarse.
- Sesgos conocidos: no documentados en la información disponible.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta, sin validación comunitaria.
- Es una conversión de terceros: la calidad de la cuantización depende del proceso de Unsloth y del autor, no del desarrollador original de Gemma 4.
- Longitud de contexto desconocida: limita la planificación de casos de uso con documentos largos.
- Fecha de creación futura en los metadatos (2026-12-14): conviene verificar la integridad y procedencia del repositorio antes de descargarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Neloy-chandra-deb/codiumbdXgemma4
- Unsloth (herramienta de conversión): https://github.com/unslothai/unsloth
- llama.cpp (runtime recomendado por la model card): no enlazado en la información proporcionada, disponible en el repositorio oficial del proyecto.
