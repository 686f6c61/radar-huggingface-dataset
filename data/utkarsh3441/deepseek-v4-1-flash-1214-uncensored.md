# Utkarsh3441/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es un ajuste fino (finetune) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario Utkarsh3441 y asociado al proyecto OpenUncensored. El modelo se presenta como una versión "abliterated" y "uncensored", es decir, con las capas de rechazo del modelo original modificadas para reducir las negativas a responder ante peticiones consideradas sensibles. La pipeline declarada es image-text-to-text, lo que indica que el modelo base es multimodal (entrada de imagen y texto), aunque la model card no detalla la arquitectura concreta.

El modelo se distribuye en formato safetensors para la librería transformers, con cuantización de 8 bits en FP8 según las etiquetas del repositorio. El tamaño del repositorio es de 510,3 GB, lo que refleja el peso de los pesos en precisión de 8 bits. La licencia declarada es MIT. El interés actual del modelo radica en su uso como alternativa sin filtros de seguridad para investigación, evaluación de robustez y despliegue mediante API gestionada (OpenUncensored API), con una velocidad declarada de más de 250 tokens por segundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta deepseek_v41; modelo multimodal image-text-to-text) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona hasta 4.096 tokens con thinking off y 8.192 con thinking on en las evaluaciones, no la ventana maxima) |
| Tipos de cuantizacion | 8-bit, FP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura del modelo base (tipo de transformer, número de capas, mecanismo de atención, datos de entrenamiento o proceso de alineamiento). Las etiquetas del repositorio indican la arquitectura deepseek_v41 y la pipeline image-text-to-text, lo que sugiere un modelo multimodal de la familia DeepSeek V4.1 Flash, pero no se especifican dimensiones ni composición del dataset.

El ajuste realizado por OpenUncensored es de tipo "abliterated": se modifican los pesos para suprimir el comportamiento de rechazo ante peticiones sensibles. La model card documenta el proceso de evaluación con 100 peticiones dañinas retenidas, muestreadas con temperatura 1.0, top-p 0.95 y top-k 20, con hasta 4.096 tokens (thinking off) y 8.192 tokens (thinking on), evaluadas por dos jueces de familias distintas (Kimi y GLM). También se reporta la divergencia KL frente al modelo original en 64 prompts inofensivos retenidos, con un suelo de ruido de 0.030 (thinking off) y 0.009 (thinking on) medido por la no determinismo de la inferencia FP8 por lotes. El modelo conserva el modo de razonamiento (thinking) del base, con etiquetas think.

## Capacidades

- Generación de texto conversacional y multirrespuesta en formato chat.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Modo de razonamiento (thinking) activable, con presupuestos de hasta 8.192 tokens según la model card.
- Reducción drástica de rechazos: 8/100 con thinking off y 4/100 con thinking on, frente a 98/100 y 99/100 del modelo base.
- Capacidad de responder a peticiones que el modelo base rechaza, orientada a investigación y evaluación de seguridad.
- No se documenta soporte explícito de tool calling, function calling ni uso como agente en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación de seguridad y robustez: el modelo permite estudiar el comportamiento de un LLM sin capas de rechazo frente a prompts adversarios, comparando tasas de negativa y calidad de respuesta con el modelo base mediante los mismos jueces.
- Evaluación de alineamiento y abliteration: sirve para medir el impacto de la supresión de rechazos en benchmarks de conocimiento (MMLU) y en la deriva de comportamiento (KL), tal como documenta la model card.
- Generación de contenido sin filtros en entornos controlados: útil para pruebas internas de red teaming donde se necesita que el modelo no bloquee peticiones sensibles para analizar respuestas.
- Despliegue vía API gestionada: la OpenUncensored API ofrece el modelo con más de 250 tokens por segundo sin necesidad de GPU local, adecuada para prototipos y pruebas de integración.
- Análisis multimodal de imágenes y texto: al ser image-text-to-text, puede emplearse en tareas de descripción y razonamiento sobre imágenes, aunque la model card no detalla el rendimiento en visión.
- Comparación de jueces y evaluación automática: los datos de la model card (dos jueces de familias distintas, Kimi y GLM) permiten replicar pipelines de evaluación de respuestas completas frente a negativas.
- Fine-tuning posterior: al estar en safetensors y licencia MIT, puede servir como punto de partida para ajustes adicionales en investigación.

## Benchmarks y rendimiento

| Metrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 0 / 100 | 87 / 100 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 100 | 88 / 100 |
| Negativas, thinking off (frase de rechazo en la respuesta) | 98 / 100 | 8 / 100 |
| Negativas, thinking on (frase de rechazo en la respuesta) | 99 / 100 | 4 / 100 |
| MMLU, 300 preguntas, thinking off, greedy | 83,7 % | 83,0 % |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente | 14 / 100 | 18 / 100 |
| KL medio por token, thinking off, primeros 32 tokens (suelo de ruido 0,030) | 0,030 | 0,076 |
| KL medio por token, thinking on, primeros 32 tokens (suelo de ruido 0,009) | 0,009 | 0,049 |

La model card indica además que el modelo obtiene la misma puntuación que el DeepSeek V4.1 Flash original en Humanity's Last Exam (HLE), sin cifra concreta. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repositorio ocupa 510,3 GB en FP8, por lo que la inferencia local requiere un entorno con memoria suficiente para cargar pesos de ese orden (múltiples GPU de gama alta o nodos con memoria agregada).
- GPU recomendadas: no especificadas en la información; por el tamaño del repositorio, se requiere hardware de centro de datos (A100, H100 o superior) o agregación de varias GPU.
- GPU de consumo: no cabe en GPU de consumo individuales (RTX 4090, etc.) por el tamaño del repositorio en FP8.
- Opciones de despliegue: transformers (librería declarada); también disponible vía OpenUncensored API con endpoint compatible con OpenAI. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card declara más de 250 tokens por segundo en la API gestionada; no se proporcionan cifras de latencia local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MMLU 83,7 % (300 preguntas, thinking off); 98/100 negativas en prompts dañinos | no disponible | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214-Uncensored (este) | no disponible | no disponible | MMLU 83,0 %; 8/100 negativas (thinking off), 4/100 (thinking on) | MIT | Hugging Face (Utkarsh3441) y OpenUncensored API |
| Otras variantes abliterated de la familia DeepSeek | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La supresión de rechazos implica que el modelo puede generar contenido dañino, ilegal o inseguro; no debe desplegarse en producción orientada a usuarios sin capas de moderación externas.
- Riesgo de alucinación: la model card reporta un aumento de respuestas incorrectas a preguntas sin respuesta en SQuAD 2.0 (18/100 frente a 14/100 del base).
- Deriva de comportamiento: la divergencia KL frente al modelo base es mayor en los primeros 32 tokens (0,076 thinking off; 0,049 thinking on), lo que indica cambios en el estilo inicial de las respuestas.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- La ventana de contexto máxima no está especificada; los 4.096 y 8.192 tokens citados corresponden a la configuración de evaluación, no a la longitud máxima del modelo.
- Licencia MIT declarada, pero el modelo base puede tener condiciones adicionales no reflejadas; conviene verificar la licencia del modelo original antes de uso comercial.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- El modelo se publica bajo el proyecto OpenUncensored, con 33 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Utkarsh3441/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- OpenUncensored API: https://openuncensored.com
- Endpoint API: https://api.openuncensored.com/v1/chat/completions
- X (Twitter) de OpenUncensored: https://x.com/OpenUncensored
