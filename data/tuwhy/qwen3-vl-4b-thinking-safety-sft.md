# Tuwhy/Qwen3-VL-4B-Thinking-Safety-SFT

## Resumen

Qwen3-VL-4B-Thinking-Safety-SFT es un ajuste fino supervisado (SFT) del modelo multimodal Qwen3-VL-4B-Thinking de Qwen, publicado por el usuario Tuwhy en Hugging Face. El modelo recibe pares de imagen y texto y genera respuestas de texto, con el objetivo declarado de evaluar seguridad multimodal. El repositorio contiene los pesos completos en formato Safetensors (unos 4.437 millones de parametros) e incluye una plantilla de chat propia que debe usarse en inferencia.

El ajuste se realizo sobre el conjunto de datos MIS (MIS_Train), compuesto por pares de imagenes y preguntas orientadas a la evaluacion de seguridad multimodal. Durante el entrenamiento, el estudiante genero su propio razonamiento y solo la respuesta de referencia y el token de fin de secuencia contribuyeron a la funcion de perdida, de modo que el proceso de razonamiento no se supervisa directamente.

Su relevancia es acotada: se trata de un experimento de investigacion con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni idiomas especificados. Resulta util como referencia para quienes trabajan en evaluacion de seguridad de modelos vision-lenguaje y en tecnicas de SFT que preservan el razonamiento generado por el estudiante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (vision-lenguaje, familia Qwen3-VL); detalles internos no disponibles |
| Parametros totales | 4.437.815.808 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 17.8 GB |
| Modelo base | Qwen/Qwen3-VL-4B-Thinking |
| Pipeline | image-text-to-text |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-VL-4B-Thinking, un modelo de la familia Qwen3-VL con capacidad de procesamiento de imagen y texto y modo de razonamiento (thinking). No se dispone de detalles tecnicos del backbone (numero de capas, dimensiones, mecanismo de atencion ni estrategia de vision encoder) en la informacion proporcionada.

El entrenamiento consistio en un ajuste fino supervisado sobre el dataset MIS (Tuwhy/MIS_Train), formado por pares de imagenes y preguntas para evaluacion de seguridad multimodal. La particularidad metodologica es que el estudiante genero su propio razonamiento durante el entrenamiento y la perdida se calculo unicamente sobre la respuesta de referencia y el token de fin de secuencia, es decir, el razonamiento intermedio no recibe gradiente. La model card menciona etiquetas think del modelo base, aunque no se detalla como se gestionan en el ajuste. No se documentan datos sobre numero de tokens de entrenamiento, composicion del dataset, RLHF ni DPO.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text): el modelo acepta una o varias imagenes junto con una pregunta y produce una respuesta textual.
- Razonamiento multimodal en modo thinking, heredado del modelo base Qwen3-VL-4B-Thinking.
- Evaluacion de seguridad multimodal: el ajuste esta orientado a responder preguntas de seguridad sobre contenido visual.
- Conversacion multi-turno: la model card indica que debe usarse la plantilla de chat incluida en el repositorio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente para este ajuste.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Capacidades de audio: no disponibles.

## Casos de uso

- Evaluacion de seguridad de contenido visual: el modelo puede usarse como clasificador o evaluador de pares imagen-pregunta para detectar contenido inseguro, aprovechando que fue ajustado especificamente sobre el dataset MIS de seguridad multimodal.
- Investigacion en SFT con razonamiento no supervisado: sirve como referencia reproducible para estudiar el efecto de entrenar solo sobre la respuesta final mientras el estudiante genera su propio razonamiento.
- Generacion de conjuntos de datos de seguridad: puede producir respuestas de referencia sobre imagenes para ampliar datasets de evaluacion, siempre con revision humana posterior.
- Moderacion asistida en plataformas con contenido generado por usuarios: como componente de un pipeline de revision de imagenes y preguntas asociadas, combinado con reglas y revision humana.
- Analisis de robustez de modelos vision-lenguaje: permite comparar el comportamiento del ajuste frente al modelo base Qwen3-VL-4B-Thinking en tareas de seguridad.
- Prototipado de asistentes visuales con requisitos de seguridad: en entornos de investigacion, para explorar respuestas mas conservadoras ante consultas sensibles sobre imagenes.
- Docencia y formacion: ejemplo practico de ajuste fino de un modelo multimodal de 4.400 millones de parametros con transformers y safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 9 GB solo para pesos (4.437 millones de parametros), mas overhead de activaciones, cache KV y el vision encoder; en la practica se recomienda al menos 16-24 GB de VRAM.
- GPU recomendadas: NVIDIA A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para inferencia en precision reducida.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 3090, RTX 4090) en BF16 con cuidado en la longitud de contexto; en tarjetas de 12-16 GB seria necesario cuantizar, aunque no se publican variantes cuantizadas.
- Opciones de despliegue: transformers (libreria declarada en el repositorio) y endpoints compatibles segun los tags; vLLM, llama.cpp, Ollama o TGI no estan documentados para este repositorio, y la ausencia de pesos GGUF limita llama.cpp y Ollama sin conversion previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tuwhy/Qwen3-VL-4B-Thinking-Safety-SFT | 4.437 M | no disponible | no disponible | Hugging Face, 0 descargas | Ajuste SFT de seguridad sobre Qwen3-VL-4B-Thinking |
| Qwen/Qwen3-VL-4B-Thinking | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face (modelo base) | Modelo base multimodal con modo thinking |
| Otros modelos de seguridad multimodal de ~4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

La unica comparacion directa posible es con su modelo base, Qwen/Qwen3-VL-4B-Thinking, del que hereda arquitectura y tamano; las diferencias se limitan al ajuste SFT sobre el dataset MIS. No se dispone de datos de rendimiento de ninguno de los dos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del ajuste, lo que impide determinar si el uso comercial esta permitido; debe consultarse con el autor antes de cualquier despliegue en produccion.
- Sin datos de benchmarks: no hay evidencia publicada de rendimiento ni de mejora frente al modelo base.
- Riesgo de alucinacion: como todo modelo generativo, puede producir respuestas incorrectas o inventadas sobre el contenido de las imagenes; el ajuste de seguridad no elimina este riesgo.
- Sesgos conocidos: no documentados, pero el ajuste sobre un unico dataset (MIS) puede introducir sesgos especificos de ese conjunto.
- Idiomas y contexto no declarados: se desconocen los idiomas soportados y la longitud maxima de contexto, lo que limita la planificacion de despliegues.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso ni validacion por parte de la comunidad.
- Dependencia de la plantilla de chat: la model card exige usar la plantilla incluida; no hacerlo puede degradar la calidad de las respuestas.
- Uso en produccion: al tratarse de un experimento de investigacion sin documentacion de evaluacion, no se recomienda su uso en produccion sin una validacion exhaustiva propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tuwhy/Qwen3-VL-4B-Thinking-Safety-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Thinking
- Dataset de entrenamiento MIS: https://huggingface.co/datasets/Tuwhy/MIS_Train
- Resultado de busqueda web no relacionado con el modelo (librerias ZKP de Google): https://blog.google/innovation-and-ai/technology/safety-security/opening-up-zero-knowledge-proof-technology-to-promote-privacy-in-age-assurance/
