# savealamb/Qwen3.5-0.8B-Q4_K_M-Abliterated-rapid

## Resumen

Qwen3.5-0.8B-Abliterated-rapid es una edición experimental del modelo Qwen3.5-0.8B de Qwen (Alibaba) publicada por el usuario savealamb en Hugging Face. Se trata de un derivado "abliterated": se ha aplicado una dirección de edición estimada en la capa 13 a los embeddings de tokens y a los pesos de salida de atención y feed-forward en las 24 capas del decodificador, con el objetivo de reducir los mecanismos de rechazo del modelo base. La versión publicada está cuantizada a Q4_K_M en formato GGUF (534,7 MB) y es solo texto: omite el codificador de visión y la capa auxiliar de predicción multi-token del modelo original.

El modelo conserva la arquitectura del Qwen3.5-0.8B base, con 752.393.024 parámetros totales según los metadatos del Hub, y está pensado para ejecución local en dispositivos con recursos limitados (etiqueta "mobile"). El autor no ha realizado fine-tuning adicional: la edición de pesos se aplicó directamente sobre el checkpoint original y después se convirtió a GGUF y se cuantizó.

Su relevancia es acotada: es un derivado comunitario con cero descargas y cero likes en el momento de la consulta, validado únicamente con dos pruebas básicas de compatibilidad (una suma y una pregunta de capitales) en llama.cpp build 12870 sobre CPU Linux. No hay mediciones de rendimiento, memoria ni latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), 24 capas de decodificador, embeddings de tokens atados |
| Parametros totales | 752.393.024 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el autor recomienda empezar con 2.048 tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF); el autor indica que se cuantizó a Q4_K_M |
| Idiomas soportados | No disponibles (la model card no los declara; el modelo base Qwen3.5-0.8B no los detalla en la información proporcionada) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el archivo incluye tokenizer y chat template |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura del Qwen3.5-0.8B original: un transformer decoder-only con 24 capas de decodificador y embeddings de tokens atados. La modificación respecto al base consiste en una edición de pesos "abliterated": se estimó una única dirección a partir de la capa 13 y se aplicó a los embeddings de tokens atados y a los pesos de salida de atención y feed-forward en las 24 capas. El autor verificó los 488 tensores contra el checkpoint original y confirmó que cambiaron los 49 tensores esperados. No hubo fine-tuning adicional tras la edición.

La conversión a GGUF eliminó el codificador de visión y la capa auxiliar de predicción multi-token, de modo que el modelo resultante es exclusivamente de texto. La cuantización Q4_K_M reduce el archivo a 534,7 MB. El autor no documenta el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO; esa información no está disponible en la model card. Tampoco se documentan innovaciones técnicas adicionales más allá de la propia edición de pesos y la omisión de la capa de predicción multi-token.

## Capacidades

- Generación de texto conversacional en formato chat, con chat template embebido en el GGUF.
- Razonamiento básico y respuesta a preguntas simples: el autor verificó una suma y una pregunta de capitales con el modo de pensamiento desactivado.
- Compatibilidad con mensajes de sistema: se comprobó el formateo de prompt con y sin system message.
- Modo de razonamiento desactivable mediante la opción `--reasoning off` de llama.cpp (etiquetas think del modelo base).
- Capacidades de visión: no disponibles; el codificador de visión se omitió en la conversión.
- Predicción multi-token: no disponible; la capa auxiliar se omitió.
- Tool calling y function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; los idiomas figuran como no disponibles.

## Casos de uso

