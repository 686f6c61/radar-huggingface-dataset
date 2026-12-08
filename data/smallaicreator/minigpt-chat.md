# SmallAICreator/Minigpt-chat

## Resumen

MiniGPT-22M Chat es un modelo de lenguaje conversacional de tamano muy reducido (22,5 millones de parametros) desarrollado por el creador independiente SmallAICreator. Se presenta como el chatbot multilingue coherente mas pequeno conocido, entrenado desde cero en una instancia de Google Colab con una GPU A100. Su proposito es ofrecer conversacion basica multilingue en un paquete de apenas 86 MB en formato GGUF, lo que permite ejecutarlo en dispositivos con recursos muy limitados, incluidos telefonos moviles.

El modelo sigue una arquitectura tipo GPT-2 (transformer decoder-only) y fue entrenado sobre una mezcla de SlimPajama, Wikipedia y unas 3.000 conversaciones de ejemplo, con un total de aproximadamente 4.000 millones de tokens vistos (unas 6,7 epocas sobre un corpus de 600 millones de tokens). El autor indica un ratio de sobrentrenamiento de 9-10x respecto al optimo de Chinchilla, decision intencionada para modelos pequenos.

Es relevante ahora como referencia de hasta donde se puede llevar la eficiencia en modelos conversacionales: demuestra que con 22,5M de parametros se puede mantener una conversacion coherente en diez idiomas y desplegarse en movil a mas de 70 tokens por segundo. No obstante, su utilidad practica esta acotada a tareas conversacionales simples, no a razonamiento complejo ni generacion de codigo de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only) |
| Parametros totales | 22.464.000 (22,5M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el autor distribuye una version GGUF de 86 MB; niveles de cuantizacion concretos no disponibles) |
| Idiomas soportados | en, fr, de, es, zh, ja, ar, hi, pt, it |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 0,2 GB; safetensors referenciados en metadatos) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura GPT-2 clasica, es decir, un transformer decoder-only con atencion causal. Con 22,5M de parametros se situa muy por debajo de los modelos conversacionales habituales, lo que explica su reducido tamano de archivo (86 MB en GGUF). No se documentan innovaciones arquitectonicas como atencion lineal, decodificacion especulativa ni mezclas de expertos; el autor menciona que otros modelos suyos posteriores (MiniGPT3-22M) si exploran hibridos Mamba-2/atencion, pero no este.

El entrenamiento se realizo desde cero en una A100 de Google Colab. La mezcla de datos combina SlimPajama, Wikipedia y aproximadamente 3.000 ejemplos de conversacion, con unos 4.000 millones de tokens vistos a lo largo de 6,7 epocas sobre un corpus de 600 millones de tokens. El autor reporta un ratio de sobrentrenamiento de 9-10x sobre el optimo de Chinchilla, con una perdida de validacion ligeramente inferior a la de entrenamiento y sin senales de sobreajuste. No se detalla si hubo fases de RLHF o DPO; la informacion disponible solo indica ajuste conversacional (chat-tuned).

## Capacidades

- Generacion de texto conversacional multi-turno con formato simple User/Assistant.
- Conversacion coherente basica en diez idiomas: ingles, frances, aleman, espanol, chino, japones, arabe, hindi, portugues e italiano.
- Respuestas de saludo y comportamiento conversacional, area en la que el autor afirma superar a Rocket-3B.
- Capacidad de chat comparable, segun el autor, a SmolVLM-256M en tareas de conversacion.
- Ejecucion local en dispositivos de bajos recursos, incluidos telefonos moviles.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Chatbot embebido en aplicaciones moviles: con 86 MB en GGUF y mas de 70 tokens/s en un Pixel 6a, puede integrarse en apps Android para conversacion basica offline sin depender de la nube.
- Asistente conversacional en dispositivos IoT o de borde: su huella minima permite desplegarlo en hardware con poca memoria para respuestas de saludo, FAQ y dialogos guiados.
- Demo educativa de entrenamiento de LLM: sirve para ilustrar el ciclo completo de entrenamiento desde cero, ajuste conversacional y cuantizacion GGUF en un entorno de recursos limitados.
- Prototipado rapido de interfaces de chat: util para validar flujos de UI y formato de prompt User/Assistant antes de migrar a modelos mayores.
- Traduccion y respuesta multilingue de frases cortas: su soporte de diez idiomas permite respuestas sencillas en contextos de atencion basica multilingue.
- Pruebas de inferencia local con llama.cpp, LM Studio u Ollama: util como banco de pruebas para medir latencia y throughput en hardware modesto.
- Filtro o primera capa de triaje conversacional: puede gestionar saludos y consultas triviales antes de derivar a un modelo mayor, reduciendo coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo aporta comparaciones cualitativas y una metrica de velocidad:

