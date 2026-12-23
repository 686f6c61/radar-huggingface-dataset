# sensenova/SenseNova-Decision-4B

## Resumen

SenseNova-Decision-4B es un modelo multimodal ligero de 4B parámetros desarrollado por SenseNova (OpenSenseNova) que unifica predicción estructurada, grounding espacial y grounding temporal en un único modelo. A diferencia de los modelos generativos habituales, su salida es JSON estructurado con probabilidades sobre opciones, verosimilitud de afirmaciones, puntuaciones esperadas, cajas delimitadoras o intervalos temporales de eventos.

El modelo está construido sobre Qwen/Qwen3.5-4B como base y acepta entradas de texto, imagen y vídeo, con una ventana de contexto de hasta 256K tokens. Su propósito es servir como componente de decisión dentro de pipelines: clasificar intención, enrutar peticiones a herramientas, seleccionar evidencia o verificar contenido, en lugar de generar texto libre.

Es relevante porque cubre tareas de grounding visual y temporal con un modelo de escala 4B ejecutable en GPU de consumo (la variante GGUF Q8 requiere algo más de 6 GB de VRAM, según el autor), y porque publica resultados propios (índice Decision) que lo sitúan como referencia entre modelos de su escala en tareas de decisión multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen/Qwen3.5-4B (detalles internos no disponibles) |
| Parametros totales | 4.547.151.364 (aproximadamente 4,5B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 256K tokens (configurable mediante `SENSENOVA_DECISION_MAX_CTX`) |
| Tipos de cuantizacion | BF16 (repo principal); GGUF Q8 y Q4 anunciados |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B como modelo base y se ajusta para producir salidas estructuradas en lugar de texto libre. La model card no detalla la arquitectura interna más allá de la base, ni el número de tokens de entrenamiento, la composición del dataset o si se emplearon técnicas de RLHF o DPO; estos datos no están disponibles.

La innovación destacable es la interfaz de decisión: el modelo recibe un `state` (contexto, preguntas y respuestas candidatas, opcionalmente con imágenes o un vídeo) y devuelve un JSON con probabilidades sobre hasta 255 opciones (`choice`), probabilidad de verdadero/falso (`noul`), distribución sobre 1–10 niveles ordinales con puntuación esperada (`score`), cajas delimitadoras normalizadas (`bbox`) o tiempos de inicio y fin de eventos (`temporal_grounding`). El runtime incluye un servidor HTTP en el puerto 18777, una app Gradio y un entry point de inferencia en Python; los ficheros de procesador provienen de una revisión fijada de Qwen3.5-4B.

## Capacidades

- Clasificación de opción múltiple con texto, imágenes o vídeo (`choice`), con distribución de probabilidad sobre 1–255 candidatos.
- Evaluación de afirmaciones verdadero/falso (`noul`), con probabilidad en [0,1].
- Puntuación ordinal (`score`) sobre 1–10 niveles, con puntuación esperada.
- Localización de objetos en imagen (`bbox`), devolviendo coordenadas normalizadas x1, y1, x2, y2.
- Grounding temporal en vídeo (`temporal_grounding`), con tiempos de inicio y fin en segundos y estimación de calidad de localización.
- Comprensión de imagen y vídeo como entrada multimodal.
- Salida estructurada en JSON, apta para consumo programático.
- Soporte de dos idiomas: chino e inglés.
- No se documenta soporte de tool calling, agentes o modo de razonamiento extendido en la información disponible.

## Casos de uso

- Enrutamiento de peticiones a herramientas: el modelo recibe la intención del usuario y una lista de herramientas candidatas y devuelve la opción seleccionada con su probabilidad, lo que permite decidir con umbral de confianza en lugar de parsear texto generado.
- Detección de phishing y clasificación de correos: el ejemplo incluido en el repositorio clasifica un correo como "phishing" mediante una pregunta `choice`, útil para filtros de seguridad con salida probabilística.
- Verificación de contenido: usar la tarea `noul` para asignar probabilidad de veracidad a afirmaciones y construir pipelines de moderación o fact-checking con umbral configurable.
- Localización de objetos en imagen: dada una descripción en lenguaje natural, obtener la caja delimitadora normalizada para tareas de anotación automática, recorte o inspección visual.
- Grounding temporal en vídeo: localizar el intervalo de inicio y fin de un evento descrito en texto, aplicable a indexación de vídeo, búsqueda de momentos concretos o generación de clips.
- Evaluación ordinal de calidad: usar `score` para puntuar respuestas, productos o contenidos en una escala de 1 a 10 con puntuación esperada, útil en sistemas de ranking o evaluación automática.
- Selección de evidencia en RAG: elegir entre fragmentos candidatos el más relevante para una consulta mediante `choice`, aprovechando la ventana de 256K tokens para contextos largos.

## Benchmarks y rendimiento

El autor publica puntuaciones del índice Decision: 79.02 en Vision Public (indicado como número 1 entre modelos de escala 4B) y 75.80 en Text Public. No se proporcionan resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

| Benchmark | SenseNova-Decision-4B |
|---|---|
| Decision Index - Vision Public | 79.02 |
| Decision Index - Text Public | 75.80 |
| MMLU / HumanEval / GSM8K | no disponible |

## Requisitos de hardware

- VRAM estimada: la variante GGUF Q8 requiere algo más de 6 GB de VRAM según el autor; los pesos BF16 del repo principal ocupan 9,1 GB, por lo que la inferencia en BF16 necesita más memoria que la cuantizada.
- GPU recomendadas: el autor menciona explícitamente la NVIDIA GeForce RTX 3060 8GB para la variante GGUF Q8; no se detallan recomendaciones para A100, H100 u otras GPU de datacenter.
- Cabe en GPU de consumo: sí, al menos con la cuantización Q8 en una RTX 3060 8GB.
- Opciones de despliegue: entry point Python con safetensors, runtime GGUF, servidor HTTP propio (`serve_sensenova_decision.py`, puerto 18777) y app Gradio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota de memoria: si la inferencia agota la memoria, el autor recomienda acortar la entrada o reducir las dimensiones de imagen; el contexto por defecto es 256K y puede reducirse con `SENSENOVA_DECISION_MAX_CTX`.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada; el autor solo indica que el modelo ocupa el puesto 1 entre modelos de escala 4B en Vision Public del índice Decision, sin listar los modelos comparados.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SenseNova-Decision-4B | ~4,5B | 256K | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| Alternativas de escala 4B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: el modelo produce distribuciones de probabilidad y puntuaciones, no texto libre; aun así, las probabilidades pueden estar mal calibradas y no se aportan métricas de calibración.
- Limitaciones de idioma: solo chino e inglés; no se garantiza el rendimiento en otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- El modelo está diseñado para tareas de decisión y grounding, no para generación de texto abierta; usarlo fuera de esas tareas no está soportado por la documentación.
- Para preguntas `choice` con imágenes o vídeo se exigen al menos dos opciones, y para `score` al menos dos niveles; las preguntas `bbox` requieren exactamente una referencia de imagen.
- Las peticiones HTTP con imágenes requieren la cabecera `SenseNova-Danger-Zone-Images: true`.
- El contexto por defecto es 256K; en entornos con poca memoria hay que reducirlo manualmente o acortar la entrada.
- La variante GGUF Q4 estaba anunciada como "próximamente" en el momento de la información; solo Q8 estaba disponible.
- Los ficheros de procesador provienen de una revisión fijada de Qwen3.5-4B; si solo se descargan los pesos, el script los recupera de esa revisión en el primer uso, lo que requiere conectividad.

## Enlaces

- Hugging Face: https://huggingface.co/sensenova/SenseNova-Decision-4B
- Model card en chino: https://huggingface.co/sensenova/SenseNova-Decision-4B/blob/main/README_CN.md
- Variante GGUF Q8: https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF-Q8
- Variante GGUF Q4: https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF-Q4
- Repositorio GitHub: https://github.com/OpenSenseNova/SenseNova-Decision
- Script de inferencia: https://github.com/OpenSenseNova/SenseNova-Decision/blob/main/inference.py
- Documentación de la API HTTP: https://github.com/OpenSenseNova/SenseNova-Decision/blob/main/docs/en/api.md
- Guía de inicio con safetensors y Gradio: https://github.com/OpenSenseNova/SenseNova-Decision/blob/main/docs/safetensors-quickstart.md
- Sección de evaluación: https://github.com/OpenSenseNova/SenseNova-Decision/blob/main/README.md#evaluation
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia: https://huggingface.co/sensenova/SenseNova-Decision-4B/blob/main/LICENSE