- Chat local en dispositivos móviles o de bajos recursos: el archivo Q4_K_M de 534,7 MB y los 752 millones de parámetros permiten ejecutar el modelo en CPU o en GPUs integradas con llama.cpp, usando una ventana inicial de 2.048 tokens y el modo de razonamiento desactivado para respuestas cortas.
- Asistente de texto sin censura para investigación sobre alineación y seguridad: la edición abliterated permite estudiar cómo cambia el comportamiento del modelo al eliminar la dirección de rechazo, comparando respuestas frente al Qwen3.5-0.8B original en el mismo prompt.
- Prototipado rápido de pipelines de generación de texto: al ser un GGUF compatible con llama.cpp y con endpoints compatibles, sirve para validar integraciones de chat y formateo de prompts antes de pasar a modelos mayores.
- Pruebas de compatibilidad de runtimes: el autor lo validó en llama.cpp build 12870; puede usarse como caso de prueba para verificar soporte de la arquitectura Qwen3.5 en distintas versiones de llama.cpp, Ollama u otros runners GGUF.
- Generación de texto en entornos sin GPU: al ejecutarse en CPU Linux con validación de tensores activada, es adecuado para entornos de CI o servidores sin acelerador donde solo se necesita texto.
- Evaluación de cuantización Q4_K_M: permite medir la degradación de calidad frente al checkpoint original en tareas simples de aritmética y conocimiento factual, como las dos pruebas que documenta el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo documenta dos comprobaciones cualitativas con el modo de pensamiento desactivado: una suma simple y una pregunta de capital, ambas respondidas correctamente. No hay mediciones de velocidad, uso de memoria ni consumo de batería en teléfono.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 534,7 MB; el autor advierte que hay que reservar memoria adicional para el runtime y la caché KV más allá del tamaño de descarga. No se proporcionan cifras concretas de VRAM.
- GPU recomendadas: no disponibles; el autor solo verificó la ejecución en CPU Linux con llama.cpp build 12870.
- Cabe en GPU de consumo: sí, por tamaño (534,7 MB en Q4_K_M), aunque no hay validación documentada en GPU concreta.
- Opciones de despliegue: llama.cpp (comando documentado: `llama-cli -m Qwen3.5-0.8B-Abliterated-rapid-Q4_K_M.gguf -c 2048 --reasoning off`); cualquier aplicación de inferencia que soporte la arquitectura Qwen3.5 en GGUF. El tag "endpoints_compatible" sugiere compatibilidad con endpoints, pero no se detalla.
- Latencia y throughput estimados: no disponibles; el autor declara no tener mediciones de velocidad ni de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Abliterated-rapid (este) | 752.393.024 | No disponible (recomendado 2.048) | GGUF Q4_K_M, solo texto | Apache 2.0 | Edición abliterated, sin fine-tuning, 0 descargas |
| Qwen/Qwen3.5-0.8B (base) | No disponible en la información | No disponible | Checkpoint original con visión y capa MTP | Apache 2.0 | Modelo original del que deriva; incluye codificador de visión y predicción multi-token |
| Alternativas de ~0,8B en GGUF | No disponible | No disponible | GGUF | No disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- La edición abliterated puede debilitar las salvaguardas del modelo; el propio autor advierte que puede producir respuestas inseguras o inexactas y recomienda revisar la salida antes de confiar en ella.
- Riesgo de alucinación: no se han evaluado tasas de alucinación; las únicas pruebas documentadas son dos preguntas simples.
- Limitación de modalidad: es solo texto; se omitieron el codificador de visión y la capa auxiliar de predicción multi-token del modelo base.
- Contexto: no se declara la longitud máxima; el autor recomienda empezar con 2.048 tokens, lo que limita conversaciones largas y documentos extensos.
- Idiomas: no declarados; no hay garantía de cobertura multilingüe.
- Licencia: Apache 2.0 permite uso comercial, pero el derivado no incluye garantías y el autor no asume responsabilidad sobre el comportamiento del modelo editado.
- Validación mínima: solo se comprobó la carga con validación de tensores en llama.cpp build 12870 sobre CPU Linux y dos preguntas; no hay mediciones de velocidad, memoria ni batería en móvil.
- Reputación: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.
- Integridad del archivo: el autor publica el SHA-256 (`301ea8831d879263a7db03344278ca855581a10cf5b9829aa7f376c5d7883c13`) para verificar la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/savealamb/Qwen3.5-0.8B-Q4_K_M-Abliterated-rapid
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Revisión del modelo base citada por el autor: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