| Metrica | Valor | Fuente |
|---|---|---|
| Throughput en Pixel 6a | 70+ tokens/s | Model card |
| Comparacion cualitativa | Supera a Rocket-3B en saludos/conversacion | Model card |
| Comparacion cualitativa | Comparable a SmolVLM-256M en tareas de chat | Model card |
| Perdida de validacion | Ligeramente inferior a la de entrenamiento | Model card |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquier cuantizacion GGUF razonable (el archivo distribuido pesa 86 MB; con overhead de contexto, cabe holgadamente en 512 MB-1 GB).
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060, RTX 3060, RTX 4090) e incluso CPUs; el modelo se entrena en A100 pero la inferencia no requiere hardware dedicado.
- Cabe en GPU consumer y en moviles: el autor reporta 70+ tokens/s en un Pixel 6a.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y cualquier runtime compatible con GGUF.
- Latencia y throughput: mas de 70 tokens/s en Pixel 6a segun el autor; no hay datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniGPT-22M Chat | 22,5M | no disponible | Apache 2.0 | Hugging Face (GGUF) | Chat multilingue en 10 idiomas, 86 MB |
| SmolVLM-256M | 256M | no disponible | no disponible en la informacion | Hugging Face | Referencia del autor para tareas de chat; multimodal |
| Rocket-3B | 3B | no disponible | no disponible en la informacion | no disponible en la informacion | Referencia del autor en comportamiento conversacional |
| MiDo-70M-v4 | 70M | no disponible | no disponible en la informacion | Hugging Face (mismo autor) | Modelo de chat del mismo autor, mayor tamano |

La comparacion con SmolVLM-256M y Rocket-3B proviene unicamente de afirmaciones cualitativas del autor; no se dispone de resultados numericos que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Con 22,5M de parametros, la capacidad de razonamiento, matematicas y conocimiento factual es muy limitada; no es adecuado para tareas que requieran precision.
- Riesgo elevado de alucinacion y de respuestas genericas o incoherentes en conversaciones largas o complejas.
- Longitud de contexto no documentada; no se recomienda para dialogos con historial extenso.
- El soporte multilingue, aunque declarado para diez idiomas, probablemente sea desigual y mucho mas debil en idiomas con menos representacion en los datos (arabe, hindi, japones).
- Las afirmaciones de rendimiento (superar a Rocket-3B, comparable a SmolVLM-256M) son cualitativas y no verificadas con benchmarks publicos.
- Aunque la licencia Apache 2.0 permite uso comercial, la calidad del modelo limita su viabilidad en produccion mas alla de tareas triviales.
- El autor lo describe como uno de sus modelos antiguos; existen alternativas posteriores suyas (GRAFT-1B, GRAFT-10B-A2B, MiDo-70M-v4) con mayor capacidad.
- No se documenta filtrado de seguridad ni alineacion; puede generar contenido inapropiado sin salvaguardas.

## Enlaces

- Hugging Face: https://huggingface.co/SmallAICreator/Minigpt-chat
- GRAFT-50B-A3B-GGUF: https://huggingface.co/SmallAICreator/GRAFT-50B-A3B-GGUF
- GRAFT-10B-A2B-GGUF: https://huggingface.co/SmallAICreator/GRAFT-10B-A2B-GGUF
- GRAFT-10B-A2B-Mobile-GGUF: https://huggingface.co/SmallAICreator/GRAFT-10B-A2B-Mobile-GGUF
- GRAFT-1B: https://huggingface.co/SmallAICreator/GRAFT-1B
- GRAFT-1B-Agentic: https://huggingface.co/SmallAICreator/GRAFT-1B-Agentic
- GRAFT-1B-Vision-GGUF: https://huggingface.co/SmallAICreator/GRAFT-1B-Vision-GGUF
- GMiDo-1B: https://huggingface.co/SmallAICreator/GMiDo-1B
- MiDo-70M-v4: https://huggingface.co/SmallAICreator/MiDo-70M-v4
- MiniGPT3-22M: https://huggingface.co/SmallAICreator/MiniGPT3-22M
- MiniGPT2-22M-GGUF: https://huggingface.co/SmallAICreator/MiniGPT2-22M-GGUF
- TRM-LM-v3-10M: https://huggingface.co/SmallAICreator/TRM-LM-v3-10M
- t2i300m: https://huggingface.co/SmallAICreator/t2i300m
- L-AI (app Android): https://huggingface.co/SmallAICreator/L-AI-Android
