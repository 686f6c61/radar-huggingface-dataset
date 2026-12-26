# sensenova/SenseNova-Decision-4B

## Resumen

SenseNova-Decision-4B es un modelo multimodal ligero de 4B parámetros desarrollado por SenseNova (SenseTime), diseñado específicamente para tareas de decisión estructurada sobre entradas de texto, imagen y vídeo. A diferencia de un modelo generativo convencional, su salida es JSON con distribuciones de probabilidad, puntuaciones esperadas, cajas delimitadoras o intervalos temporales, lo que lo convierte en un componente de razonamiento y enrutamiento más que en un generador libre de texto.

El modelo está construido sobre Qwen/Qwen3.5-4B como base afinada y soporta una ventana de contexto de hasta 256K tokens, con pesos en BF16 (4.547.151.364 parámetros totales) y versiones GGUF cuantizadas en Q8_0 y Q4_K_M. Su relevancia actual radica en que unifica en un solo modelo de 4B predicción estructurada, grounding espacial y grounding temporal, alcanzando según el autor 79,02 en Vision Public (posición 1 entre modelos de escala 4B) y 75,80 en Text Public en el índice propio Decision Index.

La licencia Apache-2.0 y la disponibilidad de pesos safetensors y GGUF lo hacen desplegable tanto en servidores como en equipos de consumo, algo poco habitual en modelos multimodales con capacidades de grounding temporal de vídeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen/Qwen3.5-4B) |
| Parametros totales | 4.547.151.364 (4B, BF16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 256K tokens (configurable mediante `SENSENOVA_DECISION_MAX_CTX`) |
| Tipos de cuantizacion | BF16 (safetensors), GGUF Q8_0 (4.502 GB), GGUF Q4_K_M (2.763 GB) |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) y GGUF; proyector de visión F16 compartido (0.672 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (revisión fijada en el repositorio base) y añade un proyector de visión que procesa entradas de imagen y vídeo junto con el texto. La arquitectura es de tipo transformer multimodal con codificador visual y decodificador de lenguaje, con capacidad de recibir contexto, preguntas y respuestas candidatas acompañadas opcionalmente de una imagen o un vídeo. La salida no es texto libre sino estructuras tipadas: probabilidades sobre opciones, probabilidades de verdadero/falso, puntuaciones esperadas sobre escalas ordinales, coordenadas de caja delimitadora normalizadas o marcas temporales de inicio y fin de evento.

No se ha publicado en la información disponible el detalle del volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El autor sí indica que el modelo se entrenó para producir decisiones tipadas en cinco modos de petición (`choice`, `noul`, `score`, `bbox` y `temporal_grounding`), lo que sugiere un ajuste supervisado orientado a tareas específicas de predicción estructurada. El código de inferencia Python proviene de un commit concreto del repositorio GitHub (75f0116) y los ficheros del procesador de `native/` proceden de una revisión fijada de Qwen3.5-4B.

## Capacidades

- Predicción de opción múltiple sobre entradas de texto, imagen o vídeo, con distribución de probabilidad sobre entre 1 y 255 candidatos.
- Evaluación de verdadero/falso con probabilidad en [0,1] para cada afirmación.
- Puntuación ordinal con probabilidades sobre entre 1 y 10 niveles ordenados y puntuación esperada.
- Localización de objetos en imagen mediante cajas delimitadoras normalizadas (x1, y1, x2, y2) a partir de una descripción en lenguaje natural.
- Grounding temporal en vídeo: devuelve tiempos de inicio y fin en segundos, puntos normalizados y una estimación de calidad de la localización.
- Comprensión de vídeo y respuesta a preguntas sobre vídeo (video question answering).
- Clasificación de intención, enrutamiento de peticiones a herramientas y selección de evidencia.
- Verificación de contenido (verificación de afirmaciones con probabilidad asociada).
- Capacidades multilingües limitadas a chino e inglés.
- Soporte de contextos largos de hasta 256K tokens.
- No se menciona soporte explícito de tool calling, agentes o modo de razonamiento en la información disponible.

## Casos de uso

- Enrutamiento de peticiones en sistemas de atención al cliente: el modelo clasifica la intención del usuario en una taxonomía cerrada de hasta 255 opciones y devuelve una distribución de probabilidad, lo que permite decidir a qué flujo o herramienta derivar la conversación con umbrales de confianza explícitos.
- Verificación de contenido y detección de phishing: el ejemplo incluido en el repositorio clasifica un correo electrónico como `phishing` mediante el modo `choice`; el mismo patrón sirve para detección de spam, clasificación de documentos financieros o filtrado de contenido en pipelines de moderación.
- Evaluación automática con rúbricas: usando el modo `score` sobre escalas ordinales de 1 a 10, se puede calificar la calidad de respuestas de otros modelos o de documentos generados, con puntuación esperada y distribución completa para analizar incertidumbre.
- Grounding espacial en visión por computador: localización de objetos en imágenes de inventario, control de calidad en líneas de producción o anotación automática de datasets a partir de descripciones en lenguaje natural, devolviendo coordenadas normalizadas listas para usar.
- Grounding temporal en vídeo para análisis de contenido: dado un vídeo y una descripción de evento, el modelo devuelve el intervalo de tiempo en segundos donde ocurre, útil para indexación de archivos de vídeo, edición automática, generación de clips o búsqueda semántica en grabaciones de vigilancia.
- Respuesta a preguntas sobre vídeo en aplicaciones de formación o inspección: combinando el modo `choice` con contexto de vídeo se pueden construir evaluaciones de comprensión de procedimientos, verificando si el trabajador realizó el paso correcto en el orden correcto.
- Selección de evidencia en sistemas RAG: el modo `choice` permite puntuar fragmentos candidatos y seleccionar el más relevante antes de pasarlo a un modelo generativo, con una distribución explícita que facilita el control de umbrales.
- Verificación de afirmaciones en sistemas de fact-checking: el modo `noul` devuelve una probabilidad de verdad para cada afirmación, apropiado para pipelines que necesitan una señal calibrada en lugar de una respuesta textual.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Decision Index — Vision Public | 79,02 | Posición 1 entre modelos de escala 4B según el autor |
| Decision Index — Text Public | 75,80 | Índice propio del proyecto |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El Decision Index es una métrica propia del proyecto SenseNova-Decision, definida en el repositorio GitHub del proyecto.

## Requisitos de hardware

- Inferencia en BF16 (safetensors): pesos de 9,1 GB del repositorio completo; se recomienda GPU con al menos 12-16 GB de VRAM para contexto corto, y bastante más si se explota la ventana completa de 256K tokens.
- GGUF Q8_0: fichero de 4,502 GB más proyector de visión F16 de 0,672 GB; apto para GPU de consumo de 8-12 GB.
- GGUF Q4_K_M: fichero de 2,763 GB más proyector de visión F16 de 0,672 GB; apto para GPU de consumo de 6-8 GB (por ejemplo RTX 3060, RTX 4060, RTX 4070).
- GPU recomendadas para máximo rendimiento: A100, H100 o RTX 4090 para BF16 con contexto largo; RTX 3090/4090 con GGUF Q8 para cargas medias.
- Opciones de despliegue: inferencia Python con safetensors (script `inference.py` incluido), runtime GGUF del repositorio GitHub del proyecto; no se mencionan integraciones con vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. El autor advierte que si la inferencia agota la memoria se debe reducir la longitud de entrada o las dimensiones de la imagen, y que la ventana por defecto es de 256K tokens, configurable mediante `SENSENOVA_DECISION_MAX_CTX`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SenseNova-Decision-4B | 4B | 256K tokens | Apache-2.0 | Decisiones tipadas, grounding espacial y temporal, entrada texto/imagen/vídeo |
| Qwen3.5-4B (base) | 4B | no disponible en la info | no disponible en la info | Modelo base sobre el que se afina; no está especializado en decisiones tipadas |
| Otros modelos de decisión de escala 4B | no disponible | no disponible | no disponible | El autor afirma la posición 1 en Vision Public entre modelos de escala 4B, sin nombrar comparadores |

No se dispone de comparativas detalladas con modelos de la misma categoría en la información proporcionada. Los únicos datos de comparación son la posición declarada número 1 en Vision Public entre modelos de escala 4B según el Decision Index del propio proyecto.

## Limitaciones y advertencias

- Idiomas soportados limitados a chino e inglés; no se declaran capacidades en castellano ni en otros idiomas.
- Modelo especializado en decisiones estructuradas: no está diseñado como modelo generativo libre, por lo que usarlo como chatbot o generador de texto no es el caso de uso previsto.
- El Decision Index (79,02 y 75,80) es una métrica propia del proyecto SenseNova-Decision, no un benchmark estándar independiente; los resultados por encima de otros modelos de escala 4B provienen del propio autor y no están verificados de forma independiente en la información disponible.
- El contexto máximo es de 256K tokens, pero la memoria necesaria crece con la ventana y el autor advierte de errores de memoria si no se reduce la entrada o las dimensiones de imagen.
- Riesgo de alucinación no cuantificado; en tareas de grounding temporal o espacial conviene validar la estimación de calidad devuelta por el modelo antes de automatizar acciones.
- Sesgos no documentados en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero no se documentan condiciones adicionales sobre redistribución de cuantizaciones.
- Las cuantizaciones GGUF requieren siempre el proyector de visión F16 compartido, incluso para peticiones solo de texto, lo que añade unos 0,672 GB al despliegue.
- No se documenta soporte de tool calling, uso como agente ni modo de razonamiento explícito; conviene no asumir estas capacidades en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sensenova/SenseNova-Decision-4B
- Versión cuantizada Q8: https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF-Q8
- Versión cuantizada Q4: https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF-Q4
- Repositorio GitHub del proyecto: https://github.com/OpenSenseNova/SenseNova-Decision
- Commit del código de inferencia: https://github.com/OpenSenseNova/SenseNova-Decision/tree/75f0116bf24149a894968a941315b83af2250254
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Revisión fijada de Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Perfil de SenseNova en Hugging Face: https://huggingface.co/sensenova
- Plataforma SenseNova: https://www.sensenova.ai/
- Plataforma SenseNova en chino: https://www.sensenova.cn/
